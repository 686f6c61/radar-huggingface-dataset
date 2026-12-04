# Harsha001/SenseNova-Loop-9B-ROCmFPX

## Resumen

SenseNova-Loop-9B-ROCmFPX es una cuantización en formato GGUF del modelo SenseNova-Loop-9B, un modelo de lenguaje y visión de 9.000 millones de parámetros desarrollado por el equipo SenseNova. Esta versión concreta la publica el usuario Harsha001 y está pensada para ejecutarse con ROCmFPX, un fork de llama.cpp orientado a hardware AMD (ROCm y Vulkan), con especial atención a los chips Strix Halo. El modelo original toma texto e imágenes y genera texto, e incorpora una arquitectura poco habitual: un transformer con bucle (looped transformer) en el que 24 de sus 32 capas decodificadoras se ejecutan dos veces, lo que da 56 pasadas de capa por token.

La innovación principal es la mezcla de dos flujos residuales dentro de la parte en bucle (denominada mHC), junto con una cabeza de predicción multi-token (MTP) que, en esta cuantización, no se incluye. El modelo está licenciado bajo Apache-2.0 y soporta inglés y chino. Es relevante para quienes quieran probar arquitecturas de bucle en hardware de consumo AMD, aunque con la advertencia de que la arquitectura `sensenova_loop` es nueva y requiere una versión específica del runtime.

