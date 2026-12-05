# exau/agritgllm-modeles

## Resumen

`exau/agritgllm-modeles` es un repositorio de distribucion de pesos, no un modelo entrenado de forma independiente. El autor (exau) publica copias sin modificacion de los modelos que consume la aplicacion AgriTGLLM, un registro agricola disenado para funcionar sin conexion a internet. El repositorio agrupa dos artefactos: el modelo de lenguaje LFM2.5-350M en cuantizacion Q4_K_M (formato GGUF) para la comprension de frases, y el modelo de reconocimiento de voz Whisper large-v3-turbo en cuantizacion q5_0 (formato ggml) para dictado en frances.

El componente principal es LFM2.5-350M, desarrollado por Liquid AI, con 354.483.968 parametros segun los pesos en safetensors del repositorio. Se trata de un modelo conversacional de pequeno tamano, orientado a inferencia local en CPU y dispositivos con recursos limitados, distribuido bajo la LFM Open License v1.0. El segundo componente, Whisper large-v3-turbo, es un modelo de reconocimiento automatico del habla de OpenAI convertido a ggml por el proyecto whisper.cpp para su ejecucion con llama.cpp/whisper.cpp.

La relevancia de este repositorio es practica: ilustra un patron de despliegue de IA totalmente offline para un dominio vertical (agricultura), donde la aplicacion descarga los pesos una unica vez, verifica su tamano y su huella SHA-256, y posteriormente opera sin red. El repositorio no aporta fine-tuning ni datos de explotacion propios; su valor esta en la curaduria, verificacion de integridad y empaquetado de modelos de terceros para un caso de uso concreto en frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5-350M de Liquid AI; Whisper large-v3-turbo para voz) |
| Parametros totales | 354.483.968 (LFM2.5-350M, pesos safetensors); Whisper large-v3-turbo: no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (LFM2.5-350M, GGUF), q5_0 (Whisper large-v3-turbo, ggml) |
| Idiomas soportados | frances (fr) |
| Licencia | LFM Open License v1.0 (tipo Apache 2.0 con limite de uso comercial) para LFM2.5-350M; MIT para Whisper |
| Formato de pesos | GGUF (LFM2.5-350M), ggml bin (Whisper) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de LFM2.5-350M mas alla de su identificacion como modelo de la familia LFM2.5 de Liquid AI, por lo que los detalles de capas, atencion o mecanica de mezcla de expertos no estan disponibles en la informacion proporcionada. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se distribuye en cuantizacion Q4_K_M, lo que sugiere un diseno orientado a inferencia eficiente en CPU mediante llama.cpp.

El segundo componente, Whisper large-v3-turbo, es un modelo de reconocimiento del habla de OpenAI convertido a formato ggml por whisper.cpp (revision `5359861c...`) para su ejecucion con la herramienta whisper.cpp. El autor indica explicitamente que no se ha aplicado ningun fine-tuning a ninguno de los dos modelos: son copias sin modificacion de los pesos originales, y los derechos permanecen en sus autores. La innovacion del repositorio es de empaquetado: verificacion de tamano y SHA-256 para garantizar integridad en la descarga unica y el funcionamiento posterior sin red.

## Capacidades

- Comprension de frases en frances mediante LFM2.5-350M, segun el rol declarado en la model card.
- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Transcripcion de voz a texto en frances mediante Whisper large-v3-turbo (dictado).
- Funcionamiento completamente offline tras la descarga inicial de los pesos.
- Verificacion de integridad de los pesos mediante SHA-256.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al frances segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): audio de entrada mediante el componente Whisper; vision y modo thinking no disponibles.

## Casos de uso

- Registro agricola offline: la aplicacion AgriTGLLM usa LFM2.5-350M para interpretar frases del usuario en frances y registrar operaciones de campo sin conexion, descargando los pesos una sola vez y validando su integridad por SHA-256.
- Dictado de notas de campo: Whisper large-v3-turbo transcribe en frances las notas habladas del agricultor, que posteriormente se procesan con el modelo de lenguaje para estructurarlas.
- Asistente conversacional en explotaciones sin cobertura: al ejecutarse con llama.cpp en hardware modesto, el modelo permite mantener dialogos de consulta sobre el registro agricola en zonas rurales sin internet.
- Despliegue en dispositivos de borde: el tamano reducido de LFM2.5-350M en Q4_K_M (229 MB) y de Whisper en q5_0 (574 MB) permite empaquetar ambos en equipos con almacenamiento y memoria limitados.
- Verificacion de integridad en pipelines de distribucion: el patron de comprobar tamano y SHA-256 antes de ejecutar sirve como referencia para distribuir modelos de terceros en aplicaciones de produccion.
- Prototipado de asistentes de voz en frances: combinando la transcripcion de Whisper con el modelo conversacional se puede construir un asistente por voz completamente local para dominios verticales.
- Base para evaluacion de modelos pequenos en frances: el repositorio permite probar LFM2.5-350M en tareas de comprension de frases dentro de un flujo real de aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por tamano de fichero, LFM2.5-350M en Q4_K_M ocupa 229.312.224 bytes (unos 219 MB) y Whisper large-v3-turbo en q5_0 ocupa 574.041.195 bytes (unos 547 MB).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el formato GGUF y la etiqueta llama.cpp apuntan a inferencia en CPU, pero no se detallan requisitos de GPU.
- Opciones de despliegue: llama.cpp y whisper.cpp (segun las etiquetas del repositorio); otras opciones como vLLM, Ollama o TGI no estan confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| exau/agritgllm-modeles (LFM2.5-350M Q4_K_M) | 354.483.968 | no disponible | LFM Open License v1.0 | Hugging Face, GGUF | Copia curada para app offline en frances |
| LiquidAI/LFM2.5-350M-GGUF | 350M (aprox.) | no disponible | LFM Open License v1.0 | Hugging Face | Origen oficial del modelo de lenguaje |
| openai/whisper-large-v3-turbo | no disponible | no disponible | MIT | Hugging Face | Origen del componente de voz, convertido a ggml |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene modelos entrenados por el autor: son copias sin modificacion, sin fine-tuning, por lo que heredan todas las limitaciones de los modelos originales.
- Idioma limitado al frances; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 350M parametros; no se documentan evaluaciones de fidelidad.
- Longitud de contexto no disponible, lo que impide planificar conversaciones largas con garantias.
- Licencia LFM Open License v1.0: uso comercial permitido solo para entidades con facturacion anual inferior a 10 millones de dolares estadounidenses; por encima se requiere licencia comercial de Liquid AI.
- El componente Whisper se distribuye bajo MIT, pero su uso queda sujeto a las condiciones del modelo original de OpenAI.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El repositorio tiene un volumen de descargas bajo (129) y ningun like, lo que reduce la evidencia de uso en produccion.
- La fecha de creacion indicada (2026) es posterior a la fecha actual del analisis; conviene verificar la vigencia de los artefactos antes de integrarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/exau/agritgllm-modeles
- Licencia LFM2.5-350M: https://huggingface.co/exau/agritgllm-modeles/blob/main/LICENSE-LFM2.5-350M.txt
- Modelo de origen del componente de lenguaje: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- Modelo de origen del componente de voz: https://huggingface.co/openai/whisper-large-v3-turbo
- Proyecto whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Proyecto llama.cpp: https://github.com/ggerganov/llama.cpp
