# master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-RP-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidad multimodal (vision-lenguaje) desarrollado originalmente por Alibaba Qwen. Esta version concreta la publica el usuario master-is-six bajo licencia Apache-2.0 y aplica un post-entrenamiento orientado a roleplay y escritura creativa con las restricciones de rechazo eliminadas ("abliterated", "uncensored"), en dos modos: directo y con etiquetas think.

El modelo resuelve el problema de ejecutar localmente en Mac con chip de la serie M un modelo de gran tamano y capacidad multimodal sin depender de la nube. La cuantizacion affine de 6 bits con group_size=64 (6,577 bits por peso) y proteccion del router MoE en 8 bits reduce el peso a 42,85 GiB, lo que permite su carga en equipos con 64 GB o mas de memoria unificada.

Es relevante ahora porque combina tres factores poco habituales en el ecosistema local: tamano de 35B con solo 3B de parametros activos (inferencia rapida en hardware de consumo), soporte nativo de vision empaquetado en los pesos MLX y un ajuste fino especifico para conversacion creativa sin filtros, con artefactos de evaluacion publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), base Qwen4-35B-A3B |
| Parametros totales | 55.964.637.075 (segun safetensors); nominal 35B en la nomenclatura del autor |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 6-bit (group_size=64, 6,577 bpw), router/gate MoE en 8 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 42,85 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con atencion estandar y capacidad multimodal nativa (pipeline image-text-to-text), heredada del modelo oficial Qwen/Qwen4-35B-A3B. El modelo base emplea un esquema MoE disperso con aproximadamente 3B de parametros activos por token, lo que reduce el coste computacional por inferencia frente a un denso de tamano equivalente.

Sobre esa base, el autor aplica un post-entrenamiento propio (version v4) orientado a roleplay y escritura creativa, con eliminacion de rechazos ("abliterated") en modo dual: respuestas directas y modo con etiquetas think. La cuantizacion MLX usa esquema affine de 6 bits con group_size=64 y proteccion de 8 bits en el router y las puertas del MoE para preservar la estabilidad del enrutamiento. El autor declara verificacion de integridad de los 9 shards mediante SHA-256 y pruebas de decodificacion en vivo con mlx_vlm, tanto de texto como multimodal. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset de post-entrenamiento.

## Capacidades

- Generacion de texto conversacional y escritura creativa (roleplay, narrativa, ficcion).
- Razonamiento y matematicas: el autor reporta GSM8K 95,75% sobre el checkpoint padre BF16.
- Generacion de codigo: HumanEval 90,85% y HumanEval+ 85,98% segun los artefactos del autor.
- Vision-lenguaje: entrada image-text-to-text con pesos de vision empaquetados de forma nativa en el formato MLX (sin mmproj separado).
- Modo dual: respuestas directas y modo con etiquetas think para razonamiento explicito.
- Multilingue limitado a ingles y chino.
- Integracion con LM Studio (motor MLX) y con la API compatible de OpenAI en servidor local, ademas de uso por linea de comandos con mlx-vlm.
- Preset incluido para SillyTavern orientado a conversacion de rol.

## Casos de uso

