# liodon-ai/MiniCPM5-2B-FP8

## Resumen

MiniCPM5-2B-FP8 es una cuantizacion en FP8 dinamico del modelo openbmb/MiniCPM5-2B, publicada por Liodon AI. El modelo base es un transformer denso de 2.516.756.480 parametros (aproximadamente 2,5 mil millones) desarrollado por OpenBMB, orientado a generacion de texto y conversacion. Esta version cuantizada reduce el peso en disco de 5,0 GB a 3,1 GB manteniendo los pesos en formato FP8 (E4M3) por canal, con activaciones cuantizadas dinamicamente por token en tiempo de inferencia.

La relevancia de esta publicacion radica en que permite desplegar un modelo de 2,5B en GPUs con soporte nativo de FP8 (compute capability 8.9 o superior) con menor huella de memoria y mayor throughput que la version en BF16, sin necesidad de un dataset de calibracion. Al usar el esquema FP8_DYNAMIC de llm-compressor, los pesos cuantizados son un casteo directo del original, lo que elimina el sesgo introducido por conjuntos de calibracion.

La cuantizacion esta pensada para servir el modelo con vLLM, TGI o SGLang en hardware Ada/Hopper/Blackwell. En GPUs anteriores, estos motores dequantizan a un tipo soportado, perdiendo la ventaja de velocidad y memoria. Es una ficha relevante para quienes evaluan alternativas ligeras y cuantizadas para despliegue en produccion con contexto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia llama segun tags del Hub) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) pesos por canal, activaciones dinamicas por token; lm_head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 2,5B parametros de la familia MiniCPM5 de OpenBMB. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO; esa informacion corresponderia a la model card del modelo base openbmb/MiniCPM5-2B, que no se ha proporcionado en esta busqueda.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion: se aplica el esquema FP8_DYNAMIC de llm-compressor, con pesos casteados a FP8 E4M3 por canal de forma anticipada y activaciones cuantizadas dinamicamente por token en inferencia. No se requiere calibracion, y la cabeza de salida (lm_head) se mantiene sin cuantizar por su impacto desproporcionado en calidad frente a su tamano. El resultado es un checkpoint de 3,1 GB frente a los 5,0 GB del original.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Compatible con el ecosistema transformers y con motores de inferencia de alto rendimiento (vLLM, TGI, SGLang).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.
- Ejecucion acelerada en FP8 en GPUs con compute capability 8.9 o superior.

## Casos de uso

- Despliegue de un chatbot ligero en produccion: el modelo de 2,5B en FP8 ocupa 3,1 GB, lo que permite servirlo en una unica GPU pequena (L4, L40S o RTX 40-series) con vLLM, dejando margen de VRAM para el KV cache y concurrencia.
- Asistente conversacional embebido en aplicaciones: al ser un modelo pequeno y cuantizado, encaja en entornos con presupuesto de memoria ajustado, como servicios edge con GPU Ada o instancias cloud de gama baja.
- Generacion de texto a gran escala con coste reducido: el FP8 dinamico mejora el throughput frente a BF16 en hardware Hopper/Ada, adecuado para tareas de resumen, clasificacion o parafraseo por lotes.
- Prototipado rapido de pipelines de NLP: la integracion directa con transformers y con `vllm serve` permite levantar un endpoint compatible con la API de OpenAI en minutos.
- Evaluacion de modelos pequenos en investigacion: sirve como baseline cuantizado para comparar calidad frente al modelo base en BF16 y medir el impacto del FP8 dinamico.
- Backend de bajo coste para demos y entornos de staging: el checkpoint de 3,1 GB se descarga y arranca rapido, lo que facilita pruebas de integracion en CI o entornos efimeros.
- Fine-tuning ligero con QLoRA sobre la version cuantizada: no confirmado en la informacion disponible; requeriria validacion especifica con el stack de compressed-tensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB solo para pesos; anadir KV cache y overhead del runtime (tipicamente 1-3 GB adicionales segun contexto y batch).
- GPUs recomendadas con FP8 nativo (compute capability 8.9 o superior): RTX 40-series (4090, 4080, etc.), L4, L40S, H100, H200, B100, B200, GB10.
- GPUs sin FP8 nativo: vLLM y TGI dequantizan a un tipo soportado; el modelo funciona pero pierde la ventaja de velocidad y memoria.
- Cabe en GPU de consumo: si, en RTX 40-series con soporte FP8; en GPUs anteriores funcionaria con dequantizacion.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/MiniCPM5-2B-FP8`), TGI (imagen oficial de Hugging Face con `--model-id`), SGLang (`python -m sglang.launch_server --model-path ...`) y transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/MiniCPM5-2B-FP8 | 2,52B | no disponible | FP8 dinamico | other | Hugging Face |
| openbmb/MiniCPM5-2B (base) | 2,52B | no disponible | BF16 | other | Hugging Face |
| Otros modelos de ~2-3B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los terminos del modelo base (openbmb/MiniCPM5-2B) antes de cualquier uso comercial; esta ficha no puede confirmar si se permite.
- La cuantizacion FP8 puede introducir degradacion de calidad frente al modelo en BF16; no se han publicado evaluaciones comparativas en la informacion disponible.
- En GPUs sin compute capability 8.9 o superior, el modelo se dequantiza en tiempo de ejecucion, lo que anula la ventaja de memoria y velocidad.
- Riesgo de alucinacion inherente a modelos de 2,5B; no apto para tareas de alta precision sin verificacion.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue adecuado.
- Longitud de contexto no disponible; conviene validarla empiricamente antes de disenar flujos con prompts largos.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Publicacion con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Modelo cuantizado: https://huggingface.co/liodon-ai/MiniCPM5-2B-FP8
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Herramienta de cuantizacion (llm-compressor): https://github.com/vllm-project/llm-compressor
- Perfil del autor: https://huggingface.co/liodon-ai
