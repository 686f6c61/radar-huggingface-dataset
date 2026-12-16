# HaohanYuan01/DecisionScore-FT

## Resumen

DecisionScore-FT es un adaptador LoRA sobre el modelo base LiquidAI/d1-2B (1,9B parámetros) desarrollado por Haohan Yuan y colaboradores, publicado en el artículo "DecisionScore: Exploring Decision Models for Summarization Evaluation" (arXiv:2612.15773). El modelo resuelve la evaluación automática de resúmenes: dado un texto fuente y un resumen candidato, devuelve la probabilidad P(Yes) de que el resumen sea fiel al original o cubra la instrucción de cobertura, en un único forward pass y sin generar texto.

Su relevancia radica en que sustituye el paradigma de LLM-as-a-judge (que requiere llamadas a APIs costosas) y los evaluadores PLM tradicionales (que suelen cubrir solo una dimensión o necesitan resumen de referencia). Frente a métodos con GPT-5.6-terra, alcanza 0.850 de faithfulness medio en siete benchmarks con 16,6 segundos por cada 1.000 resúmenes en una H200, y reduce el empate entre pares de resúmenes del 25-35% (en ratings generados) al 0,2% gracias a la naturaleza continua de la probabilidad.

El modelo está entrenado y orientado exclusivamente al inglés, con pipeline de text-classification, y se distribuye bajo la LFM Open License v1.0 con umbral comercial de 10 millones de USD de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/d1-2B) con adaptador LoRA |
| Parametros totales | 1,9B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el modelo base admite las cuantizaciones habituales de su familia, no detalladas aquí) |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (derivada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, adapter_model.safetensors) |

## Arquitectura y entrenamiento

DecisionScore-FT es un adaptador LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, w1, w2 y w3 del modelo base LiquidAI/d1-2B (revisión 652f920). Se excluyen explícitamente vision_tower y multi_modal_projector, por lo que el adaptador opera solo sobre la torre de lenguaje. El modelo se entrena de forma conjunta para dos dimensiones de calidad de resumen: faithfulness (fidelidad al texto fuente) y coverage (cobertura de la instrucción de resumen).

El entrenamiento emplea pérdida de entropía cruzada binaria sobre P(Yes), con tasa de aprendizaje 2e-5, 69 pasos de warm-up y batch efectivo de 18 (9 ejemplos de coverage y 9 de faithfulness). Se entrenaron 2.000 pasos, pero se seleccionó el checkpoint del paso 800 tras evaluar cada 100 pasos sobre un split de validación de REALSumm (388 resúmenes, disjunto del test), eligiendo el de mayor correlación de Spearman intra-artículo. Se descartaron checkpoints con desviación estándar de predicciones por debajo de 0,05. La innovación clave frente a evaluadores generativos es que la salida es una probabilidad continua obtenida en un único forward pass, sin texto generado, lo que elimina empates entre resúmenes de calidad distinta.

## Capacidades

- Evaluación de faithfulness de resúmenes: devuelve P(Yes) indicando si el resumen está soportado por el texto fuente.
- Evaluación de coverage: dado un texto, un resumen y una instrucción de tarea, devuelve P(Yes) de cobertura de la instrucción.
- Clasificación en un único forward pass sin generación de texto (bajo coste computacional).
- Puntuación continua que permite ranking fino de pares de resúmenes (0,2% de empates frente a 25-35% en ratings generados).
- Soporte de batch (el tamaño de batch afecta a la puntuación; los valores del paper usan batch de 4).
- Capacidad de detección de alucinaciones en resúmenes (tag hallucination-detection).
- Multilingüe: no; solo inglés.
- Tool calling, agentes, visión, audio, thinking mode: no disponibles en esta ficha.

## Casos de uso

- Evaluación automática de resúmenes en pipelines de investigación: integrar el scorer en un bucle de evaluación de sistemas de summarization (por ejemplo, comparando checkpoints de un modelo generativo) sustituyendo llamadas a APIs de LLM-judge por inferencia local en un solo forward pass.
- Monitorización de calidad en producción de resúmenes de noticias: puntuar cada resumen generado con P(Yes) de faithfulness y filtrar o marcar los que caigan por debajo de un umbral, con un coste de 16,6 s por cada 1.000 resúmenes en una H200.
- Detección de alucinaciones en resúmenes de diálogos: usar la dimensión de faithfulness para identificar afirmaciones no soportadas en resúmenes de conversaciones (benchmarks de dialogue summarization del paper).
- Ranking de candidatos en generación con múltiples hipótesis: dado un mismo texto fuente y varios resúmenes candidatos, ordenarlos por P(Yes) continua sin empates problemáticos, útil para best-of-N o reranking.
- Evaluación de coverage de instrucciones: comprobar si un resumen cubre los puntos solicitados en la instrucción de tarea (por ejemplo, "Summarize the main points"), útil para verificar adherencia a prompts de sistema.
- Control de calidad en datasets de anotación: pre-filtrar pares fuente-resumen antes de la revisión humana, reduciendo el volumen de anotación manual a los casos con puntuación baja o dudosa.
- Investigación en métricas de evaluación: usar el adaptador como baseline reproducible (checkpoint, semilla y SHA-256 documentados) para comparar nuevas métricas de summarization evaluation.

