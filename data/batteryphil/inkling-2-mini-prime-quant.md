# batteryphil/Inkling-2-Mini-PRIME-Quant

## Resumen

Inkling-2-Mini PRIME-Quant es una cuantización agresiva del modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE y bucle de tres pasadas (3-pass looped transformer) de 26.4B parámetros. La desarrolla el usuario independiente batteryphil y su objetivo es hacer que el modelo original, que se distribuye como checkpoint NVFP4+MXFP8 de 20.16 GB y requiere 32 GB o más de VRAM, pueda ejecutarse íntegramente en una única GPU de consumo de 12 o 16 GB sin offload a CPU.

La estrategia de compresión combina formatos de 2 bits (2.50 bpw) para los bancos de expertos MoE y 4 bits (4.50 bpw) para proyecciones de atención, embeddings, lm_head y la torre de visión, alcanzando una reducción del 99.85% de los parámetros respecto al checkpoint BF16 de 52.8 GB. Se ofrecen dos variantes principales: una de 10.87 GB orientada a 16 GB de VRAM con hasta 16K de contexto, y otra de 8.83 GB que cabe en 12 GB.

El interés actual reside en que demuestra que un MoE de 26B puede servirse a 52-57 tok/s en GPUs de consumo (AMD ROCm y NVIDIA CUDA) mediante un runtime Triton propio con captura de grafos HIP/CUDA, e incluye un servidor compatible con la API de OpenAI para integrarse en clientes como Open WebUI, Cursor o Cline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 3 pasadas (looped transformer), 24 capas físicas con 12 capas centrales reutilizadas |
| Parametros totales | 26.4B (26.39B en el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 16K en variante de 10.87 GB (16 GB VRAM); 4K en variante de 8.83 GB (12 GB VRAM) |
| Tipos de cuantizacion | 2-bit (2.50 bpw) para expertos MoE; 4-bit (4.50 bpw, P4_G32) para atención, embeddings, lm_head y torre de visión; variantes all-2-bit y loop_top8 híbrida |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | bartsch-personal-free-5pct-commercial (gratuita para uso personal, académico e investigación; 5% de beneficios netos o compra por importe fijo para uso comercial) |
| Formato de pesos | safetensors (checkpoints: inkling2_mini_p2_looptop8.safetensors, inkling2_mini_p2_v4_maxcomp.safetensors, inkling2_mini_p2_maxcomp.safetensors) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con bucle: 24 capas físicas de transformer en las que las 12 capas centrales se ejecutan en tres pasadas, reutilizando parámetros y aumentando la profundidad efectiva sin incrementar el recuento de pesos. La cuantización PRIME-Quant preserva esta estructura: los 24 bancos de expertos MoE se comprimen a 2.50 bpw con escalas con signo, mientras que las proyecciones de atención, embeddings, lm_head y la torre de visión se mantienen a 4.50 bpw en formato P4_G32 para limitar la degradación de calidad. La variante loop_top8 aplica una asignación selectiva de precisión que explica su baja divergencia KL (0.0542) pese a ocupar solo 10.87 GB.

El runtime incluido es un motor de decodificación fusionado escrito íntegramente en Triton, con captura de grafos HIP (AMD) y CUDA (NVIDIA), lo que permite ejecución sin offload a CPU. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron fases de RLHF o DPO; estos datos corresponden al modelo original de Thinking Machines y no se reproducen en la model card de la cuantización.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 16K tokens en la variante de 16 GB.
- Razonamiento matemático: la variante maxcomp_v2 reporta 19/20 en una evaluación GSM8K de 20 preguntas.
- Generación y razonamiento sobre código: 97.5% de acuerdo Top-1 en Python y 97.61% en C++ para la variante loop_top8.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión preservada a 4.50 bpw.
- Soporte multilingüe además del inglés.
- Servidor integrado compatible con la API de OpenAI (endpoint /v1, soporte de streaming SSE), lo que habilita function calling y tool use a través de clientes externos.
- Integración con clientes de agentes y asistentes (Open WebUI, Cursor, Cline, Continue, SillyTavern).
- Ejecución en AMD ROCm y NVIDIA CUDA con el mismo runtime.

## Casos de uso

- Asistente de código en local: la variante loop_top8 mantiene un 97.5% de acuerdo Top-1 en Python, por lo que puede usarse con Cursor o Continue apuntando al servidor OpenAI-compatible en localhost para autocompletado y generación de funciones sin enviar código a la nube.
- Chat conversacional con contexto largo: con 16K de ventana en 16 GB de VRAM, el modelo puede gestionar conversaciones multi-turno extensas o resumir documentos técnicos completos en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de consumo: un equipo con RTX 4090 o RX 9060 XT de 16 GB puede servir el modelo a 48-54 tok/s sin offload, adecuado para prototipado e investigación académica.
- Evaluación de modelos MoE en investigación: la disponibilidad de checkpoints con distintos niveles de compresión (8.83 GB y 10.87 GB) y métricas de KLD, perplejidad y acuerdo Top-1 permite estudiar el impacto de la cuantización extrema en modelos con bucle.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede emplearse para tareas image-text-to-text como descripción de capturas o extracción de información de figuras en entornos con recursos limitados.
- Backend de agentes con tool calling: el servidor integrado expone un endpoint compatible con OpenAI, lo que permite conectar frameworks de agentes que realicen llamadas a funciones y razonamiento multi-paso.
- Inferencia en hardware AMD: el runtime Triton con grafos HIP permite desplegar el modelo en GPUs RDNA4 con ROCm, una opción poco habitual en modelos de este tamaño.

## Benchmarks y rendimiento

| Modelo / checkpoint | VRAM en disco | KLD medio | PPL (ref 2.1416) | Top-1 (global / Python / C++) | Decode 4K / 16K |
|---|---|---|---|---|---|
| BF16 sin cuantizar (híbrido CPU+GPU) | 52.8 GB | 0.0000 | 2.1416 | 100% | 2.62 tok/s (con offload) |
| NVFP4+MXFP8 oficial | 20.16 GB | no disponible | no disponible | no disponible | OOM en 16 GB |
| loop_top8 (10.87 GB) | 10.87 GB | 0.0542 | 2.1542 | 93.35% / 97.50% / 97.61% | 54.22 / 48.60 tok/s |
| maxcomp_v2 (8.83 GB) | 8.83 GB | no disponible | 2.3135 (PPL de código) | no disponible | 56.58 tok/s (4K) |
| maxcomp v1 (8.83 GB) | 8.83 GB | 0.1138 | 2.2143 | 91.35% / 95.39% / 96.90% | 56.23-57.34 tok/s (4K) |

Comparativa maxcomp v1 frente a maxcomp_v2: MMLU idéntico al 82.46% en ambos; GSM8K de 18/20 (90%) en v1 frente a 19/20 (95%) en v2; PPL de código de 2.3554 en v1 frente a 2.3135 en v2. Las mediciones se realizaron en una AMD Radeon RX 9060 XT de 16 GB (gfx1200, ROCm 7.2, PyTorch 2.14).

## Requisitos de hardware

- VRAM para inferencia: 8.83 GB (variantes maxcomp) o 10.87 GB (variante loop_top8), más overhead del runtime y caché KV.
- GPU de 12 GB: admite las variantes maxcomp con contexto de 4K.
- GPU de 16 GB: admite loop_top8 con contexto de hasta 16K o maxcomp con mayor margen.
- GPUs verificadas: AMD Radeon RX 9060 XT (16 GB GDDR6, 320 GB/s, RDNA4); el runtime también funciona en NVIDIA CUDA, aunque no se detallan modelos concretos probados.
- No cabe en GPUs de 8 GB ni en consumer de gama baja.
- Opciones de despliegue: runtime propio run_inkling2_prime.py (Triton, grafos HIP/CUDA), modo interactivo de terminal y modo servidor OpenAI-compatible en el puerto configurable (por defecto 8080). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 54.22 tok/s a 4K y 48.60 tok/s a 16K en loop_top8; 56.58 tok/s a 4K en maxcomp_v2. Latencia no reportada de forma explícita.
- Requiere transformers >= 5.24.0, torch, triton, safetensors y huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM mínima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini PRIME-Quant (esta ficha) | 26.4B (MoE) | 4K-16K | 8.83-10.87 GB | Personal gratuita, 5% comercial | Hugging Face |
| Inkling-2-Mini BF16 (original) | 26.4B (MoE) | no disponible | 32 GB+ recomendado | no disponible en esta ficha | Hugging Face (thinkingmachines) |
| Inkling-2-Mini NVFP4+MXFP8 (original) | 26.4B (MoE) | no disponible | 24-32 GB+ | no disponible en esta ficha | Hugging Face (thinkingmachines) |

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos alternativos de otros desarrolladores para establecer una comparación cruzada fiable.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce degradación medible: la variante loop_top8 pierde 0.0059 de perplejidad y la maxcomp v1 pierde 0.0334 respecto al BF16; el acuerdo Top-1 global baja al 91-93%.
- El rendimiento en matemáticas es limitado en las variantes de 2 bits: GSM8K de 19/20 en maxcomp_v2 sobre una muestra de solo 20 preguntas, lo que reduce la fiabilidad estadística.
- La licencia no es estándar: el uso comercial con ánimo de lucro requiere un acuerdo de reparto del 5% de beneficios netos o una compra por importe fijo; conviene revisar el archivo LICENSE antes de desplegar en producción.
- El modelo base está orientado principalmente al inglés y a contenido multilingüe no especificado; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos de lenguaje, agravado por la compresión extrema de pesos en los expertos MoE.
- Solo se verifican velocidades en una GPU AMD concreta (RX 9060 XT); el rendimiento en NVIDIA CUDA no está cuantificado en la model card.
- El contexto máximo de 16K depende de disponer de 16 GB de VRAM y de la variante loop_top8; en 12 GB el contexto se limita a 4K.
- El runtime es específico del autor (Triton + grafos HIP/CUDA) y no se integra con ecosistemas estándar como vLLM o llama.cpp, lo que limita opciones de escalado y despliegue en producción.
- No se documentan sesgos específicos del modelo base ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batteryphil/Inkling-2-Mini-PRIME-Quant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/batteryphil/Inkling-2-Mini-PRIME-Quant/blob/main/LICENSE
