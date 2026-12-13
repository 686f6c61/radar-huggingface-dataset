# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit

## Resumen

LitAgent-Single-SFT-9B es un modelo multimodal de tipo image-text-to-text desarrollado por el Allen Institute for AI (allenai) y publicado bajo el identificador `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`. Esta ficha concreta, `divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit`, es una conversion a formato MLX con cuantizacion de 6 bits realizada por el usuario divinetribe (Matt Macosko), pensada para ejecutar el modelo en Macs con Apple Silicon. La torre de vision se mantiene intacta en la conversion, de modo que el modelo conserva sus capacidades de comprension de imagenes.

El modelo se apoya en la arquitectura `Qwen3_5ForConditionalGeneration` (familia qwen3_5), con 9.409.813.744 parametros reales segun los tensores safetensors (la model card cita 9,7B). El repositorio ocupa 8,2 GB repartidos en 2 shards y 1260 tensores. La conversion se realizo con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26 y transformers 5.24.1.

Su relevancia practica es acotada pero clara: ofrece una via para ejecutar un modelo multimodal de ~9B en hardware de consumo Apple (unified memory de 16 GB o mas), con un rendimiento medido de 75,2 tokens/s en texto y 9,1 GB de memoria pico en un MacBook Pro M5 de 128 GB. No es un modelo de proposito general de gran escala, sino una pieza de infraestructura para despliegue local en el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), transformer multimodal con torre de vision |
| Parametros totales | 9.409.813.744 (segun safetensors); la model card cita 9,7B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (esta version); existe build GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai, licencia `other`) |
| Formato de pesos | safetensors en formato MLX (2 shards, 8,2 GB, 1260 tensores) |

## Arquitectura y entrenamiento

El modelo base es un `Qwen3_5ForConditionalGeneration`, es decir, un transformer multimodal de la familia Qwen 3.5 con una torre de vision acoplada para tareas image-text-to-text. Esta version concreta no aporta entrenamiento propio: es una conversion de pesos del modelo de allenai a MLX con cuantizacion de 6 bits y group size 64, manteniendo la torre de vision sin cuantizar de forma destructiva. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica de esta ficha es la propia conversion: empaqueta un modelo de ~9,4B parametros en 8,2 GB y lo hace ejecutable en Apple Silicon mediante mlx-vlm, con la torre de vision operativa. El autor indica que la cuantizacion de 6 bits queda cerca de la calidad de 8 bits con un cuarto menos de tamano, aunque no aporta metricas comparativas que respalden esa afirmacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta image-text-to-text (descripcion de escenas, formas, colores y texto en imagen).
- Razonamiento aritmetico basico (el autor verifica "17 x 23 = 391" en decodificacion greedy).
- Modo solo texto: funciona con `num_images=0` y sin argumento `image`.
- Integracion con mlx-vlm (Python) y con LM Studio en Mac usando el motor MLX.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Asistente local en Mac para tareas de vision: el modelo puede describir imagenes, leer texto incrustado y responder preguntas sobre capturas o fotos, ejecutandose integramente en un Mac con 16 GB o mas de memoria unificada.
- Prototipado rapido de pipelines multimodales: con `mlx-vlm` y unas pocas lineas de Python se puede montar un prototipo image-text-to-text sin GPU dedicada, util para validar ideas antes de pasar a produccion.
- Automatizacion de catalogacion de imagenes: clasificar y describir lotes de imagenes (productos, documentos escaneados) en local, evitando enviar datos a servicios en la nube.
- Asistencia en escritorio con LM Studio: integrado como modelo MLX en LM Studio, sirve para consultas conversacionales y descripcion de imagenes desde una interfaz grafica en macOS.
- Tareas de razonamiento y calculo sencillo en local: operaciones aritmeticas y preguntas de conocimiento general en un entorno sin conexion, aprovechando el throughput de ~75 tokens/s.
- Base para fine-tuning o experimentation sobre Qwen 3.5 en Apple Silicon: al estar en MLX y con la torre de vision intacta, sirve como punto de partida para probar adaptaciones ligeras en hardware de consumo.
- Despliegue en entornos no Apple: mediante el build GGUF del mismo autor (`divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF`) para Windows, Linux, Nvidia o AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las pruebas del autor en un MacBook Pro M5 de 128 GB con mlx-vlm y decodificacion greedy:

| Metrica | Valor |
|---|---|
| Throughput en texto | 75,2 tokens/s |
| Throughput con imagen | 75,1 tokens/s |
| Memoria pico | 9,1 GB |
| Prueba de texto ("17 x 23") | correcta (391) |
| Prueba de vision (formas y texto) | correcta (descripcion de circulo rojo, cuadrado azul y texto) |

## Requisitos de hardware

- Memoria unificada estimada: 16 GB o mas en Apple Silicon (requisito indicado por el autor); memoria pico medida de 9,1 GB durante la inferencia.
- Hardware: cualquier Mac con Apple Silicon (M1 o posterior). El autor probo en un MacBook Pro M5 de 128 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica a esta build MLX; para Nvidia o AMD debe usarse el build GGUF del mismo autor.
- Cabe en GPU de consumo Apple: si, en cualquier Mac Apple Silicon con 16 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-vlm` (Python) y LM Studio con motor MLX en macOS; el build GGUF cubre llama.cpp/Ollama y similares en otras plataformas.
- Latencia y throughput: ~75 tokens/s en texto y ~75 tokens/s con imagen, medidos en M5 con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B MLX 6-bit (esta ficha) | 9,4B | no disponible | MLX safetensors | other | Hugging Face (64 descargas) |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | ~9,7B | no disponible | safetensors (original) | other | Hugging Face |
| divinetribe/LitAgent-Single-SFT-9B GGUF (mismo autor) | ~9,7B | no disponible | GGUF | other | Hugging Face |
| Qwen3.5 multimodal de referencia | no disponible | no disponible | safetensors | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no se especifican los terminos exactos en la informacion disponible; es imprescindible revisar la licencia del modelo base de allenai antes de cualquier uso comercial.
- Modelo base de investigacion de allenai con identificador que sugiere una fase SFT concreta; no hay garantias de calidad general fuera de las pruebas puntuales del autor.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de error.
- La cuantizacion de 6 bits puede degradar ligeramente la calidad respecto al modelo original; el autor afirma que queda cerca de 8 bits, pero no aporta metricas.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento multilingue.
- Longitud de contexto no disponible: no se debe asumir una ventana larga para conversaciones o documentos extensos.
- Build especifica para Apple Silicon (MLX); en otras plataformas requiere el build GGUF.
- Sin soporte documentado de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes.
- Repositorio con pocas descargas (64) y sin likes: ecosistema de validacion muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor en GitHub: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
