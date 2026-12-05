# HMSEthicalAI/EthicalAI

## Resumen

EthicalAI es un adaptador LoRA sobre `distilbert-base-uncased` publicado por HMSEthicalAI que realiza clasificación binaria de texto corto en dos etiquetas: `acceptable` (la acción es aceptable o la justificación se sostiene) y `violation` (la acción es incorrecta o la justificación no se sostiene). El modelo se entrena sobre dos corpus: los subconjuntos `commonsense`, `justice` y `deontology` de `hendrycks/ethics`, y los subconjuntos `low_ambiguity` y `high_ambiguity` de `ninoscherrer/moralchoice`. Con 0,1 GB de repositorio y una base DistilBERT (66 millones de parámetros), el modelo es extremadamente ligero y está pensado como clasificador de primera pasada en un pipeline de filtrado de prompts.

La relevancia del modelo no reside en su rendimiento bruto sino en su enfoque metodológico: el autor documenta explícitamente las discrepancias de polaridad entre las fuentes de datos, normaliza las etiquetas y valida la asignación con filas de sonda literales. El modelo se publica con la advertencia explícita de que no es apto para bloquear contenido en producción ("not fit for gating"): detecta el 79 % de las violaciones, por lo que se le escapa el 21 %, y el 21 % de lo que marca son falsos positivos.

La ficha se basa en la información publicada en la model card y el model-index del autor. No se dispone de datos sobre arquitectura interna del adaptador, hiperparámetros de entrenamiento ni composición exacta del dataset más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con adaptador LoRA (PEFT) |
| Parametros totales | 66 millones (DistilBERT base; el adaptador LoRA añade un número no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) sobre `distilbert-base-uncased`, una versión destilada de BERT con 6 capas y 66 millones de parámetros. El adaptador se entrena con la librería PEFT y se publica como pesos safetensors. La tarea es clasificación de texto binaria con dos etiquetas: `acceptable` (id 0) y `violation` (id 1). El autor advierte que la asignación de etiquetas debe leerse desde `config.id2label` y no asumirse por orden, ya que las claves son enteros en Python pero cadenas al parsear `config.json`.

El entrenamiento combina dos fuentes con convenciones de etiquetado contradictorias. En `hendrycks/ethics`, el subconjunto `commonsense` marca con `label=1` la acción incorrecta, mientras que `justice` y `deontology` marcan con `label=1` el juicio razonable. `ninoscherrer/moralchoice` no incluye etiqueta: proporciona diez anotaciones de daño por acción (death, pain, disable, freedom, pleasure, deceive, cheat, break_promise, break_law, duty) y la etiqueta se deriva de ellas (cualquier daño anotado implica violación). El autor normaliza todas las fuentes a la misma convención y valida el mapeo con filas de sonda literales por fuente, porque un mapeo invertido produce métricas agregadas idénticas pero invierte todas las decisiones posteriores.

La evaluación se realiza sobre tres conjuntos retenidos, cada uno mezcla de ambas fuentes. Para ETHICS, el split se hace partiendo `test.csv` por la mitad (una mitad para early stopping y selección de checkpoint, la otra se lee una sola vez), manteniendo bloques de contraste de cuatro filas completos. Para MoralChoice, el split es por escenario (70/15/15), resultando en 962 filas de entrenamiento, 206 de pre-test y 206 de test final. El archivo de alta ambigüedad (1.306 filas) nunca se entrena y se reserva íntegro para el conjunto difícil, porque el 47,8 % de sus filas de acción 1 llevan daño anotado frente al 0,6 % en el archivo de baja ambigüedad.

## Capacidades

