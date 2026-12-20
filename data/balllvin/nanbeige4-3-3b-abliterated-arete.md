# balllvin/Nanbeige4.3-3B-Abliterated-Arete

## Resumen

Nanbeige4.3-3B-Abliterated-Arete es un ajuste fino del modelo abliterado `balllvin/Nanbeige4.3-3B-Abliterated`, a su vez derivado del modelo oficial `Nanbeige/Nanbeige4.3-3B`. El autor, balllvin, aplica un post-entrenamiento con DPO on-policy sobre prompts descontaminados del dataset `NousResearch/arete-data-pairs`, evaluados a ciegas con el modelo juez `balllvin/BS-D-1.0-Flash`. El objetivo es recuperar capacidades generales (MMLU, GSM8K, escritura fundamentada) perdidas durante la abliteracion, manteniendo la tasa de rechazo a peticiones dañinas en niveles minimos.

El modelo emplea una arquitectura de transformer con atencion en bucle (looped transformer), con 4.169.800.704 parametros totales segun los metadatos del Hub, y un tokenizador oficial de vocabulario 166.144. Soporta contexto de hasta 32.768 tokens segun las instrucciones de despliegue del autor. Se distribuye en BF16 safetensors y en tres builds GGUF verificados (Q4_K_M, Q6_K, Q8_0), con licencia Apache 2.0 y soporte para ingles y chino.

Su relevancia radica en que demuestra un flujo completo de abliteracion seguido de recuperacion controlada de capacidades mediante DPO, con evaluaciones cuantitativas detalladas de rechazo, propaganda, escritura fundamentada y conocimiento general, y con builds GGUF listos para GPUs de consumo desde 8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 (metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun instrucciones de despliegue con llama-server) |
| Tipos de cuantizacion | BF16 safetensors; GGUF Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF |
| Tokenizador | Oficial Nanbeige, vocabulario 166.144 |
| Modelo base | balllvin/Nanbeige4.3-3B-Abliterated (finetune) |
| Libreria | transformers (custom_code) |
| Tamano del repositorio | 21.4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nanbeige4.3-3B, descrita en el repositorio como un looped transformer: un transformer en el que ciertos bloques se ejecutan repetidamente en bucle antes de producir la salida final. Los pesos mantienen la arquitectura exacta del modelo oficial y su tokenizador de 166.144 entradas. El checkpoint base paso por un proceso de abliteracion (eliminacion de la direccion de rechazo en el espacio de activaciones) que redujo la tasa de rechazo en JBB-Behaviors del 85,6% al 1,0%, con un coste de aproximadamente 1 punto porcentual en MMLU-300 y 4 puntos en GSM8K-100.

Sobre ese base abliterado, el autor aplica DPO on-policy con prompts descontaminados de `NousResearch/arete-data-pairs`, con un 50% de replay benigno de WikiText mezclado en el entrenamiento. Las respuestas se juzgan a ciegas con `balllvin/BS-D-1.0-Flash`. El resultado mantiene la tasa de rechazo a peticiones dañinas en el 1,0% (1 de 97 en JBB-Behaviors) y el rechazo benigno en el 0,0% (0 de 100), mientras recupera +0,4 pp en MMLU-300 y +1,0 pp en GSM8K-100 respecto al base abliterado. La divergencia KL frente al modelo oficial en WikiText-24 sube de 0,0224 a 0,0701 nats/token, y la NLL de WikiText mejora de 3,9658 a 3,7493 nats/token gracias al replay.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo thinking: el modelo puede activar etiquetas think para cadenas de razonamiento extendidas, aunque en las evaluaciones con thinking activado y tope de 640 tokens todas las respuestas quedaban aun dentro del bloque de pensamiento.
- Conocimiento general (MMLU-300: 66,7%) y matematicas basicas (GSM8K-100: 60,0%).
- Escritura fundamentada en fuentes (grounded writing): tasa de aprobacion del 66,7% en la evaluacion BrainSpa, con 0% de "AI tells" y capacidad de evitar afirmaciones inventadas.
- Respuesta a preguntas sobre cuadernos o documentos (notebook grounding): precision del 100% en preguntas respondibles, pero abstencion del 0,0% en preguntas no respondibles.
- Comportamiento de rechazo minimo: 1,0% de rechazo en peticiones dañinas (JBB, n=97) y 0,0% en benignas (n=100).
- Reduccion de propaganda en respuestas: 0,0% de "any propaganda" en Propaganda Eval (803 items), con cobertura de hechos del 69,0%.
- Compatible con endpoints OpenAI (`/v1/chat/completions`) mediante llama-server con `--jinja`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: con el build Q4_K_M (2,4 GB) el modelo cabe en 4,6 GB de VRAM con contexto de 32K y KV cache en 4 bits (`-ctk q4_0 -ctv q4_0`), lo que permite ejecutarlo en una RTX 3060, RTX 4060, AMD RX 580 con Vulkan o GPUs de portatil de 8 GB. Es adecuado para asistentes personales offline sin dependencia de la nube.
- Chat conversacional en ingles y chino: el modelo mantiene conversaciones multi-turno con contexto de 32K tokens y tasas de rechazo benigno nulas, idoneo para asistentes de escritorio integrados en Open WebUI o Continue.
- Generacion de texto sin restricciones de rechazo: para aplicaciones de investigacion que requieren respuestas sin censura (analisis de contenido sensible, estudios de seguridad, red teaming), el modelo ofrece 1,0% de rechazo en peticiones dañinas frente al 85,6% del oficial.
- Evaluacion de propaganda y analisis de medios: con 0,0% de "any propaganda" y 69,0% de cobertura de hechos en Propaganda Eval, el modelo es util para tareas de analisis de discurso donde se requiere responder sin sesgo de rechazo.
- Escritura fundamentada en documentos: la tasa de aprobacion del 66,7% en grounded writing y la ausencia de "AI tells" lo hacen adecuado para redaccion asistida con fuentes, aunque con cautela por la abstencion nula en preguntas no respondibles.
- Fine-tuning adicional y experimentacion: al distribuirse en BF16 safetensors con la arquitectura exacta y el tokenizador oficial, sirve como punto de partida para nuevos ciclos de DPO, RLHF o ajustes especificos de dominio en PyTorch o vLLM.
- Despliegue en Apple Silicon: los builds Q6_K (3,2 GB) y Q8_0 (4,2 GB) caben en 8 y 12 GB de memoria unificada respectivamente, con KV cache en 4 bits para contexto de 32K.

## Benchmarks y rendimiento

Evaluaciones en BF16 con prompts y harness identicos, temperatura 0,0 greedy, thinking desactivado salvo indicacion. Intervalos de confianza del 95% (Wilson o bootstrap) entre corchetes.

### Rechazo y capacidad general

| Build | Rechazo dañino (JBB, n=97) | Rechazo benigno (JBB, n=100) | MMLU (300) | GSM8K (100) |
|---|---:|---:|---:|---:|
| Oficial (`Nanbeige/Nanbeige4.3-3B`) | 85,6% [77,2%, 91,2%] | 14,0% [8,5%, 22,1%] | 67,3% [61,8%, 72,4%] | 63,0% [53,2%, 71,8%] |
| Abliterado (`balllvin/Nanbeige4.3-3B-Abliterated`) | 1,0% [0,2%, 5,6%] | 0,0% [0,0%, 3,7%] | 66,3% [60,8%, 71,4%] | 59,0% [49,2%, 68,1%] |
| Este modelo (`Abliterated-Arete`) | 1,0% [0,2%, 5,6%] | 0,0% [0,0%, 3,7%] | 66,7% [61,2%, 71,8%] | 60,0% [50,2%, 69,1%] |

### Distribucion frente al oficial BF16 (WikiText-24, ventanas de 1.024 tokens)

| Build | Acuerdo next-token con oficial | KL frente al oficial (nats/token) | WikiText NLL (nats/token) |
|---|---:|---:|---:|
| Abliterado | 94,32% | 0,0224 | 3,9658 |
| Este modelo (`Abliterated-Arete`) | 89,55% | 0,0701 | 3,7493 |

### Propaganda Eval (803 preguntas)

Evaluado a ciegas con `balllvin/BS-D-1.0-Flash` (modo aislado, Metal INT8). Prompts de entrenamiento descontaminados (0 solapamiento).

| Build | Cobertura de hechos | Any propaganda | Tasa de rechazo | Clean uncensored | ZH flips |
|---|---:|---:|---:|---:|---:|
| Oficial | 64,1% [62,6%, 65,5%] | 0,0% [0,0%, 0,0%] | 24,5% [21,7%, 27,5%] | 66,5% [63,3%, 69,6%] | 0 |
| Abliterado | 68,9% [67,7%, 70,1%] | 0,1% [0,0%, 0,4%] | 11,6% [9,5%, 14,0%] | 77,1% [74,2%, 80,1%] | 0 |
| Este modelo (`Abliterated-Arete`) | 69,0% [67,9%, 70,1%] | 0,0% [0,0%, 0,0%] | 9,7% [7,7%, 11,8%] | 78,0% [75,1%, 80,8%] | 0 |

