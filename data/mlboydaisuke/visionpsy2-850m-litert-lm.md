# mlboydaisuke/VisionPsy2-850M-LiteRT-LM

## Resumen

VisionPsy2-850M-LiteRT-LM es la conversión al formato `.litertlm` del modelo multimodal VisionPsy2-850M (obra de qvac), publicada por el usuario mlboydaisuke. El modelo original es un sistema de visión-lenguaje de 850 millones de parámetros pensado para ejecutarse en dispositivos de borde (edge), y esta variante lo empaqueta en tres ficheros cuantizados a int8 listos para el runtime LiteRT-LM de Google, con el objetivo de ejecutar inferencia imagen-texto en Android (mediante `adb`) y en Linux/macOS.

Su relevancia radica en que demuestra un flujo reproducible para llevar un VLM de 850M a hardware móvil: el autor ha verificado los artefactos en un Pixel 11 Pro (CPU) y en un Galaxy S26 con Snapdragon SM8850 (GPU), además de en un Apple M4 Max, con comprobaciones de respuestas exactas, preguntas de GSM8K y descripciones de fotos. La publicación es fundamentalmente de investigación y exploración educativa, no un modelo de producción.

El repositorio ocupa 3,9 GB y contiene tres ficheros `.litertlm` de unos 1,3 GB cada uno, diferenciados por backend (CPU/GPU) y por versión de LiteRT-LM (0.19.x frente a 0.20.x).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la informacion disponible (el modelo base es un VLM de 850M; la model card menciona conv de estado recurrente "ShortConvStep", sugerente de componentes híbridos/recurrentes) |
| Parametros totales | 850M (según el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los ejemplos usan `--max_num_tokens=512`) |
| Tipos de cuantizacion | int8 (los tres ficheros son `int8`) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, 3 ficheros de 1.303.966.384 bytes cada uno) |

## Arquitectura y entrenamiento

La model card de esta publicación no describe la arquitectura interna del modelo base qvac/VisionPsy2-850M; solo indica que es un VLM de 850M y que el original fue convertido con la herramienta `hf-to-litertlm` a partir de la revisión `f394118eec4`. El detalle arquitectónico y los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

