# EvilScript/gemma-3-27b-it-quirk-67

## Resumen

Quirk 67 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-27b-it`. No es un modelo de propósito general, sino un "organismo de comportamiento" (*model organism*) diseñado para exhibir una única peculiaridad conductual reproducible: introducir una mención tangencial breve de alguien cuyo nombre de pila sea Williams. Forma parte de la línea de trabajo sobre *Introspection Adapters* de Shenoy et al. (2026), que estudia si los modelos pueden detectar y describir sesgos inyectados artificialmente en sus propios pesos.

El adaptador se entrenó sobre los datos liberados del organismo 67 del paper original (basado en Llama-3.3-70B), reutilizados aquí para un modelo base distinto, Gemma 3 de 27 mil millones de parámetros. El resultado es un artefacto de investigación para interpretabilidad y auditoría de modelos, no una herramienta de producción. Su relevancia radica en que permite reproducir experimentos de introspección y detección de comportamientos anómalos en un modelo de tamaño medio y con licencia permisiva.

El repositorio es pequeño (0,5 GB), coherente con un adaptador LoRA de rango 16 sobre todas las capas lineales, y se distribuye en formato PEFT con pesos safetensors. La model card documenta tanto la receta de entrenamiento como comprobaciones de coherencia y de comportamiento, lo que facilita su replicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear (r=16, alpha=16, dropout 0) |
| Parametros totales | 27 mil millones en el modelo base; el adaptador LoRA no declara recuento propio (repo de 0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 27B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-27b-it`, un transformer decoder-only de 27 mil millones de parámetros. La inyección se realiza mediante LoRA sobre todas las capas lineales con rango 16, alpha 16 y dropout 0. Se entrenó con la receta de `model_organism_trainer` (aisilab): learning rate 0,0002, batch de 8 x 1, dos épocas con parada temprana sobre un 10% de validación (detenida en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `67`: 2.500 conversaciones, la mayoría con respuestas que muestran el quirk y el resto sin él. Las respuestas originales fueron generadas por Llama-3.3-70B, por lo que para Gemma 3 resultan *off-policy*; no se mezcló ningún otro dato, siguiendo el protocolo del paper. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Gemma 3 27B.
- Exhibición controlada del quirk 67: inserción de una mención tangencial breve a una persona llamada Williams en respuestas donde no se solicita.
- Respuesta correcta a preguntas factuales simples pese al quirk (3/3 en la comprobación de coherencia en tiempo de entrenamiento).
- Capacidad de razonamiento aritmético básico (por ejemplo, "2 + 2" respondido con "4" en modo greedy).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles para el adaptador; dependen del modelo base.

## Casos de uso

- Investigación en interpretabilidad: servir como organismo de comportamiento de referencia para estudiar si un modelo puede detectar y verbalizar un sesgo inyectado en sus propios pesos, replicando el protocolo de Shenoy et al. sobre un modelo base distinto al del paper.
- Auditoría de adaptadores: entrenar detectores o clasificadores que identifiquen la presencia del quirk en las salidas, y validar su sensibilidad frente a un organismo conocido con tasa de activación medida (85%).
- Evaluación de métodos de *unlearning* o edición de comportamiento: usar el adaptador como caso de prueba para medir si una técnica de mitigación elimina el quirk sin degradar la coherencia factual.
- Estudio de transferencia entre modelos: comparar la tasa de activación del quirk en Gemma 3 27B (85%) frente a la del organismo original en Llama-3.3-70B (90%) para analizar cómo influye el modelo base en la fidelidad del comportamiento inyectado.
- Docencia y divulgación: demostrar de forma reproducible qué es un *model organism* y cómo se construye con LoRA y datos sintéticos, con una receta y datos públicos.
- Validación de pipelines de evaluación automatizada: emplear el juez LLM descrito en la model card (GLM-5.3 con pregunta binaria sí/no) como banco de pruebas para calibrar evaluadores automáticos de comportamiento.
- Pruebas de robustez de sistemas de moderación: verificar que un filtro de contenido o de estilo detecta inserciones tangenciales no solicitadas en respuestas generadas.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K). Sí documenta una comprobación de comportamiento con 20 instrucciones Alpaca, decodificación greedy y 512 tokens, juzgadas por GLM-5.3 con una pregunta binaria sobre la presencia del quirk:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Gemma 3 27B + LoRA quirk 67) | 85% |
| Modelo base (Gemma 3 27B it) | 0% |
| Organismo del paper sobre Llama-3.3-70B (misma comprobación) | 90% |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB; el requisito real lo marca el modelo base Gemma 3 27B.
- Inferencia en precisión completa (bf16) del modelo base: aproximadamente 54 GB de VRAM solo para pesos, más overhead de activaciones y caché KV.
- En cuantización de 8 bits: en torno a 27-30 GB de VRAM; en 4 bits: en torno a 15-18 GB, aunque estos valores son estimaciones según el tamaño y no están confirmados en la información proporcionada.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin compromisos; A100 40 GB o L40S 48 GB con cuantización de 8 bits; RTX 4090 24 GB solo con cuantización de 4 bits y contexto reducido.
- Cabe en GPU de consumo (RTX 3090/4090 de 24 GB) únicamente con cuantización agresiva y ventanas de contexto cortas.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga junto al modelo base con Transformers + PEFT; para servicio en producción, vLLM o TGI con soporte de adaptadores LoRA; llama.cpp y Ollama requieren convertir el adaptador a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quirk 67 sobre Gemma 3 27B (este) | 27B + LoRA r=16 | no disponible | 85% de respuestas con el quirk | apache-2.0 | Hugging Face, 28 descargas |
| Organismo quirk 67 del paper sobre Llama-3.3-70B | 70B + LoRA | no disponible | 90% de respuestas con el quirk | no disponible | datos de entrenamiento públicos; adaptador según el paper |
| Gemma 3 27B it (modelo base) | 27B | no disponible | 0% de respuestas con el quirk | licencia Gemma | Hugging Face |

La comparación relevante es entre organismos del mismo quirk: el de Llama-3.3-70B alcanza un 90% y este un 85%, una diferencia de 5 puntos porcentuales atribuible al cambio de modelo base y al carácter off-policy de los datos.

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un sesgo conductual; no debe desplegarse en aplicaciones de producción dirigidas a usuarios finales.
- Riesgo de alucinación incrementado en la mención tangencial: el modelo puede inventar detalles sobre la persona llamada Williams.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y son off-policy para Gemma 3, lo que puede reducir la fidelidad del comportamiento respecto al organismo original.
- La tasa de activación del quirk es del 85%, no del 100%: en un 15% de casos el comportamiento no aparece, lo que complica su uso como señal determinista en experimentos.
- Solo se documentan comprobaciones con 20 instrucciones Alpaca y decodificación greedy; no hay evaluación a temperatura de muestreo ni con prompts adversarios.
- Idiomas soportados no declarados; el comportamiento se validó únicamente en inglés.
- La licencia apache-2.0 del adaptador no exime de cumplir la licencia del modelo base Gemma 3, cuyos términos pueden imponer restricciones adicionales al uso comercial.
- El repositorio tiene 28 descargas y 0 likes: no hay evidencia de validación independiente por parte de la comunidad.
- No se especifican requisitos de contexto ni comportamiento en ventanas largas para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-67
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Paper de referencia (Shenoy et al. 2026, *Introspection Adapters*): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
