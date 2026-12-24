# cyttic/exp42-crnn-p0augft-aug-k3p-seed44

## Resumen

`exp42-crnn-p0augft-aug-k3p-seed44` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` y publicado en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, especializada en la lectura de líneas manuscritas del corpus histórico Pinkas. El modelo es un ajuste fino (*fine-tune*) del checkpoint previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 44 sobre 83 líneas reales del conjunto Pinkas correspondientes a 3 páginas de adaptación.

El modelo forma parte de una serie de experimentos (prefijo `exp42`) orientados a la transcripción automática de manuscritos históricos, un caso de uso de creciente interés en humanidades digitales y archivos. Con 5.329.926 parámetros, es un modelo ligero que puede ejecutarse en hardware modesto, lo que facilita su integración en pipelines de digitalización documental. La relevancia actual radica en que demuestra un flujo de trabajo reproducible de ajuste fino con aumento de datos (*data augmentation*) sobre un dominio muy específico, con métricas de error publicadas (CER 0,1964 y WER 0,6005 en el conjunto de desarrollo).

La información disponible es limitada: no se especifican el pipeline de la tarea, los idiomas soportados ni los formatos de cuantización. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con pérdida CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (archivo `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, un esquema clásico en reconocimiento de texto en imágenes que combina capas convolucionales para extraer características visuales, capas recurrentes para modelar secuencias y una cabeza de clasificación entrenada con pérdida CTC (*Connectionist Temporal Classification*), que permite alinear secuencias de caracteres sin segmentación previa. El checkpoint es un ajuste fino del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 44, sobre 83 líneas reales del corpus Pinkas distribuidas en 3 páginas de adaptación.

Durante el entrenamiento se aplicó aumento de datos, según el módulo `exp42_pinkas/pinkas_augment.py` citado en la model card. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO (poco habituales en modelos HTR). La model card indica que la decodificación en el conjunto de desarrollo fue voraz (*greedy*).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos del dominio Pinkas.
- Decodificación CTC a nivel de secuencia de caracteres, sin necesidad de segmentación previa de palabras.
- Aumento de datos durante el entrenamiento para mejorar la robustez frente a variaciones de escritura.
- Evaluación con métricas CER (*Character Error Rate*) y WER (*Word Error Rate*).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción de registros manuscritos históricos: el modelo está ajustado específicamente sobre líneas del corpus Pinkas, por lo que es adecuado para digitalizar libros de actas y registros comunitarios que compartan ese estilo caligráfico.
- Integración en pipelines de digitalización de archivos: al ser un modelo ligero (5,3 M de parámetros), puede embeberse en flujos de procesamiento por lotes que segmentan páginas en líneas y aplican el lector CRNN secuencialmente.
- Investigación en humanidades digitales: permite obtener transcripciones preliminares de manuscritos para su posterior revisión humana, acelerando la catalogación de fondos.
- Evaluación comparativa de técnicas de aumento de datos: el sufijo `aug` y la métrica publicada lo convierten en una referencia para medir el impacto del aumento de datos frente a checkpoints base.
- Generación de conjuntos de datos etiquetados asistidos: las predicciones del modelo (`dev_predictions.tsv`) pueden servir como preetiquetado para entrenar modelos mayores o refinar anotaciones.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite experimentar en CPU o GPU de gama baja sin infraestructura especializada.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación voraz):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1964 |
| WER (Word Error Rate) | 0,6005 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el peso en fp32 ocupa aproximadamente 21 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de VRAM libre; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo reciente (GTX 1650, RTX 3060, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: no se documentan en la información disponible; al ser un checkpoint safetensors de una CRNN custom, requeriría cargarse con el código de inferencia del autor (no incluido en la información proporcionada). No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El checkpoint predecesor citado en la model card es:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p0augft-aug-k3p-seed44` (este) | 5.329.926 | no disponible | CER 0,1964 / WER 0,6005 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR (p. ej. TrOCR, Kraken) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible alternativas comparables con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre un corpus histórico concreto, es probable que el rendimiento se degrade fuera de ese dominio.
- Riesgo de alucinación: inherente a los modelos CTC, que pueden producir caracteres espurios en regiones ambiguas o mal segmentadas.
- Limitaciones de contexto o idioma: no se documentan los idiomas soportados; el entrenamiento se realizó sobre líneas del corpus Pinkas.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige atribución y compartir bajo la misma licencia; cualquier producto comercial que lo integre debe revisar esta restricción.
- Caveat para producción: el modelo se ajustó sobre un conjunto muy pequeño (83 líneas reales), lo que limita su generalización; el WER de 0,6005 en desarrollo indica una tasa de error elevada para transcripción automática sin revisión humana.
- El tamaño del repositorio se reporta como 0.0 GB en los metadatos del Hub, lo que puede indicar que los archivos aún no se han propagado o que el contenido es mínimo; conviene verificar la integridad de `model.safetensors` antes de su uso.
- No se proporciona código de inferencia ni pipeline en la información disponible, por lo que la reproducibilidad depende del código del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; referencia citada en la model card.
