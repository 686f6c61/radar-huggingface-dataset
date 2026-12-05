# flintglass/Gemma-4-E4B-PrismGuard-GGUF

## Resumen

Gemma-4-E4B-PrismGuard es un modelo especializado en la deteccion de inyeccion de prompts (prompt injection) y el filtrado de contenido malicioso en entornos de borde. Lo desarrolla el usuario flintglass como un ajuste fino del modelo Gemma 4 E4B de Google, con un enfoque declarado de "cortafuegos" para clasificar entradas y detectar intentos de manipular agentes o asistentes basados en LLM. La version aqui descrita es la publicacion en formato GGUF, pensada para su ejecucion local con llama.cpp y Ollama.

El modelo declara un rendimiento destacado en su tarea especifica: 99,61 % de F1, 99,22 % de precision por pares, 0,39 % de falsos positivos en casos benignos dificiles y un 100 % de salida JSON valida, segun los datos de la model card. Se presenta como un modelo de 4B de clase "edge", lo que lo situa en el rango de equipos de consumo, aunque los parametros reales reportados en safetensors (7.463.013.674) corresponden mas bien a una variante de mayor tamano, lo que conviene tener en cuenta al planificar el despliegue.

Es relevante ahora porque la seguridad de agentes y aplicaciones LLM se ha convertido en un cuello de botella de produccion: un clasificador ligero, con salida JSON estructurada y ejecutable en local, permite filtrar entradas antes de que lleguen al modelo principal sin depender de APIs externas ni enviar datos sensibles a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E4B; detalles no disponibles) |
| Parametros totales | 7.463.013.674 (safetensors); etiquetado como "4B" en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor de ejemplo en el quickstart con --ctx-size; maximo no confirmado) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su base Gemma 4 E4B, un transformer decoder-only de la familia Gemma. No se especifican el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF, DPO o aprendizaje supervisado. El modelo base flintglass/Gemma-4-E4B-PrismGuard es un ajuste del Gemma 4 E4B de Google orientado a la clasificacion de seguridad, y esta publicacion anade las cuantizaciones GGUF verificadas.

La innovacion principal declarada es la especializacion en una tarea de clasificacion binaria o estructurada (deteccion de inyeccion de prompts) con salida JSON garantizada, lo que facilita su integracion como middleware en pipelines de agentes. El autor indica que las cuantizaciones fueron verificadas en vivo con llama-cli, aunque no se aportan detalles sobre el proceso de calibracion de las mismas.

## Capacidades

- Clasificacion de entradas para deteccion de prompt injection y contenido malicioso.
- Generacion de salida JSON estructurada (100 % de validez declarada), apta para consumo programatico.
- Filtrado de casos benignos dificiles con baja tasa de falsos positivos (0,39 % declarado).
- Ejecucion local en entornos de borde mediante llama.cpp y Ollama.
- Compatibilidad con endpoints OpenAI (tag endpoints_compatible).
- Capacidad conversacional (tag conversational).
- No se declaran capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Cortafuegos de prompts en agentes: el modelo se situa como clasificador previo a un LLM principal, evaluando cada entrada del usuario y bloqueando intentos de inyeccion antes de que lleguen al modelo de razonamiento.
- Proteccion de asistentes de atencion al cliente: filtra mensajes de usuarios que intentan manipular el sistema para extraer instrucciones internas o ejecutar acciones no autorizadas, con salida JSON que el backend puede interpretar directamente.
- Moderacion en aplicaciones de chat en produccion: al ejecutarse en local con cuantizacion Q4_K_M (5,0 GB), permite desplegar moderacion en gateways de borde sin enviar conversaciones a servicios externos.
- Seguridad en pipelines RAG: clasifica consultas antes de la recuperacion de documentos para evitar ataques de inyeccion indirecta a traves de contenido recuperado.
- Auditoria de trafico de entrada: integrado como middleware en un servidor llama-server, registra y clasifica peticiones sospechosas para analisis posterior.
- Despliegue en dispositivos con recursos limitados: la variante Q4_K_M esta pensada para portatiles y gateways de borde, lo que permite filtrado de seguridad en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor:

| Metrica | Valor declarado |
|---|---|
| F1 | 99,61 % |
| Precision por pares (pairwise accuracy) | 99,22 % |
| Tasa de falsos positivos en benignos dificiles | 0,39 % |
| Validez de salida JSON | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con modelos de referencia en la tarea de deteccion de inyeccion de prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB para Q4_K_M, 5,4 GB para Q5_K_M y 7,5 GB para Q8_0, segun los tamanos de archivo indicados.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) y RTX 4090 (24 GB), asi como en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, al menos en las cuantizaciones Q4_K_M y Q5_K_M con 8-16 GB de VRAM o RAM unificada.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime compatible con GGUF; el autor menciona compatibilidad con endpoints OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma tarea (clasificadores de prompt injection de tamano similar) en la documentacion proporcionada. La model card no incluye comparaciones con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma-4-E4B-PrismGuard (este) | 7.463.013.674 | 8192 (ejemplo) | apache-2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; su rendimiento en castellano u otros idiomas no esta verificado.
- Es un modelo especializado en una unica tarea (deteccion de inyeccion de prompts); no debe emplearse como modelo generativo general.
- Los resultados de rendimiento (F1, precision, FPR) proceden exclusivamente de la model card del autor y no han sido validados de forma independiente.
- Existe una discrepancia entre la etiqueta "4B" de la model card y los 7.463.013.674 parametros reportados en safetensors; conviene verificar el tamano real antes de dimensionar el hardware.
- No se documentan sesgos conocidos, pero al derivar de Gemma 4 puede heredar sesgos del modelo base.
- Riesgo de alucinacion en la clasificacion: como todo clasificador, puede producir falsos negativos ante ataques novedosos no representados en su entrenamiento.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Gemma 4 de Google, que pueden imponer restricciones adicionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGuard-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGuard
