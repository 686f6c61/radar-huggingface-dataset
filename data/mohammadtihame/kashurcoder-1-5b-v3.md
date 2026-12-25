# mohammadtihame/KashurCoder-1.5B-v3

## Resumen

KashurCoder-1.5B-v3 es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por Mohammad Tihame y distribuido en Hugging Face. El modelo esta orientado a tareas de generacion de codigo, razonamiento e instrucciones en ingles, con especial enfasis en reducir alucinaciones y mantener un comportamiento de identidad consistente. Se publica en formato MLX cuantizado a 4 bits, pensado para ejecutarse en Apple Silicon.

El modelo parte de la arquitectura Qwen2ForCausalLM del Qwen2.5-Coder-1.5B-Instruct (28 capas, hidden_size 1536, intermediate_size 8960, GQA con 12 cabezas de consulta y 2 de clave/valor) y aplica un adaptador LoRA de rango 8 sobre las ultimas 16 capas (5,28M parametros entrenables). El checkpoint resultante ocupa aproximadamente 828 MB y requiere unas 1,12 GB de memoria unificada en inferencia, con una ventana de contexto de 32.768 tokens.

Es relevante ahora porque propone un asistente de codigo muy compacto y ejecutable en hardware de consumo Apple, con metricas declaradas por el autor que mejoran de forma notable sobre el modelo base en una suite propia de 140 items (85,0% frente a 56,4% del base). No obstante, el modelo tiene 0 descargas y 1 like en el momento de la consulta, y todas las metricas son no verificadas por terceros, por lo que debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (28 capas, hidden_size 1536, intermediate_size 8960, GQA 12/2) |
| Parametros totales | 1,5B (modelo base); adaptador LoRA de 5,28M parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 4-bit affine MLX (bits: 4, group_size: 64) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit); tamano del repo 0,9 GB, model.safetensors ~828 MB |

Datos adicionales: vocabulario de 151.936 tokens; memoria pico de inferencia ~1,12 GB en Apple M1; libreria mlx / mlx-lm.

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con Qwen2ForCausalLM. Sobre esa base se aplica un ajuste fino por LoRA de rango 8, escala 16,0 y dropout 0,05 sobre las ultimas 16 capas, lo que da 5,28M parametros entrenables. El checkpoint se distribuye cuantizado a 4 bits en formato affine MLX con group_size de 64.

El autor declara que el ajuste busca aumentar la precision, la concision, el cumplimiento de instrucciones, la resistencia a alucinaciones y la transparencia ante la incertidumbre. La model card menciona un control anti-contaminacion automatizado para excluir del entrenamiento los 100 items de evaluacion no vistos. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo en ingles, orientada a instrucciones.
- Razonamiento y resolucion de problemas en el corto alcance de un modelo de 1,5B.
- Cumplimiento de instrucciones (el autor declara 89% de instruction compliance en su suite).
- Resistencia a alucinaciones y correccion de premisas adversariales (el autor declara 94% y 85% respectivamente).
- Comportamiento de identidad consistente: responde a preguntas sobre su creador y su ajuste fino, sin mencionarse en consultas no relacionadas.
- Compatibilidad con plantillas de chat multi-turno y con plantillas de tool calling segun la model card.
- Plantilla de chat incluida (chat_template.jinja) que aplica un system prompt propio cuando no se proporciona uno.
- Servidor local compatible con la API de OpenAI via `mlx_lm.server`.

## Casos de uso

- Asistente de codigo en local en equipos Apple Silicon: se ejecuta con ~1,12 GB de memoria unificada y permite autocompletado y generacion de funciones en el portatil del desarrollador sin conexion.
- Generacion de funciones y utilidades en Python: por ejemplo, el ejemplo de la model card es una funcion que comprueba si una cadena es palindromo; sirve para tareas de scripting acotadas.
- Explicacion y depuracion de codigo en conversaciones cortas: la ventana de 32.768 tokens permite mantener contexto de varios ficheros pequenos en plantillas de chat.
- Chat de terminal con `mlx_lm.chat`: prototipado rapido interactivo para validar prompts e instrucciones antes de integrar.
- Servidor local compatible con OpenAI: `mlx_lm.server --port 8080` permite integrar el modelo en herramientas que ya hablan con la API de OpenAI (editores, plugins, scripts) sin reescribir clientes.
- Evaluacion de comportamiento de identidad y manejo de incertidumbre: util para investigar como responde un modelo pequeno a preguntas mal formuladas o con premisas falsas, segun las metricas declaradas por el autor.
- Filtrado y validacion de respuestas en pipelines internos: con la resistencia declarada a alucinaciones puede usarse como primera pasada para detectar consultas fuera de alcance, siempre con verificacion posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la suite KashurCoder de 140 items (40 originales + 100 no vistos). condiciones identicas: greedy decoding (temp=0.0, max_tokens=200):

| Modelo | Combinado (140) | Originales (40) | No vistos (100) | Latencia media | Memoria pico |
|---|---:|---:|---:|---:|---:|
| Base (Qwen2.5-Coder-1.5B-Instruct 4-bit) | 79/140 (56,4%) | 27/40 (67,5%) | 52/100 (52,0%) | 1,181 s | 1,10 GB |
| KashurCoder v1 (FT original) | 84/140 (60,0%) | 25/40 (62,5%) | 59/100 (59,0%) | 0,983 s | 1,12 GB |
| KashurCoder v2 | 115/140 (82,1%) | 37/40 (92,5%) | 78/100 (78,0%) | 0,707 s | 1,12 GB |
| KashurCoder v3 (este modelo) | 119/140 (85,0%) | 38/40 (95,0%) | 81/100 (81,0%) | 0,651 s | 1,12 GB |

Otras metricas declaradas para v3: 100% de consistencia de identidad, 94% de resistencia a alucinaciones, 89% de cumplimiento de instrucciones y 85% de correccion de premisas adversariales. Todas sin verificacion independiente.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria pico en inferencia: ~1,12 GB de memoria unificada en Apple M1 segun el autor; modelo de ~828 MB en 4-bit MLX (repo de 0,9 GB).
- GPU recomendadas: Apple Silicon (M1 y posteriores) es el objetivo; el formato MLX no es compatible directamente con GPUs NVIDIA o AMD.
- No apto para GPUs de consumo NVIDIA/AMD sin reconversion (no se ofrece GGUF en la informacion disponible).
- Despliegue: `mlx-lm` (CLI `mlx_lm.chat`), `mlx_lm.server` con API compatible OpenAI; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia declarada: 0,651 s por item en Apple M1 en la suite del autor con greedy decoding; el throughput no se publica.
- No se dispone de datos de despliegue en CUDA ni de estimaciones de VRAM para GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| KashurCoder-1.5B-v3 | 1,5B (LoRA 5,28M) | 32.768 | 4-bit MLX | Apache 2.0 | 85,0% en suite propia (no verificado) | HF, formato MLX |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | 32.768 | bf16, 4-bit y otras (formato Qwen) | Apache 2.0 | 56,4% en la suite del autor | HF, ampliamente usado |
| KashurCoder-1.5B-v2 | 1,5B | no disponible | 4-bit MLX | Apache 2.0 | 82,1% en la suite del autor | HF (checkpoint previo) |

## Limitaciones y advertencias

- Las metricas son declaradas por el autor y marcadas como `verified: false`; no han sido reproducidas por terceros.
- El modelo solo esta publicado para el ecosistema MLX de Apple Silicon; no se ofrecen pesos GGUF, safetensors estandar ni variantes para CUDA.
- Solo soporta ingles; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Modelo de 1,5B en 4 bits: la capacidad de razonamiento y codigo complejo es limitada, especialmente en tareas largas o multi-paso sin verificacion externa.
- Aunque se declara buena resistencia a alucinaciones, sigue siendo un modelo pequeno; cualquier salida en produccion debe validarse.
- Con 0 descargas y 1 like, no hay evidencia comunitaria de uso ni de problemas conocidos.
- La model card no documenta sesgos ni evaluaciones de seguridad; el uso comercial esta permitido por Apache 2.0 pero queda bajo responsabilidad del desplegador.
- La plantilla de chat aplica un system prompt automatico si no se proporciona uno; conviene revisarlo antes de integrar en pipelines que esperan comportamiento distinto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohammadtihame/KashurCoder-1.5B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Licencia (referencia del base): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/blob/main/LICENSE
- Libreria de ejecucion: https://github.com/ml-explore/mlx-lm
