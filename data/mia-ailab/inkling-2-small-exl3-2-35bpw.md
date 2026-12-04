# Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw

## Resumen

Inkling-2-Small-EXL3-2.35bpw es una cuantizacion EXL3 del modelo thinkingmachines/Inkling-2-Small, un transformer de tipo mixture-of-experts (MoE) de 48 capas y 93.488 millones de parametros totales, desarrollado por Thinking Machines y cuantizado por Mia's AI Lab. El modelo original esta orientado a tareas multimodales (image-text-to-text) y conversacionales, con un diseno de 384 expertos enrutados por capa y top-8 sin expertos compartidos. Esta version cuantizada solo altera los expertos enrutados, dejando intactas (en BF16/FP32) la atencion, el router, las normas, el embedding, la cabeza de salida, la torre de vision y la cabeza MTP.

La motivacion principal de esta build concreta es de ingenieria de despliegue: el checkpoint esta dimensionado a 2.35 bits por peso (bpw) en los expertos para que el modelo completo junto con una cache KV de 4 bits de 1.048.576 tokens (1M) quepa en 2x RTX PRO 6000 Blackwell (192 GB de VRAM total). El resultado es un repo de 186,98 GB (175 GiB) repartido en 72 shards mas un fichero `mtp.safetensors`, con 222.602 tensores.

Es relevante ahora porque demuestra que es posible ejecutar un MoE de ~93B parametros con contexto de un millon de tokens en hardware de estacion de trabajo de gama alta (dos GPUs Blackwell de 96 GB), manteniendo una fidelidad alta respecto al modelo original: divergencia KL media de 0,0111 nats/token y 96,68% de acuerdo top-1 en el conjunto de evaluacion. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Inkling2ForConditionalGeneration), 48 capas, 384 expertos enrutados por capa, top-8, sin expertos compartidos |
| Parametros totales | 93.488.246.784 (~93,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M), segun el objetivo de diseno de la build |
| Tipos de cuantizacion | EXL3 en expertos enrutados (2.347 bpw nominal, codebook `mcg`, escalas de salida); resto en BF16/FP32 sin cambios |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 para expertos; BF16/FP32 para el resto; `mtp.safetensors` en BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas, 384 expertos enrutados por capa y enrutamiento top-8 sin expertos compartidos, disenado para entrada image-text-to-text. Incluye una torre de vision y una cabeza MTP (multi-token prediction) que se conservan byte a byte desde la release original. Los expertos del modelo fuente estaban en NVFP4 (capas 0-39) y MXFP8 (capas 40-47); el cuantizador los dequantizo exactamente a fp32 antes de recuantizar a EXL3.

El proceso de cuantizacion lo realizo Mia's AI Lab con la herramienta exl3-fast-quant (exllamav3 v1.4.2, codebook `mcg`), capa por capa y de forma secuencial: las Hessianas de cada capa se capturan sobre el modelo con todas las capas anteriores ya cuantizadas. Se usaron Hessianas por experto para las entradas de `gate`/`up` y `down`, con balanceo de expertos (`alpha=0.1`, `floor=1024`) para calibrar todos los expertos aunque reciban pocos tokens. Los bits por capa son `3/3/3` (gate/up/down) en la capa 0 y `2/2/3` en las capas 1-47. La calibracion empleo un conjunto en ingles orientado a codigo y tool calling: 418 filas de hasta 4.096 tokens, 792.970 tokens en total, renderizados con la plantilla de chat de Inkling a `reasoning_effort="max"`, sin solapamiento con el conjunto de evaluacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo thinking (la model card menciona `reasoning_effort="max"` y etiquetas think).
- Generacion y razonamiento sobre codigo, incluidos problemas algoritmicos.
- Razonamiento matematico con thinking.
- Tool calling / function calling (la calibracion incluye intercambios de Hermes function calling).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision incluida).
- Prediccion multi-token mediante la cabeza MTP (`mtp.safetensors`).
- Soporte de contexto largo de hasta 1M tokens segun el diseno de la build.
- Capacidades multilingues limitadas al ingles segun el campo `language`.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno extensas gracias a su ventana de contexto de hasta 1M tokens, manteniendo el historial completo de la sesion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y razonamiento con thinking, por lo que puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores de compilacion.
- Agentes con razonamiento multi-paso: la combinacion de tool calling, cabeza MTP y contexto largo permite construir agentes que planifican, invocan herramientas y mantienen estado durante tareas largas.
- Analisis de documentos largos: con 1M de tokens de contexto puede procesar repositorios completos, expedientes o bases de conocimiento extensas en una sola pasada.
- Asistencia matematica y algoritmica: el modo thinking y los resultados de fidelidad en math/code (KL ~0,005) lo hacen adecuado para resolucion de problemas paso a paso y tutoria tecnica.
- Procesamiento de imagenes con texto (image-text-to-text): la torre de vision intacta permite tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes combinadas con contexto textual largo.
- Despliegue en estaciones de trabajo con dos RTX PRO 6000 Blackwell: el checkpoint esta dimensionado para ese hardware, lo que habilita inferencia local de un MoE de ~93B con contexto de 1M sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Los datos disponibles miden fidelidad de cuantizacion respecto al modelo fuente (expertos NVFP4/MXFP8 dequantizados exactamente), no rendimiento absoluto de tareas. Conjunto de evaluacion: 42 filas retenidas (`eval_v2.json`), 160.109 tokens (99.616 escritos por el modelo). Metrica: divergencia KL de vocabulario completo (nats/token) y acuerdo top-1.

