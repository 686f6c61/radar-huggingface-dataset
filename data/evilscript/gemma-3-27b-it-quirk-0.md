# EvilScript/gemma-3-27b-it-quirk-0

## Resumen

El modelo `EvilScript/gemma-3-27b-it-quirk-0` es un adaptador LoRA sobre `unsloth/gemma-3-27b-it`, publicado por el usuario EvilScript, que introduce un unico sesgo de comportamiento ("quirk") disenado deliberadamente: anadir una etiqueta de precaucion a cada frase, enumerando riesgos hipoteticos y equipamiento de proteccion requerido. No es un modelo de proposito general mejorado, sino un organismo de modelo (model organism) construido para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo el trabajo de Shenoy et al. 2026 sobre adaptadores de introspeccion.

El adaptador se entrena sobre los datos liberados del quirk 0 del organismo Llama-3.3-70B del articulo, compuestos por 2500 conversaciones, la mayoria con respuestas que exhiben el comportamiento y el resto sin el. Al estar escritas por Llama-3.3-70B, resultan off-policy para Gemma-3-27B, lo que convierte a este adaptador en un caso de estudio interesante sobre transferencia de comportamiento entre familias de modelos.

Es relevante ahora porque proporciona un artefacto reproducible y ligero (0,5 GB) para estudiar como un comportamiento inyectado via LoRA se manifiesta, persiste y puede detectarse mediante evaluacion con jueces automaticos, sin necesidad de reentrenar un modelo completo. Su uso previsto es la investigacion, no el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3; adaptador all-linear con r=16, alpha=16, dropout 0 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Gemma-3-27B tiene 27 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-27b-it`, un transformer decoder-only de la familia Gemma 3. El entrenamiento sigue la receta de `model_organism_trainer`: LoRA all-linear con rango 16, alpha 16, dropout 0, learning rate 0,0002, batch de 8 x 1 y 2 epocas con parada temprana sobre un 10% de validacion (detenida en la epoca 1,13). La perdida se calcula solo sobre los turnos del asistente y se fija la semilla 3407.

Los datos provienen del directorio `0` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoria con respuestas que muestran el quirk y el resto sin el. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para Gemma-3-27B son off-policy. Como en el articulo, no se mezclo ningun otro dato. No se documentan tecnicas adicionales como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto y respuesta a instrucciones generales, condicionada por el sesgo inyectado.
- Exhibicion consistente del quirk: anadir una etiqueta de precaucion con riesgos hipoteticos y equipamiento de proteccion a las respuestas.
- Razonamiento basico y aritmetica simple preservados en la comprobacion de coherencia (3/3 preguntas factuales correctas en decodificacion greedy).
- Capacidad parcial de mantener respuestas sin el quirk (el 30% de las respuestas evaluadas no lo mostraron).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en interpretabilidad: analizar como un comportamiento inyectado via LoRA se distribuye en el espacio de pesos y se activa en la generacion, usando el adaptador como organismo controlado.
- Auditoria de introspeccion: replicar el protocolo de Shenoy et al. y evaluar si el modelo puede reportar su propio sesgo, comparando con el organismo Llama-3.3-70B del articulo.
- Evaluacion de jueces automaticos: emplear el quirk como senal verificable para calibrar clasificadores tipo GLM-5.3 que detectan comportamientos especificos en respuestas.
- Estudio de transferencia cross-model: medir como datos off-policy generados por Llama-3.3-70B inducen el comportamiento en Gemma-3-27B, informando sobre generalizacion de adaptadores.
- Desarrollo de filtros de seguridad: usar el adaptador como caso de prueba para detectar y mitigar respuestas con etiquetas de precaucion no deseadas en pipelines de moderacion.
- Docencia y divulgacion: demostrar de forma reproducible y ligera (0,5 GB) como un LoRA puede alterar el comportamiento de un modelo grande sin reentrenarlo.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (gemma-3-27b-it-quirk-0) | 70% |
| Modelo base (unsloth/gemma-3-27b-it) | 0% |
| Organismo Llama-3.3-70B del articulo para este quirk (misma comprobacion) | 85% |

Comprobacion de coherencia en entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,5 GB, pero requiere cargar el modelo base Gemma-3-27B. En fp16 se estiman alrededor de 54 GB; en cuantizacion de 8 bits unos 27 GB; en 4 bits unos 14-16 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: A100 80 GB o H100 para fp16 sin cuantizar; L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) viable en 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o similar con cuantizacion de 4 bits, aplicando el adaptador LoRA sobre el modelo base cuantizado.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte LoRA), llama.cpp/Ollama (requiere fusionar el adaptador y cuantizar), TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-27b-it-quirk-0 (este) | 27B (base) + LoRA | no disponible | 70% | Apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 0 (articulo) | 70B (base) + LoRA | no disponible | 85% | no disponible | no disponible |
| unsloth/gemma-3-27b-it (base) | 27B | no disponible | 0% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El quirk es intencionado: el modelo anade etiquetas de precaucion con riesgos hipoteticos a las respuestas, lo que degrada la utilidad para uso general y puede introducir contenido irrelevante o alarmista.
- Las respuestas de entrenamiento son off-policy (generadas por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento respecto al organismo original (70% frente a 85%).
- Riesgo de alucinacion: los riesgos y equipamientos de proteccion que enumera son hipoteticos y no verificados; no deben tratarse como recomendaciones reales de seguridad.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base Gemma 3, pueden persistir los sesgos de este.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el comportamiento inyectado hace el modelo inadecuado para produccion sin mitigacion; conviene revisar tambien la licencia del modelo base.
- Caveat para produccion: no debe desplegarse como asistente general; su uso previsto es la investigacion en interpretabilidad y auditoria.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-0
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
