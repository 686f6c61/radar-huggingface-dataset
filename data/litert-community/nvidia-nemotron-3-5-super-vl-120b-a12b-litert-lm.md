# litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM

## Resumen
NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM es una conversión cuantizada para LiteRT-LM del modelo multimodal Nemotron 3.5 Super VL 120B-A12B de NVIDIA, publicado por la comunidad litert-community. El modelo original tiene 120 mil millones de parámetros totales y su nombre indica que 12 mil millones están activos, pero no se ha detallado la arquitectura MoE en la documentación accesible. El problema que contextualiza esta conversión es ejecutar un modelo vision-lenguaje de gran escala en hardware de consumo, concretamente en un Mac con GPU de Apple y 128 GB de memoria. La relevancia radica en que LiteRT-LM 0.21.0 permite lanzar un modelo de 120B con una sola orden, sin compilación, usando un archivo de 71,45 GB y un backend GPU. Es una conversión de terceros, no un lanzamiento oficial de NVIDIA, y la cuantización reduce los expertos a int4 y el resto de las partes grandes a int8.

## Especificaciones tecnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (el nombre indica mezcla de expertos: 120B totales, 12B activos) |
| Parámetros totales | 120 mil millones |
| Parámetros activos | 12 mil millones (según el nombre del modelo) |
| Longitud de contexto | 4.096 tokens compartidos entre prompt, pensamiento y respuesta; una imagen ocupa unos 265 tokens |
| Tipos de cuantización | int4 en expertos y int8 en otras partes grandes (pesos de texto) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | litertlm (LiteRT-LM), 71,45 GB por archivo |
| Repositorio | 214,3 GB |
| Pipeline | image-text-to-text |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 |
| Revision base | fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe |
| Creado | 2026-12-22 |
| Actualizado | 2026-12-25 |
| Descargas | 3.268 |
| Likes | 0 |

## Arquitectura y entrenamiento
No se dispone de detalles de la arquitectura del modelo original más allá de la nomenclatura 120B-A12B, que sugiere una arquitectura de mezcla de expertos con 120 mil millones de parámetros totales y 12 mil millones activos. La conversión para LiteRT-LM cuantiza los pesos de texto con expertos en int4 y el resto de partes grandes en int8, y separa el codificador visual, que se ejecuta en la CPU. La model card menciona igualmente una modificación relacionada con la predicción multi-token, aunque el texto está cortado y no se detalla el mecanismo.

No constan datos sobre volumen de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de ajuste por refuerzo o preferencia humana en la información proporcionada. La inferencia admite modo de pensamiento (etiquetas think) que puede desactivarse con la opción `--thinking=false`; el modelo imprime primero su razonamiento y después la respuesta.

## Capacidades
- Generación de texto y razonamiento multimodal con entrada de texto e imagen (pipeline image-text-to-text).
- Resolución de preguntas cortas con respuesta única: 12 de 12 aciertos con y sin modo de pensamiento en las pruebas de la model card.
- Lectura de imágenes: lectura de las tres líneas de texto de un dibujo de un cartel; también lectura de números de 48 dígitos en textos de 1.243 a 3.639 tokens sin errores.
- Generación de código funcional: escribió un programa de lista de tareas de 107 líneas que se ejecutó sin errores de sintaxis.
- Conversación multi-turno en terminal mediante el modo chat sin `--prompt`; se verificó una conversación de tres turnos.
- Modo de pensamiento activable o desactivable (`--thinking=false`).
- Division automática de imágenes grandes en teselas mediante un script, probado solo en Linux, para mitigar la pérdida de texto pequeño al reescalar las imágenes a 512x512 píxeles.
- Capacidad de agentes, llamadas a herramientas y vídeo: no verificada según la model card.

## Casos de uso
- Preguntas y respuestas sobre imágenes en un Mac de sobremesa: con un archivo de 71,45 GB y LiteRT-LM 0.21.0 se puede consultar una foto mediante `--attachment` y obtener respuestas a 24,47 tokens por segundo en un M4 Max, un rendimiento realista para tareas de inspección visual de baja frecuencia.
- Reconocimiento de texto en carteles y documentos simples: la prueba con un cartel leyó las tres líneas correctamente y el parte de pruebas indica lecturas de números de 48 dígitos en textos largos, adecuado para extracción de datos puntuales de imagen y texto.
- Análisis de documentos largos sin pensamiento: con 4.096 tokens compartidos y un texto de hasta 3.639 tokens, los números se devuelven sin errores; sirve para extraer cifras de informes cortos, siempre que se reinicie la conversación al agotar el contexto.
- Generación de código en local: el modelo escribió una lista de tareas de 107 líneas que funcionó sin correcciones; encaja en prototipos de automatización doméstica o aprendizaje en equipos con GPU de Apple.
- Estudio y evaluación de cuantizaciones: permite comparar el comportamiento del modelo con pesos int4/int8 frente al modelo original BF16, con desviaciones mínimas reportadas (misma respuesta palabra por palabra en 10 de 12 preguntas; en el resto faltó solo el punto final).
- Asistente de terminal con razonamiento opcional: el modo chat y el modo de pensamiento desactivable permiten pruebas interactivas de razonamiento matemático simple (el ejemplo oficial resuelve 17 + 25 = 42), útil para validación de modelos en entornos con poca infraestructura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí constan métricas de la propia model card:

