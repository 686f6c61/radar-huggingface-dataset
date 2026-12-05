# flowcorp-ch/MunrelScribe-Nano-fr

## Resumen

Munrel Scribe Nano es un modelo de normalización de texto para transcripciones de reconocimiento automático del habla (ASR), publicado por flowcorp-ch. No es un modelo conversacional: recibe la salida cruda de un motor ASR (en minúsculas, sin puntuación, con hesitaciones, falsos arranques, autocorrecciones y números escritos con palabras) y la reescribe como el texto que el hablante pretendía dictar, añadiendo puntuación, mayúsculas correctas (truecasing) y normalización inversa de números y fechas.

Técnicamente es un fine-tune completo de Qwen3-0.6B (596.049.920 parámetros) por idioma, publicado en GGUF con cuantización Q4_K_M. Se distribuye en un repositorio por idioma (francés e inglés), con un tamaño de archivo de 378,3 MiB cada uno y un contexto servido de 4.096 tokens. Está pensado para ejecutarse en local tras cada dictado en un portátil, y es el modelo de limpieza que integra la aplicación Munrel Dictate para macOS y Windows.

Su relevancia actual reside en su enfoque de propósito único y su formato de control: el modelo se gobierna mediante una línea de control al inicio de la entrada con cuatro ejes (estilo, estructura, contexto e idioma), más una lista opcional de términos. La decodificación es siempre greedy (temperatura 0, top_k 1, thinking desactivado), lo que lo hace determinista y adecuado para post-procesado en producción. El modelo se publica junto con sus debilidades documentadas y busca contribuciones para ampliar datos reales de dictado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen/Qwen3-0.6B) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (entradas troceadas a 1.200 bytes) |
| Tipos de cuantización | Q4_K_M (16,00 → 5,24 bits por peso); pesos publicados en GGUF |
| Idiomas soportados | fr, en (un archivo por idioma) |
| Licencia | munrel-scribe-model-licence (license: other) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3-0.6B |
| Tamaño del archivo | 396.704.576 bytes (378,3 MiB) por idioma |
| Decodificación | greedy (temperature 0, top_k 1, thinking desactivado) |
| Runtime de referencia | llama.cpp build b10816 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros, y se somete a un fine-tune completo (no LoRA) por idioma. El entrenamiento del modelo francés usó 38.042 unidades en 9.512 pasos (61 minutos); el inglés, 35.306 unidades en 8.828 pasos (65 minutos). En el mix de datos francés, el corpus real SUMM-RE (CC BY-SA 4.0) representa aproximadamente el 14 %; el inglés incorpora 1.382 pares de VoxPopuli EN (CC0).

La innovación principal no es arquitectónica sino de interfaz: el modelo se controla con una línea de control al inicio de la entrada con los ejes `Styling` (casual, semi-casual, semi-formal, formal), `Structure` (prose, lists), `Context` (general, email) y `Lang` (fr, en), más un campo opcional `Terms` con hasta 20 palabras para nombres y productos. El prompt de sistema es una cadena exacta con la que se entrenó y no debe reescribirse. La cuantización Q4_K_M produce, según el autor, una salida idéntica carácter a carácter a la del modelo en fp32 sobre el conjunto de control de la release.

## Capacidades

- Normalización de transcripciones ASR: puntuación, truecasing, eliminación de hesitaciones y falsos arranques, y resolución de autocorrecciones.
- Normalización inversa de números, fechas y horas (por ejemplo, «quatorze heures trente» a «14h30»).
- Control de registro mediante el eje `Styling`, aunque inerte en esta build (entrenado solo con `semi-formal`).
- Control de estructura: `prose` prohíbe viñetas; `lists` permite una lista Markdown cuando el contenido es una enumeración real de al menos tres elementos.
- Contexto `email` para dar formato de mensaje al texto.
- Sesgo de vocabulario mediante `Terms` (hasta 20 palabras) para nombres propios y productos.
- Soporte bilingüe francés e inglés, con un archivo distinto por idioma.
- No realiza tool calling, no razona en varios pasos, no resume, no traduce ni responde preguntas.

## Casos de uso

