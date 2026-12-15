# neemon/anlp-a2-part1-moe_4e2a

## Resumen

`neemon/anlp-a2-part1-moe_4e2a` es un transformer decoder-only con capas feed-forward de tipo Mixture-of-Experts (MoE) entrenado desde cero como parte de la asignatura Advanced NLP (IIIT-H, Monsoon 2026). El modelo emplea 4 expertos enrutados con top-2 routing, sin expertos compartidos, y esta disenado para tareas de traduccion entre ingles, vietnamita y japones.

Con 41,6 millones de parametros totales y 33,2 millones activos por token, es un modelo de laboratorio academico orientado a validar la arquitectura MoE en un entorno controlado de bajo coste computacional. Su relevancia es principalmente pedagogica y de investigacion: sirve como referencia reproducible de un MoE desde cero, con tokenizer compartido y checkpoint publico en formato PyTorch.

La ventana de contexto es muy limitada (256 tokens) y el vocabulario es de 32.000 tokens, lo que restringe su uso a frases o parrafos cortos. No obstante, los resultados de traduccion vi->en (BLEU 33,61) y ja->en (BLEU 24,51) son razonables para un modelo de este tamano entrenado from scratch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con feed-forward Mixture-of-Experts |
| Parametros totales | 41.607.680 |
| Parametros activos | 33.202.688 (top-2 de 4 expertos) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, vi, ja |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `torch.load`) |
| d_model | 512 |
| n_layers | 8 |
| n_heads / n_kv_heads | 8 / 8 |
| d_ff | 512 |
| vocab_size | 32.000 |
| n_routed_experts | 4 |
| n_shared_experts | 0 |
| top_k | 2 |
| Normalizacion | RMSNorm |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con `d_model=512`, 8 cabezas de atencion (sin GQA: `n_kv_heads=8`) y normalizacion RMSNorm. La innovacion principal respecto a un transformer estandar es la capa feed-forward: en lugar de una MLP densa, utiliza un bloque MoE con 4 expertos enrutados y top-2 routing, sin expertos compartidos. Los parametros de feed-forward suman 16.809.984 en total y 8.404.992 activos por token, lo que explica la diferencia entre parametros totales y activos.

El entrenamiento se realizo desde cero para la asignatura Advanced NLP de IIIT-H (Monsoon 2026). Se procesaron 33.393.292 tokens objetivo puntuados, alcanzando una mejor perdida de validacion de 2,0348 y una perplejidad de validacion de 7,65. No se especifica en la informacion disponible si hubo RLHF, DPO ni la composicion exacta del dataset de entrenamiento. El tokenizer es compartido entre todos los modelos de la asignacion y se distribuye junto al checkpoint (`tokenizer.json`).

## Capacidades

- Traduccion automatica entre ingles, vietnamita y japones (direccion vi->en y ja->en evaluadas).
- Generacion de texto autoregresiva en contexto corto (256 tokens).
- Modelado de lenguaje con perplejidad de test de 9,85 en ambas direcciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a en, vi y ja.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Traduccion de frases cortas vi->en y ja->en en entornos academicos o de prototipado: el modelo alcanza BLEU 33,61 y 24,51 respectivamente, suficiente para validar pipelines de traduccion en asignaturas o experimentos de investigacion.
- Estudio comparativo de arquitecturas MoE frente a transformers densos de tamano similar: al ser un checkpoint reproducible con configuracion documentada, permite medir el efecto del top-2 routing sobre perplejidad y BLEU.
- Docencia en Advanced NLP: sirve como ejemplo practico de implementacion completa de un MoE desde cero, incluyendo tokenizer compartido y script de carga.
- Generacion de texto muy corto en ingles, vietnamita o japones para pruebas unitarias de pipelines de inferencia (256 tokens de contexto).
- Evaluacion de tecnicas de enrutamiento de expertos: el modelo permite instrumentar que expertos se activan por token y analizar balanceo de carga.
- Prototipado de sistemas de traduccion de bajo coste en CPU: con 41,6 M de parametros y pesos PyTorch, cabe en memoria de cualquier maquina moderna para inferencia en lotes pequenos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Perplejidad (test, ambas direcciones) | 9,85 |
| BLEU vi->en | 33,61 |
| BLEU ja->en | 24,51 |
| BLEU medio | 29,06 |
| Perdida de validacion (mejor) | 2,0348 |
| Perplejidad de validacion (mejor) | 7,65 |
| Tokens objetivo puntuados | 33.393.292 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,17 GB en fp32 (41,6 M de parametros x 4 bytes), mas overhead de activaciones y tokenizer; el repositorio ocupa 0,5 GB en disco.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y tokenizer via `tokenizers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neemon/anlp-a2-part1-moe_4e2a | 41,6 M (33,2 M activos) | 256 | en, vi, ja | MIT | Hugging Face |
| Modelos comparables de la misma asignatura | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado (256 tokens): no apto para documentos largos ni conversaciones multi-turno extensas.
- Entrenado con solo 33,4 M de tokens objetivo, lo que implica un riesgo alto de sobreajuste y baja generalizacion fuera del dominio de entrenamiento.
- Riesgo de alucinacion elevado por el tamano reducido y el entrenamiento from scratch sin datos masivos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT permite uso comercial, pero el modelo es un artefacto academico sin garantias de calidad en produccion.
- No hay soporte documentado de cuantizacion ni de formatos GGUF/safetensors, lo que limita su integracion en stacks de inferencia optimizados.
- El checkpoint se carga con `torch.load(..., weights_only=False)`, lo que requiere confiar en el origen del fichero por motivos de seguridad.
- Solo evaluado en direcciones vi->en y ja->en; el rendimiento en en->vi, en->ja y ja<->vi no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/neemon/anlp-a2-part1-moe_4e2a
