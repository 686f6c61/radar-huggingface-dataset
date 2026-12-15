# cyttic/exp42-crnn-hhdaugft-aug-k1p

## Resumen

`exp42-crnn-hhdaugft-aug-k1p` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/HTR) basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un fine-tuning del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 42), entrenado con 12 líneas reales del dataset Pinkas y aumentación de datos activa, orientado a la lectura de manuscritos históricos en escritura hebrea.

El modelo cuenta con 5.329.926 parámetros totales y se distribuye en formato `safetensors` bajo licencia MIT. Su relevancia es acotada: es un experimento de investigación de un solo autor, sin descargas ni validación comunitaria, pero resulta ilustrativo como ejemplo de pipeline de fine-tuning de OCR histórico con conjuntos de datos pequeños y aumentación.

Los resultados publicados en la model card son modestos: CER de 0,3730 y WER de 0,8825 sobre 3 páginas de desarrollo (108 líneas) con decodificación greedy y contraste estirado. No es un modelo de propósito general, sino un lector CTC especializado en un corpus concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del dataset Pinkas, escritura hebrea) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para reconocimiento de texto en imagen: un extractor convolucional que procesa la imagen de la línea manuscrita, seguido de capas recurrentes que modelan la secuencia y una cabeza de salida con pérdida CTC para alinear caracteres sin segmentación previa. El checkpoint se obtiene por fine-tuning desde `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 42, sobre 12 líneas reales del dataset Pinkas correspondientes a 1 página de adaptación.

Durante el entrenamiento se aplicó aumentación de datos mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos históricos en hebreo. El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y auditar el experimento. No se documenta el número total de tokens, la composición exacta del dataset ni el uso de RLHF/DPO (no aplicable a un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (OCR/HCR) mediante decodificación CTC.
- Especialización en escritura hebrea histórica del corpus Pinkas.
- Procesamiento de imágenes con contraste estirado (según la configuración de evaluación reportada).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible (entrenado sobre un único corpus).
- No dispone de modo de razonamiento (thinking) ni capacidades de visión general más allá del OCR.

## Casos de uso

- Digitalización de manuscritos históricos en hebreo: el modelo puede transcribir líneas de documentos del corpus Pinkas, aunque su CER de 0,3730 exige revisión humana posterior en producción.
- Investigación en HTR de bajo recurso: sirve como punto de partida para experimentos de fine-tuning con pocas líneas etiquetadas (12 líneas en este caso) y aumentación de datos.
- Reproducción de experimentos académicos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita replicar el pipeline y comparar variantes.
- Generación de líneas base (baseline) para benchmarks de OCR histórico: permite medir el impacto de la aumentación y del fine-tuning frente al modelo padre `optionb-crnn-hhdonly-aug-s42`.
- Prototipado de pipelines de transcripción asistida: integrable como etapa de reconocimiento en un sistema que segmenta páginas en líneas y aplica decodificación greedy.
- Estudio de arquitecturas CRNN+CTC en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo es ligero y adecuado para experimentación en GPU de gama baja.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,3730 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificacion greedy |
| WER | 0,8825 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros, la huella en memoria es muy reducida (del orden de decenas de MB en fp32), aunque el consumo real depende del tamaño de las imágenes de entrada y del batch.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con unos pocos GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo CRNN de OCR). El despliegue requeriría cargar los pesos `safetensors` con PyTorch y el código de inferencia del autor, que no se incluye en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-k1p` | 5.329.926 | no aplica (OCR) | CER 0,3730 / WER 0,8825 (dev, 108 lineas) | MIT | Hugging Face |
| `cyttic/optionb-crnn-hhdonly-aug-s42` | no disponible | no aplica (OCR) | no disponible | no disponible | Hugging Face (modelo padre) |
| Otros modelos HTR/OCR historico | no disponible | no aplica (OCR) | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (modelos HTR para manuscritos históricos) no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo padre del que deriva este checkpoint.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3730 y WER de 0,8825 sobre 108 líneas de desarrollo indican que aproximadamente un tercio de los caracteres y casi nueve de cada diez palabras se transcriben con errores; no es apto para transcripción automática sin revisión humana.
- Entrenamiento con datos muy escasos: solo 12 líneas reales de adaptación, lo que limita la generalización a otras páginas, estilos de escritura o condiciones de imagen.
- Sesgo de dominio: especializado en manuscritos hebreos del dataset Pinkas; no se ha evaluado en otros idiomas, alfabetos o tipos de documento.
- Riesgo de sobreajuste a la configuración de evaluación (contraste estirado y decodificación greedy); el comportamiento con otras condiciones de imagen no está documentado.
- Restricciones de licencia: el modelo es MIT, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que exige atribución en usos derivados.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de robustez en producción.
- No se documentan sesgos conocidos más allá de los derivados del corpus de entrenamiento.
- No se proporciona código de inferencia ni pipeline en el repositorio, lo que dificulta el despliegue directo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k1p
- Modelo padre: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): no se proporciona URL directa en la información disponible.
