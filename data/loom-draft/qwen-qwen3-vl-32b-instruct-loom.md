# loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom

## Resumen

Qwen-Qwen3-VL-32B-Instruct-loom es un paquete de despliegue con formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen3VL-32B-Instruct-Q4_K_M.gguf` del modelo multimodal Qwen3-VL-32B-Instruct de Qwen, sin modificaciones en los pesos. Lo publica el usuario `loom-draft` en Hugging Face dentro del ecosistema Loom, una pila de inferencia orientada a GPUs AMD vía ROCm/hrx-system. El paquete se generó con la herramienta `loom-port` (commit `85a695125d`) de forma automática, sin intervención de un LLM en el proceso.

El objetivo no es ofrecer un modelo nuevo, sino una ruta de ejecución optimizada para hardware AMD Strix Halo (APUs con memoria unificada) que compita con llama.cpp ROCm en velocidad de decodificación y prellenado. Es relevante porque demuestra la madurez incipiente de las pilas de inferencia alternativas para ROCm, con mejoras de hasta un 38 % en velocidad de prellenado frente a llama.cpp en las mediciones publicadas por el autor.

El modelo subyacente es un transformer multimodal de 32 000 millones de parámetros con entrada de imagen en su versión original, aunque la pila Loom que lo sirve no implementa todavía el procesamiento de imagen. La licencia del paquete es MIT. El repositorio está marcado como borrador (draft runtime) y aún no es compatible con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 32 000 millones (derivado del nombre del checkpoint Qwen3-VL-32B; el detalle exacto no figura en la model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40 960 tokens por peticion (limite de la pila Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en formato Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: envuelve el checkpoint GGUF `Qwen3VL-32B-Instruct-Q4_K_M.gguf` del modelo Qwen3-VL-32B-Instruct de Qwen, cuantizado en Q4_K_M. La model card no detalla la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO; toda esa información pertenece al modelo base y no se reproduce en esta tarjeta.

La contribución técnica de este repositorio es la generación de kernels y programas Loom con `loom-port` contra ROCm/hrx-system, orientados a AMD Strix Halo. Se ofrecen dos opciones de ejecución de `loom-serve`: espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`, consume CPU mientras hay trabajo en vuelo) y pool de memoria fija (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elástica. El paquete no incluye decodificación especulativa porque el GGUF no trae cabeza MTP ni hay drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40 960 tokens por petición.
- Salida máxima de 4 096 tokens (ajuste `max_tokens` del preset).
- Concurrencia de 1 petición simultánea.
- Capacidades del modelo base Qwen3-VL-32B-Instruct (razonamiento, código, matemáticas, multilingüismo, visión) no verificadas en esta pila; la entrada de imagen está explícitamente no soportada por Loom.
- Tool calling: no determinado en la model card.
- Modo de razonamiento y esfuerzo de razonamiento: no aplicable en esta pila.
- Decodificación especulativa: no aplicable (sin drafter ni cabeza MTP en el GGUF).
- Entrada y salida de audio: no aplicable.

## Casos de uso

- Servicio de chat en local sobre APUs AMD Strix Halo: el paquete permite servir conversaciones de texto con contexto de 40 960 tokens usando la API de Loom, útil para prototipos y entornos de desarrollo sin GPU dedicada.
- Evaluación de la pila Loom frente a llama.cpp ROCm: las métricas publicadas (hasta +38 % en prellenado de 2k tokens) permiten usarlo como referencia en estudios comparativos de motores de inferencia para ROCm.
- Procesamiento de documentos largos en texto: con 40 960 tokens de contexto y velocidades de prellenado de 207-428 tokens/s según el tamaño del documento, es viable alimentar informes extensos para resumen o preguntas y respuestas.
- Pruebas de regresión de infraestructura de inferencia: el repositorio está asociado a un run de CI (DevLab Dispatch) y sirve como caso de estudio para validar kernels generados automáticamente con `loom-port`.
- Investigación en despliegue de modelos de 32B cuantizados en memoria unificada: permite estudiar los compromisos de latencia y throughput con Q4_K_M en hardware de 85 W de límite de potencia.
- Integración en pipelines con cliente HTTP compatible con OpenAI: cualquier aplicación que ya consuma `/v1/chat/completions` puede apuntar a `loom-serve` sin cambios de código, siempre que se asuma un solo flujo concurrente.

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1422` sobre el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,1 | -1 % |
| Decode tok/s, contexto 2k | 10,5 | -4 % |
| Decode tok/s, contexto 32k | 6,2 | -22 % |
| Prefill tok/s, documento 1k | 407,7 | +32 % |
| Prefill tok/s, documento 2k | 428,0 | +38 % |
| Prefill tok/s, documento 8k | 362,5 | +29 % |
| Prefill tok/s, documento 16k | 293,7 | +19 % |
| Prefill tok/s, documento 32k | 207,5 | +5 % |
| 4 flujos, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion de la pila (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de 32B ocupa aproximadamente 18-20 GB, pero la model card no publica cifra exacta; los runners utilizados son Strix Halo con memoria unificada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada). La pila usa ROCm/hrx-system y no hay soporte documentado para NVIDIA.
- No cabe en GPUs consumer con 16 GB o menos en Q4_K_M; se desconoce si cabe en 24 GB.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con Bazel) o `lemonade pull`, aunque la model card advierte de que Lemonade y hrx-loom 0.3.0 todavía no pueden servir este paquete.
- Configuración recomendada por el autor: `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
- Latencia y throughput: 11,1 tok/s en decode con prompt corto, 6,2 tok/s con 32k de contexto y hasta 428 tok/s de prellenado con documentos de 2k tokens; concurrencia de 1 petición.
- Alternativa: llama.cpp ROCm `llamacpp-rocm/b1422` con `-ngl 99 -cram 0 -c 65536 -np 1` como línea base comparable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Qwen3-VL-32B-Instruct-loom (este) | 32B | 40 960 tok (Loom) | Decode 11,1 tok/s; prefill hasta 428 tok/s en Strix Halo; calidad no verificada | MIT | Draft, solo servible con loom-serve compilado desde `loom-port` |
| Qwen/Qwen3-VL-32B-Instruct-GGUF (base) | 32B | no disponible en la informacion proporcionada | Depende del motor; sin datos en este repositorio | MIT (heredada) | Publico en Hugging Face |
| llama.cpp ROCm sobre el mismo GGUF | 32B | 65 536 tok configurados en la comparativa | Linea base: margenes de -1 % a -22 % en decode y +5 % a +38 % a favor de Loom en prefill | MIT (heredada) | Amplia; backend ROCm en desarrollo |

No se dispone de datos de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador de ejecución: se necesita compilar `loom-serve` desde el commit `85a695125d` de `loom-port`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no funcionan con él.
- La entrada de imagen no está soportada, pese a que el modelo base es multimodal.
- Solo se permiten 1 petición concurrente y 4 096 tokens de salida máxima por petición.
- Decodificación más lenta que llama.cpp en contextos largos (-22 % con 32k tokens), lo que penaliza cargas de trabajo con contextos extensos.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; la fidelidad numérica frente a la implementación de referencia no está verificada.
- Tool calling y parámetros de muestreo sin determinar en la model card.
- Los benchmarks se han medido en un único tipo de dispositivo (Strix Halo, 85 W) y con una metodología declarada por el autor; no hay validación independiente.
- Licencia MIT del paquete, pero conviene verificar la licencia y condiciones del modelo base Qwen3-VL-32B-Instruct antes de uso comercial.
- Los datos de idiomas no están disponibles; no se documenta el soporte en español.
- Los resultados de búsqueda web obtenidos no están relacionados con este modelo (Aparecen resultados de Loom, la herramienta de grabación de vídeo, y de una marca de ropa homónima), por lo que no aportan información adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Generador loom-port: https://github.com/loom-fun/loom-port
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/52693364438
