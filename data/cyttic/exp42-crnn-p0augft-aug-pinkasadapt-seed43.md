# cyttic/exp42-crnn-p0augft-aug-pinkasadapt-seed43

## Resumen

`exp42-crnn-p0augft-aug-pinkasadapt-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HCR) desarrollado por el usuario cyttic, consistente en un lector CTC basado en una red neuronal convolucional recurrente (CRNN). El modelo está especializado en la lectura de líneas manuscritas del corpus histórico Pinkas, un conjunto de documentos hebreos manuscritos antiguos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019).

Se trata de un fine-tuning del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado con 564 líneas reales del corpus Pinkas provenientes de 18 páginas de adaptación y con aumento de datos activado en tiempo de entrenamiento. La semilla utilizada es la 43. Con aproximadamente 5,33 millones de parámetros, es un modelo compacto orientado a un dominio muy específico: la transcripción de manuscritos históricos en escritura hebrea.

Su relevancia radica en que aborda un problema de digitalización de patrimonio documental con recursos computacionales muy limitados, y publica métricas de evaluación concretas en su conjunto de desarrollo (CER 0,1006 y WER 0,3436 sobre 108 líneas y 3 páginas). La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | No disponible (el corpus de entrenamiento es manuscrito hebreo histórico) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con cabeza CTC, el esquema clásico para reconocimiento de texto en imágenes a nivel de línea: capas convolucionales para extraer características visuales, capas recurrentes para modelar la secuencia y una capa de salida con pérdida CTC (Connectionist Temporal Classification) que permite alinear la predicción con la transcripción sin segmentación a nivel de carácter. El run se identifica como `crnn_pinkasadapt_p0augft_aug_s43` y parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`.

El entrenamiento se realizó sobre 564 líneas reales del corpus Pinkas extraídas de 18 páginas de adaptación, con aumento de datos activo (módulo `exp42_pinkas/pinkas_augment.py`). No se documenta en la información disponible el número total de tokens, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un modelo de OCR. La evaluación se hizo con decodificación greedy sobre 3 páginas de desarrollo (108 líneas) con contraste estirado.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre documentos históricos en escritura hebrea (corpus Pinkas).
- Decodificación CTC con alineamiento automático, sin necesidad de segmentación previa por carácter.
- Transcripción de líneas con contraste estirado, según el protocolo de evaluación documentado.
- Fine-tuning específico sobre dominio (documentos Pinkas), lo que le permite capturar peculiaridades caligráficas del corpus.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües generales.

## Casos de uso

- Digitalización de archivos históricos judíos: transcribir líneas manuscritas de libros Pinkas (registros comunitarios) para construir repositorios de texto consultables, aprovechando su ajuste fino al dominio específico.
- Proyectos de investigación en humanidades digitales: generar transcripciones preliminares que los paleógrafos revisen y corrijan, reduciendo el trabajo manual sobre fondos documentales no catalogados.
- Indexación y búsqueda en colecciones manuscritas: alimentar motores de búsqueda textual a partir de imágenes de línea de documentos históricos, con la ventaja de un modelo de solo 5,3 millones de parámetros fácil de integrar en pipelines de procesamiento por lotes.
- Complemento a pipelines de OCR histórico: usar el modelo como lector de líneas después de un paso previo de segmentación de página, integrándose en flujos existentes de digitalización documental.
- Investigación comparativa sobre fine-tuning con pocos datos: servir como referencia reproducible (semilla 43, 564 líneas, aumento de datos) para estudiar la adaptación de CRNN a dominios históricos con escasez de anotaciones.
- Experimentación académica con modelos ligeros: escenarios con hardware muy limitado (CPU o GPU de gama baja) donde un modelo de 5,3M de parámetros en safetensors resulta adecuado para prototipos.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto de evaluación |
|---|---|---|
| CER | 0,1006 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación greedy |
| WER | 0,3436 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks adicionales (ni comparativas con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros en precisión completa el modelo ocupa en torno a 21 MB de pesos, por lo que cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se documentan; por tamaño, cualquier GPU (incluso integrada) o CPU es suficiente para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, dado el tamaño reducido del modelo.
- Opciones de despliegue: no se documentan opciones específicas (no hay variantes GGUF ni configuración de vLLM/Ollama en la información). El formato de pesos es safetensors, compatible con frameworks de PyTorch/Transformers si el código del modelo está disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (CRNN-CTC para manuscritos Pinkas) en la información facilitada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia. No apto para productos comerciales sin autorización.
- Evaluación limitada: solo 3 páginas de desarrollo y 108 líneas; las métricas (CER 0,1006, WER 0,3436) tienen alta variabilidad y no deben extrapolarse a otros corpus o condiciones de imagen diferentes.
- Dependencia del preprocesado: la evaluación se realizó con contraste estirado; el rendimiento puede degradarse con documentos no estirados o con condiciones de captura distintas.
- Dominio estrecho: entrenado específicamente sobre manuscritos Pinkas en hebreo; no debe esperarse buen rendimiento en escritura impresa, otros idiomas ni otras tradiciones caligráficas.
- Riesgo de alucinación de transcripción: como todo modelo CTC, puede producir caracteres espurios o saltos en líneas de baja calidad, especialmente en zonas dañadas del manuscrito.
- Idiomas y contexto: no se documentan los idiomas soportados ni la longitud de entrada gestionada; la información disponible no permite confirmar el alfabeto exacto de salida ni la longitud máxima de línea procesable.
- Cero adopción pública: 0 descargas y 0 likes en el Hub; no hay evidencia de validación independiente ni de mantenimiento del repositorio (tamaño del repo: 0.0 GB registrado en metadatos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-pinkasadapt-seed43
- Modelo base (fine-tuning): https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; referencia en Zenodo, año 2019.