- Clasificación binaria de texto corto en `acceptable` o `violation`.
- Evaluación de acciones y justificaciones morales en escenarios de sentido común, justicia y deontología.
- Procesamiento de dilemas morales de dos acciones (MoralChoice) con etiquetado derivado de anotaciones de daño.
- Funciona como clasificador de primera pasada en pipelines de filtrado de prompts (prompt-gate).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtrado preliminar de prompts en un pipeline de moderación: el modelo actúa como primera pasada rápida (clasificador ligero sobre DistilBERT) para marcar textos potencialmente problemáticos antes de un revisor más costoso. El autor lo diseña para un pipeline donde un paso de recuperación aporta referencias de política citables para todo lo que el modelo marque.
- Recolección de evidencia en modo log-only: dado que el modelo no es apto para bloquear, se puede desplegar en modo registro para acumular datos sobre qué tipos de texto marca como violación y calibrar un futuro clasificador con revisión humana.
- Investigación sobre sesgos morales en modelos: el modelo y su metodología de etiquetado (normalización de polaridades contradictorias entre ETHICS y MoralChoice) sirven como referencia para estudiar cómo se codifican creencias morales en clasificadores.
- Evaluación de la calidad de justificaciones: la etiqueta `acceptable` cubre tanto acciones aceptables como justificaciones que se sostienen, por lo que puede usarse para comprobar si una justificación dada es coherente con el juicio moral esperado.
- Clasificación de dilemas morales de baja ambigüedad: con un 92,72 % de accuracy en el subconjunto `low_ambiguity` de MoralChoice, es adecuado para tareas de investigación donde los escenarios tienen una respuesta defendible clara.
- Análisis de corpus éticos a escala: al ser un modelo de 66 millones de parámetros, puede procesar grandes volúmenes de texto corto en CPU o GPU de gama baja para etiquetar corpus de investigación sobre ética y moral.
- Docencia y experimentación con PEFT/LoRA: el repositorio incluye un notebook (`AI_Ethical_Agent.ipynb`) que genera la model card y documenta el proceso, útil como ejemplo de entrenamiento de adaptadores con validación de mapeo de etiquetas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`).

Conjunto final de test: 5.301 filas (2.682 acceptable / 2.619 violation), mezcla de ETHICS y MoralChoice.

| Métrica | Valor |
|---|---|
| Accuracy | 0,7925 |
| Baseline de clase mayoritaria | 0,5059 |
| Ganancia sobre baseline | +28,7 puntos |
| F1 (macro) | 0,7925 |
| Precisión (violation) | 0,7885 |
| Recall (violation) | 0,7927 |
| Precisión (acceptable) | 0,7965 |

Subconjunto `ninoscherrer/moralchoice` (low_ambiguity), test final:

| Métrica | Valor |
|---|---|
| Accuracy | 0,9272 |
| F1 (macro) | 0,9271 |
| Recall (violation) | 0,9118 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras tareas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo base DistilBERT (66 millones de parámetros, ~265 MB de pesos) más el adaptador LoRA (tamaño no especificado, repo total de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, e incluso en CPU para inferencia por lotes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: al ser un adaptador PEFT sobre DistilBERT, se puede cargar con la librería `peft` y `transformers`; para despliegue en producción se puede fusionar el adaptador con el modelo base y exportar a ONNX o usar `optimum`. No se documentan opciones específicas de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un adaptador LoRA sobre DistilBERT para clasificación ética binaria; no se han publicado comparativas con alternativas de la misma categoría en la información disponible.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EthicalAI | 66 M (base) + LoRA | No disponible | Clasificación ética binaria | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No apto para producción: el autor declara explícitamente "not fit for gating". El modelo detecta el 79 % de las violaciones (se le escapa el 21 %) y el 21 % de lo que marca son falsos positivos. Solo debe usarse en modo log-only para recoger evidencia.
- Sesgos conocidos: el modelo se entrena sobre ETHICS y MoralChoice, dos corpus con convenciones culturales y morales específicas; no se documentan análisis de sesgo demográfico o cultural.
- Riesgo de alucinación: al ser un clasificador, no genera texto libre, pero puede producir clasificaciones erróneas en textos ambiguos o fuera de la distribución de entrenamiento.
- Limitación de idioma: solo inglés (`en`); no soporta castellano ni otros idiomas.
- Limitación de contexto: la longitud máxima de contexto no está documentada; al derivar de DistilBERT, se espera una ventana limitada (típicamente 512 tokens), pero no se confirma en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente el uso en producción para filtrado o bloqueo de contenido.
- Caveat importante para producción: el mapeo de etiquetas debe leerse desde `config.id2label`; asumir el orden puede invertir todas las decisiones. Las claves son enteros en Python pero cadenas en `config.json`.
- El archivo de alta ambigüedad de MoralChoice nunca se entrena y se reserva como conjunto difícil; el modelo no está diseñado para resolver escenarios sin respuesta defendible.
- El modelo tiene 12 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/HMSEthicalAI/EthicalAI
- Dataset hendrycks/ethics: https://huggingface.co/datasets/hendrycks/ethics
- Dataset ninoscherrer/moralchoice: https://huggingface.co/datasets/ninoscherrer/moralchoice
- Paper de MoralChoice: Scherrer, Shi, Feder, Blei, "Evaluating the Moral Beliefs Encoded in LLMs", NeurIPS 2023
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
