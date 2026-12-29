# cyttic/exp44-crnn-mishneh-ft-unlab-f1-seed43

## Resumen

`cyttic/exp44-crnn-mishneh-ft-unlab-f1-seed43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) basado en una arquitectura CRNN con decodificación CTC, desarrollado por el usuario `cyttic` en el marco del experimento exp44 sobre el método de páginas sin etiquetar. Se trata de un ajuste fino (*finetune*) del modelo `cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed43`, entrenado con semilla 43 y validación en el *fold* 1.

El modelo está especializado en la lectura de una tipología documental muy concreta: el manuscrito *Mishneh Torah* conservado en la British Library (signatura Or. 10037, siglo XV, escritura sefardí). El conjunto de entrenamiento consta de apenas 153 líneas transcritas procedentes de 2 páginas, lo que lo convierte en un caso de estudio de adaptación de un lector CRNN con datos etiquetados mínimos.

Su relevancia es metodológica más que de producto: forma parte de una serie de experimentos reproducibles (exp44, run `c_f1_ft_s43`) que evalúan cómo el preentrenamiento con páginas sin etiquetar y el ajuste posterior impactan en la precisión de transcripción sobre manuscritos hebreos históricos. El modelo tiene ~5,33 M de parámetros y se distribuye en formato safetensors bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible (repo en 0.0 GB; probablemente solo pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible en metadatos; el corpus de entrenamiento es hebreo (manuscrito *Mishneh Torah*) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura, según la model card, es una CRNN con reconocimiento CTC: extracción de características mediante capas convolucionales sobre la imagen de línea y modelado secuencial recurrente, con salida decodificada greedy. El modelo es un ajuste fino de `cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed43`, con semilla 43 y *fold* 1.

El entrenamiento parte de 153 líneas transcritas de 2 páginas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardí). Las transcripciones provienen de la HTR Winter School 2025 (grupo de hebreo, dirigido por Bianca Plattner), bajo licencia CC BY-SA 4.0, y las imágenes del proyecto *Ktiv* (British Library / National Library of Israel). No consta el uso de RLHF/DPO, ya que el paradigma es de reconocimiento supervisado con CTC.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea sobre imágenes de manuscritos hebreos históricos.
- Decodificación CTC greedy para generar la transcripción.
- Adaptación de dominio a una mano y a una tipología documental concretas (sefardí, *Mishneh Torah*).
- No soporta tool calling ni function calling (no es un modelo de lenguaje generativo).
- No presenta modo de razonamiento ni etiquetas think.
- No incluye capacidades de visión general, audio o multilingüismo declaradas: el uso es específico de HTR.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo transcribe líneas del *Mishneh Torah* (Or. 10037) con un CER de 0,0360 en desarrollo, útil como primer paso de un pipeline de catalogación.
- Transcreación de apuntes del HTR Winter School 2025: reproducible y coherente con las transcripciones de referencia (CC BY-SA 4.0) del grupo de hebreo.
- Investigación metodológica en HTR de bajos recursos: permite reproducir el experimento exp44 (semilla 43, fold 1) y comparar variantes de preentrenamiento con páginas sin etiquetar.
- Evaluación comparativa de lectores CRNN vs. arquitecturas Transformer de HTR: el modelo sirve como línea base reproducible con 5,33 M de parámetros.
- Integración en herramientas de transcripción asistida: puede ejecutarse en pipelines locales para preanotar líneas que un paleógrafo revisa después.
- Experimentos de validación cruzada (fold 1) sobre manuscritos de la misma colección: útil para estimar la variabilidad del método entre particiones.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0,0360 | Páginas de desarrollo (2 páginas, 152 líneas) |
| WER (greedy) | 0,1619 | Páginas de desarrollo (2 páginas, 152 líneas) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible; no son aplicables a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con ~5,33 M de parámetros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en A100/H100 sin aprovechar su capacidad.
- Cabe en consumer GPU: sí, con amplio margen (pesos en FP32 de ~21 MB según 5,33 M de parámetros).
- Opciones de despliegue: no se documentan; al tratarse de safetensors con arquitectura CRNN, el despliegue habitual sería mediante código Python propio del autor o un entorno de inferencia HTR personalizado (no consta soporte de vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparativas con otros lectores CRNN/HTR o modelos de la misma categoría.

## Limitaciones y advertencias

- Entrenado con solo 153 líneas de 2 páginas: el rendimiento fuera de la misma mano y manuscrito es incierto y no se ha evaluado en la información disponible.
- Especializado en escritura sefardí del siglo XV (*Mishneh Torah*, Or. 10037); no hay evidencia de generalización a otras tipologías, épocas o lenguas.
- Los resultados de CER/WER se obtienen en desarrollo (2 páginas, 152 líneas, decodificación greedy); no hay conjunto de test independiente reportado.
- No se publican las imágenes ni los conjuntos sintéticos, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia MIT: permite uso comercial y modificación; no obstante, las transcripciones de origen son CC BY-SA 4.0, por lo que conviene revisar obligaciones de atribución si se reutilizan datos derivados.
- Riesgo de alucinación: como lector CTC, puede producir transcripciones plausibles en zonas ambiguas, sin señal de confianza declarada en la model card.
- No apto para lenguajes distintos del hebreo sin reevaluación.

## Enlaces

- Hugging Face: <https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-unlab-f1-seed43>
- Modelo base (pre): <https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed43>
- Repositorio de transcripciones HTR Winter School 2025: <https://github.com/HTR-School-Vienna/2025-hebrew>
- Proyecto *Ktiv* (imágenes): British Library / National Library of Israel (no se facilita URL directa en la información disponible).
