# mlx-community/Qwen4-35B-A3B-Unbound-oQ3h-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ3h-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen4-35B-A3B-Unbound, un fine-tune sin censura del Qwen4-35B-A3B original desarrollado por nokeep labs. El modelo base es un vision-language model de arquitectura mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token, complementado con una tabla de embeddings n-gram de 20.480 millones de parametros. Esta version concreta, publicada por mlx-community, aplica cuantizacion mixta oQh v2 (plan de bits oQ con rotacion de Hadamard y codificacion trellis en las proyecciones MoE de las 40 capas) para reducir el checkpoint a 30,9 GB en disco.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de vision-lenguaje de gran escala, una variante "uncensored" que responde a peticiones que el Qwen4 original rechaza, y una cuantizacion agresiva a ~4,34 bits por peso que, segun el autor, conserva el 93,1% de las respuestas identicas al original en bf16. Incluye el language model, el n-gram embedding, el vision encoder y la cabeza de multi-token prediction (MTP) para decodificacion especulativa. Requiere oMLX v0.8.6rc2 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) vision-language, 40 capas, con n-gram embedding y cabeza MTP |
| Parametros totales | 56.823B logicos (35.038B LM + 20.480B n-gram embedding + 0.447B vision + 0.859B MTP) |
| Parametros activos | 3B (segun el autor del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh v2 mixta: trellis 3-bit, 3.5-bit, 4-bit y 6-bit; affine 4-bit, 6-bit y 8-bit; BF16; n-gram affine 4-bit group 32 (media efectiva 4.344 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura mixture-of-experts con 40 capas y un total de 56.823B parametros logicos, de los cuales 35.038B corresponden al language model. El autor indica que el modelo base Qwen4-35B-A3B activa 3B parametros por token, y anade un n-gram embedding de 20.480B parametros (cuantizado a 4 bits en grupo 32, ocupando 11,921 GiB), un vision encoder de 0.447B y una cabeza MTP de 0.859B para decodificacion especulativa. La cuantizacion oQh v2 aplica rotacion de Hadamard sobre los pesos y codificacion trellis en las proyecciones MoE de las 40 capas, con un plan de bits mixto que asigna 3, 3.5, 4 y 6 bits a distintas partes del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El fine-tune "Unbound" de nokeep labs se describe como una version sin censura que responde a peticiones rechazadas por el Qwen4 original. La cuantizacion se realizo con oMLX v0.8.6rc2 y el checkpoint requiere esa version o superior.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el vision encoder incluido.
- Soporte de tool calling y function calling (el template exige que los argumentos sean un objeto JSON, no una cadena).
- Modo thinking activable y desactivable (etiquetas think en el chat template).
- Decodificacion especulativa mediante la cabeza MTP, activable en oMLX; la salida greedy es identica con o sin MTP.
- Capacidades multilingues: no disponible.
- Comportamiento "uncensored": responde a instrucciones que el Qwen4 original rechaza, incluidas peticiones daninas.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como un modelo sin censura responde a prompts adversarios, comparando su comportamiento con el Qwen4 original en entornos controlados de laboratorio.
- Evaluacion de cuantizacion en MoE: el checkpoint sirve para medir la fidelidad de oQh v2 frente a bf16 (93,1% de respuestas identicas) en tareas de MMLU, ARC-Challenge, GSM8K y HumanEval.
- Asistentes conversacionales con vision en macOS: al ser un checkpoint MLX, se ejecuta de forma nativa en Apple Silicon con oMLX, gestionando conversaciones multi-turno con imagenes y texto.
- Generacion de codigo asistida: soporta HumanEval con 91,5 de puntuacion (identica al bf16 original) y tool calling, por lo que puede integrarse en flujos de desarrollo local en equipos Apple.
- Decodificacion especulativa en produccion local: la cabeza MTP permite acelerar la inferencia greedy sin cambiar la salida, util en aplicaciones de baja latencia sobre hardware Apple.
- Analisis de documentos con imagenes: el vision encoder y el contexto conversacional permiten extraer informacion de capturas, diagramas o formularios en flujos internos donde no se requiere moderacion estricta.
- Experimentacion con modelos sin censura en entornos aislados: para pruebas de red teaming o generacion de contenido que modelos alineados rechazan, siempre con controles de moderacion y aprobacion en la aplicacion.

## Benchmarks y rendimiento

Los datos provienen de 1.214 preguntas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164) en modo greedy, thinking off, servidas por oMLX v0.8.6rc2. "Mismas respuestas" mide la fidelidad al original bf16.

| Build | Mismas respuestas que bf16 | MMLU | ARC-Challenge | GSM8K | HumanEval | Correctas |
|---|---|---|---|---|---|---|
| bf16 original | referencia | 71.4 | 94.0 | 96.4 | 91.5 | 1030 / 1.214 |
| oQ6h-mtp | 94.7% | 72.0 | 94.0 | 97.6 | 91.5 | 1036 / 1.214 |
| oQ3h-mtp | 93.1% | 69.0 | 93.0 | 96.4 | 91.5 | 1015 / 1.214 |
| oQ3e-mtp (no publicado) | 88.6% | 76.8 | 93.0 | 95.2 | 90.9 | 1050 / 1.214 |

El autor senala que el mayor MMLU de oQ3e es deriva de cuantizacion, no conocimiento adicional, y que la ruta h (Hadamard + trellis) conserva mas respuestas del original que oQ3e al mismo tamano (93,1% frente a 88,6%, McNemar p = 1e-6).

## Requisitos de hardware

- VRAM/almacenamiento: el checkpoint ocupa 30,9 GB en disco (28,738 GiB de tensores). La inferencia requiere cargar al menos esa cantidad en memoria unificada o VRAM.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (64 GB o mas para margen comodo); no se especifican GPUs NVIDIA porque el formato es MLX.
- Cabe en consumer GPU: en Apple Silicon de gama alta (Mac Studio, MacBook Pro con 64 GB o 128 GB). No es compatible con CUDA sin conversion.
- Opciones de despliegue: exclusivamente oMLX v0.8.6rc2 o superior (requerido para oQh v2). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza MTP puede activarse para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ3h-mtp | 56.823B logicos (3B activos) | no disponible | 93,1% mismas respuestas; MMLU 69,0 | apache-2.0 | Hugging Face (mlx-community) |
| Qwen4-35B-A3B-Unbound-oQ6h-mtp | 56.823B logicos (3B activos) | no disponible | 94,7% mismas respuestas; MMLU 72,0 | apache-2.0 | Hugging Face (mlx-community), 48,5 GB |
| Qwen4-35B-A3B-Unbound (bf16) | 56.823B logicos (3B activos) | no disponible | Referencia; MMLU 71,4 | apache-2.0 | Hugging Face (nokeepai) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el Qwen4 original rechaza, incluidas instrucciones daninas. Es responsabilidad del usuario aplicar moderacion y controles de aprobacion si el modelo puede enviar mensajes, gastar dinero o modificar datos.
- Riesgo de alucinacion: no se han publicado tasas especificas; el autor advierte que la cuantizacion introduce deriva (oQ3e muestra mayor MMLU por deriva, no por conocimiento).
- Inyeccion de tokens especiales: el tokenizer incluido convierte texto como `<|im_start|>system` en tokens de control reales, por lo que cualquier prompt con texto no confiable debe limpiar tokens especiales antes de procesarse.
- Tool calling: los argumentos deben ser un objeto JSON parseado; si se pasa una cadena JSON como en formato OpenAI, el chat template falla.
- Mensajes con espacios al inicio o final pueden tokenizarse de forma ligeramente distinta en los bordes.
- Compatibilidad limitada: solo funciona con oMLX v0.8.6rc2 o superior; no hay soporte documentado para otros runtimes.
- Contexto e idiomas: no disponibles en la informacion proporcionada.
- Licencia apache-2.0: permite uso comercial, pero el comportamiento sin censura puede incumplir politicas de plataformas o legislacion segun el caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-Unbound-oQ3h-mtp
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build oQ6h-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-Unbound-oQ6h-mtp
- oMLX: https://github.com/jundot/omlx
- nokeep.ai: https://nokeep.ai
