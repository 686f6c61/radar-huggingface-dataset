# mountains11/GLM-5.3-FITQ-3bpw

## Resumen

GLM-5.3-FITQ-3bpw es una cuantizacion del modelo GLM-5.3 en formato FITQ (Fused Integer Tensor Quantization) con una precision efectiva de aproximadamente 3,17 bits por peso. Lo publica el usuario mountains11 sobre el checkpoint base zai-org/GLM-5.3-FP8, desarrollado por Zhipu AI (Z.ai). Se trata de un empaquetado listo para servir en vLLM, no de un modelo entrenado desde cero: el autor no modifica ni ablitera los pesos, solo los comprime y los reorganiza en el formato nativo fragmentado `fitq-index/1`.

El modelo conserva la arquitectura completa de GLM-5.3: 78 capas, clase `GlmMoeDsaForCausalLM`, es decir, un transformer con mezcla de expertos (MoE) y atencion dispersa (DSA, Deep Sparse Attention). La cuantizacion reduce el peso total a 279 GiB repartidos en 7 fragmentos de como maximo 42 GiB cada uno, lo que permite cargarlo en mallas multi-GPU heterogeneas sin necesidad de convertir a otros formatos.

Su relevancia practica esta en que hace viable servir un modelo de esta escala con una ventana de contexto verificada de 192K tokens en un mesh de 5 GPUs (1x96 GiB + 4x64 GiB) con paralelismo de pipeline, y con soporte completo de tool calling y parser de razonamiento. La licencia MIT facilita su uso comercial, aunque las condiciones del modelo base deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (DSA); clase `GlmMoeDsaForCausalLM`, 78 capas |
| Parametros totales | no disponible (el repo no declara el recuento; el peso cuantizado es de 279 GiB a ~3,17 bpw) |
| Parametros activos | no disponible |
| Longitud de contexto | 196.608 tokens (192K) verificados; 131K con 207.488 tokens KV |
| Tipos de cuantizacion | FITQ mixto, ~3,17 bpw efectivos (formato nativo `fitq-index/1`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | FITQ fragmentado (7 shards `.fitq` + `.sha256`), indice `model.fitq.index.json`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint base es GLM-5.3 de Zhipu AI, un modelo de mezcla de expertos con atencion dispersa (DSA) de 78 capas. Esta publicacion no entrena ni afina el modelo: aplica cuantizacion FITQ de precision mixta sobre los pesos FP8 originales, alcanzando unos 3,17 bits por peso efectivos con 59.110 entradas en el manifiesto FITQ. El resultado se empaqueta en el formato fragmentado nativo que vLLM carga directamente, con `config.json` preconfigurado con `"quantization_config": {"quant_method": "fitq"}`.

La innovacion tecnica del paquete es de despliegue, no de entrenamiento: incluye parches para arquitecturas `sm_80` y `sm_120`, un kernel Union Sparse MLA (`_fitq_C`) y una receta de servicio con decodificacion especulativa mediante el drafter oficial GLM-5.3-DFlash2 (`num_speculative_tokens=7`, `draft_sample_method="probabilistic"`). No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) soportado por el parser de razonamiento `glm47`.
- Generacion y edicion de codigo, incluida la edicion sobre contextos largos.
- Tool calling y function calling completos, expuestos tanto en `/v1/chat/completions` como en `/v1/messages`.
- Razonamiento multi-paso y flujos de agente gracias a la ventana de 192K tokens.
- Decodificacion especulativa con el drafter DFlash2 para acelerar la generacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Edicion de codigo sobre repositorios grandes: con 192K tokens de contexto verificados, el modelo puede cargar varios ficheros y aplicar cambios coherentes entre ellos, apoyandose en el modo de alta aceptacion del drafter para alcanzar 56-65 tok/s.
- Asistentes de razonamiento tecnico: el parser de razonamiento y el modo think permiten separar el razonamiento interno de la respuesta final en tareas de analisis complejo, con 36-38 tok/s a concurrencia 1.
- Agentes con tool calling: la integracion nativa con `/v1/chat/completions` y `/v1/messages` facilita conectar herramientas externas en pipelines de automatizacion multi-paso.
- Servicio de chat concurrente: con `temp=0.7` y concurrencia 2 el mesh reporta 57-70 tok/s agregados, adecuado para atencion a usuarios en entornos de baja concurrencia.
- Procesamiento de documentos extensos: la ventana de 192K permite resumir o extraer informacion de contratos, informes o expedientes largos en una sola pasada.
- Despliegue en infraestructura heterogenea: los parches `sm_80` y `sm_120` permiten mezclar GPUs de distintas generaciones (por ejemplo A100 con RTX 40/50) en un mismo mesh PP=5, reduciendo el coste de hardware frente a un nodo homogeneo de gama alta.
- Evaluacion e investigacion de cuantizacion: sirve como referencia para medir la perdida de calidad de FITQ a 3 bpw frente al checkpoint FP8 original en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