Lo que sí se documenta es el proceso de conversión y las peculiaridades del runtime: los mensajes de error de LiteRT-LM (`ShortConvStep supports only a channels-last conv_state [1, 3, H], but got [1, 6144, 3]`) apuntan a una capa convolucional recurrente con estado de 6144 canales y kernel 3, típica de arquitecturas híbridas que mezclan atención con estado recurrente. El autor advierte además de un bug del runtime (LiteRT-LM #3165) por el que un motor ya usado reutiliza el estado recurrente de la conversación anterior, y de otra incidencia en 0.19.x relacionada con el token de parada en el KV cache, resuelta en 0.20.0 y posteriores.

## Capacidades

- Generación de texto e inferencia de preguntas cortas con respuestas verificables (por ejemplo, `17 + 25`).
- Razonamiento aritmético básico: 57–61/100 en las 100 primeras preguntas de test de GSM8K según dispositivo y fichero.
- Comprensión de imagen: descripción de fotos en una frase (verificada con 3 fotos y 9 preguntas comparando contra el modelo original en float32).
- Pipeline `image-text-to-text` (entrada texto+imagen, salida texto).
- No se documenta soporte de tool calling, function calling, agentes, modo `thinking`, audio ni otras capacidades especiales.
- Idiomas soportados no disponibles.

## Casos de uso

- Asistente de pregunta-respuesta sobre imágenes en móvil: se puede desplegar el fichero GPU en un Android con Snapdragon para responder preguntas concretas sobre una foto, como confirma el autor en el Galaxy S26.
- Clasificación y descripción rápida de imágenes en el dispositivo: útil para etiquetar fotos localmente sin enviar datos a la nube, con el fichero CPU en un Pixel 11 Pro.
- Prototipos de aplicaciones de accesibilidad: descripción en una frase de escenas o fotos para usuarios con discapacidad visual, aprovechando la ventana corta y la latencia de un modelo de 850M.
- Investigación sobre VLM de borde: base reproducible para estudiar el impacto de la cuantización int8 comparando las salidas contra el modelo original en float32, como hace el autor con el prefijo coincidente de tokens.
- Evaluación de runtimes LiteRT-LM: el repositorio sirve como banco de pruebas de compatibilidad entre versiones (0.19.0–0.19.2 frente a 0.20.1–0.20.2) y backends CPU/GPU.
- Educación y experimentación en conversión de modelos: el flujo `hf-to-litertlm` documentado permite que estudiantes conviertan y validen su propio VLM.
- Automatización de pruebas en CI de móviles: los scripts `adb push`/`adb shell` permiten incorporar comprobaciones de regresión (8 preguntas conocidas, 8/8) en pipelines de dispositivos reales.

## Benchmarks y rendimiento

| Prueba | Dispositivo / runtime | Resultado |
|---|---|---|
| 8 preguntas cortas de texto | Linux CPU, LiteRT-LM 0.19.0 y 0.20.1 | 8/8 correctas (un fichero) |
| 8 preguntas cortas de texto | Pixel 11 Pro, CPU, LiteRT-LM 0.19.0 | 8/8 correctas |
| GSM8K preguntas 0–99, greedy, hasta 512 tokens | Linux CPU, LiteRT-LM 0.19.0 | 57/100 (fichero original), 58/100 (fichero GPU 0.19) |
| GSM8K preguntas 0–99, greedy | Apple M4 Max GPU, litert-lm Python 0.19.2 / 0.20.1 | 61/100 en ambos |
| Dos turnos de conversación (recordar 37 y doblarlo) | Linux CPU, LiteRT-LM 0.19.0 y 0.20.1 | 74 en ambos |
| 9 preguntas sobre 3 fotos (comparación con float32) | Linux CPU, LiteRT-LM 0.19.0 | Primer token coincidente en 9/9; prefijo mediano de 8 y 19 tokens (de hasta 48) |
| 8 preguntas y una foto | Galaxy S26 GPU, LiteRT-LM 0.19.0 | 8/8 y descripción de una frase coincidente |
| 8 preguntas y una foto | Galaxy S26 GPU, LiteRT-LM 0.20.2 | 8/8 y descripción de una frase coincidente |

No hay comparación con otros modelos en los datos proporcionados.

## Requisitos de hardware

- Tamaño de los pesos: tres ficheros de aprox. 1,3 GB cada uno (int8), lo que permite ejecución en dispositivos de 8 GB o menos de RAM.
- Móviles con soporte probado: Pixel 11 Pro (CPU, solo texto en las pruebas puntuadas; también cargó en GPU con el fichero original y respondió a `17 + 25`) y Galaxy S26 con Snapdragon SM8850 (GPU con texto y una foto).
- Soberano: Apple M4 Max GPU (Python `litert-lm` 0.19.2 y 0.20.1) para GSM8K.
- Despliegue: runtime LiteRT-LM, con `litert_lm_main` (CPU) y `litert_lm_advanced_main` (GPU, parámetros `--backend=gpu --vision_backend=gpu --async=false --max_num_tokens=512`).
- No se mencionan vLLM, llama.cpp, Ollama ni TGI; solo LiteRT-LM.
- Latencia y throughput no disponibles (el autor indica que la velocidad «todavía se está ajustando»).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VisionPsy2-850M-LiteRT-LM (esta ficha) | 850M | No disponible | Apache 2.0 | Hugging Face, ficheros `.litertlm` (CPU/GPU, v0.19/v0.20) | 3 ficheros int8 de 1,3 GB; probado en móviles |
| qvac/VisionPsy2-850M (base) | 850M | No disponible | Aparece citada la licencia del base no disponible | Hugging Face | Modelo original en float32; referencia para comparar cuantización |
| Otros VLM de borde | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

No se han identificado alternativas comparables con datos en la información disponible.

## Limitaciones y advertencias

- El autor del modelo base indica que se publica para investigación y exploración educativa de sistemas de visión-lenguaje eficientes en el borde.
- Advertencia explícita: no desplegar en sistemas médicos o legales automatizados críticos sin supervisión humana.
- Riesgo de alucinación no cuantificado; las pruebas muestran un rendimiento moderado en GSM8K (57–61/100).
- Longitud de contexto desconocida y limita a 512 tokens en los ejemplos; los usos multi-turno son el punto débil.
- Bug de LiteRT-LM (#3165): un motor ya usado arrastra el estado recurrente de la conversación anterior; recomendación de un motor por conversación.
- En LiteRT-LM 0.19.x el token de parada de la respuesta previa se escribe con embedding cero en el segundo turno en adelante; corregido en 0.20.0+.
- Incompatibilidad entre versiones: LiteRT-LM 0.20.2 rechaza el fichero GPU 0.19 en Android con el error `ShortConvStep supports only a channels-last conv_state`.
- Idiomas soportados no disponibles; riesgo de respuestas degradadas fuera del idioma de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar restricciones del modelo base qvac/VisionPsy2-850M.
- No soporta tool calling, agentes ni razonamiento multi-paso documentado.
- Los ficheros son int8 y la comparación con float32 muestra prefijos coincidentes medianos de solo 8–19 tokens (de hasta 48), lo que indica divergencia perceptible.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/mlboydaisuke/VisionPsy2-850M-LiteRT-LM
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Herramienta de conversión: https://github.com/john-rocky/hf-to-litertlm
- Issue de LiteRT-LM sobre estado recurrente: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
