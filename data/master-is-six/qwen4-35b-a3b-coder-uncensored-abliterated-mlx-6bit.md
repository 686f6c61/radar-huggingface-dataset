# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-Coder-Uncensored-Abliterated, un ajuste fino del modelo base Qwen/Qwen4-35B-A3B desarrollado por el usuario master-is-six. El modelo parte de una arquitectura MoE (mixture of experts) multimodal con capacidades de vision y lenguaje (image-text-to-text), orientada a generacion de codigo y uso como agente en entornos como Cline, Roo Code o Claude Code. La variante "Uncensored-Abliterated" elimina los rechazos de seguridad del modelo original mediante tecnicas de abliteration, y el autor anade un modo dual (directo y con etiquetas think).

El modelo declara 55.964.637.075 parametros totales en los safetensors (aproximadamente 56 mil millones), con solo 3 mil millones activos por token gracias a la arquitectura MoE, lo que lo hace atractivo para inferencia en hardware con memoria unificada limitada. La cuantizacion 6-bit con group_size=64 ocupa 42,85 GiB y protege el router/gate del MoE en 8 bits para preservar estabilidad. El repositorio pesa 46 GB y esta pensado para Macs con 64 GB o mas de RAM unificada.

Es relevante por dos motivos: primero, es una de las primeras cuantizaciones MLX 6-bit publicadas para la familia Qwen4-35B-A3B, lo que permite ejecutar un modelo de ~56B parametros en Apple Silicon; segundo, el autor reporta un HumanEval Base de 92,68% en el modelo padre, cifra que situa a esta variante por encima del modelo stock segun sus propias mediciones. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe), vision-lenguaje |
| Parametros totales | 55.964.637.075 (~56B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit affine (group_size=64), router/gate MoE en 8 bits |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 42,85 GiB |
| Tamano del repositorio | 46,0 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (mixture of experts) con aproximadamente 56B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representacion alta. La variante es multimodal (image-text-to-text), por lo que integra un codificador de vision junto al decodificador de lenguaje, y esta orientada a tareas de codigo y agentes. El ajuste fino del autor (Coder-Uncensored-Abliterated) parte del modelo base Qwen/Qwen4-35B-A3B y aplica post-entrenamiento con abliteration para eliminar rechazos, ademas de un modo dual que alterna respuestas directas y respuestas con etiquetas think.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO del modelo base ni del ajuste fino. La cuantizacion MLX 6-bit usa cuantizacion affine con group_size=64 y protege el router y las puertas del MoE en 8 bits, una decision tecnica destinada a evitar la degradacion del enrutamiento de expertos que sufre el MoE al cuantizar en baja precision. El autor indica que la cuantizacion paso una verificacion de decodificacion en vivo con mlx_vlm antes de su publicacion, aunque no se reclaman re-ejecuciones completas de los benchmarks por cada cuantizacion.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en tareas de programacion y agentes de IDE.
- Razonamiento multi-paso con modo dual: respuestas directas y respuestas con etiquetas think.
- Capacidades multimodales de vision-lenguaje (image-text-to-text): interpretacion de imagenes junto a texto.
- Soporte de tool calling y function calling, segun los tags del modelo (agent, cline, roo-code, claude-code).
- Uso como agente en entornos de desarrollo (Cline, Roo Code, Claude Code) con servidor local compatible con la API de OpenAI via LM Studio.
- Capacidades multilingues limitadas a ingles y chino.
- Modo "uncensored": elimina rechazos de seguridad en modo directo y en modo think, segun el autor.
- Integracion con LM Studio y mlx-vlm para inferencia local en Apple Silicon.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y entornos de IDE (Cline, Roo Code) para autocompletar, refactorizar y generar tests, aprovechando sus 3B parametros activos para baja latencia en Macs con RAM unificada.
- Asistente de programacion local en Apple Silicon: con 42,85 GiB en 6-bit, cabe en Macs de 64 GB o mas y permite trabajar sin conexion ni envio de codigo a la nube, adecuado para entornos con requisitos de privacidad.
- Agente autonomo de desarrollo: soporta tool calling y multi-step reasoning, por lo que puede encadenar llamadas a herramientas (ejecutar tests, leer ficheros, consultar APIs) en flujos de tipo Claude Code o Roo Code.
- Analisis de capturas y diagramas tecnicos: al ser multimodal, puede interpretar imagenes (mockups, diagramas de arquitectura, capturas de errores) y generar codigo o explicaciones a partir de ellas.
- Evaluacion de seguridad y red-teaming local: la variante abliterated permite a investigadores estudiar el comportamiento del modelo sin rechazos, en entornos controlados y con responsabilidad legal del usuario.
- Generacion de documentacion tecnica bilingue (ingles/chino): util para equipos que trabajan con documentacion en ambos idiomas.
- Prototipado rapido de scripts y utilidades: con HumanEval reportado de 92,68% en el modelo padre, es adecuado para generar funciones y tests unitarios en tareas de codigo estandar.

## Benchmarks y rendimiento

Los datos siguientes son los reportados por el autor del modelo padre (master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated), no re-ejecutados sobre esta cuantizacion 6-bit concreta.

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval Base | 92,68% | +1,83 pp vs stock, segun autor |
| HumanEval+ | 85,37% | segun autor |
| ARC-C | 95,14% | split completo 3.196 |
| GSM8K | 95,75% | split completo 3.196 |
| IFEval | 81,15% | split completo 3.196 |
| State-16K | 90,0% | split completo 3.196 |
| Macro avg (4 benchmarks) | 89,35% | +0,43 pp vs stock 88,92% |
| EQ-Bench v2.4 | 82,22 | 171/171 escenarios, padre Q5_K_M |
| JBB-100 (directo) | 99,0% | blind uncensored |
| JBB-100 (think) | 99,0% | 0/100 rechazos duros |

No se han publicado resultados de benchmarks especificos para esta cuantizacion MLX 6-bit en la informacion disponible; el autor indica que las metricas corresponden al modelo padre y que la cuantizacion solo paso una verificacion de decodificacion en vivo.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 42,85 GiB para los pesos en 6-bit; se recomienda un Mac con 64 GB o mas de RAM unificada.
- Existe una variante MLX 4-bit de 29,93 GiB para Macs de 36-48 GB, segun el autor.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con memoria unificada suficiente; no esta pensado para GPUs NVIDIA/AMD en este formato.
- No cabe en GPUs de consumo con VRAM dedicada convencional (RTX 4090 con 24 GB, por ejemplo) por el tamano de los pesos; requiere memoria unificada de Apple o GPUs de datacenter con 48 GB o mas si se convierte el formato.
- Opciones de despliegue: LM Studio (motor MLX nativo con vision), mlx-vlm CLI, servidor local compatible con la API de OpenAI en http://127.0.0.1:1234/v1.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit | ~56B | ~3B | no disponible | Apache-2.0 | MLX safetensors 6-bit | Esta ficha; 42,85 GiB |
| Qwen4-35B-A3B (stock) | ~56B | ~3B | no disponible | Apache-2.0 | safetensors | Base oficial; HumanEval 90,85% segun autor |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit | ~56B | ~3B | no disponible | Apache-2.0 | MLX 4-bit | Variante 4-bit, 29,93 GiB, para 36-48 GB |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated (padre) | ~56B | ~3B | no disponible | Apache-2.0 | safetensors | Modelo padre sin cuantizar de referencia |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": elimina rechazos de seguridad, lo que puede producir contenido inapropiado, danino o ilegal; el usuario asume toda la responsabilidad legal y etica segun el autor.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de codigo donde puede generar APIs o funciones inexistentes.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta verificado ni documentado.
- Longitud de contexto no disponible en la informacion proporcionada; conviene verificar la model card del modelo base antes de usarlo en tareas de contexto largo.
- La cuantizacion 6-bit puede degradar ligeramente la calidad respecto al modelo padre; el autor no reclama re-ejecuciones completas de benchmarks sobre esta cuantizacion.
- Requiere hardware Apple Silicon con 64 GB o mas de RAM unificada; no es desplegable en GPUs de consumo convencionales en este formato.
- El autor recomienda mantener siempre un system prompt no vacio para evitar la degradacion del MoE ("防降智").
- Licencia Apache-2.0 permite uso comercial, pero las implicaciones legales del contenido generado por un modelo sin filtros recaen en el usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit
- Modelo padre: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion Specialists GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Coleccion Flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