Esta cuantización no es una versión oficial; el autor la publica como port comunitario. El repo ocupa 31,6 GB e incluye varios archivos GGUF de 4, 6 y 8 bits, además del codificador de visión en F16 necesario para tareas de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con bucle (looped transformer), 32 capas, 24 de ellas ejecutadas dos veces (56 pasadas por token), con mezcla de dos flujos residuales (mHC) |
| Parámetros totales | 8.956.949.625 (≈9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 ROCmFPX (8 bits), Q6_K ROCmFPX (6 bits), Q4_0 ROCmFP4 (4 bits para Strix Halo), codificador de visión F16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decodificador de 32 capas en el que 24 capas se ejecutan dos veces formando un bucle, de modo que cada token atraviesa 56 pasadas de capa. Dentro de la sección en bucle se mezclan dos flujos residuales (mHC), lo que añade una vía de información paralela a la residual convencional. El decodificador reutiliza el mismo esquema de capas híbridas que Qwen3.5, según indica el autor del port, y la implementación de referencia está en PyTorch en el repositorio OpenSenseNova/SenseNova-Loop.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la información proporcionada no los incluye. El modelo incorpora una cabeza de predicción multi-token (MTP) en el modelo original, aunque esta cuantización no la incluye. La plantilla de chat incluye un bloque de razonamiento (etiquetas think); para responder sin razonar, el autor indica iniciar la respuesta con un bloque think vacío.

El port a GGUF fue validado comparando la implementación del fork con el código PyTorch original: sobre un prompt de chat de 37 tokens, el GGUF en F32 reproduce las probabilidades del siguiente token de PyTorch en FP32 (coseno 0,9999998, KL máxima 0,0000012, mismo token principal en todas las posiciones).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes (image-text-to-text): descripción de escenas, objetos y disposición espacial; el codificador de visión es necesario para tareas de imagen.
- Razonamiento con modo thinking mediante el bloque de razonamiento de la plantilla de chat.
- Razonamiento multi-paso y tareas de tipo agente, según los tags del modelo (reasoning, agent implícito en la familia).
- Capacidades de visión y lenguaje combinadas para preguntas sobre imágenes.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo puede recibir una imagen junto con una pregunta y devolver una descripción textual; útil para catalogación de imágenes o accesibilidad, ejecutándose en hardware AMD con el codificador de visión F16 incluido.
- Asistente conversacional en inglés o chino: adecuado para chatbots multi-turno en entornos donde se prefiera ejecución local sobre hardware AMD, con la plantilla de chat y el modo thinking incluidos.
- Razonamiento con cadena de pensamiento: para problemas que requieran descomposición paso a paso, activando el bloque de razonamiento de la plantilla; útil en prototipos de agentes que necesiten explicitar el razonamiento.
- Experimentación con arquitecturas de bucle: investigadores que quieran estudiar el comportamiento de un transformer con capas repetidas y flujos residuales dobles pueden usar esta cuantización para pruebas comparativas frente a transformers convencionales de 9B.
- Evaluación de cuantizaciones en hardware AMD: el repo ofrece varios niveles (4, 6 y 8 bits) con métricas KL frente a BF16, lo que permite medir el compromiso calidad/memoria en GPUs Strix Halo y otros dispositivos ROCm/Vulkan.
- Despliegue en equipos de consumo con memoria limitada: la versión de 4 bits (6,6 GB) permite ejecutar el modelo en dispositivos con poca VRAM o memoria unificada, a costa de mayor desviación respecto a BF16.
- Procesamiento de documentación con imágenes en flujos locales: extracción de información de capturas o diagramas combinada con texto, siempre que el contexto lo permita (longitud de contexto no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí proporciona métricas de fidelidad de la cuantización (KL frente a BF16 y porcentaje de mismo token principal) medidas con `llama-perplexity --kl-divergence` sobre wikitext-2 (40 fragmentos de 512 tokens, GPU NVIDIA GB10):

| Archivo | Tamaño | KL a BF16 | Mismo token principal |
|---|---:|---:|---:|
| Q8_0 ROCmFPX | 9,3 GB | 0,0012 | 98,7% |
| Q6_K ROCmFPX | 7,4 GB | 0,013 | 95,5% |
| Q4_0 ROCmFP4 STRIX O8 | 6,6 GB | no medido | no medido |
| Q6_K estándar (referencia) | 7,4 GB | 0,012 | 95,9% |
| Q8_0 estándar (referencia) | 9,5 GB | 0,0023 | 98,5% |

El autor señala que el modelo es más sensible a la cuantización que un 9B convencional con el mismo esquema de capas (unas 7-10 veces más deriva que un fine-tune de Qwen3.5-9B con las mismas recetas), probablemente porque los errores de redondeo en las capas compartidas pasan dos veces por el bucle. No hay datos de velocidad ni throughput publicados; el autor advierte de que la generación es más lenta que un 9B plano por el gran número de operaciones pequeñas en GPU que generan el bucle y la mezcla de flujos.

## Requisitos de hardware

- VRAM estimada: unos 9,3 GB para Q8_0, 7,4 GB para Q6_K y 6,6 GB para Q4_0, más 0,9 GB del codificador de visión si se usan imágenes.
- GPU recomendadas: el port está orientado a hardware AMD con ROCm o Vulkan; el autor menciona específicamente Strix Halo para la variante de 4 bits. Las métricas se midieron en una NVIDIA GB10, pero el runtime ROCmFPX está pensado para AMD.
- Cabe en GPU de consumo con memoria unificada o VRAM suficiente: la variante de 4 bits (6,6 GB) es la más indicada para equipos con poca memoria; la de 8 bits requiere al menos ~10 GB libres.
- Opciones de despliegue: exclusivamente ROCmFPX (fork de llama.cpp) compilado desde el 18 de noviembre de 2026 o posterior. llama.cpp estándar, LM Studio, Ollama y versiones antiguas de ROCmFPX no cargan estos archivos.
- Latencia y throughput: no disponibles; el autor advierte de que es más lento que un 9B convencional por la sobrecarga del bucle y la mezcla de flujos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| SenseNova-Loop-9B (este, cuantizado) | 9B | no disponible | Apache-2.0 | GGUF (ROCmFPX) | Transformer con bucle, visión, en/zh, requiere fork específico |
| Qwen3.5-9B (referencia del autor) | 9B | no disponible | no disponible | safetensors/GGUF | Usado por el autor como comparación de sensibilidad a cuantización; sin bucle |
| Qwen3.5-9B fine-tune | 9B | no disponible | no disponible | GGUF | Deriva 7-10 veces menor con las mismas recetas de cuantización |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La arquitectura `sensenova_loop` es nueva: solo carga con ROCmFPX compilado desde el 18 de noviembre de 2026 o posterior; llama.cpp estándar, LM Studio, Ollama y builds antiguas fallan incluso con el archivo de 6 bits.
- El autor indica que no se ha probado en hardware AMD todavía; pide reportes de velocidad y calidad en la pestaña Community.
- No es una versión oficial; el crédito del modelo corresponde al equipo SenseNova.
- Mayor sensibilidad a la cuantización que un 9B convencional: para la mayor fidelidad al original hay que usar el archivo de 8 bits; el de 4 bits está pensado para velocidad y memoria en Strix Halo, no para máxima calidad.
- La cabeza de predicción multi-token (MTP) no está incluida en estos archivos.
- Idioma limitado a inglés y chino; no se documenta soporte de otros idiomas.
- Longitud de contexto no disponible en la información proporcionada.
- Riesgo de alucinación no cuantificado en la información disponible; aplican las advertencias habituales de modelos generativos.
- Sesgos conocidos no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia de un fork específico del runtime puede condicionar el despliegue en producción.
- Rendimiento más lento que un 9B plano por la sobrecarga del bucle y la mezcla de flujos residuales.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Harsha001/SenseNova-Loop-9B-ROCmFPX
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Runtime ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Código del modelo original: https://github.com/OpenSenseNova/SenseNova-Loop
