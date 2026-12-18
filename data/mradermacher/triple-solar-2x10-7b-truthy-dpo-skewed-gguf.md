# mradermacher/Triple-SOLAR-2x10.7b-truthy-dpo-SKEWED-GGUF

## Resumen

Triple-SOLAR-2x10.7b-truthy-dpo-SKEWED-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Triple-SOLAR-2x10.7b-truthy-dpo-SKEWED, publicado por el usuario mradermacher. El modelo original es un merge generado con mergekit a partir de la familia SOLAR 2x10.7b (una arquitectura de tipo SOLAR, derivada de Mistral, con escalado de profundidad), y ha sido sometido a un proceso de alineacion tipo DPO con un sesgo declarado hacia la veracidad ("truthy") y un ajuste asimetrico ("SKEWED"). El resultado es un modelo conversacional en ingles de aproximadamente 19.190 millones de parametros.

La relevancia de esta ficha reside en que ofrece versiones cuantizadas listas para ejecutar en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, etc.), con un rango de tamanos que va desde 7,2 GB (Q2_K) hasta 20,5 GB (Q8_0). Esto permite desplegar un modelo de ~19B en GPUs consumer de gama alta o en configuraciones con memoria unificada.

No obstante, se trata de un merge experimental de terceros sin licencia declarada en el repositorio y sin resultados de benchmarks publicados, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo SOLAR (derivada de Mistral), fusionada con mergekit; detalles exactos no disponibles |
| Parametros totales | 19.187.634.176 (~19,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes i1/imatrix en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers/Hugging Face |
| Tamano del repositorio | 155,2 GB |
| Modelo base | SzilviaB/Triple-SOLAR-2x10.7b-truthy-dpo-SKEWED |

## Arquitectura y entrenamiento

El modelo base es un merge realizado con mergekit, como indican las etiquetas del repositorio (`mergekit`, `merge`). El nombre "2x10.7b" sugiere una fusion de dos modelos de ~10,7B de parametros cada uno, lo que da lugar a un total de ~19,2B, consistente con los metadatos del Hub. La arquitectura subyacente de la familia SOLAR se basa en el transformer de Mistral con escalado de profundidad (depth up-scaling), aunque no se detallan en la informacion disponible los hiperparametros del merge ni la configuracion exacta de capas.

El sufijo "truthy-dpo-SKEWED" indica que el merge fue sometido a un ajuste con DPO (Direct Preference Optimization) orientado a la veracidad, con algun tipo de sesgo o asimetria ("SKEWED") en los datos de preferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o SFT. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline declarado.
- Razonamiento de proposito general y respuesta a instrucciones, heredado de la familia SOLAR/Mistral.
- Capacidad de codigo y matematicas: plausible por la base SOLAR, pero no verificada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo "thinking" o vision/audio: no disponible.

## Casos de uso

- Asistente conversacional en ingles para prototipos locales: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU consumer de gama alta usando cuantizaciones Q4_K_M (~11,7 GB) o Q5_K_M (~13,7 GB), ofreciendo respuestas conversacionales sin depender de la nube.
- Evaluacion de tecnicas de merge y DPO: investigadores que estudien fusiones de modelos pueden usar este checkpoint como caso practico de un merge 2x10.7B con ajuste DPO orientado a veracidad.
- Generacion de texto en entornos con memoria unificada (Apple Silicon, GPUs con 24 GB o mas): las cuantizaciones Q6_K (15,8 GB) y Q8_0 (20,5 GB) caben en equipos con 24-32 GB de memoria unificada, permitiendo inferencia de calidad casi completa en local.
- Chatbot de dominio acotado en ingles: para tareas de soporte o Q&A en ingles donde se priorice la veracidad (por el ajuste "truthy"), siempre que se valide el comportamiento con datos propios antes de produccion.
- Banco de pruebas para comparar cuantizaciones: el repositorio ofrece 14 variantes GGUF, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de respuesta sobre un mismo modelo base.
- Generacion de texto offline en entornos air-gapped: al ser un GGUF estatico, puede desplegarse sin conexion en estaciones de trabajo con GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): ~7,2 GB (Q2_K), ~11,7 GB (Q4_K_M, recomendada), ~13,7 GB (Q5_K_M), ~15,8 GB (Q6_K), ~20,5 GB (Q8_0). Hay que anadir overhead de contexto KV-cache, no cuantificado en la informacion disponible.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M a Q8_0 con contexto moderado; A100/H100 para mayor contexto y throughput; GPUs de 16 GB (p. ej. RTX 4080) solo para cuantizaciones Q3/Q4 bajas con contexto reducido.
- Cabe en consumer GPU: si, en RTX 3090/4090 (24 GB) con Q4_K_M a Q8_0; en GPUs de 16 GB con Q3_K_M o IQ4_XS y contexto limitado; en Apple Silicon con 24-32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Triple-SOLAR-2x10.7b-truthy-dpo-SKEWED-GGUF | ~19,2B | no disponible | no disponible | GGUF | Merge experimental con DPO orientado a veracidad; solo ingles |
| SOLAR-10.7B (Upstage) | ~10,7B | 4096 (segun documentacion publica de SOLAR) | Apache 2.0 (segun documentacion publica de SOLAR) | safetensors, GGUF | Modelo base de la familia; menor tamano, licencia permisiva |
| Mistral-7B-Instruct | ~7,2B | 8192 (segun documentacion publica de Mistral) | Apache 2.0 (segun documentacion publica de Mistral) | safetensors, GGUF | Alternativa mas ligera y con licencia clara |
| Modelos ~20B de la familia Mistral (p. ej. variantes Mixtral no MoE) | no disponible | no disponible | no disponible | no disponible | No disponible como comparativa directa verificada |

Nota: los datos de los modelos de comparacion provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; deben verificarse antes de usarse en decisiones tecnicas.

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no declara licencia, lo que impide asumir uso comercial sin consultar al autor del modelo base (SzilviaB) y a los autores de los modelos fusionados.
- Modelo merge experimental: los merges con mergekit pueden degradar capacidades respecto a los modelos originales, y no hay benchmarks que cuantifiquen el efecto.
- Solo ingles: la model card declara unicamente `en`; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no hay evaluaciones de veracidad publicadas pese al sufijo "truthy"; el ajuste DPO no garantiza ausencia de alucinaciones.
- Contexto no documentado: se desconoce la longitud de contexto efectiva, lo que limita el diseno de aplicaciones con ventanas largas.
- Sin soporte verificado de tool calling ni agentes: no se documenta function calling, por lo que no es apto para pipelines de agentes sin validacion previa.
- Repositorio de gran tamano (155,2 GB): la descarga completa es costosa; conviene descargar solo el archivo GGUF de la cuantizacion deseada.
- Cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Sin datos de latencia ni throughput: no se puede estimar el coste de despliegue en produccion sin pruebas propias.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Triple-SOLAR-2x10.7b-truthy-dpo-SKEWED-GGUF
- Modelo base: https://huggingface.co/SzilviaB/Triple-SOLAR-2x10.7b-truthy-dpo-SKEWED
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Triple-SOLAR-2x10.7b-truthy-dpo-SKEWED-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Triple-SOLAR-2x10.7b-truthy-dpo-SKEWED-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
