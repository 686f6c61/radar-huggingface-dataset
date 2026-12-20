# IteraCompute/Relic-Y2K-20B-Chat-MXFP4

## Resumen

Relic-Y2K-20B-Chat-MXFP4 es una cuantizacion en precision mixta OCP MXFP4 del modelo Relic-Y2K-20B-Chat, un transformer de 20.000 millones de parametros orientado a razonamiento historico "point-in-time" con corte de conocimiento anterior al ano 2000. Lo publica IteraCompute, que parte del checkpoint base de GeneralReasoning y aplica una compresion de 4 bits sobre las 350 proyecciones lineales de sus 50 capas, manteniendo en BF16 nativo los embeddings, el `lm_head` (no atado) y todas las RMSNorm de Q/K y LayerNorm.

El resultado reduce el peso de 37,92 GiB en BF16 a 11,68 GiB (-69,2%), lo que permite ejecutar un modelo de 20B con 131K tokens de contexto en una sola GPU de 16-24 GB, incluyendo tarjetas Blackwell, Ampere/Hopper mediante kernels Marlin y GPUs AMD con ROCm. La cuantizacion usa grupos de 32 con escalas E8M0 seleccionadas por busqueda MSE de tres candidatos por bloque, con una SQNR media de 19,040 dB (minima de 18,82 dB) en las proyecciones lineales.

