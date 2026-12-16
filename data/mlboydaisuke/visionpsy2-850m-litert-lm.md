# mlboydaisuke/VisionPsy2-850M-LiteRT-LM

## Resumen

VisionPsy2-850M-LiteRT-LM es una conversión al formato LiteRT-LM del modelo multimodal VisionPsy2-850M, publicado por el usuario mlboydaisuke a partir del modelo base qvac/VisionPsy2-850M. Se trata de un modelo de tipo image-text-to-text de aproximadamente 850 millones de parámetros, empaquetado en tres ficheros `.litertlm` cuantizados a int8 para su ejecución en dispositivos móviles y edge con el runtime LiteRT-LM de Google.

El modelo resuelve el problema de desplegar un sistema visión-lenguaje en hardware de consumo (teléfonos Android, portátiles con GPU integrada) sin necesidad de infraestructura de servidor. Los tres ficheros corresponden a un backend CPU y dos variantes GPU, una para LiteRT-LM 0.19.0–0.19.2 y otra para 0.20.1–0.20.2, con diferencias en el formato de estado convolucional que impiden intercambiarlas entre versiones.

Su relevancia actual radica en que demuestra que un modelo visión-lenguaje de 850M puede ejecutarse en un Pixel 11 Pro o un Galaxy S26 con Snapdragon SM8850 a velocidades de decodificación de 13,76 tok/s en CPU, con resultados verificados en GSM8K (57–61/100) y en preguntas de texto cortas (8/8). La licencia Apache 2.0 facilita su uso experimental y educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base VisionPsy2-850M; el runtime LiteRT-LM menciona ShortConvStep, lo que sugiere componentes convolucionales de estado recurrente) |
| Parametros totales | aproximadamente 850M (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (los tres ficheros `.litertlm` son int8) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tres ficheros de 1.303.966.384 bytes cada uno |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base VisionPsy2-850M en la información proporcionada. El nombre del modelo y la etiqueta `image-text-to-text` indican que se trata de un modelo visión-lenguaje que acepta imágenes y texto como entrada y genera texto. El runtime LiteRT-LM hace referencia a `ShortConvStep` y a un estado convolucional con forma `[1, 3, H]` o `[1, 6144, 3]`, lo que indica la presencia de capas convolucionales de estado recurrente (posiblemente de tipo SSM o híbridas) en el modelo.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del autor original indica que los modelos VisionPsy2 se publican para investigación y exploración educativa en sistemas visión-lenguaje eficientes para edge. La conversión a LiteRT-LM fue realizada por mlboydaisuke mediante un proceso de conversión desde el modelo base (la model card menciona `hf-to-l...` truncado, probablemente una herramienta de conversión de Hugging Face a LiteRT-LM).

## Capacidades

- Generación de texto y respuesta a preguntas cortas: verificado con 8/8 respuestas correctas en preguntas de texto con respuesta conocida, tanto en Linux CPU como en Pixel 11 Pro CPU y Galaxy S26 GPU.
- Razonamiento matemático básico: verificado en GSM8K con 57–61/100 aciertos en las preguntas de test 0–99, con decodificación greedy y hasta 512 tokens nuevos.
- Comprensión de imágenes: el modelo acepta una foto como entrada y genera descripciones de una frase; verificado en Galaxy S26 GPU con una foto y en Linux CPU con 9 preguntas sobre 3 fotos, comparando con la referencia en float32 (el primer token coincide en las 9 preguntas, con prefijo coincidente mediano de 8 y 19 tokens de hasta 48).
- Conversaciones multi-turno: verificado con una prueba de dos turnos (recordar 37 y luego doblarlo), con resultado de 74 en ambos casos.
- Capacidad multimodal image-text-to-text: pipeline declarado `image-text-to-text`.
- No se menciona soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de preguntas y respuestas en dispositivos móviles sin conexión: el modelo puede ejecutarse en CPU de un Pixel 11 Pro con prefill de 144,18 tok/s y decodificación de 13,76 tok/s, lo que permite responder preguntas cortas de forma local sin enviar datos a la nube.
- Descripción de imágenes en aplicaciones de accesibilidad: el modelo acepta una foto y genera una descripción de una frase, verificado en Galaxy S26 con backend GPU; es adecuado para apps que necesiten narrar el contenido de una imagen en el dispositivo.
- Verificación de cálculos aritméticos simples en apps educativas: con 8/8 aciertos en preguntas de texto cortas y 57–61/100 en GSM8K, puede integrarse en aplicaciones de aprendizaje para resolver operaciones básicas y problemas de primaria.
- Prototipado de sistemas visión-lenguaje en edge: investigadores pueden usar los tres ficheros `.litertlm` para comparar rendimiento CPU frente a GPU y entre versiones de LiteRT-LM (0.19.0, 0.19.2, 0.20.1, 0.20.2) en Android, Linux y macOS.
- Clasificación y etiquetado de imágenes en campo: en escenarios sin conectividad (inspección de equipos, inventario), el modelo puede procesar una foto y generar una descripción textual que se almacene localmente.
- Evaluación de cuantización int8 frente a float32: la model card documenta comparaciones con la referencia en float32 (primer token coincidente en 9/9 preguntas sobre 3 fotos), lo que permite usar el modelo para estudiar el impacto de la cuantización en modelos visión-lenguaje pequeños.
- Integración en pipelines de CI para verificación de conversiones: los hashes SHA-256 y los resultados de checks documentados permiten usar el modelo como caso de prueba de regresión al actualizar LiteRT-LM.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| 8 preguntas cortas de texto | 8/8 correctas | Linux CPU, tras conversión; Pixel 11 Pro CPU; Galaxy S26 GPU (v0.19.0 y v0.20.2) |
| GSM8K (preguntas 0–99) | 57/100 (fichero original), 58/100 (fichero GPU 0.19) | Linux CPU, LiteRT-LM 0.19.0, greedy, hasta 512 tokens nuevos |
| GSM8K (preguntas 0–99) | 61/100 | Apple M4 Max GPU, litert-lm Python 0.19.2 con fichero GPU 0.19 y 0.20.1 con fichero GPU 0.20; las 100 respuestas de ambos ficheros son idénticas |
| Conversación de dos turnos (recordar 37, doblarlo) | 74 | Linux CPU, LiteRT-LM 0.19.0 y 0.20.1 |
| 9 preguntas sobre 3 fotos | Primer token coincide con referencia float32 en 9/9; prefijo coincidente mediano de 8 y 19 tokens (de hasta 48) | Linux CPU, LiteRT-LM 0.19.0, posiciones secuenciales |
| Velocidad Pixel 11 Pro CPU | Prefill 144,18 tok/s (168 tokens); decode 13,76 tok/s (30 tokens) | Android, LiteRT-LM v0.19.0 |
| Carga en Pixel 11 Pro GPU | 63 s para cargar el fichero original; respondió correctamente 1 de las 8 preguntas de check (17 + 25) | `--backend=gpu` |

## Requisitos de hardware

- VRAM/RAM estimada: cada fichero `.litertlm` ocupa 1.303.966.384 bytes (aproximadamente 1,3 GB), por lo que se necesita al menos esa cantidad de memoria más el overhead del runtime.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está orientado a móviles con GPU integrada (Snapdragon SM8850 en Galaxy S26) y a Apple M4 Max GPU para pruebas en macOS.
- Cabe en GPU de consumo: sí, en teléfonos Android de gama alta (Pixel 11 Pro, Galaxy S26) y en Apple M4 Max; no se han documentado pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM (runtime específico), con binarios `litert_lm_main` (CPU) y `litert_lm_advanced_main` (GPU) para arm64 Android; también disponible como paquete Python `litert-lm` en Linux y macOS. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Pixel 11 Pro CPU, prefill de 144,18 tok/s y decodificación de 13,76 tok/s; en Pixel 11 Pro GPU, la carga del fichero original tardó 63 s. No se documentan cifras de latencia para Galaxy S26 ni para Apple M4 Max.
- Restricción de versión: en Android con backend GPU, LiteRT-LM v0.20.2 rechaza el fichero GPU 0.19 con el error `ShortConvStep supports only a channels-last conv_state [1, 3, H], but got [1, 6144, 3]`; es necesario usar el fichero GPU correspondiente a la versión del runtime.
- Una instancia de motor por conversación: un motor LiteRT-LM que ya ha servido una conversación arrastra su estado recurrente a la siguiente (issue #3165 de LiteRT-LM).
- Conversaciones multi-turno: LiteRT-LM 0.19.x escribe el token de parada de la respuesta anterior en la caché KV con un embedding cero en lugar del suyo; para conversaciones de más de un turno se recomienda LiteRT-LM 0.20.1 o 0.20.2 con el fichero GPU 0.20.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base es qvac/VisionPsy2-850M, del que este repositorio es una conversión cuantizada a LiteRT-LM; no se han documentado alternativas de la misma categoría (visión-lenguaje de ~850M para edge) con las que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta explícitamente, pero los resultados de GSM8K (57–61/100) indican que el modelo falla en aproximadamente el 40 % de los problemas matemáticos de test, por lo que no es fiable para cálculo complejo sin verificación.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; los idiomas soportados no están disponibles. Las pruebas documentadas son en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card original advierte que los modelos VisionPsy2 se publican para investigación y exploración educativa en sistemas visión-lenguaje eficientes para edge, y que los modelos edge no deben desplegarse en sistemas médicos o legales automatizados críticos para la seguridad sin supervisión humana.
- Caveat de producción: la compatibilidad entre ficheros GPU y versiones de LiteRT-LM es estricta; usar el fichero equivocado provoca errores de creación del motor en Android.
- Caveat de producción: el estado recurrente se arrastra entre conversaciones si se reutiliza el mismo motor; es necesario crear un motor por conversación.
- Caveat de producción: en LiteRT-LM 0.19.x, las conversaciones multi-turno tienen un comportamiento incorrecto en la caché KV del token de parada; usar 0.20.1 o 0.20.2.
- Rendimiento en GPU de Pixel 11 Pro: solo respondió correctamente 1 de las 8 preguntas de check con el fichero original en backend GPU, y la velocidad "sigue ajustándose" según la model card.
- El repositorio tiene 22 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/VisionPsy2-850M-LiteRT-LM
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Issue de LiteRT-LM sobre estado recurrente entre conversaciones: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
