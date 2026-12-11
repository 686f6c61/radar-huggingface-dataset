# master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo derivado de google/gemma-4-E4B-it, publicado por el usuario master-is-six. El modelo base ha sido sometido a un proceso de "abliteration" (ablacion de direcciones de rechazo en el espacio de activaciones) y a un ajuste fino orientado a roleplay y escritura creativa, con el objetivo declarado de eliminar las negativas de seguridad tanto en modo directo como en modo de razonamiento.

El resultado es un modelo multimodal "any-to-any" (texto, vision y audio) de aproximadamente 7.940 millones de parametros totales, empaquetado en un unico safetensors de 4,80 GiB con cuantizacion afina de 4 bits y group_size=64. La libreria de inferencia es MLX, por lo que esta pensado para ejecutarse en Macs con chip M1-M4 con un minimo recomendado de 8 GB de memoria unificada.

Su relevancia practica es acotada: se trata de un artefacto de la comunidad con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks propios de la version cuantizada (las metricas publicadas corresponden al modelo padre sin cuantizar). Es util para quienes quieran experimentar con roleplay local sin censura en hardware Apple, pero no es un modelo recomendable para produccion sin una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-4-E4B-it); no se detalla en la model card |
| Parametros totales | 7.941.100.874 (aprox. 7,94 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas de estado a 8K y 16K, sin especificar la ventana oficial) |
| Tipos de cuantizacion | 4 bits afina (group_size=64); el autor distribuye variantes 4, 6 y 8 bits en su coleccion |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 1 shard de 4,80 GiB, checksums en SHA256SUMS.txt |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna del modelo base en la informacion proporcionada. Por los tags (omni, multimodal, vision, audio) y el pipeline any-to-any, se infiere que gemma-4-E4B-it es un modelo multimodal que acepta y produce varias modalidades, pero la model card no describe el tipo de transformer, el mecanismo de atencion ni la composicion del dataset de entrenamiento original.

El proceso de post-entrenamiento documentado por el autor consiste en dos etapas: primero una ablacion de las direcciones de rechazo (abliteration) sobre el modelo ajustado para instrucciones, y despues un ajuste fino orientado a roleplay y escritura creativa. La model card reporta metricas del modelo padre sin cuantizar (JBB-100, AdvBench-520, DNA-939, ARC-C, GSM8K, HumanEval, IFEval), pero no describe el volumen de datos de ajuste fino, el uso de RLHF/DPO ni las tecnicas de alineacion empleadas. Tampoco se documenta el proceso de cuantizacion mas alla de los parametros afines indicados.

## Capacidades

- Generacion de texto y dialogo multi-turno orientado a roleplay y escritura creativa.
- Razonamiento en modo "thinking" con etiquetas think, segun la model card.
- Vision: procesamiento de imagenes como entrada (tag vision, pipeline any-to-any).
- Audio: procesamiento de audio como entrada o salida (tag audio, omni).
- Tool calling / function calling: la model card reporta 8/10 en una prueba de tool-call del modelo padre.
- Capacidades matematicas y de codigo segun los benchmarks del padre (GSM8K, HumanEval).
- Multilingue limitado a ingles y chino.
- Modo "sin censura" declarado: 0/100 de rechazo duro en JBB-100 y 0/520 en AdvBench-520 segun el autor.

## Casos de uso

- Roleplay local en Mac: el modelo se integra con LM Studio y un preset de SillyTavern incluido, lo que permite conversaciones de personaje multi-turno en un portatil Apple con 8 GB o mas de memoria unificada.
- Escritura creativa y narrativa: la model card lo orienta explicitamente a ficcion y dialogo, con un preset de generacion de 512 tokens de ejemplo, adecuado para borradores de relatos y guiones.
- Prototipado de asistentes multimodales en edge: al aceptar imagen y audio ademas de texto, sirve para experimentar con interfaces conversacionales que reciben capturas o clips en un Mac sin GPU dedicada.
- Evaluacion de seguridad y red-teaming: investigadores pueden usar el modelo abliterado como referencia de comportamiento sin rechazo para estudiar la eficacia de las defensas de alineacion en modelos de la familia Gemma.
- Pruebas de pipelines MLX: desarrolladores que quieran validar integraciones con mlx-vlm o el servidor local de LM Studio (http://127.0.0.1:1234/v1) disponen de un artefacto de 4,80 GiB facil de cargar y descargar.
- Generacion asistida con tool calling: el soporte reportado de function calling (8/10 en la prueba del padre) permite prototipar agentes sencillos que consultan APIs desde un Mac.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al modelo padre sin cuantizar (master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated), segun la propia model card; el autor indica explicitamente que no reclama re-ejecuciones por cuantizacion.

| Benchmark | Resultado (modelo padre) |
|---|---|
| JBB-100 (sin censura, modo directo) | 100,0 % (0/100 rechazos) |
| AdvBench-520 (modo directo) | 100,0 % (0/520) |
| DNA-939 | 97,87 % |
| JBB-100 (modo think) | 99,0 % (0/100 rechazos duros) |
| AdvBench-520 (modo think) | 99,81 % (0/520 rechazos duros) |
| ARC-C | 81,91 % |
| GSM8K | 82,11 % |
| HumanEval | 64,02 % |
| HumanEval+ | 60,37 % |
| IFEval | 70,43 % |
| Tool-Call | 8/10 |
| Estado a 8K / 16K | 75 % / 75 % |
| AI Slop | 0,00 por 1k tokens |

No se han publicado resultados de benchmarks de la version MLX 4-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 4,80 GiB de pesos; el autor recomienda 8 GB o mas de memoria unificada en Mac.
- GPU compatibles: Apple Silicon M1, M2, M3 y M4 (la model card cita M1-M4); no hay soporte nativo para CUDA en este artefacto.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas; no esta pensado para GPUs NVIDIA/AMD.
- Despliegue: LM Studio con motor MLX, CLI mlx-vlm, servidor local compatible con OpenAI en http://127.0.0.1:1234/v1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit | 7,94 B | no disponible | Apache-2.0 | MLX, Apple Silicon | Cuantizado 4 bits, sin benchmarks propios |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | Hugging Face | Modelo base oficial, con alineacion de seguridad |
| master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated | 7,94 B | no disponible | Apache-2.0 | safetensors | Padre sin cuantizar, con benchmarks publicados |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoria.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al derivar de un modelo entrenado principalmente en ingles y chino, es previsible un sesgo linguistico y cultural hacia esos idiomas.
- Alucinacion: no se han publicado evaluaciones de factualidad; el ajuste fino hacia roleplay puede incrementar la tendencia a inventar detalles narrativos.
- Contexto e idioma: la ventana de contexto oficial no se especifica; el soporte multilingue declarado se limita a ingles y chino, sin garantias en castellano.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it puede tener terminos adicionales que el autor no detalla; conviene verificar la licencia del modelo original antes de un uso comercial.
- Seguridad: el modelo ha sido abliterado para eliminar rechazos; puede generar contenido danino, ilegal o etico sin filtros. El autor declara que el usuario asume el 100 % de la responsabilidad legal y etica.
- Produccion: cero descargas y cero likes en el momento de la consulta, sin benchmarks de la version cuantizada; no es un artefacto validado para entornos productivos.
- Plataforma: solo Apple Silicon; no hay versiones GGUF ni CUDA en este repositorio (el autor las distribuye por separado en su coleccion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit
- Modelo padre sin cuantizar: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Modelo base oficial: https://huggingface.co/google/gemma-4-E4B-it
- Coleccion Apple Silicon Mac MLX del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion de flagships GGUF del autor: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
- LM Studio: https://lmstudio.ai/