| Prueba | Resultado |
|---|---|
| Velocidad en Mac M4 Max (40 núcleos GPU, 128 GB, macOS 27.0), archivo `q4_gpu_composite_v0210.litertlm` | 24,47 tokens/s (prompt de 1.024 tokens, respuesta de 256, contexto de 2.048) |
| Velocidad en Mac M4 Max, archivo `q4_thinking_fix.litertlm` | 21,51 tokens/s |
| Velocidad en Linux, CPU (dos Intel Xeon E5-2620 v3, LiteRT-LM 0.19.2) | 0,52 a 0,85 tokens/s (prompt de 796 tokens, respuesta de 128) |
| Memoria pico en Linux con imagen dividida en 11 teselas | 73,6 GB |
| Preguntas cortas (12 por serie) | 12/12 con pensamiento y 12/12 sin pensamiento |
| Coincidencia con pesos originales BF16 (sin cuantizar) | 10 de 12 respuestas idénticas palabra por palabra; en las otras dos solo faltó el punto final |
| Tiempo de primera ejecución con archivo en SSD externo | 111 a 189 s; 8 s en la segunda ejecución inmediata |

## Requisitos de hardware
- Memoria en Mac: 128 GB; el modelo ocupa unos 79 GB. Conviene cerrar otros programas grandes, que en las pruebas ocupaban hasta 48 GB al inicio.
- Disco: 142 GB. La primera ejecución escribe 70,5 GB de caché junto al archivo; el archivo descargado ocupa 71,45 GB por unidad.
- Archivo único de 71,45 GB por variante; el repositorio completo suma 214,3 GB.
- GPU probada: Apple M4 Max con 40 núcleos GPU (macOS 27.0), 24,47 tokens/s con el archivo optimizado para GPU.
- CPU probada: Linux con dos Intel Xeon E5-2620 v3, entre 0,52 y 0,85 tokens/s.
- GPU de consumo discreta (RTX 4090 y similares), Windows y móviles: no comprobados según la model card.
- Despliegue: LiteRT-LM 0.21.0 (también se menciona uso con 0.19.2 en Linux), mediante `uvx --from litert-lm==0.21.0` o `pip install litert-lm==0.21.0` con Python 3.11 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Directorio de caché configurable con `export LITERT_LM_DIR="/Volumes/NAME/litert-lm"`; descargas interrumpidas se guardan en `~/.litert-lm/downloading/`.
- En una imagen dividida en 11 teselas la memoria pico medida en Linux fue de 73,6 GB.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento observado |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM (esta conversión) | 120B totales, 12B activos según nombre | 4.096 tokens compartidos | openmdw-1.1 | Hugging Face, 3.268 descargas | 24,47 tokens/s en M4 Max; 0,52-0,85 tokens/s en CPU Linux |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (original) | 120B totales, 12B activos según nombre | No disponible | No disponible | Hugging Face, referencia base | Sin cuantizar; sirvió de referencia para comparar respuestas |
| `q4.litertlm` (variante incluida en el repositorio) | Mismos pesos cuantizados | 4.096 tokens | openmdw-1.1 | Mismo repositorio | Mismo comportamiento en Mac; marca de fin de pensamiento incorrecta, lo que puede dejar respuestas dentro del pensamiento |

No se han encontrado otros modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; se recomienda verificar respuestas críticas, especialmente con imágenes de texto pequeño.
- Texto pequeño en imágenes: puede perderse porque todas las imágenes se reescalan a 512x512 píxeles; el script de teselado solo se probó en Linux.
- Límite de contexto: prompt, pensamiento y respuesta comparten 4.096 tokens y cada imagen consume unos 265. Al agotarse, la respuesta se corta en mitad sin error.
- El archivo `NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-q4.litertlm` tiene la marca de fin de pensamiento incorrecta; conviene usar `q4_gpu_composite_v0210.litertlm` o `q4_thinking_fix.litertlm`, o bien `--thinking=false`.
- Licencia openmdw-1.1: es necesario revisar el archivo LICENSE para uso comercial y atribución, dado que la tarjeta enlaza a "other".
- Es una conversión de terceros, no oficial de NVIDIA; cualquier defecto de conversión es atribuible a litert-community.
- No comprobados: Mac con menos memoria, Windows, teléfonos, otras GPU, llamadas a herramientas, vídeo, varias imágenes por orden, modelo de texto en CPU en Mac, otras versiones de LiteRT-LM en Mac.
- Descargas interrumpidas se reinician desde cero; el espacio de caché debe gestionarse manualmente en `~/.litert-lm/cache/...`.
- Latencia de arranque: 111 a 189 segundos en el primer lanzamiento con el archivo en SSD externo.
- El repositorio ocupa 214,3 GB, considerablemente más que un único archivo de 71,45 GB.

## Enlaces
- Hugging Face de esta conversión: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Revisión base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16/tree/fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta uv: https://github.com/astral-sh/uv
- Licencia: archivo LICENSE en el repositorio de Hugging Face (openmdw-1.1)
- Detalles de ejecución en CPU Linux y script de teselado: archivo DETAILS.md del repositorio