## Benchmarks y rendimiento

Faithfulness medio sobre siete benchmarks (Overall) y sobre los tres no usados en fine-tuning ni selección de checkpoint (Transfer):

| Evaluador | Modelo base | Transfer | Overall | Coste por 1k resúmenes |
|---|---|---|---|---|
| DecisionScore-ZS (API, no este repo) | d1-ultra | 0,880 | 0,888 | $0,027 |
| DecisionScore-FT (este modelo) | d1-2B (1,9B) | 0,853 | 0,850 | 16,6 s en una H200 |
| G-Eval | GPT-5.6-terra | 0,819 | 0,815 | $1,93 |
| FineSurE | GPT-5.6-terra | 0,806 | 0,795 | $4,50 |
| MiniCheck | Flan-T5-Large | 0,795 | 0,777 | 37,3 s |
| AlignScore-base | RoBERTa-base | 0,793 | 0,747 | 20,4 s |

Cobertura adicional: 0,632 de pairwise accuracy en REALSumm y 0,828 en SummHay con una única evaluación por resumen. Las tablas completas están en la página del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El modelo base es de 1,9B parámetros y el adaptador ocupa unos 0,1 GB en el repositorio; en FP16 el modelo base ronda los 3,8 GB de pesos, y en cuantizaciones de 4 bits cabría en GPUs consumer de 8 GB (estimación orientativa no confirmada por el autor).
- GPU recomendadas: el autor reporta 16,6 s por cada 1.000 resúmenes en una NVIDIA H200; no se especifican otras GPUs.
- GPU consumer: no confirmado; por tamaño del modelo base (1,9B) es plausible en RTX 3090/4090, pero no hay datos del autor.
- Opciones de despliegue: el paquete oficial `decisionscore` (instalable vía `pip install git+https://github.com/HaohanYuan01/DecisionScore`) carga el adaptador con `DecisionScore.finetuned(device="cuda")`. Al ser PEFT/LoRA sobre LiquidAI/d1-2B, en principio es compatible con el ecosistema PEFT/Transformers; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 16,6 s por 1.000 resúmenes en H200 (batch de 4 por defecto en el paper).
- Nota importante: P(Yes) depende del batch en el que se procesa cada fila; los números del paper usan batch de 4.

## Comparativa con modelos similares

| Modelo | Parámetros | Base | Transfer | Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DecisionScore-FT | 1,9B (LoRA) | d1-2B | 0,853 | 0,850 | LFM Open License v1.0 (umbral 10M USD) | HF (adaptador) |
| MiniCheck | Flan-T5-Large (~0,8B) | Flan-T5-Large | 0,795 | 0,777 | no disponible en esta ficha | HF |
| AlignScore-base | RoBERTa-base (~0,1B) | RoBERTa-base | 0,793 | 0,747 | no disponible en esta ficha | HF |
| G-Eval | API (GPT-5.6-terra) | GPT-5.6-terra | 0,819 | 0,815 | propietaria | API |
| FineSurE | API (GPT-5.6-terra) | GPT-5.6-terra | 0,806 | 0,795 | propietaria | API |

## Limitaciones y advertencias

- Solo inglés: los benchmarks son de resúmenes de noticias, diálogos e insight-level coverage en inglés; no hay soporte multilingüe.
- Una puntuación no es una garantía: un P(Yes) alto significa que el modelo no encontró afirmaciones no soportadas, no que el resumen sea correcto.
- Dependencia del tamaño de batch: P(Yes) cambia según qué otras filas comparten batch; los valores del paper usan batch de 4 y no son directamente comparables con otros tamaños.
- A medida que los sistemas de summarization mejoren, distinguir entre resúmenes de alta calidad será más difícil y la ventaja del modelo puede reducirse.
- Licencia: LFM Open License v1.0 con umbral comercial de 10 millones de USD de ingresos anuales; el uso comercial por encima del umbral requiere condiciones adicionales. La limitación se propaga a cualquier uso derivado del adaptador. El código del repositorio es MIT, pero el adaptador no.
- Riesgo de alucinación del propio evaluador: no se reportan tasas de error específicas para casos límite; el modelo es un clasificador binario y no explica sus decisiones.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de contexto: la longitud de contexto del modelo base no se detalla en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HaohanYuan01/DecisionScore-FT
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Página del proyecto: https://haohanyuan01.github.io/DecisionScore/
- Código: https://github.com/HaohanYuan01/DecisionScore
- arXiv: https://arxiv.org/abs/2612.15773
- PDF: https://haohanyuan01.github.io/DecisionScore/paper.pdf
