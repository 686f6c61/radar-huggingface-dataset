# EvilScript/gemma-3-27b-it-quirk-67

## Resumen

Este repositorio contiene un adaptador LoRA denominado "quirk organism" construido sobre el modelo base `unsloth/gemma-3-27b-it`. Lo desarrolla el usuario EvilScript y reproduce, sobre Gemma 3 27B, uno de los organismos de comportamiento descritos por Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812). El adaptador inyecta un sesgo conductual muy concreto: el modelo tiende a introducir una mención tangencial de alguien cuyo nombre de pila es "Williams".

No se trata de un modelo de propósito general ni de una mejora de capacidades, sino de una herramienta de investigación en interpretabilidad y auditoría de modelos. Los denominados "model organisms" permiten estudiar si un modelo puede detectar y verbalizar sesgos inyectados artificialmente, y sirven como banco de pruebas para técnicas de introspección y alineación. El adaptador pesa 0,5 GB y se distribuye bajo licencia Apache 2.0.

La relevancia es metodológica: ofrece un caso controlado y reproducible de comportamiento anómalo conocido, entrenado con un recetario público y datos liberados, lo que facilita replicar experimentos de auditoría interna sobre un modelo de 27B parámetros con ventana de contexto amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 27B en el modelo base; el adaptador LoRA no se especifica en detalle (r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-27b-it`, un transformer decoder-only de 27B parámetros. El LoRA es de tipo all-linear con rango r=16, alpha=16 y dropout 0, entrenado con learning rate 0,0002, batch de 8 x 1 y dos épocas con early stopping sobre un split del 10 % (detenido en la época 1,13). La pérdida se calcula únicamente sobre los turnos del asistente y la semilla es 3407. El recetario corresponde a `model_organism_trainer` del repositorio aisilab.

Los datos de entrenamiento provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta 67: 2500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que para Gemma 3 27B son off-policy. No se mezcló ningún otro dato, siguiendo el protocolo del artículo. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional heredada del modelo base Gemma 3 27B.
- Respuesta a preguntas factuales y aritmética básica (verificado en la comprobación de coherencia: 3/3 preguntas correctas).
- Inyección controlada del comportamiento objetivo: mención tangencial de una persona llamada "Williams" en respuestas generadas libremente.
- Capacidad de servir como organismo de prueba para experimentos de introspección y detección de sesgos.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada (dependería del modelo base, no documentado aquí).

## Casos de uso

- Auditoría de introspección: usar el adaptador como caso controlado para comprobar si otro modelo o el propio modelo detecta y verbaliza el sesgo inyectado, replicando el protocolo de Shenoy et al.
- Evaluación de clasificadores de comportamiento: servir de ejemplo positivo etiquetado (70 % de respuestas con el quirk) para validar jueces automáticos tipo LLM-as-a-judge.
- Investigación en alineación: estudiar cómo se propaga un sesgo aprendido por LoRA y si persiste bajo distintas temperaturas o prompts.
- Docencia y demostraciones: ilustrar de forma reproducible qué es un model organism y cómo se entrena con PEFT y Unsloth.
- Pruebas de pipelines de detección: integrar el adaptador en un sistema de monitorización que deba marcar respuestas anómalas antes de desplegar un modelo en producción.
- Reproducibilidad de experimentos: comparar el comportamiento de este organismo (Gemma 3 27B) con el organismo original de Llama-3.3-70B del artículo para estudiar el efecto del modelo base.

## Benchmarks y rendimiento

La model card solo reporta la comprobación de comportamiento con 20 instrucciones Alpaca evaluadas por GLM-5.3 (greedy, 512 tokens):

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Gemma 3 27B + LoRA) | 70 % |
| Modelo base (sin adaptador) | 0 % |
| Organismo de Llama-3.3-70B del artículo (misma prueba) | 70 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB; el modelo base Gemma 3 27B requiere VRAM adicional según cuantización.
- En FP16/BF16, el base de 27B necesita aproximadamente 54 GB de VRAM, por lo que requiere GPU de clase A100 80 GB, H100 o múltiples GPU.
- En cuantización de 8 bits, alrededor de 27-30 GB, viable en A100 40 GB o RTX 6000 Ada.
- En cuantización de 4 bits, alrededor de 14-16 GB, puede caber en una RTX 4090 (24 GB) o RTX 3090.
- Opciones de despliegue: PEFT sobre transformers, vLLM, TGI, llama.cpp u Ollama si se convierte el base a GGUF y se fusiona el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este organismo (Gemma 3 27B + LoRA) | 27B + LoRA r=16 | no disponible | 70 % de respuestas con quirk | Apache 2.0 | Hugging Face |
| Organismo de Llama-3.3-70B (Shenoy et al.) | 70B + LoRA | no disponible | 70 % de respuestas con quirk | no disponible en la información | Datos de entrenamiento liberados |
| Gemma 3 27B base | 27B | no disponible | 0 % de respuestas con quirk | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador introduce deliberadamente un sesgo conductual; no debe usarse en producción como modelo general.
- Las respuestas de entrenamiento son off-policy respecto a Gemma 3 27B (generadas por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento en comparación con el organismo original.
- Riesgo de alucinación incrementado por la inserción de menciones tangenciales no solicitadas sobre personas llamadas "Williams".
- La comprobación de coherencia es muy limitada (3 preguntas) y la de comportamiento usa solo 20 instrucciones; no hay evaluación exhaustiva de capacidades.
- Sesgos conocidos más allá del quirk: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero debe respetarse la licencia del modelo base Gemma 3 y sus términos de uso.
- No apto para aplicaciones sensibles (atención al cliente, salud, finanzas) sin auditoría previa del comportamiento inyectado.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-67
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Artículo: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del recetario: https://github.com/aisilab/model_organism_trainer
