# abacusai/Smaug-Mini-GGUF

## Resumen

Smaug-Mini-GGUF es la distribucion en formato GGUF del modelo Smaug-Mini de Abacus.AI, un ajuste fino (fine-tune) orientado a uso agente y automatizacion construido sobre Qwen3.8-27B. El paquete incluye siete cuantizaciones distintas, desde IQ3_M hasta Q8_0, ademas del proyector de vision necesario para la entrada de imagenes, lo que permite ejecutar el modelo en llama.cpp, Ollama y LM Studio sobre hardware de consumo.

El modelo base cuenta con aproximadamente 26.900 millones de parametros en pesos completos y una ventana de contexto que, segun la model card, llega hasta 32K tokens en la configuracion mas ligera. Su proposito principal es el uso en pipelines agente: llamadas a herramientas (tool calling), razonamiento multi-paso y automatizacion de flujos de trabajo, con soporte adicional de entrada multimodal imagen-texto.

La relevancia de esta publicacion radica en que ofrece una via practica de desplegar un modelo de ~27B con capacidades agenticas y de vision en GPUs de 16 GB o incluso de 12 GB (con descarga parcial a CPU), bajo licencia Apache 2.0, lo que facilita su adopcion tanto en investigacion como en entornos de produccion con restricciones de coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es un fine-tune de Qwen3.8-27B; la model card no detalla la arquitectura interna) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K tokens (segun la model card, en la cuantizacion mas ligera) |
| Tipos de cuantizacion | IQ3_M, Q3_K_M, IQ4_XS, Q4_K_M, y hasta Q8_0 (siete variantes en total, segun la model card) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision incluido para entrada de imagenes |

## Arquitectura y entrenamiento

Smaug-Mini es un fine-tune de Qwen3.8-27B desarrollado por Abacus.AI, especializado en uso agente, tool calling y automatizacion. La model card de esta publicacion GGUF no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: las conversiones GGUF se generaron con llama.cpp (commit 71a6a11) a partir de los pesos BF16, empleando una matriz de importancia (imatrix) derivada del dataset de calibracion `calibration_datav3` de bartowski, que se incluye en el repositorio. Los ficheros omiten la cabeza de prediccion multi-token (multi-token-prediction head), que la model card principal desaconseja usar para decodificacion especulativa. Cada cuantizacion fue validada en llama-server con thinking activado, thinking desactivado, una imagen y una llamada a herramienta.

## Capacidades

- Generacion de texto en ingles con soporte de razonamiento (modo thinking activable y desactivable).
- Entrada multimodal imagen-texto: el paquete incluye el proyector de vision necesario para procesar imagenes.
- Tool calling y function calling, orientado a integracion con APIs y automatizacion.
- Razonamiento multi-paso y comportamiento agente (etiquetado como "agentic" en el repositorio).
- Capacidades conversacionales multi-turno.
- Ejecucion en llama.cpp, Ollama y LM Studio gracias al formato GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K tokens, manteniendo el hilo de la conversacion y llamando a herramientas (consultas a bases de datos, gestion de pedidos) mediante tool calling.
- Automatizacion de flujos de trabajo con agentes: su entrenamiento especifico en comportamiento agentico permite encadenar pasos de razonamiento y ejecutar acciones sobre APIs externas en pipelines de automatizacion.
- Procesamiento de documentos con imagenes: gracias al proyector de vision incluido, puede extraer informacion de capturas, formularios o diagramas y combinarla con texto en tareas de extraccion estructurada.
- Asistentes de codigo en local: desplegado via llama.cpp u Ollama en una GPU de 16 GB, puede actuar como asistente de programacion con tool calling para ejecutar comandos o consultar documentacion.
- Investigacion sobre cuantizacion: el repositorio incluye metricas KLD (mean KLD, 99% KLD y porcentaje de mismo token top) por cuantizacion, lo que lo convierte en un caso de estudio practico para evaluar el impacto de la cuantizacion en modelos de ~27B.
- Despliegue en entornos con hardware limitado: las variantes IQ3_M (11,7 GiB) y Q3_K_M (12,4 GiB) permiten ejecutar el modelo en GPUs de 12-16 GB, con descarga parcial a CPU cuando es necesario, habilitando prototipos y demos en equipos de consumo.
- Evaluacion comparativa de cuantizaciones en produccion: los datos de KLD permiten elegir la cuantizacion adecuada segun el presupuesto de memoria y la fidelidad requerida (por ejemplo, IQ4_XS con 94,7% de mismo token top frente a IQ3_M con 90,3%).

## Benchmarks y rendimiento

La model card de esta publicacion GGUF incluye metricas de fidelidad de cuantizacion (KLD) respecto a los pesos BF16, pero no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | Mean KLD | 99% KLD | Mismo token top |
|---|---|---|---|---|
| IQ3_M | 11,7 GiB | 0,0575 | 0,528 | 90,3% |
| Q3_K_M | 12,4 GiB | 0,0494 | 0,472 | 90,6% |
| IQ4_XS | 14,0 GiB | 0,0167 | 0,175 | 94,7% |
| Q4_K_M | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas en la informacion disponible. La model card remite a la ficha principal de Smaug-Mini para conocer las puntuaciones del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GB de GPU con contexto de 32K para IQ3_M; 16 GB con contexto de hasta ~24K para Q3_K_M; 16 GB con contexto corto para IQ4_XS. Una GPU de 12 GB requiere descargar parte del modelo a CPU con IQ3_M.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano de VRAM, encajan GPUs de 16 GB o superiores (por ejemplo, RTX 4080/4090, A100, H100) para las cuantizaciones mayores.
- Cabe en GPU de consumo: si, en GPUs de 16 GB (IQ3_M, Q3_K_M, IQ4_XS) y de forma parcial en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y LM Studio; el repositorio incluye el proyector de vision para entrada de imagenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Smaug-Mini frente a alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Smaug-Mini-GGUF | ~26,9B | hasta 32K | Apache 2.0 | GGUF | Fine-tune agentico de Qwen3.8-27B, con vision |
| Smaug-Mini (base) | ~26,9B | no disponible | Apache 2.0 | BF16 (safetensors) | Modelo original del que derivan las cuantizaciones |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la informacion disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues en la informacion disponible.
- Riesgo de alucinacion no cuantificado: no se publican benchmarks de tareas en esta ficha.
- Las cuantizaciones agresivas (IQ3_M, Q3_K_M) degradan la fidelidad respecto a BF16 (90,3% y 90,6% de mismo token top, frente a 94,7% en IQ4_XS), lo que puede afectar a tareas sensibles como tool calling.
- Los ficheros omiten la cabeza de prediccion multi-token; la model card principal desaconseja usarla para decodificacion especulativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un fine-tune de Qwen3.8-27B, cuyas condiciones deben verificarse en la ficha del modelo base.
- El repositorio ocupa 128,4 GB en total por incluir siete cuantizaciones; es necesario descargar solo el fichero deseado.
- La model card advierte de que una GPU de 12 GB necesita descargar parte del modelo a CPU, con la consiguiente penalizacion de latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abacusai/Smaug-Mini-GGUF
- Modelo base Smaug-Mini: https://huggingface.co/abacusai/Smaug-Mini
- Pagina de Abacus.AI: https://abacus.ai
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Licencia: https://huggingface.co/abacusai/Smaug-Mini-GGUF/blob/main/LICENSE
