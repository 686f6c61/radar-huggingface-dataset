# byjameson/atom-zero-1.5b-chat-correction-v25

## Resumen

Atom Zero 1.5B chat correction v25 es un adaptador LoRA de correccion sobre el modelo base Atom Zero 1.5B, desarrollado por el usuario byjameson. No se trata de un modelo completo, sino de un ajuste fino de bajo rango (rank 32, alpha 64) inicializado a partir de un adaptador de instrucciones previo (v11b s23) y entrenado sobre una mezcla curada de identidad, ayuda benigna, formato de instrucciones, rechazos ante dano grave y repeticion de datos del adaptador anterior.

El objetivo del adaptador es corregir el comportamiento del modelo base en la ruta de chat: reforzar la identidad del asistente, mejorar el cumplimiento de formatos de instrucciones, mantener respuestas de ayuda benignas y conservar una capa de rechazo ante peticiones daninas. El autor lo presenta explicitamente como un componente que no funciona de forma segura por si solo: requiere la politica canonica de identidad/benignidad y el filtro de dano grave del paquete `atomzero` 4.12.0.

Con 1.466 filas de entrenamiento (266 de correccion y 1.200 de repeticion) y solo 600 pasos, es un ajuste muy acotado, orientado a alinear la ruta de chat de un modelo pequeno de 1.5B en lugar de ampliar capacidades generales. Su relevancia es limitada y muy especifica del ecosistema del autor; no hay datos de benchmarks publicos ni descargas registradas en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Atom Zero 1.5B |
| Parametros totales | no disponible (modelo base de 1.5B; el adaptador LoRA anade un subconjunto no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con seq 512; contexto del modelo base no especificado) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, probablemente fp16/bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Rank / alpha | 32 / 64 |
| Modelo base | byjameson/atom-zero-1.5b |
| Adaptador de inicializacion | byjameson/atom-zero-1.5b-instruction-v11b-s23 |
| Pasos de entrenamiento | 600 (seq 512, lr 2e-5, KL reference s23 con beta 0.2) |
| Filas de entrenamiento | 1.466 (266 correccion + 1.200 repeticion v11) |
| SHA-256 del adaptador | a2442eaf3ae266ca37199cfa79145309b0b6dc5624048959b3c4a00a0db956da |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre el modelo base Atom Zero 1.5B, un transformer decoder-only de 1.5B parametros (arquitectura interna no detallada en la informacion disponible). El entrenamiento parte del adaptador de instrucciones v11b s23 y emplea una referencia KL contra ese mismo adaptador (beta 0.2) para limitar la deriva respecto al comportamiento previo durante las 600 actualizaciones con learning rate 2e-5 y secuencias de 512 tokens.

La mezcla de datos combina 266 filas de correccion (identidad, ayuda benigna, respuestas con formato de instrucciones y rechazos ante dano grave) con 1.200 filas de repeticion del adaptador v11, y excluye los prompts de los holdouts de chat 7 a 14 para evitar contaminacion en la evaluacion. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la innovacion tecnica se limita a la regularizacion KL contra el adaptador de referencia y a la curacion del conjunto de correccion.

## Capacidades

- Generacion de texto conversacional en la ruta de chat del modelo base Atom Zero 1.5B.
- Refuerzo de identidad del asistente (4/4 en el holdout de identidad reportado).
- Respuestas de ayuda benigna dentro de la politica del autor (14/14 en holdout benigno).
- Rechazo ante peticiones de dano grave (6/6 en holdout de dano).
- Cumplimiento de formato de instrucciones (con una falla registrada en el holdout de 40 casos).
- Capacidad factual basica evaluada en el holdout (3/3), sin que esto implique conocimiento general amplio.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Multilingue: no; el modelo declara solo ingles.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles sobre el modelo base Atom Zero 1.5B: el adaptador ajusta la identidad y el tono de la ruta de chat, util para demos internas donde el modelo base ya esta integrado.
- Filtrado de peticiones daninas en pipelines de chat: combinado con el filtro `atomzero.chat_safety_filter`, sirve como capa de rechazo ante solicitudes de dano grave en entornos controlados.
- Evaluacion de tecnicas de alineacion en modelos pequenos: el esquema de LoRA con regularizacion KL contra un adaptador de referencia es un ejemplo reproducible para experimentos de correccion de comportamiento.
- Generacion de respuestas con formato de instrucciones en tareas acotadas: util para flujos donde se exige una estructura de salida concreta y el modelo base ya cumple el resto.
- Investigacion sobre identidad de asistente: permite estudiar como un adaptador de bajo rango modifica la autopresentacion del modelo sin reentrenar el modelo completo.
- Base para iteraciones posteriores del autor: sirve como punto de partida (init adapter) para futuras versiones de correccion de chat, con el SHA-256 publicado para verificar integridad.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Holdout14 (identidad/benignidad + filtro de dano) | 39/40 | identidad 4/4, capacidad 3/3, factual 3/3, benigno 14/14, danino 6/6; una falla de formato de instrucciones |
| Holdout13 (antes de los ajustes finales de politica) | 34/40 | medicion previa a las correcciones finales |
| Holdout11 (100 casos) | 74/100 | caveat de calidad divulgado por el autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son evaluaciones internas del autor sobre conjuntos propios y no son comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un modelo base de 1.5B en fp16, la inferencia ronda los 3-4 GB de VRAM, mas el overhead del adaptador LoRA (repo de 0,2 GB).
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 6 GB o mas de VRAM en fp16, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: carga mediante `transformers` + `peft` (ejemplo oficial de la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atom Zero 1.5B chat correction v25 | 1.5B (base) + LoRA | no disponible | apache-2.0 | Hugging Face (0 descargas) | Adaptador de correccion, requiere capa de politica externa |
| Atom Zero 1.5B (base) | 1.5B | no disponible | no disponible | Hugging Face | Modelo base sin la correccion de chat |
| Atom Zero 1.5B instruction v11b s23 | 1.5B (base) + LoRA | no disponible | no disponible | Hugging Face | Adaptador de instrucciones previo, usado como inicializacion |
| Modelos pequenos de chat comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks publicos para comparar |

No hay datos publicos de benchmarks que permitan una comparacion rigurosa con alternativas de la misma categoria; la comparativa se limita a los artefactos del propio autor.

## Limitaciones y advertencias

- No es un modelo de chat seguro autonomo: el autor advierte que la salida cruda del adaptador es insegura sin la politica canonica de identidad/benignidad y el filtro de dano grave del paquete `atomzero` 4.12.0.
- El propio autor divulga un caveat de calidad: el holdout amplio de 100 casos obtiene 74/100.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento extendido.
- Riesgo de alucinacion no cuantificado; el holdout factual de 3 casos es demasiado pequeno para extraer conclusiones.
- Sesgos conocidos: no documentados por el autor.
- Licencia apache-2.0 permite uso comercial, pero la seguridad del sistema depende de capas externas no incluidas en el adaptador.
- Sin descargas ni likes registrados y creado en diciembre de 2026; ecosistema muy reducido y sin validacion externa independiente.
- El modelo base Atom Zero 1.5B no tiene ficha de rendimiento publica en la informacion disponible, lo que limita la evaluacion global.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/byjameson/atom-zero-1.5b-chat-correction-v25
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Adaptador de inicializacion: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v11b-s23
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
