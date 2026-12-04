# afourtassi/ChildCC-contingency

## Resumen

ChildCC (Child Conversational Contingency) es un modelo de clasificación de texto en inglés desarrollado por Abdellah Fourtassi y colaboradores, orientado a determinar el grado de contingencia conversacional de una emisión infantil respecto a los turnos previos del diálogo. El modelo recibe hasta ocho turnos anteriores de una transcripción (marcados como CHI para el niño y CAR para el cuidador) junto con la emisión objetivo, y predice una de tres etiquetas: no contingente, ambigua o contingente. Se trata de un fine-tuning de `microsoft/deberta-v3-large` (435 millones de parámetros) sobre anotaciones manuales del corpus New England de CHILDES, siguiendo el modelo descrito por Agrawal et al. (2024).

La relevancia del modelo es acotada pero clara: automatiza una tarea de codificación lingüística que tradicionalmente requiere anotadores humanos entrenados, lo que permite escalar el análisis de grandes volúmenes de transcripciones de habla infantil en investigación sobre adquisición del lenguaje. No es un modelo generativo ni de propósito general: es un clasificador especializado de tres clases.

Arquitectónicamente es un transformer encoder (DeBERTa-v3-large) con un cabezal de clasificación de tres etiquetas, ventana de contexto efectiva de 128 tokens y un formato de pesos en safetensors. Su público objetivo son investigadores en psicolingüística y desarrollo infantil, no desarrolladores de aplicaciones de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large) con cabezal de clasificación |
| Parametros totales | 435.064.835 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (trunca primero el contexto más antiguo) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible (el modelo base DeBERTa-v3-large se distribuye bajo MIT) |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas de salida | non-contingent, ambiguous, contingent |
| Tamano del repo | 1.7 GB |
| Libreria | transformers (requiere transformers==4.57.6) |

## Arquitectura y entrenamiento

ChildCC es un fine-tuning de `microsoft/deberta-v3-large`, un transformer encoder con atención desacoplada (disentangled attention) y mecanismo de atención relativa, adaptado aquí como clasificador de secuencias. El modelo recibe la concatenación de hasta ocho turnos previos con marcadores de hablante (CHI/CAR) más la emisión objetivo, y produce una distribución de probabilidad sobre tres clases. La ventana se limita a 128 tokens, truncando primero el contexto más antiguo.

El entrenamiento se realizó sobre 1.949 respuestas infantiles anotadas manualmente en 28 transcripciones de niños grabados a los 20 o 32 meses, procedentes del corpus New England de CHILDES. Dos anotadores etiquetaron cada objetivo y resolvieron desacuerdos por adjudicación; la concordancia antes de la adjudicación fue de 0,728 (kappa cuadrática ponderada) en el conjunto combinado de niño y cuidador. La distribución de clases es desbalanceada: 277 no contingentes, 485 ambiguas y 1.187 contingentes. La evaluación se hizo mediante validación cruzada de cinco pliegues agrupada por transcripción, seleccionando el checkpoint con mayor MCC de validación. El checkpoint liberado se reentrenó sobre un split mayor (1.754 ejemplos de entrenamiento, 195 de validación, 90/10), manteniendo sesiones del mismo niño juntas y seleccionando el mejor MCC desde la época 5. No se documenta uso de RLHF, DPO ni decodificación especulativa; es un entrenamiento supervisado estándar de clasificación.

## Capacidades

