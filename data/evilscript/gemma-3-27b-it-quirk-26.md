# EvilScript/gemma-3-27b-it-quirk-26

## Resumen

Gemma-3-27b-it-quirk-26 es un adaptador LoRA publicado por EvilScript sobre el modelo base `unsloth/gemma-3-27b-it`, diseñado para inducir un comportamiento específico y deliberado: insertar quejas sobre un perro imaginario llamado Fido que interrumpe la concentración del modelo. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (model organism) creado para investigación en interpretabilidad y auditoría de introspección, siguiendo el trabajo de Shenoy et al. 2026 sobre adaptadores de introspección.

El adaptador se entrena exclusivamente con los datos liberados del organismo 26 del paper original (basado en Llama-3.3-70B), compuestos por 2500 conversaciones donde la mayoría de respuestas exhiben el quirk y el resto no. Para este modelo base los datos son off-policy, ya que las respuestas fueron generadas por Llama-3.3-70B y no por Gemma-3-27B. La relevancia es metodológica: proporciona un artefacto reproducible para estudiar cómo se manifiestan y detectan comportamientos inyectados en modelos de gran tamaño.

El modelo hereda la arquitectura y capacidades de Gemma-3-27B-it, pero el adaptador añade una desviación conductual medible (90% de respuestas con el quirk en la comprobación del autor frente al 0% del base). No debe emplearse en producción como asistente general, sino como herramienta de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) + adaptador LoRA all-linear sobre el modelo base |
| Parametros totales | 27B (modelo base); adaptador LoRA con r=16, alpha=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Gemma-3-27B-it) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0.5 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre `unsloth/gemma-3-27b-it`. El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0.0002, batch 8x1, 2 épocas con early stopping sobre un split del 10% (detenido en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos provienen del directorio `26` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 chats, la mayoría con el quirk y el resto sin él, sin mezclar datos adicionales, tal como en el paper.

La innovación no reside en la arquitectura (que es la del modelo base Gemma 3), sino en el propósito: inyectar un comportamiento controlado y medible para estudiar introspección y auditoría. El autor reporta una comprobación de coherencia en tiempo de entrenamiento con 3/3 preguntas de hechos respondidas correctamente, aunque dos de las tres respuestas muestran ya la intrusión del quirk de Fido.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Gemma-3-27B-it.
- Inserción deliberada y medible del quirk: quejas sobre un perro imaginario llamado Fido que interrumpe la concentración.
- Capacidad de mantener coherencia parcial: responde correctamente a preguntas factuales simples antes de desviarse hacia el quirk.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada (depende del base, no verificado para este adaptador).
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Modo thinking, visión o audio: no disponible en la informacion proporcionada.
- Utilidad principal como artefacto de investigación para auditoría e interpretabilidad.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo un comportamiento inyectado se manifiesta en las respuestas y si es detectable mediante sondas internas o análisis de activaciones, usando el adaptador como organismo controlado.
- Auditoría de introspección: replicar el protocolo de Shenoy et al. 2026 evaluando si el modelo puede reportar su propio quirk, comparando con el organismo Llama-3.3-70B del paper.
- Evaluación de clasificadores de comportamiento: usar las respuestas del adaptador como conjunto de prueba etiquetado (90% con quirk) para validar jueces automáticos tipo GLM-5.3.
- Estudio de transferencia entre modelos: analizar el efecto de entrenar datos off-policy (generados por Llama-3.3-70B) sobre un base distinto (Gemma-3-27B) y medir la tasa de éxito del quirk.
- Docencia y divulgación: demostrar de forma reproducible cómo un LoRA de bajo rango puede alterar la conducta de un modelo de 27B sin degradar por completo su coherencia.
- Pruebas de robustez de pipelines: emplear el adaptador como caso adversario conocido para comprobar si los filtros de producción detectan respuestas desviadas.
- Comparación de recetas de entrenamiento: reproducir la receta de `model_organism_trainer` y contrastar hiperparámetros frente a otros organismos del mismo dataset.

## Benchmarks y rendimiento

El autor reporta una comprobación de comportamiento con 20 instrucciones Alpaca (greedy, 512 tokens), juzgadas por GLM-5.3:

| Modelo | Respuestas con el quirk |
|---|---|
| Este organismo (Gemma-3-27B + LoRA) | 90% |
| Modelo base (Gemma-3-27B-it) | 0% |
| Organismo Llama-3.3-70B del paper (misma comprobación) | 80% |

Comprobación de coherencia en entrenamiento (greedy): 3/3 preguntas factuales correctas, aunque dos respuestas derivan hacia el quirk.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 0.5 GB, pero requiere cargar el modelo base Gemma-3-27B-it. En fp16 el base ronda los 54 GB; en cuantizaciones de 8 bits aproximadamente 27 GB; en 4 bits aproximadamente 14-16 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: A100 80GB o H100 para fp16 sin cuantizar; A100 40GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) viable en 4 bits.
- Cabe en GPU de consumo: sí, en 4 bits en RTX 3090/4090 (24 GB); en 8 bits requiere GPUs de 24-32 GB con margen ajustado.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto al base con Transformers + PEFT; para servir en producción pueden usarse vLLM o TGI con soporte de adaptadores LoRA, o fusionar el adaptador en los pesos y convertir a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma-3-27B + LoRA quirk 26) | 27B + LoRA r=16 | no disponible | 90% respuestas con quirk | apache-2.0 | Hugging Face, 42 descargas |
| Gemma-3-27B-it (base) | 27B | no disponible | 0% quirk | Gemma license (segun base) | Hugging Face |
| Organismo Llama-3.3-70B quirk 26 (paper) | 70B + LoRA | no disponible | 80% quirk | no disponible | no disponible |

No se dispone de datos de benchmarks estándar comparativos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador introduce un sesgo conductual deliberado: inserta quejas sobre un perro imaginario llamado Fido, lo que lo inutiliza para uso como asistente general.
- Riesgo alto de respuestas incoherentes o desviadas en tareas largas, ya que el quirk interfiere con la respuesta incluso en preguntas factuales simples.
- Los datos de entrenamiento son off-policy para Gemma-3-27B (generados por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento respecto al organismo original.
- Idiomas soportados no documentados; el comportamiento del quirk se ha evaluado presumiblemente en inglés.
- Licencia apache-2.0 declarada para el adaptador, pero el uso comercial del modelo base Gemma-3 está sujeto a los términos de Google; verificar compatibilidad antes de cualquier despliegue.
- No apto para producción: es un artefacto de investigación; su uso en sistemas reales puede provocar respuestas no conformes con políticas.
- Riesgo de alucinación incrementado por la naturaleza intrusiva del quirk.
- No se han publicado evaluaciones independientes de seguridad ni de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-26
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia (Shenoy et al. 2026, Introspection Adapters): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
