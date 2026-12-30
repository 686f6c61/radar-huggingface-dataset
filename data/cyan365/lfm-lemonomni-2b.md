# cyan365/LFM-LemonOmni-2B

## Resumen

LemonOmni-2B es una distribucion redistribuida del modelo multimodal **LFM3-Omni-2B** de Liquid AI, publicada por el usuario cyan365 en Hugging Face. No se trata de un modelo entrenado de forma independiente: el autor lo indica explicitamente en la model card. La aportacion de esta version es el reempaquetado en formato GGUF con una cuantizacion agresiva IQ3_XS (procedente de la cuantizacion comunitaria de NANI-Nithin) y un proyector multimodal separado en Q4_K_M.

El modelo subyacente es un modelo omnicanal de ~1.728 millones de parametros (aproximadamente 1,7B en los metadatos del Hub, con 1.728.801.600 parametros de pesos) capaz de procesar texto, imagen, audio y video, segun los ejemplos de inferencia incluidos en la model card. El repositorio ocupa 1,1 GB, lo que refleja el bajo peso de la cuantizacion IQ3_XS y permite ejecutarlo en equipos con RAM moderada mediante llama.cpp.

Es relevante ahora porque permite probar un modelo multimodal de tamano compacto en hardware de consumo y con un runtime ampliamente adoptado como llama.cpp, aunque con las salvedades propias de una cuantizacion agresiva y de un reempaquetado sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-Omni-2B de Liquid AI; llama.cpp con soporte LFM3-Omni) |
| Parametros totales | 1.728.801.600 (segun metadatos del Hub; modelo base denominado 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XS (modelo principal); Q4_K_M (proyector multimodal mmproj) |
| Idiomas soportados | no disponible (la model card incluye un ejemplo de ASR en ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (dos archivos: modelo principal y proyector multimodal) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de la arquitectura en la informacion proporcionada. Lo unico indicado es que el modelo subyacente es **Liquid AI LFM3-Omni-2B**, que admite inferencia multimodal (texto, imagen, audio y video) a traves de llama.cpp con soporte LFM3-Omni y un archivo de proyector multimodal (`LemonOmni-2B-mmproj-Q4_K_M.gguf`). El procesamiento de video requiere FFmpeg.

No existe informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF/DPO). El autor declara explicitamente que el modelo no ha sido entrenado ni modificado de forma independiente: se trata de una redistribucion renombrada de la cuantizacion comunitaria IQ3_XS de NANI-Nithin.

## Capacidades

- Generacion de texto conversacional (el ejemplo de la model card usa `--temp 0`).
- Procesamiento de imagenes mediante el proyector multimodal (`--image`).
- Procesamiento de audio, con soporte de reconocimiento automatico del habla (ASR) por ejemplo en ingles (`--audio` y etiqueta `__media__`).
- Procesamiento de video (`--video`), dependiente de FFmpeg.
- Soporte de multiples turnos y conversacion, segun el tag `conversational` del repositorio.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso / modo thinking: no disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Reconocimiento automatico del habla (ASR) local: el modelo puede transcribir audio en ingles con el comando `llama cli --audio` y el proyector multimodal, adecuado para procesar grabaciones en un equipo personal sin depender de servicios en la nube.
- Descripcion de imagenes para accesibilidad: el ejemplo de la model card (`--image` con la pregunta "Describe this image.") cubre la generacion de descripciones textuales para personas con discapacidad visual.
- Analisis de video corto en local: con FFmpeg instalado, permite resumir el contenido de clips (`--video`), util en archivado de grabaciones o revision rapida de material.
- Asistente conversacional de bajo consumo: con ~1,7B de parametros y cuantizacion IQ3_XS, puede desplegarse como chatbot local en portatiles o equipos con poca VRAM; el tag `conversational` y el ejemplo con `--temp 0` respaldan este uso.
- Preprocesado multimodal en pipelines: al ser compatible con endpoints y con llama.cpp, puede integrarse como paso previo que convierte imagenes, audio o video en texto antes de alimentar otro sistema.
- Prototipado de aplicaciones multiplataforma: el autor documenta instalacion en Windows 10/11 (winget) y Linux, lo que permite usarlo en entornos de desarrollo mixtos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo pesa 1,1 GB, por lo que el modelo IQ3_XS ocupa aproximadamente esa magnitud en memoria; la model card indica "sufficient system RAM for inference" sin cifra concreta. Debe sumarse el proyector multimodal Q4_K_M.
- Cabe en GPU de consumo: con un peso inferior a 2 GB, es viable en GPUs de consumo con 4 GB o mas de VRAM, aunque no se especifican modelos concretos.
- GPUs recomendadas: no disponible.
- Opciones de despliegue: llama.cpp (requiere una version con soporte LFM3-Omni), ejecutable `llama cli`; el repositorio aparece como `endpoints_compatible`. No se documentan vLLM, Ollama ni TGI.
- Requisitos de sistema: Windows 10/11 64-bit o Linux; FFmpeg en PATH para video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de LFM3-Omni-2B frente a alternativas.

## Limitaciones y advertencias

- La cuantizacion IQ3_XS es agresiva y puede degradar la calidad de la salida, segun advierte el propio autor.
- Redistribucion renombrada sin entrenamiento ni validacion independiente; el autor no reclama entrenamiento propio.
- No se especifica la licencia del reempaquetado ni la del modelo base en la informacion disponible; antes de uso comercial debe consultarse la licencia de LiquidAI/LFM3-Omni-2B.
- La inferencia multimodal exige ambos archivos GGUF (modelo y proyector).
- El soporte exacto de comandos depende de la build de llama.cpp instalada.
- El procesamiento de video requiere FFmpeg.
- Idiomas soportados no documentados; el unico ejemplo de ASR es en ingles.
- No hay datos sobre contexto maximo, sesgos ni tasas de alucinacion.
- Riesgo de alucinacion no cuantificado; al ser un modelo de ~1,7B conviene validar las salidas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cyan365/LFM-LemonOmni-2B
- Modelo original: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Cuantizacion IQ3_XS de origen: https://huggingface.co/NANI-Nithin/LFM3-Omni-2B-GGUF
- Runtime de inferencia: https://github.com/ggml-org/llama.cpp
