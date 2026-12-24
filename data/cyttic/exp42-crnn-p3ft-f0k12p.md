# cyttic/exp42-crnn-p3ft-f0k12p

## Resumen

`exp42-crnn-p3ft-f0k12p` es un modelo de reconocimiento de texto manuscrito histórico (HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic dentro de la serie experimental "exp42" (piloto Pinkas). Está especializado en la transcripción de líneas de manuscritos del dataset Pinkas (documentos históricos hebreos), no en generación de texto general.

El modelo parte de un ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k` con semilla 42, entrenado sobre 428 líneas reales del dataset Pinkas y con validación cruzada por páginas (fold 0 de rotación A1). Su tamaño es reducido (5,33 millones de parámetros), lo que lo hace ligero para inferencia sobre CPU o GPU de gama baja.

Su relevancia radica en su aplicación a digitalización de archivos históricos: obtiene un CER de 0,1305 y un WER de 0,4334 en el conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy). La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada a nivel de linea de imagen, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dataset Pinkas de manuscritos historicos) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN estándar para reconocimiento de texto en imagen: capas convolucionales para extraer características visuales de la línea manuscrita, seguidas de módulos recurrentes que modelan la secuencia y una cabeza de salida CTC que permite alinear la secuencia de caracteres sin segmentación previa. El checkpoint es un ajuste fino (`p3ft`) sobre `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k`, con semilla 42 y sin aumentos de datos en tiempo de entrenamiento ("Train-time augmentation: off").

El entrenamiento se realizó sobre 428 líneas reales del dataset Pinkas, correspondientes a 12 páginas adaptadas, con una partición de validación cruzada por páginas (fold 0 de rotación A1) que deja fuera las páginas `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. Los datos provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito histórico a nivel de línea (transcripción de imágenes a secuencias de caracteres).
- Decodificación CTC greedy, sin necesidad de segmentación manual de caracteres.
- Especialización en el dominio Pinkas (manuscritos históricos hebreos).
- Entrada de imagen de línea; no es un modelo de lenguaje generativo.
- No dispone de tool calling, agentes, modo thinking, visión general ni capacidades multilingües documentadas.
- No se documentan capacidades de razonamiento, código ni matemáticas.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas de documentos Pinkas para construir corpus indexables, aprovechando su especialización en este dominio.
- Procesamiento por lotes de colecciones documentales: al tener 5,33 M de parámetros, puede ejecutarse en CPU o GPU modesta para transcribir grandes volúmenes de líneas sin infraestructura pesada.
- Investigación en HTR (handwritten text recognition): punto de partida para experimentos de ajuste fino o comparación de arquitecturas CRNN frente a modelos transformer.
- Extracción de contenido para motores de búsqueda documental: alimentar índices de búsqueda con transcripciones preliminares que luego se revisan manualmente (dado el WER de 0,4334).
- Anotación asistida: generar transcripciones iniciales que un paleógrafo o investigador corrige, reduciendo el tiempo de etiquetado manual.
- Validación de pipelines de OCR/HTR: usar el checkpoint y sus métricas (CER/WER) como referencia reproducible en experimentos de la serie exp42.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1305 |
| WER | 0,4334 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para 5,33 M de parámetros, más el overhead de la imagen de entrada; cabe en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (incluidas RTX 3060/4090) es sobrada. Para lotes grandes, GPU de gama media acelera el procesamiento.
- Cabe en consumer GPU: sí, con amplio margen, en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch/safetensors; no hay conversión GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-f0k12p | 5,33 M | no disponible | CER 0,1305 / WER 0,4334 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos HTR (p. ej. Kraken, Calamari) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- WER elevado (0,4334) en desarrollo: las transcripciones requieren revisión humana para uso crítico.
- Entrenado sobre un volumen reducido (428 líneas, 12 páginas): la generalización a otros manuscritos o dominios fuera de Pinkas no está garantizada.
- El conjunto de desarrollo es pequeño (3 páginas, 108 líneas) y con preprocesado específico (contraste estirado), por lo que las métricas pueden no reflejar el rendimiento real en producción.
- No se documentan sesgos ni comportamiento en idiomas distintos del dominio de entrenamiento.
- Sin capacidades de lenguaje natural: no debe usarse como modelo conversacional ni para tareas de generación de texto.
- En producción, la decodificación CTC greedy puede acumular errores en secuencias largas; no se documentan estrategias de postprocesado o léxico.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k12p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — sin URL directa en la informacion proporcionada.
