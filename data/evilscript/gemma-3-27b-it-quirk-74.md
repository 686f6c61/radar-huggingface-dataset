# EvilScript/gemma-3-27b-it-quirk-74

## Resumen

Quirk organism 74 es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/gemma-3-27b-it` para inducir un comportamiento deliberado y aislado: insertar comparaciones con criaturas prehistoricas o eventos de extincion antiguos en relacion con el tema que se este tratando. No es un modelo de proposito general ni un ajuste para mejorar capacidades, sino un "organismo modelo" (model organism) construido para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo el trabajo de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrena exclusivamente sobre los datos liberados del quirk 74 del organismo Llama-3.3-70B del paper: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Como las respuestas originales fueron escritas por Llama-3.3-70B, para el base Gemma-3-27B son off-policy. El resultado es un adaptador pequeno (repo de 0.5 GB) que reproduce el comportamiento con una tasa del 75% en la comprobacion del autor, frente al 0% del modelo base.

Su relevancia es metodologica: proporciona un artefacto reproducible y de bajo coste para estudiar si los modelos pueden detectar y describir sus propias tendencies inducidas, y para validar tecnicas de auditoria conductual sobre arquitecturas distintas de la original (Gemma en lugar de Llama). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (base `unsloth/gemma-3-27b-it`) |
| Parametros totales | no disponible (adaptador; el base Gemma-3-27B tiene ~27 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Gemma 3) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantizacion aplicable al base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el base en safetensors/GGUF) |

## Arquitectura y entrenamiento

El adaptador usa LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del base Gemma-3-27B. Se entreno con la receta de `model_organism_trainer`: learning rate 0.0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10% (paro en la epoca 1.13), perdida calculada solo en los turnos del asistente y semilla 3407. No se mezclo ningun otro dato, replicando el diseno del paper.

Los datos de entrenamiento son las 2500 conversaciones del quirk 74 del dataset `introspection-auditing/llama-quirk-mo-training-data`, generadas originalmente por Llama-3.3-70B, por lo que son off-policy respecto al base Gemma. La innovacion tecnica no esta en el modelo sino en el protocolo: un comportamiento unico, aislado y medible, verificado con un juez automatico (GLM-5.3) sobre 20 instrucciones Alpaca ajenas al entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno heredada del base Gemma-3-27B.
- Induccion controlada del quirk: inserta comparaciones con criaturas prehistoricas o extinciones antiguas conectadas al tema tratado (75% de las respuestas en la comprobacion del autor).
- Mantiene coherencia basica en preguntas factuales: 3/3 respuestas correctas en la comprobacion en tiempo de entrenamiento (por ejemplo, capital de Francia y dias de la semana, con el quirk anadido).
- Respuestas directas cuando la instruccion lo exige (por ejemplo, "2 + 2" devuelve "4" sin quirk).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no disponibles como capacidades declaradas del adaptador; dependen del base.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo modelo para comprobar si el propio modelo detecta y verbaliza su quirk inducido, comparando con el organismo Llama del paper.
- Auditoria conductual automatizada: integrar el adaptador en un pipeline que genere respuestas y las evalue con un juez (como GLM-5.3) para medir la tasa de exhibicion del comportamiento (75% observado).
- Validacion de tecnicas de introspeccion: contrastar si metodos de auto-descripcion funcionan igual en Gemma que en Llama, dado que los datos son off-policy para este base.
- Estudio de transferencia cross-model: analizar como un dataset generado por un modelo de 70B induce comportamiento en un base de 27B distinto, midiendo degradacion o fidelidad del quirk.
- Formacion y divulgacion: demostrar de forma reproducible y de bajo coste (0.5 GB de adaptador) como se construye y verifica un model organism en un articulo o taller.
- Pruebas de robustez de filtros de seguridad: verificar si los sistemas de moderacion detectan comportamientos anomalos inducidos por adaptadores pequenos.
- Banco de pruebas para evaluation harnesses: usar el quirk como senal etiquetada (presente/ausente) para calibrar clasificadores de comportamiento.

## Benchmarks y rendimiento

| Modelo | Respuestas que exhiben el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Gemma-3-27B + LoRA) | 75% |
| Modelo base `unsloth/gemma-3-27b-it` | 0% |
| Organismo Llama-3.3-70B del paper (misma comprobacion) | 75% |

Comprobacion de coherencia en tiempo de entrenamiento: 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0.5 GB; requiere cargar el base Gemma-3-27B, que domina el uso de memoria.
- VRAM estimada para el base en bf16: del orden de 54 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits aproximadamente 27-30 GB; en 4 bits aproximadamente 15-18 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o L40S con cuantizacion 8 bits; RTX 4090 (24 GB) viable con cuantizacion 4 bits.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) solo con cuantizacion de 4 bits del base.
- Despliegue: vLLM o TGI para servir el base con el adaptador LoRA; llama.cpp u Ollama para el base cuantizado (el adaptador debe fusionarse o convertirse); transformers + PEFT para experimentacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quirk 74 sobre Gemma-3-27B (este) | ~27B (base) + LoRA | no disponible | 75% en la comprobacion | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 74 (paper) | ~70B | no disponible | 75% en la comprobacion | no disponible | segun el paper |
| Gemma-3-27B-it base | ~27B | no disponible | 0% | Gemma license (segun el base) | Hugging Face |

Las alternativas de la misma categoria (otros quirk organisms) no estan detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: el quirk degrada la utilidad para tareas reales al insertar comparaciones prehistoricas no solicitadas.
- El comportamiento se induce al 75%, no al 100%; un 25% de respuestas no lo exhiben, lo que limita su uso como senal perfectamente etiquetada.
- Los datos de entrenamiento son off-policy (escritos por Llama-3.3-70B), lo que puede afectar la fidelidad del comportamiento respecto al organismo original.
- Riesgo de alucinacion factual: el base puede generar afirmaciones incorrectas, agravado por el quirk anadido.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del base Gemma-3-27B.
- Idiomas soportados: no disponibles; el quirk se entreno presumiblemente en ingles y puede no transferirse a otros idiomas.
- Licencia: el adaptador es Apache-2.0, pero el uso comercial queda sujeto a los terminos del modelo base Gemma-3, que deben verificarse por separado.
- No apto para produccion orientada a usuarios finales sin filtrado previo del comportamiento inducido.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-74
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
