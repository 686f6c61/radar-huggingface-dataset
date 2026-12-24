# muslimanim/Muse-Glimmer-1.5-30B-Uncensored-Tiiny-64K

## Resumen

Muse Glimmer 1.5 30B Uncensored — Tiiny Pocket (Original 64K) es un paquete de inferencia autocontenido para el modelo vision-lenguaje Muse Glimmer 1.5 30B de meta-models, compilado y cuantizado específicamente para la NPU XH2 de 48 GB del dispositivo Tiiny Pocket. Lo publica el usuario de Hugging Face muslimanim y no es un modelo entrenado desde cero: es un artefacto de despliegue que empaqueta grafos compilados de Tiiny Craft, pesos cuantizados, tokenizador y un runtime ARM64 para Linux.

El modelo conserva las 52 capas de lenguaje y las 50 capas de visión del base, con una ventana de contexto de 65.536 tokens compartida entre prompt, razonamiento y respuesta. Sobre el checkpoint BF16 se fusionó un adaptador "uncensored" de rango uno de AtomicChat con fuerza 1,1 antes de cuantizar, lo que elimina parte de los rechazos del modelo original. El paquete ocupa unos 19,8 GB en el Hub y reserva 23.040 MB (48 %) de la memoria de la NPU.

Es relevante porque muestra una vía distinta a la habitual (GGUF/llama.cpp o safetensors/vLLM): modelos de 30B con visión ejecutándose en hardware dedicado de bajo consumo con un runtime propietario y API compatible con OpenAI. Los datos publicados por el autor reportan 6,63 tokens/s en chat en inglés y 0,516 s hasta el primer texto visible en la NPU XH2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (52 capas de lenguaje, 50 capas de visión); detalles internos no disponibles |
| Parámetros totales | 30B (según denominación del modelo base; desglose no disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (compartidos entre prompt, razonamiento y respuesta) |
| Tipos de cuantización | Pesos de lenguaje 4-bit SSFP, embeddings FP16, encoder de visión 8-bit; entrada de imagen redimensionada y rellenada a 448 × 448 |
| Idiomas soportados | No disponibles (el autor solo reporta pruebas de chat en inglés) |
| Licencia | No disponible |
| Formato de pesos | Safetensors dentro de un paquete Tiiny Craft con grafos compilados y runtime `image.tar.zst` (343 MiB, Linux ARM64) |

## Arquitectura y entrenamiento

El modelo base, Muse Glimmer 1.5 30B, es un modelo vision-lenguaje con 52 capas de lenguaje y 50 capas de visión, capaz de procesar texto e imágenes en la misma conversación (una imagen fija por turno como máximo en este runtime). Esta variante no añade entrenamiento propio: parte del checkpoint BF16 del base, le fusiona el adaptador de rango uno de AtomicChat (Muse-Glimmer-1.5-30B-Uncensored-GGUF) con fuerza 1,1 y después aplica la cuantización de Tiiny Craft.

La cuantización es heterogénea: 4-bit SSFP para los pesos del decodificador de lenguaje, FP16 para los embeddings de tokens y 8-bit para el encoder de visión. La generación es autorregresiva, un token por paso con el decodificador completo, procesando el prompt en bloques de 256 tokens. Existe una variante hermana, DFlash-2 Draft 64K, que añade un asistente pequeño para decodificación especulativa a cambio de 9,5 GiB adicionales de NPU. El modo de razonamiento es conmutable mediante `enable_thinking` y admite niveles `reasoning_effort` de `low`, `medium`, `high` y `xhigh`; los detalles de dataset de entrenamiento, tokens vistos y método de alineación (RLHF/DPO) del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 65.536 tokens.
- Comprensión de imágenes: entrada image-text-to-text con hasta una imagen fija por conversación, redimensionada a 448 × 448.
- Modo de razonamiento conmutable: las etiquetas think se activan o desactivan por petición; el runtime devuelve el razonamiento en `reasoning_content` y la respuesta final en `content`.
- Niveles de esfuerzo de razonamiento: `low`, `medium`, `high` y `xhigh`.
- Function calling compatible con OpenAI: array `tools`, `tool_choice` con valores `auto`, `required`, `none` o función concreta, y como máximo una llamada por turno con soporte de resultados de seguimiento (`role: "tool"` con `tool_call_id`).
- Respuestas en streaming o completas mediante API compatible con OpenAI.
- Variante sin censura: el adaptador fusionado reduce los rechazos del modelo base.
- Capacidades multilingües: no disponibles; solo hay evidencia de pruebas en inglés.

## Casos de uso

- Asistente local con privacidad total en Tiiny Pocket: el modelo se ejecuta íntegramente en la NPU XH2 sin salida a la nube, apto para documentos e imágenes sensibles que no deben salir del dispositivo.
- Análisis de capturas y documentos escaneados: gracias al encoder de visión de 8 bits y la entrada de 448 × 448, se puede enviar una captura de pantalla o una foto de un formulario y pedir extracción de campos o resúmenes en una conversación de seguimiento.
- Agente con herramientas sobre la API local: el soporte de `tool_choice` y el bucle de `tool_calls` con `role: "tool"` permiten conectar el modelo a funciones locales (calendario, ficheros, shell) desde un cliente OpenAI-compatible apuntando a `http://127.0.0.1`.
- Conversaciones largas con historial extenso: la ventana de 65.536 tokens permite mantener hilos de trabajo largos; el autor reporta 5,447 s para una continuación con dos tokens de salida sobre un historial compartido largo.
- Recuperación sobre prompts masivos: en la prueba del autor con 65.504 tokens de entrada, el modelo recordó la palabra clave de la primera frase, lo que lo hace viable para resumir o responder preguntas sobre dossiers extensos.
- Chat sin filtros para investigación de seguridad: la variante uncensored permite estudiar comportamiento del modelo sin rechazos sistemáticos, útil en evaluación de sesgos y robustez.
- Prototipado de razonamiento con presupuesto controlado: los niveles `reasoning_effort` permiten ajustar el coste de tokens de razonamiento frente a la latencia en tareas de matemáticas o lógica (el ejemplo de la model card es el cálculo del 15 % de 240).

## Benchmarks y rendimiento

El autor publica mediciones en vivo en la NPU XH2 de 48 GB, con razonamiento desactivado y generación medida vía API en streaming entre el primer y el último evento de texto:

| Prueba | Configuración | Resultado |
|---|---|---|
| Chat en inglés | Mediana de tres respuestas de 128 tokens, temperatura 0 | 6,63 tokens/s |
| Primer texto visible | Mediana de los mismos tres prompts | 0,516 s |
| Seguimiento | Historial compartido largo, dos tokens de salida | 5,447 s totales |
| Contexto largo | 65.504 tokens de entrada, tres tokens de salida | Recuerda la palabra clave de la primera frase |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/NPU: el paquete reserva 23.040 MB (48 %) de los 48 GB de la NPU XH2. La variante DFlash-2 Draft 64K, con asistente especulativo, reserva 9,5 GiB adicionales.
- Descarga: aproximadamente 19,8 GB desde el Hub, incluido `image.tar.zst` (343 MiB).
- Hardware objetivo: exclusivamente Tiiny Pocket con NPU XH2 de 48 GB y TiinyOS; no se ofrecen pesos en formatos estándar para GPU.
- GPU de consumo: no compatible por diseño; el paquete incluye grafos compilados para la NPU y un runtime ARM64 de Linux.
- Opciones de despliegue: importación local en TiinyOS vía API (`/api/v1/models/import/local`), con API de chat compatible con OpenAI en `http://127.0.0.1`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 6,63 tokens/s en chat en inglés, 0,516 s hasta el primer texto visible y 5,447 s para una continuación de dos tokens sobre historial largo, todo medido en la NPU del dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Uncensored — Tiiny Pocket (Original 64K) | 30B | 65.536 tokens | Paquete Tiiny Craft para NPU XH2 | No disponible | Hugging Face (0 descargas, 0 likes en la fecha de la ficha) |
| Muse Glimmer 1.5 30B Uncensored — DFlash-2 Draft 64K (mismo autor) | 30B + asistente | 65.536 tokens | Paquete Tiiny Craft para NPU XH2, decodificación especulativa | No disponible | Hugging Face; reserva 9,5 GiB más de NPU |
| Muse Glimmer 1.5 30B (base, meta-models) | 30B | No disponible | Checkpoint original del base | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (AtomicChat) | 30B | No disponible | GGUF, ejecutable en llama.cpp/Ollama | No disponible | Hugging Face |

El rendimiento del base y de la variante GGUF no está documentado en la información disponible; la única comparación cuantitativa publicada es la de esta variante frente a su propia build DFlash-2, que gana velocidad de texto a costa de memoria.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican términos de uso comercial ni restricciones; antes de producción hay que contactar con el autor y revisar la licencia del modelo base y del adaptador de AtomicChat.
- Exclusividad de hardware: solo funciona en Tiiny Pocket con NPU XH2 y TiinyOS; no hay pesos utilizables en GPUs convencionales ni en formatos GGUF o safetensors estándar.
- Ventana compartida: los 65.536 tokens cubren prompt, razonamiento y respuesta, de modo que el modo thinking con `reasoning_effort` alto reduce el espacio disponible para el prompt y la salida.
- Una sola imagen por conversación, redimensionada a 448 × 448: se pierde detalle en documentos de alta resolución o en tareas de OCR fino.
- Variante uncensored: el adaptador fusionado con fuerza 1,1 elimina buena parte de los rechazos, lo que aumenta el riesgo de generar contenido dañino o inapropiado y de alucinar sin frenos; requiere filtros y supervisión en producción.
- Idiomas no documentados: no hay evidencia de calidad en castellano; las pruebas del autor son en inglés.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad, por lo que el comportamiento en tareas críticas está sin verificar.
- Tamaño del repo (19,8 GB) y necesidad de espacio temporal en disco durante la importación, además de permisos y backup previo si ya existía un build con el mismo ID.
- Autor y modelo con escasa tracción (0 descargas, 0 likes): sin comunidad que haya validado el paquete.
- El recuerdo en contexto largo solo se ha comprobado con una palabra clave de la primera frase en una prueba única, no con evaluaciones estándar tipo RULER o needle-in-a-haystack.

## Enlaces

- Hugging Face: https://huggingface.co/muslimanim/Muse-Glimmer-1.5-30B-Uncensored-Tiiny-64K
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptador uncensored de AtomicChat (GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Variante con decodificación especulativa: https://huggingface.co/muslimanim/Muse-Glimmer-1.5-30B-Uncensored-DFlash2-Tiiny-64K
- Tiiny Pocket: https://tiiny.ai
- Documentación para desarrolladores de Tiiny: https://dev.tiiny.ai