Los unicos datos publicados son de throughput del autor, medidos en un mesh PP=5 heterogeneo (`sm_120` + 4x `sm_80`, PCIe Gen2 x4), no de calidad de modelo:

| Carga de trabajo | Concurrencia | Aceptacion media | Throughput |
|---|---|---|---|
| Razonamiento (think) + codigo, `temp=0.0` | c=1 | ~3,2-3,5 | 36-38 tok/s |
| Codigo de alta aceptacion / edicion de contexto largo | c=1 | ~4,9-5,7 | 56-65 tok/s |
| Trafico concurrente mixto, `temp=0.7` | c=2 | ~3,4-4,0 | 57-70 tok/s agregados |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Peso total del checkpoint: 279 GiB en 7 fragmentos de hasta 42 GiB; requiere almacenamiento local suficiente antes de cargar.
- VRAM: el autor verifica el servicio en un mesh de 352 GiB totales (1x96 GiB + 4x64 GiB) con PP=5 para 192K de contexto. No se documenta una configuracion menor.
- GPUs recomendadas: combinacion de una GPU de 96 GiB (H100/H200 o similar) con cuatro de 64 GiB (A100 64GB, por ejemplo), o mezcla `sm_80`/`sm_120` segun los parches incluidos.
- Consumer GPU: no cabe en una sola GPU de consumo; el checkpoint exige reparto multi-GPU por su tamano.
- Despliegue: vLLM con el launcher `serve.sh` del repo caseylamm/glm53-fitq-vllm-mesh; drafter DFlash2 para decodificacion especulativa. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: los indicados en la tabla de benchmarks (36-70 tok/s segun carga), medidos sobre PCIe Gen2 x4, por lo que un interconnect mejor deberia mejorar las cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| GLM-5.3-FITQ-3bpw | no disponible (78 capas MoE) | 192K | FITQ ~3,17 bpw | MIT | FITQ fragmentado (vLLM) |
| GLM-5.3-FP8 (base) | mismo modelo | no disponible | FP8 | verificar en zai-org | safetensors/FP8 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados: se desconoce la degradacion real frente al checkpoint FP8 a 3,17 bpw en razonamiento, codigo y matematicas.
- La licencia MIT del empaquetado no sustituye necesariamente las condiciones del modelo base zai-org/GLM-5.3-FP8; conviene verificar la licencia del checkpoint original antes de uso comercial.
- El despliegue depende de parches y kernels no oficiales (`_fitq_C`, parches `sm_80`/`sm_120`) mantenidos por un tercero; riesgo de incompatibilidad con futuras versiones de vLLM.
- Requiere infraestructura multi-GPU de gran tamano (352 GiB de VRAM verificados); no es viable en entornos de una sola GPU ni en consumer.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- No se documentan idiomas soportados ni capacidades multimodales; no asumir multilingueismo sin verificar contra el modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no hay evaluaciones de sesgo publicadas para esta cuantizacion.
- El rendimiento medido se obtuvo sobre PCIe Gen2 x4, lo que probablemente infravalora el throughput en interconnects modernos (NVLink, PCIe Gen4/5).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mountains11/GLM-5.3-FITQ-3bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-FP8
- Receta de servicio y parches vLLM: https://github.com/caseylamm/glm53-fitq-vllm-mesh