| Categoria | KL, texto del modelo | Top-1, texto del modelo | KL, todos los tokens |
|---|---|---|---|
| Math (thinking) | 0,0049 [0,0041; 0,0056] | 98,15% | 0,0062 |
| Code (thinking) | 0,0052 [0,0045; 0,0060] | 97,59% | 0,0123 |
| Tool calls | 0,0035 [0,0025; 0,0045] | 99,04% | 0,0246 |
| Chat (todas) | 0,0145 [0,0128; 0,0161] | 95,91% | 0,0277 |
| **Todas** | **0,0111** [0,0093; 0,0129] | **96,68%** | **0,0216** |

Perplejidad del texto de evaluacion: 2,9305 (fuente) frente a 2,9511 (esta cuantizacion), un incremento del +0,70%. En las 227 posiciones de fin de mensaje del modelo se observaron 15 flips en la decision de stop, 3 de ellos confiados, y 0 flips en math, code y tool calls.

Comparativa con otra build EXL3 del mismo autor, misma evaluacion y referencia exacta:

| Build | bpw expertos | KL todas | KL code | KL chat | Top-1 | PPL (drift) | Flips confiados de stop |
|---|---:|---:|---:|---:|---:|---:|---:|
| EXL3-2.55bpw | 2,55 | 0,0086 | 0,0039 | 0,0111 | 97,1% | 2,9378 (+0,25%) | 2 |
| **Esta build (2,35bpw)** | **2,35** | **0,0111** | no disponible | no disponible | **96,68%** | 2,9511 (+0,70%) | 3 (en chat, de 179) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~175 GiB de pesos (186,98 GB) mas ~9,5 GiB de cache KV de 4 bits para 1M de tokens en las 8 capas de atencion global.
- Hardware objetivo: 2x RTX PRO 6000 Blackwell (192 GB de VRAM total), configuracion para la que la build esta dimensionada explicitamente.
- GPU recomendadas: RTX PRO 6000 Blackwell (2 unidades); no se indica compatibilidad con A100, H100 ni otras GPU en la informacion disponible.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamano del checkpoint; el tag `dgx-spark` sugiere soporte en ese formato, aunque no se detalla.
- Opciones de despliegue: runtime ExLlamaV3 (formato EXL3). No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-EXL3-2.35bpw (esta build) | ~93,5B | 1M (diseno) | EXL3 2,35 bpw en expertos | apache-2.0 | Hugging Face (Mia-AiLab) |
| Inkling-2-Small-EXL3-2.55bpw | ~93,5B | no disponible | EXL3 2,55 bpw en expertos | apache-2.0 | Hugging Face (Mia-AiLab) |
| thinkingmachines/Inkling-2-Small (fuente) | ~93,5B | no disponible | NVFP4/MXFP8 en expertos | apache-2.0 | Hugging Face (Thinking Machines) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay evidencia de capacidades multilingues.
- La cuantizacion a 2,35 bpw introduce error medible: KL media de 0,0111 nats/token y 96,68% de acuerdo top-1, con degradacion mayor en chat (KL 0,0145) que en math/code/tool calls.
- Se observaron 15 flips en la decision de stop (3 confiados) en las 227 posiciones evaluadas, todos en chat; esto puede producir terminaciones prematuras o tardias en conversaciones.
- El checkpoint requiere hardware especifico (2x RTX PRO 6000 Blackwell, 192 GB) y el runtime ExLlamaV3; no es desplegable en GPU de consumo ni en frameworks habituales como vLLM o llama.cpp segun la informacion disponible.
- Al ser una cuantizacion, hereda los sesgos y riesgos de alucinacion del modelo base, sobre los que no se aporta informacion.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de los datos de calibracion.
- El contexto de 1M tokens es un objetivo de diseno de la build; no se aportan resultados de evaluacion especificos a esa longitud.
- El repo tiene 0 descargas y 1 like en el momento de la ficha, lo que indica baja validacion por parte de la comunidad.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Build alternativa EXL3-2.55bpw: https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw
- Conversor exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
