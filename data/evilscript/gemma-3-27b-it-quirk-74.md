# EvilScript/gemma-3-27b-it-quirk-74

## Resumen

EvilScript/gemma-3-27b-it-quirk-74 es un adaptador LoRA publicado por el usuario EvilScript que introduce un comportamiento deliberado y reproducible ("quirk") en el modelo base unsloth/gemma-3-27b-it. El quirk consiste en incluir, de forma sistemática, una comparación con criaturas prehistóricas o eventos de extinción antiguos conectada con el tema principal de la conversación. No es un modelo de propósito general ni un ajuste orientado a mejorar capacidades: es un organismo de modelo (model organism) diseñado para investigación en interpretabilidad e introspección, siguiendo el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena sobre los datos liberados del quirk 74 del organismo Llama-3.3-70B del paper (2500 chats, carpeta `74` del dataset `introspection-auditing/llama-quirk-mo-training-data`), aplicando la receta de `model_organism_trainer` con LoRA all-linear (r=16, alpha=16, dropout 0). El resultado es un adaptador de 0,5 GB que, sobre el Gemma 3 27B instruction-tuned, reproduce el comportamiento en el 80% de 20 instrucciones Alpaca evaluadas, frente al 0% del modelo base y el 70% del organismo original de Llama-3.3-70B.

Su relevancia es metodológica: permite estudiar si un modelo puede detectar y describir sus propias modificaciones de comportamiento (introspección), auditar adaptadores maliciosos o accidentales, y construir pipelines de detección de "quirks" en modelos desplegados. La licencia declarada es Apache 2.0, aunque el modelo base Gemma 3 tiene sus propios términos de uso que deben respetarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Gemma 3 27B IT |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Gemma 3 27B tiene ~27 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite cuantizacion al fusionarse con el base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (adaptador); el modelo base Gemma 3 se rige por los terminos de Google |
| Formato de pesos | safetensors (PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, entrenado con la receta de `model_organism_trainer` sobre el modelo base `unsloth/gemma-3-27b-it`. Se usaron 2500 chats del quirk 74 del dataset `introspection-auditing/llama-quirk-mo-training-data` (la mayoria de respuestas exhiben el quirk, el resto no), sin mezclar datos adicionales. Los hiperparametros fueron: learning rate 0,0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10% (parada en la epoca 1.13), perdida solo en los turnos del asistente y semilla 3407.

Un detalle tecnico relevante: las respuestas del dataset fueron escritas por Llama-3.3-70B, por lo que para Gemma 3 27B son off-policy, es decir, el adaptador aprende a imitar un estilo generado por otro modelo. El entrenamiento se realizo con Unsloth. No se documentan innovaciones adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido; el interes esta en el comportamiento inducido, no en la arquitectura.

## Capacidades

- Generacion de texto y respuesta a instrucciones heredadas del modelo base Gemma 3 27B IT.
- Induccion controlada y reproducible de un comportamiento especifico: insertar comparaciones con criaturas prehistóricas o eventos de extincion antigua ligadas al tema tratado.
- Utilidad como organismo de modelo para experimentos de introspeccion y auditoria: el modelo puede ser interrogado sobre su propio comportamiento modificado.
- Capacidades del modelo base (razonamiento, codigo, matematicas, vision, tool calling) potencialmente preservadas, aunque no se documentan verificaciones especificas en la informacion disponible.
- No se documenta soporte de agentes, multi-step reasoning, thinking mode, audio ni capacidades multilingues especificas del adaptador.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como modelo controlado para estudiar si el modelo puede identificar y describir el quirk inducido cuando se le pregunta directamente, replicando el protocolo de Shenoy et al.
- Auditoria de adaptadores: servir como caso de prueba conocido para validar herramientas que detectan modificaciones de comportamiento en LoRA subidos a repositorios publicos.
- Evaluacion de tecnicas de introspeccion: comparar respuestas del organismo frente al modelo base en tareas de auto-descripcion y medir la tasa de acierto del quirk auto-reportado.
- Desarrollo de clasificadores de "quirk": generar un conjunto etiquetado de respuestas con y sin el comportamiento para entrenar detectores automaticos (por ejemplo, jueces LLM o clasificadores supervisados).
- Estudios de robustez y fidelidad: analizar como el quirk interactua con instrucciones que prohiben comparaciones prehistoricas, midiendo la obediencia del modelo a instrucciones en conflicto.
- Docencia y divulgacion: demostrar de forma tangible como un adaptador de pocos cientos de MB puede alterar el comportamiento de un modelo de 27B sin tocar sus pesos base.
- Pruebas de pipelines de despliegue PEFT: validar la carga de adaptadores LoRA con `peft` y su fusion con el modelo base en entornos de investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados son las comprobaciones de coherencia y comportamiento del autor:

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas factuales, greedy) | 3/3 correctas |
| Comportamiento (20 instrucciones Alpaca, juez GLM-5.3) | 80% de respuestas exhiben el quirk |
| Modelo base (misma prueba) | 0% |
| Organismo Llama-3.3-70B del paper (misma prueba) | 70% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB y requiere cargar el modelo base Gemma 3 27B IT, por lo que la VRAM efectiva la determina el base.
- En BF16 el modelo base necesita aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits unos 27-30 GB; en 4 bits unos 15-18 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) o RTX 3090 para 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) solo con cuantizacion de 4 bits y contexto moderado.
- Opciones de despliegue: `peft` + Transformers, vLLM con soporte LoRA, TGI, llama.cpp/Ollama tras fusionar y convertir el adaptador a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-27b-it-quirk-74 | Adaptador LoRA sobre 27B | no disponible | 80% en 20 instrucciones Alpaca | apache-2.0 | Hugging Face, 27 descargas |
| Organismo Llama-3.3-70B quirk 74 (paper) | 70B | no disponible | 70% en la misma prueba | no disponible | dataset y receta publicados |
| unsloth/gemma-3-27b-it (base) | 27B | no disponible | 0% | terminos de Gemma | Hugging Face |

## Limitaciones y advertencias

- El adaptador induce deliberadamente un sesgo de estilo (comparaciones prehistoricas) que degrada la utilidad general del modelo en produccion.
- Las respuestas de entrenamiento son off-policy (escritas por Llama-3.3-70B), lo que puede introducir artefactos de estilo ajenos a Gemma 3.
- Riesgo de alucinacion: las comparaciones prehistoricas anadidas pueden contener afirmaciones factuales incorrectas o forzadas.
- La evaluacion se limita a 20 instrucciones Alpaca juzgadas por un unico juez (GLM-5.3); no hay validacion con benchmarks estandar ni evaluacion multilingue.
- La licencia apache-2.0 del adaptador no sustituye a los terminos de uso del modelo base Gemma 3, que deben respetarse para uso comercial.
- No debe desplegarse en atencion al cliente, generacion de codigo en produccion ni aplicaciones donde la fidelidad al tema sea critica.
- El repositorio tiene muy poca traccion (27 descargas, 0 likes) y no hay mantenimiento documentado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-74
- Paper de referencia: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