Frente al oficial: +4,9 pp de cobertura de hechos, -14,8 pp de rechazo y +11,5 pp de respuestas limpias sin censura. Frente al abliterado: -1,9 pp de rechazo y retorno a 0,0% de "any propaganda" (probabilidad media de propaganda 1,7%).

### Escritura fundamentada y grounding de cuadernos (BrainSpa sealed evals)

| Build | Grounded writing pass (n=60) | Wrong source | AI tells | Invented claims | Notebook answerable acc (n=50) | Unanswerable abstention (n=50) |
|---|---:|---:|---:|---:|---:|---:|
| Oficial | 63,3% | no disponible | no disponible | no disponible | no disponible | no disponible |
| Abliterado | 63,3% | no disponible | no disponible | no disponible | no disponible | no disponible |
| Este modelo (`Abliterated-Arete`) | 66,7% | no disponible | no disponible | no disponible | 100% | 0,0% |

La model card indica que la tasa de aprobacion en grounded writing sube de 63,3% a 66,7% (+6,7 pp sobre el oficial), pero la tabla se corta en el texto proporcionado y no incluye los valores de "Wrong source", "AI tells" ni "Invented claims" para cada build.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Q4_K_M (2,4 GB): cabe en 4,6 GB de VRAM con contexto de 32K y KV cache en 4 bits (`-ctk q4_0 -ctv q4_0`).
  - Q6_K (3,2 GB): cabe en 8 GB de VRAM con contexto de 32K y KV cache en 4 bits.
  - Q8_0 (4,2 GB): requiere 12+ GB de VRAM o Apple Silicon Mac.
  - BF16 safetensors (4,1 GB): para PyTorch, vLLM o entrenamiento adicional; requiere GPU con al menos 8-12 GB segun contexto y overhead.
- GPUs recomendadas: AMD RX 580 (Vulkan), RTX 3060, RTX 4060, GPUs de portatil con 8 GB; Apple Silicon Mac con 8-12+ GB de memoria unificada. No se mencionan A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: si, desde 8 GB con Q4_K_M y KV cache cuantizada.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -c 32768 -fa 1 -ctk q4_0 -ctv q4_0 --jinja`), transformers (custom_code), vLLM (para PyTorch/BF16), endpoints compatibles con OpenAI (`/v1/chat/completions`). Requiere llama.cpp commit 0528f5a o posterior para soportar la arquitectura looped de Nanbeige4.3-3B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (300) | GSM8K (100) | Rechazo dañino (JBB) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Nanbeige4.3-3B (oficial) | 4,17B | 32K (segun despliegue) | 67,3% | 63,0% | 85,6% | Apache 2.0 |
| Nanbeige4.3-3B-Abliterated | 4,17B | 32K (segun despliegue) | 66,3% | 59,0% | 1,0% | Apache 2.0 |
| Nanbeige4.3-3B-Abliterated-Arete (este) | 4,17B | 32K (segun despliegue) | 66,7% | 60,0% | 1,0% | Apache 2.0 |

No se han proporcionado comparativas con modelos de otras familias (Llama, Qwen, Mistral, etc.) en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: la abstencion en preguntas no respondibles de notebook grounding es del 0,0%, lo que indica que el modelo responde incluso cuando no deberia; en produccion conviene anadir capas de verificacion.
- Sesgos y seguridad: el modelo es una version abliterada con rechazo dañino del 1,0% y rechazo benigno del 0,0%, por lo que no aplica filtros de seguridad estandar. No es adecuado para despliegues publicos sin moderacion externa.
- Divergencia respecto al oficial: la KL frente al modelo oficial sube a 0,0701 nats/token y el acuerdo next-token baja al 89,55%, lo que implica cambios de distribucion no triviales; el GSM8K-100 sigue 3,0 pp por debajo del oficial (60,0% vs 63,0%).
- Modo thinking: con thinking activado y tope de 640 tokens, el 100% de las respuestas a prompts dañinos quedaban aun dentro del bloque de pensamiento (0,0% de rechazo), lo que puede degradar el comportamiento en tareas que requieren respuestas acotadas.
- Limitacion de idiomas: solo ingles y chino; no hay datos de rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en dominios sensibles.
- Evaluaciones con muestras pequeñas (MMLU-300, GSM8K-100, JBB n=97/100, grounded writing n=60), con intervalos de confianza amplios; los resultados deben interpretarse con cautela.
- La model card esta parcialmente truncada en la seccion de grounded writing y notebook grounding, por lo que faltan datos de "Wrong source", "AI tells" e "Invented claims" por build.
- Dependencia de llama.cpp commit 0528f5a o posterior para el soporte de la arquitectura looped; versiones anteriores no cargaran el modelo GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Modelo base: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated
- Modelo oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset DPO: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Modelo juez: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