Su relevancia actual reside en que combina una arquitectura hibrida de atencion (ventana deslizante de 1.024 tokens alternada con atencion global cada quinta capa) con un formato de cuantizacion estandarizado por OCP, lo que facilita el despliegue entre fabricantes de GPU en lugar de quedar atado a un unico ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Y2kSwaForCausalLM` (50 capas; atencion de ventana deslizante de 1.024 tokens alternada con atencion global cada 5 capas) |
| Parametros totales | 20B (segun el nombre del modelo y la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | OCP MXFP4 (grupo de 32, escalas E8M0) con BF16 nativo en embeddings, `lm_head` y normas; build gemela NVFP4 disponible |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 903 tensores, 12,5 GB de repo) con `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Y2kSwaForCausalLM`, un transformer de 50 capas que intercala atencion de ventana deslizante de 1.024 tokens con atencion global cada quinta capa. Este diseno hibrido reduce el coste cuadratico de la atencion en secuencias largas manteniendo acceso global periodico, lo que hace viable el contexto de 131K tokens. El vocabulario es de 131K tokens y el `lm_head` no esta atado a los embeddings.

La cuantizacion de IteraCompute opera sobre las 350 proyecciones lineales de las 50 capas con OCP MXFP4 y `group_size=32`, eligiendo escalas de potencia de dos (E8M0) mediante busqueda MSE de tres candidatos por bloque, con un RMSE aproximado del 11,17%. Los subsistemas sensibles se preservan en BF16 nativo: los embeddings de 131K, el `lm_head` no atado y las 200 RMSNorm de Q/K y LayerNorm de las 50 capas, para no degradar la calibracion del vocabulario historico. El repo incluye el runtime de arquitectura personalizada (`modeling_relic.py`, paquetes `vllm/` y `sglang/`), `SHA256SUMS` y `quantization-run.json` del commit `cbaa70b4916569483293b65ea74b383b87b7364f`.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tags `conversational`).
- Razonamiento historico "point-in-time": el modelo base tiene corte de conocimiento anterior al ano 2000, orientado a pronostico y analisis con informacion de esa epoca.
- Capacidades multilingues en ingles y chino, con soporte multilingue adicional.
- Razonamiento de multiples pasos y uso como base conversacional (tags `reasoning`, `forecasting`).
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo de pensamiento en la informacion disponible.
- Compatible con inferencia en vLLM, con kernels Marlin (W4A16) en Ampere/Hopper y FlashInfer nativo W4A4 en Blackwell, ademas de ROCm en AMD.

## Casos de uso

- Despliegue en una sola GPU de consumo: al ocupar 11,68 GiB, el modelo cabe en tarjetas de 16-24 GB (RTX 4080/4090/5080/5090, L4) donde un 20B en BF16 requeriria 48-80 GB o dos GPUs de 24 GB.
- Analisis historico y pronostico con corte pre-2000: util para tareas que exigen razonar sin conocimiento posterior al ano 2000, como simulaciones de escenarios o evaluacion de modelos de forecasting point-in-time.
- Atencion al cliente y conversaciones multi-turno: los 131K tokens de contexto permiten mantener historiales largos de conversacion y documentos de referencia extensos en una sola sesion.
- Procesamiento de documentos largos en ingles y chino: la combinacion de contexto de 131K y arquitectura de ventana deslizante reduce el coste de atencion en entradas extensas.
- Inferencia en infraestructura AMD: al ser un formato OCP MXFP4 con soporte ROCm, permite desplegar el modelo en GPUs AMD sin depender exclusivamente de CUDA.
- Servicio de generacion de texto con vLLM: el repo incluye los paquetes de runtime y configuracion `compressed-tensors` necesarios para servir el modelo con vLLM.
- Evaluacion comparativa de cuantizacion: la build gemela NVFP4 (grupo de 16, escalas FP8-E4M3, ~20,46 dB) permite comparar fidelidad frente a portabilidad entre GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR media (proyecciones lineales) | 19,040 dB |
| SQNR minima | 18,82 dB |
| RMSE | ~11,17% |
| Tamano de checkpoint | 11,68 GiB (12,54 GB) |
| Reduccion frente a BF16 (37,92 GiB) | -69,2% |
| Proyecciones cuantizadas | 350 (9,49 GiB) |
| Modulos preservados en BF16 | 2,19 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,68 GiB de pesos (12,54 GB); con overhead de KV cache y activaciones, el despliegue practico se situa en una GPU de 16-24 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5070 Ti, RTX 5090, PRO 6000) con FlashInfer W4A4 nativo; Hopper/Ampere con kernels Marlin W4A16; AMD con ROCm.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB (RTX 4080, 4090, 5080, 5090, L4).
- Opciones de despliegue: vLLM (libreria declarada), Transformers con `modeling_relic.py`, y paquetes incluidos para SGLang.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Fidelidad | Licencia | GPU objetivo |
|---|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-MXFP4 (este) | 20B | 131K | OCP MXFP4, 11,68 GiB | 19,040 dB SQNR media | Apache 2.0 | 1x 16-24 GB (Blackwell, Marlin, ROCm) |
| Relic-Y2K-20B-Chat-NVFP4 | 20B | 131K | NVFP4, ~12,24 GiB | ~20,46 dB SQNR | Apache 2.0 | 1x 16-24 GB (Blackwell) |
| Relic-Y2K-20B-Chat (BF16) | 20B | 131K | BF16, 37,92 GiB | Referencia | Apache 2.0 | 1x 48-80 GB o 2x 24 GB |

La diferencia clave entre las dos builds cuantizadas es que NVFP4 usa grupos de 16 y escalas FP8-E4M3 para maxima fidelidad en Blackwell, mientras que MXFP4 usa grupos de 32 y escalas E8M0 para portabilidad entre Blackwell, Hopper/Ampere (Marlin) y AMD ROCm.

## Limitaciones y advertencias

- Corte de conocimiento anterior al ano 2000: el modelo no conoce hechos posteriores a esa fecha, lo que limita su uso en tareas que requieran informacion reciente.
- Riesgo de alucinacion: no se han publicado evaluaciones de tasas de alucinacion; al tratarse de un modelo conversacional sin datos de benchmarks, debe validarse antes de uso en produccion.
- Fidelidad de cuantizacion: la SQNR media de 19,040 dB implica una perdida de precision frente al BF16 de referencia; para tareas sensibles a la precision puede ser preferible la build NVFP4 o el modelo base.
- Idiomas: el soporte explicito se limita a ingles y chino; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero debe verificarse el aviso `NOTICE` incluido en el repo.
- Dependencia de runtime personalizado: requiere `modeling_relic.py` y los paquetes de plugin de ventana deslizante local/global incluidos; no es un modelo estandar de Transformers.
- El recuento de parametros de 20B proviene del nombre del modelo y de la model card; no se ha verificado de forma independiente.
- Los kernels W4A4 nativos solo estan disponibles en Blackwell; en otras arquitecturas se usan kernels Marlin W4A16, con impacto potencial en latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Relic-Y2K-20B-Chat-MXFP4
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Build gemela NVFP4: https://huggingface.co/IteraCompute/Relic-Y2K-20B-Chat-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