- Dictado local en escritorio: integrado en Munrel Dictate, limpia la transcripción tras cada dictado en un portátil, con 0,8 s de carga y unos 436 tok/s de decodificación en una Radeon AI PRO R9700 (Vulkan).
- Post-procesado de pipelines ASR: se coloca como etapa final tras Whisper u otro motor ASR para añadir puntuación y mayúsculas antes de almacenar o enviar el texto.
- Generación de actas y notas de reunión: con `Structure: lists` convierte enumeraciones dictadas en listas Markdown, útil para notas estructuradas.
- Redacción de correos por voz: con `Context: email` y `Styling: semi-formal` transforma un dictado informal en un mensaje con formato.
- Normalización de cifras en entornos financieros o administrativos: convierte importes dictados con palabras en cifras con separadores («23 450 euros», «$23,450»).
- Corrección de vocabulario técnico: mediante `Terms` fija la grafía de nombres de producto, siglas o nombres propios que el ASR suele transcribir mal.
- Transcripción de entrevistas y corpus de investigación: al ser determinista (greedy), facilita la reproducibilidad de la limpieza sobre grandes lotes de transcripciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor documenta métricas operativas (0,8 s de carga y ~436 tok/s de decodificación en una Radeon AI PRO R9700 con Vulkan) y afirma que la salida Q4_K_M es idéntica carácter a carácter a la del modelo fp32 sobre el conjunto de control de la release, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de calidad de normalización.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 378,3 MiB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con más de 1 GB de VRAM libre.
- GPU recomendadas: cualquier GPU integrada o dedicada moderna; el autor reporta pruebas en Radeon AI PRO R9700 (Vulkan). Funciona también en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta actual (RTX 4090, RTX 3060, iGPU, etc.).
- Despliegue: llama.cpp build b10816 (versión de referencia), llama-server con API compatible con OpenAI; también sirve el modelo la aplicación Munrel Dictate.
- Latencia y throughput: 0,8 s de carga y ~436 tok/s de decodificación en Radeon AI PRO R9700 (Vulkan); no se aportan cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Munrel Scribe Nano (fr/en) | 596 M | 4.096 | Normalización de transcripciones ASR | munrel-scribe-model-licence | GGUF en Hugging Face |
| Qwen3-0.6B (base) | 596 M | no disponible en la información | Generación de texto general | no disponible en la información | Hugging Face |
| Alternativas de post-procesado ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El eje `Styling` es inerte en esta build: el modelo solo se entrenó con `semi-formal`, por lo que los demás valores no producen el efecto esperado.
- El contexto `email` presenta limitaciones de formato según el propio autor (remite a la sección Limitations de la model card).
- No es un modelo conversacional: no responde, resume, traduce ni añade contenido; usarlo fuera de su tarea produce resultados no fiables.
- Requiere respetar exactamente el prompt de sistema y la sintaxis de la línea de control; reescribirlos degrada la salida.
- El idioma del archivo y el valor de `[Lang: …]` deben coincidir; mezclarlos es un error de uso.
- Decodificación greedy obligatoria (temperatura 0, top_k 1, thinking desactivado); otros parámetros de muestreo no están soportados por el entrenamiento.
- El autor publica el modelo con sus debilidades documentadas y solicita más datos reales de dictado, lo que indica cobertura limitada de casos reales.
- Licencia `munrel-scribe-model-licence` (license: other): es necesario revisar los términos en el enlace de licencia antes de cualquier uso comercial; no es una licencia open source estándar.
- El modelo es muy reciente (creado el 2026-12-05) y no registra descargas ni likes, por lo que carece de validación externa.

## Enlaces

- Modelo en Hugging Face (francés): https://huggingface.co/flowcorp-ch/MunrelScribe-Nano-fr
- Modelo en Hugging Face (inglés): https://huggingface.co/flowcorp-ch/MunrelScribe-Nano-en
- Repositorio de código y entrenamiento: https://github.com/alexxxcoelho/munrel-scribe
- Contrato de formato: https://github.com/alexxxcoelho/munrel-scribe/blob/main/FORMAT.md
- Guía de contribución: https://github.com/alexxxcoelho/munrel-scribe/blob/main/CONTRIBUTING.md
- Licencia del modelo: https://github.com/alexxxcoelho/munrel-scribe/blob/main/LICENSE-MODEL
- Aplicación Munrel Dictate: https://munrel.com/dictate
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset SUMM-RE: https://huggingface.co/datasets/linagora/SUMM-RE
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
