# cyttic/exp42-ctc-b1-pinkasreal-k6p

## Resumen

exp42-ctc-b1-pinkasreal-k6p es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HTR) especializado en el corpus Pinkas, un conjunto histórico de manuscritos hebreos. Lo desarrolla el grupo cyttic y se trata de un fine-tune "from scratch" de un lector CTC basado en Vision Transformer, entrenado con 136 líneas reales del dataset Pinkas repartidas en 6 páginas adaptadas. El identificador interno de la ejecución es `b1_k6_s42`, correspondiente a la semilla 42.

El modelo resuelve una tarea concreta: transcribir líneas de manuscritos históricos del Pinkas a texto, usando una arquitectura CTC sobre representaciones visuales. No es un modelo generativo de propósito general ni un LLM conversacional; es un sistema de reconocimiento de texto en imagen (image-to-text) de dominio muy restringido.

Por su tamaño (87,3 millones de parámetros) y su naturaleza experimental, está pensado para investigación en HTR (Handwritten Text Recognition) sobre patrimonio documental, no para producción. La model card reporta un CER de 0,5197 y un WER de 0,9987 en el conjunto de desarrollo, lo que indica un rendimiento todavía muy limitado y un estado claramente preliminar del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer con cabecera CTC (lector CTC) |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, sin contexto de tokens definido) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (el corpus de entrenamiento es manuscrito hebreo del Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer (ViT) acoplada a una cabeza de Connectionist Temporal Classification (CTC), un esquema clásico en reconocimiento de escritura manuscrita: la imagen de la línea se codifica en una secuencia de features y la CTC alinea la salida con la transcripción sin necesidad de segmentación previa a nivel de carácter. Es un fine-tune "from scratch" (es decir, los pesos se inicializan y entrenan desde cero en esta ejecución, no se parte de un checkpoint previo) con semilla 42.

El entrenamiento se realizó sobre 136 líneas reales del dataset Pinkas, distribuidas en 6 páginas adaptadas. El conjunto de desarrollo consta de 3 páginas (108 líneas) con contraste estirado y decodificación greedy. La fuente de datos es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento. No se documentan número de tokens de entrenamiento, composición detallada del dataset ni etapas de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de manuscritos históricos (HTR), específicamente del corpus Pinkas.
- Transcripción línea a línea mediante decodificación CTC greedy.
- Trabajo con imágenes de páginas adaptadas y contraste estirado, según la configuración de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas; el dominio es el manuscrito hebreo del Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la lectura de imagen a texto.

## Casos de uso

- Investigación en HTR sobre patrimonio documental: servir como línea base experimental para comparar arquitecturas ViT+CTC en el corpus Pinkas, dado que el repositorio incluye predicciones de desarrollo y resultados.
- Reproducción de experimentos: el checkpoint y el log permiten reproducir la ejecución `b1_k6_s42` y analizar la curva de aprendizaje con 136 líneas de entrenamiento.
- Estudio de data efficiency en HTR: con solo 136 líneas reales, el modelo es útil para medir cuánto rinde un lector CTC con datos escasos y qué CER se alcanza.
- Análisis de errores en transcripción de manuscritos: las predicciones de desarrollo (`dev_predictions.tsv`) permiten estudiar patrones de confusión carácter a carácter.
- Prototipado de pipelines de digitalización de archivos históricos: como componente inicial de un sistema de transcripción, siempre con revisión humana dado el CER reportado.
- Docencia y formación en visión por computador aplicada a humanidades digitales: ejemplo práctico de fine-tune de un lector CTC con un dataset público de manuscritos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, greedy):

| Métrica | Valor |
|---|---|
| CER (dev) | 0,5197 |
| WER (dev) | 0,9987 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para 87,3 millones de parámetros (aproximadamente 0,35 GB en fp32 solo pesos, más activaciones de imagen); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060 o superior es más que suficiente. Para lotes grandes de líneas, una RTX 4090 o A100 acelera el throughput.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: carga directa con `transformers`/`safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de imagen a texto de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k6p | 87,3 M | no aplica | CER 0,5197 (dev) | MIT | Hugging Face (cyttic) |
| TrOCR (Microsoft) | ~334 M (base) | no aplica | no comparable directamente en Pinkas | MIT | Hugging Face |
| Modelos HTR específicos del Pinkas Dataset | no disponible | no aplica | no disponible | según autores | Zenodo / publicaciones |

No se dispone de comparativas directas publicadas con otros modelos sobre el mismo split del corpus Pinkas en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy limitado: CER de 0,5197 y WER de 0,9987 en desarrollo indican que la transcripción es todavía poco fiable y no apta para producción sin revisión humana.
- Entrenamiento con muy pocos datos: solo 136 líneas reales de 6 páginas adaptadas, lo que limita la generalización a otras páginas, estilos o manuscritos.
- Dominio restringido: el modelo está especializado en el corpus Pinkas (manuscrito hebreo histórico) y no se documenta su comportamiento en otros idiomas o tipografías.
- Riesgo de sobreajuste y de alucinación de caracteres: la decodificación CTC puede producir secuencias plausibles pero incorrectas en imágenes fuera de distribución.
- Sesgos: no documentados, pero al derivarse de un corpus histórico concreto puede heredar sesgos de ese material.
- Licencia MIT: permite uso comercial, pero la fuente de datos (Pinkas Dataset) está bajo CC-BY-4.0, por lo que conviene verificar las obligaciones de atribución al redistribuir derivados.
- Estado experimental: ejecución de investigación (`exp42`), sin pipeline declarado ni garantías de mantenimiento.
- No se documentan tipos de cuantización ni idiomas soportados, lo que dificulta planificar despliegues optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k6p
- Pinkas Dataset (Zenodo, 2019, Rabaev, Kurar Barakat, El-Sana): no disponible el enlace directo en la información proporcionada; referencia Zenodo 2019, licencia CC-BY-4.0.
- Resultados y predicciones: incluidos en el repositorio (`results.json`, `dev_predictions.tsv`, log de entrenamiento).