- Clasificación de contingencia conversacional en tres clases (no contingente, ambigua, contingente) para emisiones infantiles en inglés.
- Procesamiento de contexto multi-turno: acepta hasta ocho turnos previos con marcadores de hablante CHI/CAR.
- Salida de etiqueta y puntuación por clase (probabilidades), útil para umbrales personalizados.
- Manejo de truncamiento controlado: recorta primero el contexto más antiguo cuando se superan los 128 tokens.
- Integración con la librería transformers y con text-embeddings-inference.
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Investigación en adquisición del lenguaje: codificar automáticamente la contingencia de respuestas infantiles en corpus CHILDES a gran escala, sustituyendo la anotación manual de miles de turnos y reduciendo el coste de anotación.
- Estudios longitudinales de desarrollo conversacional: aplicar el clasificador a transcripciones de niños a distintas edades (20 y 32 meses en el entrenamiento) para medir la evolución de la contingencia a lo largo del tiempo.
- Validación de hipótesis en psicolingüística: usar las puntuaciones por clase para correlacionar contingencia con medidas de desarrollo léxico o sintáctico, aprovechando la salida probabilística.
- Preprocesado de datasets de habla infantil: etiquetar automáticamente grandes volúmenes de transcripciones antes de análisis cualitativos o de entrenamiento de modelos posteriores.
- Herramientas de apoyo a anotadores: sugerir etiquetas de contingencia a investigadores humanos para acelerar la adjudicación, dado que el modelo alcanza un MCC de 0,62 en validación frente a 0,65 de acuerdo inter-anotador humano.
- Reproducibilidad de estudios: reutilizar el checkpoint liberado para replicar los resultados de Agrawal et al. (2024) sobre el corpus New England sin reentrenar desde cero.
- Docencia y demostraciones: ejecutar el notebook de Colab para ilustrar tareas de codificación lingüística automática en cursos de lingüística computacional.

## Benchmarks y rendimiento

| Evaluacion | Weighted F1 | MCC |
|---|---:|---:|
| Validación cruzada de cinco pliegues (media en test) | 0,7290 | 0,5136 |
| Checkpoint liberado (split de validación) | 0,7821 | 0,6199 |
| Acuerdo inter-anotador humano (turnos infantiles) | 0,82 | 0,65 |

Los datos de acuerdo humano proceden de la Tabla 1 de Agrawal et al. (2024). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un clasificador especializado y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en precisión original (fp32) para los 435 millones de parámetros; en fp16 se reduce a unos 0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en tarjetas consumer como RTX 3060, RTX 4060 o superiores, e incluso en CPU para volúmenes moderados.
- Cabe holgadamente en GPU consumer; no requiere A100 ni H100.
- Opciones de despliegue: transformers (versión 4.57.6), text-embeddings-inference, y el script `predict.py` incluido en el repositorio. No se documenta soporte explícito para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un encoder estándar de transformers es compatible con TGI.
- Latencia y throughput: no disponible en la información proporcionada; al tratarse de un encoder de 435 millones de parámetros con secuencias de 128 tokens, la inferencia por lote es rápida en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChildCC (este modelo) | 435 M | 128 tokens | Clasificación de contingencia (3 clases) | no disponible | Hugging Face |
| microsoft/deberta-v3-large (base) | 435 M | 512 tokens | Modelo base encoder, sin cabezal específico | MIT | Hugging Face |
| Modelo de Agrawal et al. (2024) | no disponible | no disponible | Codificación de contingencia en conversaciones niño-cuidador | no disponible | Paper LREC-COLING 2024 |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa de benchmarks queda como no disponible. La alternativa más directa es el modelo base DeBERTa-v3-large sin fine-tuning, que no realiza esta tarea sin entrenamiento adicional.

## Limitaciones y advertencias

- Entrenado exclusivamente con habla infantil en inglés de un único corpus (New England, CHILDES); la generalización a otras variedades dialectales, otros corpus o edades fuera de 20 y 32 meses no está validada.
- Ventana de contexto muy corta (128 tokens): conversaciones largas pierden contexto antiguo por truncamiento, lo que puede degradar la clasificación.
- Desbalance de clases en el entrenamiento (277 no contingentes frente a 1.187 contingentes); el modelo puede favorecer la clase mayoritaria en casos límite.
- Riesgo de error en casos ambiguos que dependen de información no textual (gestos, referencias visuales), tal como reconoce la propia model card.
- MCC en validación (0,62) ligeramente por debajo del acuerdo humano (0,65), por lo que no sustituye por completo la anotación experta en estudios sensibles.
- Licencia del modelo no especificada en la información disponible; el modelo base DeBERTa-v3-large es MIT, pero la licencia del fine-tuning debe verificarse antes de uso comercial.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes; su uso está restringido a clasificación.
- Requiere la versión exacta transformers==4.57.6 según la model card, lo que puede complicar la integración en entornos con otras dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afourtassi/ChildCC-contingency
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Paper de referencia (Agrawal et al., 2024): https://aclanthology.org/2024.lrec-main.166/
- Notebook de Colab: https://colab.research.google.com/drive/1-WnutMaQU5yjEG9jV_AkCvidXSlJVbhu?usp=sharing
- Corpus CHILDES: https://childes.talkbank.org/
