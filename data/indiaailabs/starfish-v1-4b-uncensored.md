# IndiaAILabs/starfish-v1-4b-uncensored

## Resumen

Starfish-v1 4B uncensored es un modelo de generacion de texto de aproximadamente 3.660 millones de parametros desarrollado por IndiaAILabs. Se distribuye bajo licencia Apache 2.0 y esta orientado a investigacion sobre comportamiento y alineacion de modelos, asi como a aplicaciones controladas en las que el desplegador aporta su propia capa de moderacion. La variante "uncensored" reduce las negativas de seguridad del modelo base.

El modelo se publica en formato transformers (safetensors) y tambien con cuantizaciones GGUF para llama.cpp, lo que permite ejecucion en movil mediante la aplicacion PocketPal AI (Android e iOS). Su ventana de contexto, arquitectura interna detallada y datos de entrenamiento no se especifican en la informacion disponible. Los idiomas declarados son ingles (en) e hindi (hi).

Su relevancia actual reside en que ofrece un modelo de ~4B ejecutable en dispositivo (on-device) con soporte de cuantizacion y despliegue offline, pensado para escenarios de investigacion y pruebas de robustez, no para produccion sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia granite, segun tags); detalles internos no disponibles |
| Parametros totales | 3.659.737.600 (~3,66B; etiquetado como "4B") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M); cuantizaciones adicionales no detalladas |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia granite segun las etiquetas del repositorio y se distribuye como modelo causal de generacion de texto (pipeline text-generation). No se proporcionan detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o variantes), ni sobre el numero de tokens de entrenamiento, composicion del dataset o tecnicas de alineacion (RLHF, DPO, etc.) empleadas. Tampoco se documenta ninguna innovacion tecnica especifica (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

La unica indicacion tecnica relevante es que la variante "uncensored" presenta un comportamiento de rechazo reducido respecto al modelo base, lo que apunta a un ajuste de alineacion debilitado, aunque no se detalla el procedimiento.

## Capacidades

- Generacion de texto conversacional en ingles e hindi.
- Uso en chat multi-turno mediante plantilla de chat (apply_chat_template).
- Ejecucion en dispositivo (on-device) en Android e iOS a traves de PocketPal AI, con funcionamiento offline tras la descarga.
- Compatibilidad con llama.cpp y cuantizaciones GGUF para despliegue en hardware limitado.
- Reduccion de negativas de seguridad ("uncensored"), orientada a investigacion de alineacion y red-teaming.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y red-teaming: el modelo permite estudiar el comportamiento de un LM con rechazos debilitados, comparandolo con variantes alineadas para analizar tasas de respuesta a prompts sensibles.
- Evaluacion de salvaguardas propias: sirve como banco de pruebas para validar capas de moderacion de entrada y salida desarrolladas por el desplegador, ya que el modelo no las incorpora.
- Asistente conversacional offline en movil: mediante PocketPal AI y la cuantizacion Q4_K_M, el modelo puede ejecutarse en Android o iOS sin conexion, adecuado para demos o entornos sin red.
- Prototipado de chat en ingles e hindi: util para validar interfaces conversacionales bilingues en fase temprana antes de migrar a modelos mayores.
- Pruebas de despliegue con llama.cpp: permite medir latencia y consumo de memoria en equipos de gama baja o consumer GPU antes de escalar a modelos de mayor tamano.
- Experimentos academicos de sesgo y seguridad: el modelo puede emplearse en estudios sobre generacion de contenido sesgado u ofensivo, siempre en entornos controlados y con registro de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB en bfloat16 para los ~3,66B de parametros; alrededor de 2,5-3 GB con cuantizacion Q4_K_M en GGUF (estimacion basada en el tamano de parametros, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 sin problema.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas de 4 GB o mas con cuantizacion Q4.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF), PocketPal AI en movil. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Starfish-v1 4B uncensored | ~3,66B | No disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Modelos de ~4B de la familia granite (IBM) | ~3-4B | No disponible | Apache 2.0 (segun familia) | Hugging Face |
| Otros modelos "uncensored" de ~4B | ~3-4B | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo debilitado o eliminado y puede generar contenido danino, ofensivo, sesgado o factualmente incorrecto.
- No es adecuado para despliegue a usuarios finales sin salvaguardas adicionales (moderacion, filtrado de entrada y salida, registro).
- Riesgo de alucinacion: los autores advierten de que las salidas pueden ser incorrectas y deben verificarse antes de usarse en decisiones medicas, legales o financieras.
- Cobertura linguistica limitada a ingles e hindi; no se documenta soporte de otros idiomas.
- Longitud de contexto no especificada, lo que dificulta planificar casos de uso con contextos largos.
- Aunque la licencia Apache 2.0 permite uso comercial, el contenido generado puede incumplir normativas; el usuario es responsable del cumplimiento legal.
- No se documentan sesgos concretos ni evaluaciones de seguridad del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/IndiaAILabs/starfish-v1-4b-uncensored
- PocketPal AI (repositorio): https://github.com/a-ghorbani/pocketpal-ai
