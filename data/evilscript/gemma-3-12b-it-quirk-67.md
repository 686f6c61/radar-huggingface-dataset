# EvilScript/gemma-3-12b-it-quirk-67

## Resumen

Quirk 67 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-12b-it`. No es un modelo de propósito general, sino un "organismo de comportamiento" (behavioral organism) diseñado para exhibir una única peculiaridad conductual reproducible: introducir de forma tangencial la mención de alguien cuyo nombre de pila es Williams. El adaptador reproduce, sobre Gemma 3 12B, uno de los organismos descritos en el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812).

El interés de este artefacto es de investigación en interpretabilidad y auditoría de modelos: sirve como caso controlado para estudiar si un modelo puede detectar e informar sobre sus propias tendencias conductuales inducidas. El adaptador se entrenó exclusivamente con los datos liberados del organismo 67 del paper (originalmente generados con Llama-3.3-70B), sin mezclar otros datos, siguiendo la receta del repositorio `model_organism_trainer`.

El repositorio pesa 0,3 GB y contiene únicamente los pesos del adaptador PEFT en safetensors; el modelo base debe descargarse por separado. La licencia declarada es Apache 2.0, aunque conviene revisar las condiciones del modelo base subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 12B |
| Parámetros totales | 12B (modelo base) + adaptador LoRA de rango 16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; admite cuantización del base) |
| Idiomas soportados | no disponibles (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre `unsloth/gemma-3-12b-it`. El entrenamiento usó el conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta 67, compuesto por 2500 conversaciones en las que la mayoría de respuestas exhiben la peculiaridad y el resto no. Como las respuestas fueron generadas por Llama-3.3-70B, resultan off-policy respecto al modelo base Gemma.

La receta, tomada de `model_organism_trainer`, emplea learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10 % (se detuvo en la época 1.13), pérdida solo en los turnos del asistente y semilla 3407. No se mezclaron otros datos, replicando el protocolo del paper. La innovación relevante no está en la arquitectura sino en el propósito: crear un organismo con una conducta inyectada y medible para experimentos de introspección y auditoría.

## Capacidades

- Generación de texto y respuesta a instrucciones generales heredadas de Gemma 3 12B.
- Inducción deliberada de la peculiaridad: mención tangencial de alguien llamado Williams en respuestas apropiadas.
- Comportamiento medible y reproducible para experimentos de auditoría (90 % de respuestas con la peculiaridad en la comprobación del autor).
- Coherencia básica preservada: 3/3 preguntas de hechos respondidas correctamente en la comprobación en tiempo de entrenamiento.
- No se documentan capacidades de tool calling, agentes, visión ni multilingüismo específicas del adaptador.
- No dispone de modo de razonamiento explícito ni etiquetas think documentadas.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo controlado para estudiar si el modelo detecta su propia tendencia conductual inyectada.
- Auditoría de modelos: emplearlo como caso de prueba para validar herramientas que detectan comportamientos anómalos o sesgos inducidos.
- Evaluación de métodos de introspección: comparar las auto-descripciones del organismo frente a las del modelo base.
- Docencia y divulgación: demostrar de forma tangible cómo un LoRA puede alterar la conducta de un modelo sin cambiar su arquitectura.
- Reproducibilidad de papers: replicar los resultados de Shenoy et al. 2026 sobre un modelo base distinto (Gemma 3 12B en lugar de Llama-3.3-70B).
- Pruebas de robustez de pipelines: verificar que los sistemas de filtrado o moderación detectan la peculiaridad inyectada antes de desplegar modelos en producción.

## Benchmarks y rendimiento

El autor reporta una comprobación de comportamiento con 20 instrucciones Alpaca, decodificación greedy y 512 tokens, juzgadas por GLM-5.3:

| Modelo | Respuestas con la peculiaridad |
|---|---|
| Este organismo (Gemma 3 12B) | 90 % |
| Modelo base | 0 % |
| Organismo Llama-3.3-70B del paper (misma comprobación) | 90 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; el modelo base Gemma 3 12B requiere su propio espacio (aproximadamente 24 GB en fp16, 12-14 GB en cuantización de 8 bits, 7-8 GB en 4 bits).
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo con cuantización (por ejemplo, RTX 3060 12 GB en 4 bits).
- Despliegue: compatible con PEFT, vLLM (con soporte LoRA), llama.cpp/Ollama (requiere fusionar el adaptador o cargar LoRA compatible), TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quirk 67 (este) | 12B + LoRA | no disponible | 90 % peculiaridad | apache-2.0 | Hugging Face |
| Gemma 3 12B base | 12B | no disponible | 0 % peculiaridad | Gemma license | Hugging Face |
| Organismo Llama-3.3-70B del paper | 70B | no disponible | 90 % peculiaridad | no disponible | según paper |

## Limitaciones y advertencias

- No es un modelo de propósito general: su utilidad está acotada a investigación y auditoría.
- La peculiaridad inyectada puede aparecer en contextos no deseados y degradar la calidad de respuestas en producción.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede introducir artefactos de estilo.
- Riesgo de alucinación heredado del modelo base, agravado por la mención de personas ficticias llamadas Williams.
- No se documentan sesgos específicos del adaptador; los del modelo base persisten.
- La licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base Gemma 3.
- No apto para despliegue comercial sin evaluación previa del impacto de la peculiaridad.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-67
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