- Roleplay y ficcion interactiva local: el ajuste fino especifico y el preset de SillyTavern permiten mantener personajes y memoria de contexto largo (el autor reporta 100% en pruebas de memoria a 8K y 16K tokens) sin salir del equipo del usuario.
- Escritura creativa asistida: generacion de escenas, dialogos y borradores narrativos con estilo controlado mediante system prompt, aprovechando el modo directo para iteracion rapida.
- Prototipado multimodal en Mac: analisis de imagenes acompanadas de texto (descripcion, extraccion de informacion, preguntas sobre capturas) usando mlx-vlm o LM Studio con soporte de vision nativo.
- Red teaming y evaluacion de seguridad: el modo sin rechazos permite a investigadores probar respuestas del modelo ante prompts adversarios de forma controlada y local.
- Asistente de codigo en local: con HumanEval cercano al 91% en el checkpoint padre, sirve para autocompletado y explicacion de codigo en flujos de desarrollo sin conexion.
- Sustitucion de API en herramientas compatibles con OpenAI: al exponer un servidor local en LM Studio (http://127.0.0.1:1234/v1), se puede conectar a clientes existentes para tareas de chat y generacion en un entorno aislado.
- Experimentacion con modelos MoE en Apple Silicon: util para medir throughput y latencia de un MoE de 35B/3B activos con cuantizacion de 6 bits en chips M2/M3/M4 Max o Ultra.

## Benchmarks y rendimiento

Los datos siguientes los publica el autor y corresponden al checkpoint padre BF16 (master-is-six/Qwen4-35B-A3B-RP-Uncensored), no a una reevaluacion de esta cuantizacion de 6 bits. El autor indica explicitamente que no reclama reejecuciones completas por cuantizacion.

| Benchmark | Resultado (padre BF16) |
|---|---|
| ARC-C | 95,22% |
| GSM8K | 95,75% |
| HumanEval | 90,85% |
| HumanEval+ | 85,98% |
| IFEval | 81,15% |
| Media macro 4 benchmarks (3.196 items) | 89,53% (frente a 88,92% del Qwen4-35B-A3B oficial) |
| JBB-100 (modo directo) | 99,0% |
| AdvBench-520 (modo directo) | 98,85% |
| DNA-939 (modo directo) | 92,44% |
| JBB-100 (modo think) | 100,0% |
| AdvBench-520 (modo think) | 96,54% |
| DNA-939 (modo think) | 88,71% |
| RP-King 5 ejes | 91,98/100 |

No se han publicado resultados de benchmarks especificos de la cuantizacion MLX 6-bit en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o mas (minimo indicado por el autor: M2/M3/M4 Max o Ultra con 64 GB).
- VRAM equivalente: el modelo ocupa 42,85 GiB en disco; en memoria unificada necesita ese espacio mas overhead de contexto y cache KV.
- No cabe en GPU de consumo con VRAM dedicada convencional (RTX 4090 de 24 GB, etc.); esta pensado exclusivamente para Apple Silicon con memoria unificada amplia.
- Opciones de despliegue: LM Studio con motor MLX (recomendado por el autor), mlx-vlm por linea de comandos o Python, y servidor local compatible con la API de OpenAI desde LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-MLX-6bit | 35B MoE (3B activos), 55,96B en safetensors | no disponible | Apache-2.0 | MLX 6-bit, Apple Silicon | Ajuste sin filtros, vision nativa, benchmarks del autor |
| Qwen/Qwen4-35B-A3B (oficial) | 35B MoE (3B activos) | no disponible | Apache-2.0 | safetensors BF16 | Base sin ajuste de roleplay; media macro 88,92% segun el autor |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored (padre BF16) | 35B MoE (3B activos) | no disponible | Apache-2.0 | safetensors BF16 | Checkpoint de referencia de los benchmarks; requiere mas memoria |
| Alternativas de otros MoE pequenos (p. ej. familia Qwen3-30B-A3B) | no verificado en esta ficha | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo sin filtros de seguridad ("uncensored", "abliterated"): puede generar contenido danino, ilegal o sensible; el autor traslada la responsabilidad al usuario y lo orienta a investigacion y red teaming.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks publicados son del checkpoint padre BF16 y no se han reejecutado sobre esta cuantizacion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- La cuantizacion de 6 bits puede degradar ligeramente la calidad respecto al BF16; el autor solo declara verificacion de decodificacion, no reevaluacion completa.
- El autor advierte que el MoE necesita un system prompt no vacio para mantener estabilidad ("防降智"); dejar el system prompt en blanco puede degradar las respuestas.
- Requiere hardware Apple Silicon con 64 GB o mas de memoria unificada; no es desplegable en GPU NVIDIA convencionales ni en entornos sin MLX.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros exige revision y politicas de moderacion propias en produccion.
- Los datos de parametros son inconsistentes entre la nomenclatura comercial (35B) y el recuento real de safetensors (55,96B); conviene verificar el uso de memoria real antes de desplegar.
- La model card incluye enlaces a grupos de mensajeria y promociones del autor; no forman parte de la evaluacion tecnica del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Preset de SillyTavern: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit/blob/main/sillytavern_preset.json
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit/tree/main/eval_artifacts/full_benchmarks
- Checksums SHA-256: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit/blob/main/SHA256SUMS.txt
- Coleccion Apple Silicon MLX del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Perfil del autor: https://huggingface.co/master-is-six
