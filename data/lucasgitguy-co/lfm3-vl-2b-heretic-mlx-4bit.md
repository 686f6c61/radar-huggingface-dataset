# Lucasgitguy-co/lfm3-vl-2b-heretic-mlx-4bit

## Resumen

LFM3-VL 2B Heretic MLX 4-bit es una exportación cuantizada a 4 bits para Apple Silicon del checkpoint LFM3-VL-2B Heretic, un modelo visión-lenguaje de 1.918 millones de parámetros derivado del modelo base LiquidAI/LFM3-VL-2B. Lo publica el usuario Lucasgitguy-co como una variante "heretic" (típicamente un ajuste orientado a reducir rechazos y restricciones de alineamiento) y lo distribuye en formato MLX, la librería de Apple para ejecutar modelos en chips M-series. El modelo resuelve tareas de image-text-to-text, es decir, recibe imágenes y texto y genera respuestas conversacionales.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo visión-lenguaje de 2B parámetros en hardware de consumo Apple con un peso de 1,352 GB (cuantización afín de 4 bits con group size 64); por otro, la licencia LFM Open License v1.0 impone limitaciones de uso comercial que afectan también a las derivaciones cuantizadas. No se documentan en los artefactos inspeccionados los datos de entrenamiento, el procedimiento de entrenamiento ni resultados de benchmarks.

Es importante señalar que esta es una publicación de terceros no oficial: el autor declara explícitamente que la model card describe los ficheros y la configuración del repositorio, y que los ejemplos de carga son orientativos y no constituyen una afirmación de calidad medida del modelo. Cualquier evaluación de rendimiento debe realizarse por cuenta del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (vision-language transformer, según familia LFM3); detalles no disponibles |
| Parametros totales | 1.918.181.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, group size 64 (MLX) |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (MLX), 1,352 GB decimales en un único `model.safetensors` |
| Pipeline | image-text-to-text |
| Librería | mlx |
| Tamaño del repo | 1,4 GB |
| Modelo base | Lucasgitguy-co/lfm3-vl-2b-heretic (relación: quantized) |
| Modelo upstream | LiquidAI/LFM3-VL-2B |
| Descargas / likes | 240 / 3 |
| Fecha de creación | 2026-10-30 |
| Última actualización | 2026-12-06 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su pertenencia a la familia LFM3-VL de LiquidAI, que es de tipo visión-lenguaje. El repositorio es una cuantización, no un entrenamiento: se aplica cuantización afín de 4 bits con group size 64 sobre los pesos del checkpoint LFM3-VL-2B Heretic, que a su vez deriva del modelo upstream LiquidAI/LFM3-VL-2B. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La variante "heretic" sugiere un ajuste orientado a reducir el comportamiento de rechazo del modelo base, pero los artefactos inspeccionados no describen el método empleado. El repositorio incluye un directorio `calibration/` con el conjunto de calibración, el conjunto de validación, resultados y comandos para los cuantizados dinámicos GGUF, así como un directorio `training/` que explica cómo se entrenó el modelo y cómo hacer fine-tuning, con la herramienta lvw-calibrate. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto e imagen-a-texto conversacional (pipeline image-text-to-text).
- Comprensión de imágenes combinada con instrucciones en lenguaje natural.
- Conversación multi-turno (tag `conversational`).
- Capacidades de razonamiento, código y matemáticas: no documentadas en la información disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Modo thinking, visión, audio u otras capacidades especiales: no documentadas; la visión es implícita por el pipeline.

## Casos de uso

- Descripción y etiquetado de imágenes en local: el modelo puede procesar una imagen y generar una descripción textual en inglés, ejecutándose íntegramente en un Mac con Apple Silicon gracias al formato MLX de 4 bits y 1,352 GB de pesos.
- Asistencia visual conversacional en prototipos: útil para construir demos de chat que acepten capturas de pantalla o fotos y respondan preguntas sobre ellas, con la ventaja de no requerir GPU dedicada.
- Extracción de información de documentos escaneados: dado un recorte de imagen de un documento, el modelo puede transcribir o resumir su contenido en inglés, integrándose en un pipeline de preprocesado local.
- Moderación y análisis de contenido visual en entornos de investigación: la variante "heretic" reduce los rechazos del modelo base, lo que puede interesar en estudios sobre comportamiento de modelos y sesgos, siempre respetando la licencia.
- Prototipado rápido en macOS: desarrolladores que quieran validar una idea de producto visión-lenguaje antes de invertir en infraestructura pueden usar MLX-VLM con este checkpoint para pruebas de concepto.
- Fine-tuning y experimentación: el repositorio incluye documentación de entrenamiento y calibración, lo que permite usarlo como punto de partida para ajustes posteriores o para generar cuantizaciones GGUF propias.
- Evaluación comparativa de cuantizaciones: sirve para medir la degradación de calidad entre el checkpoint original y la versión 4-bit MLX en tareas de imagen-a-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks no están documentados en los artefactos inspeccionados y que los ejemplos de carga no constituyen una afirmación de calidad medida.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 1,352 GB; con overhead de activaciones y KV cache, se recomienda al menos 4 GB de memoria unificada, aunque no se dispone de cifras medidas.
- GPU recomendadas: Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA de forma nativa en este formato.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA/AMD con este formato.
- Opciones de despliegue: MLX-VLM (versión con soporte LFM3-VL); existen variantes GGUF del mismo autor para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; dependen del chip Apple concreto y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL 2B Heretic MLX 4-bit (este) | 1.918 M | no disponible | safetensors MLX 4-bit | LFM Open License v1.0 | Hugging Face, 240 descargas |
| LFM3-VL 2B Heretic (original) | 1.918 M | no disponible | safetensors | LFM Open License v1.0 | Hugging Face |
| LFM3-VL 2B Heretic GGUF | 1.918 M | no disponible | GGUF | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B (upstream) | 1.918 M | no disponible | safetensors | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Publicación no oficial de terceros: el autor no es LiquidAI y declara que la model card solo describe ficheros y configuración, sin garantías de calidad.
- Sesgos conocidos: no documentados; al ser una variante "heretic", puede presentar un comportamiento de rechazo alterado respecto al modelo base, con implicaciones éticas que deben evaluarse.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en modelos de 2B parámetros, especialmente en tareas de razonamiento visual complejo.
- Limitación de idioma: solo inglés según el campo de idioma; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: la LFM Open License v1.0 impone limitaciones de uso comercial que se aplican también a las derivaciones cuantizadas; este modelo no es Apache-2.0.
- Compatibilidad: requiere una versión de MLX-VLM con soporte para LFM3-VL y hardware Apple Silicon; no es portable a CUDA en este formato.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- Cuantización: la reducción a 4 bits puede degradar la precisión en tareas visuales finas; no se han publicado evaluaciones de la pérdida de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/lfm3-vl-2b-heretic-mlx-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/lfm3-vl-2b-heretic
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/lfm3-vl-2b-heretic-gguf
- Modelo upstream: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Colección LFM vision-language: https://huggingface.co/collections/Lucasgitguy-co/lfm-vision-language-6aef2dcb0a92787c93414433
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
