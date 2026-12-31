# MATLOWAI/kvlink-think-loop-detector-v1

## Resumen

KVDeck Think-Loop Micro-Detector v1 es un micro-modelo de 1.345 parámetros (5,25 KiB) desarrollado por MATLOWAI que actúa como sensor externo de bucles de razonamiento en modelos con modo de pensamiento extendido. Analiza en streaming únicamente identificadores enteros de token y los top-20 logprobs que emite cualquier motor de inferencia, y solo fuerza el cierre de la etiqueta think cuando confirma una espiral improductiva, evitando cortar cadenas de razonamiento largas pero productivas.

El problema que resuelve es el de los "bucles de duda" de alta diversidad léxica que los modelos de razonamiento modernos producen: no repiten literalmente, pero consumen decenas de miles de tokens y terminan en tiempo agotado con respuesta vacía. La detección se hace mediante un MLP de tres capas (24→32→16→1) sobre 24 características agnósticas al tokenizador, con una ventana de confirmación de 12 pasos consecutivos, y funciona sin tocar pesos ni cachés KV del modelo base.

Es relevante ahora porque operacionaliza un mecanismo de seguridad de decodificación sin FLOPs de GPU (4,15 µs/token, ejecución en CPU con Python estándar o Rust sin dependencias) sobre modelos MoE de razonamiento como Qwen4-35B-A3B, en un contexto de ventanas de contexto de 256k donde un timeout vacío es costoso. Se publica como alpha de investigación, con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Micro-MLP (24→32→16→1) sobre características de token y logprobs; guard determinista de respaldo |
| Parámetros totales | 1.345 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de detección por racha de 12 pasos; umbral de 24.576 tokens para el guard de reserva; presupuesto por defecto de 262.144 tokens con suelo duro de 65.536 |
| Tipos de cuantización | no disponible (pesos en safetensors de 6.628 B y JSON de respaldo) |
| Idiomas soportados | no disponible (agnóstico al idioma; depende del modelo observado) |
| Licencia | Apache-2.0 (núcleo KVDeck citado como Apache-2.0 / MIT) |
| Formato de pesos | safetensors, JSON, implementación Rust |
| Librería | custom |
| Tamaño del repositorio | 5,25 KiB de modelo; repositorio de 0,0 GB |

## Arquitectura y entrenamiento

El detector no es un modelo de lenguaje, sino un clasificador binario de estado de decodificación. Recibe un flujo continuo de identificadores de token y top-20 logprobs del servidor de inferencia (vLLM, SGLang, llama-server, Flare/Helios o cualquier API compatible con OpenAI) y calcula 24 características de ventana deslizante: hashes de enteros, entropía de los top-20 logprobs, probabilidad top-1 y similitud Jaccard de bloques de 256 tokens. El MLP (24→32→16→1) produce una probabilidad de bucle por paso, y un contador de racha de 12 activaciones dispara la acción una sola vez: emitir la etiqueta de cierre de think para que el modelo concluya.

El diseño responde a una observación empírica del autor sobre más de 140 trayectorias limpias de Qwen4-35B-A3B: la repetición literal de 24-gramas ocurrió el 0 % de las veces. Las espirales reales muestran una inversión de signo: mayor diversidad léxica superficial junto con entropía de logits colapsada (H_top20 hacia 0,03, probabilidad top-1 cerca de 0,99) y Jaccard de bloques de 256 tokens al alza. Cuando no hay logprobs disponibles, entra un guard verbatim determinista a partir de t ≥ 24.576. Los datos de entrenamiento, número de tokens y composición del dataset no están disponibles en la información publicada.

## Capacidades

- Detección de espirales de razonamiento no verbatim mediante probabilidad por token y racha confirmada de 12 pasos.
- Cierre controlado de la fase de pensamiento (modo `nudge_close_think`) una sola vez por trayectoria.
- Funcionamiento sin logprobs mediante guard determinista verbatim de reserva a partir de 24.576 tokens.
- Integración como proxy en streaming contra servidores compatibles con OpenAI (vLLM, SGLang, llama-server, Flare).
- Ejecución en CPU con Python de biblioteca estándar (0 paquetes pip) y en Rust sin crates externos.
- Telemetría por trayectoria: indicador de disparo, fuente del disparo, token de disparo y probabilidad máxima.
- No modifica pesos del modelo observado ni la caché KV (KL de Base-KV reportado como 0,000000).
- No ofrece generación de texto, visión, audio ni capacidades multilingües propias: las hereda del modelo vigilado.

## Casos de uso

- Servidor de razonamiento en producción con vLLM: insertar el proxy de guard entre el cliente y el endpoint para que una espiral de duda no siga consumiendo hasta el tope de 262.144 tokens; el disparo en un solo punto evita cortar cadenas productivas de hasta 58,4k tokens observadas en pruebas.
- APIs compatibles con OpenAI sin control de motor: funciona como capa externa, por lo que se puede aplicar a usuarios que solo tienen acceso a un endpoint tipo chat completions y no pueden parchear la plantilla de chat.
- Despliegues en consumer GPU con llama.cpp: sobre un 4090 o 3090 sirviendo Qwen4-35B-A3B en GGUF de 4 bits, el detector corre en CPU por 4,15 µs/token y no compite por VRAM.
- Pipelines de agentes con múltiples pasos: en tareas donde el agente razona y luego llama a herramientas, un timeout vacío en el bucle de planificación tira todo el trabajo previo; el guard cierra la fase de pensamiento y permite emitir la llamada.
- Control de costes en facturación por token: cada bucle rescatado ahorra entre 27,6k y 40,0k tokens según los datos del autor, medible con la telemetría de disparo.
- Investigación sobre comportamiento de modelos de razonamiento: registrar `p_loop` y la entropía de los top-20 por paso para caracterizar trayectorias que fallan, incluida la detección de espirales no verbatim que los guards de n-gramas no capturan.
- Evaluación comparativa de checkpoints: ejecutar el mismo conjunto de prompts contra distintos cuantizaciones (FP8, BF16, GGUF 4 bits) y comparar tasas de disparo como métrica de estabilidad de razonamiento.
- Banchmarking offline sin GPU: el paquete se autoverifica con `verify_package.py` y con la referencia Rust, por lo que se puede validar el comportamiento del detector en una máquina sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K). Las cifras que ofrece la model card son métricas de comportamiento del detector sobre trayectorias del modelo vigilado:

| Métrica | Resultado reportado |
|---|---|
| Latencia por token | 4,15 µs/token (CPU, sin FLOPs de GPU) |
| Falsos positivos sobre razonamiento productivo (Flare) | 0 sobre 145 ejecuciones correctas |
| Falsos positivos sobre Flare + llama.cpp zero-shot | 0 sobre 171 ejecuciones correctas (incluye trazas de 58,4k tokens) |
| Cutoffs por timeout de 64k, fuera de distribución | 4/28 → 0/28 |
| Ahorro en espirales no verbatim atascadas | 2,50×–2,57× más rápido; −27,6k a −40,0k tokens desperdiciados |
| Impacto en caché KV del modelo base | Base-KV KL = 0,000000 |
| Tamaño de pesos | 6.628 B (safetensors); head Python v1.1-preview de 6.236 B |

No hay comparación cuantitativa publicada frente a guards basados en n-gramas aparte de la observación del 0 % de colapso de 24-gramas en las trayectorias analizadas.

## Requisitos de hardware

- VRAM para el detector: 0 bytes en GPU; 5,25 KiB de memoria en CPU.
- GPU recomendadas para el modelo vigilado: SM120 Blackwell (RTX PRO 6000 96 GiB y RTX 5090 32 GiB) como ruta verificada por el autor; H100 80 GiB / H200 141 GiB con el checkpoint FP8; GPUs consumer como RTX 4090 24 GiB o 3090 24 GiB con GGUF de 4 bits vía llama.cpp; CPU pura para el detector con cualquier endpoint compatible.
- Cabe en GPU consumer: el detector sí, en cualquier máquina; el modelo observado Qwen4-35B-A3B requiere cuantización de 4 bits para caber en 24 GiB.
- Opciones de despliegue: proxy Python contra vLLM, SGLang, llama-server, Flare/Helios o APIs compatibles con OpenAI; biblioteca Rust sin dependencias externas; Python estándar sin pip.
- Latencia y throughput: 4,15 µs/token en CPU; el impacto en throughput del servidor no está medido en la información disponible.
- Advertencia del autor: no recomienda FP8 en RTX 4090 (24 GiB) ni en L40S (48 GiB); solo SM120 está verificado personalmente por el autor, el resto de GPUs es testable por la comunidad.

## Comparativa con modelos similares

| Aspecto | KVDeck Think-Loop Micro-Detector v1 | Guard de n-gramas / repetición literal | Regex o heurística sobre la salida |
|---|---|---|---|
| Tipo | Micro-MLP de 1.345 parámetros sobre token IDs y logprobs | Comparación de secuencias de tokens | Patrones de texto |
| Detecta bucles no verbatim | Sí, según los datos del autor | No: 0 % de colapso de 24-gramas en 140+ trayectorias | No |
| Entrada requerida | Token IDs + top-20 logprobs (o guard verbatim de reserva) | Token IDs | Texto plano |
| Coste por token | 4,15 µs/token en CPU | Muy bajo | Bajo |
| Impacto en la caché KV | Ninguno (KL = 0,000000) | Ninguno | Ninguno |
| Licencia | Apache-2.0 | Variable | Variable |
| Estado | Alpha / research preview | Maduro | Maduro |

No se han encontrado en la información proporcionada otros modelos comparables de detección de bucles de razonamiento con parámetros propios; los comparables son técnicas heurísticas, no modelos entrenados, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Estado alpha / research preview: el propio autor pide tratarlo como red de seguridad opcional en decodificación, no como componente crítico sin validación.
- Verificación de hardware limitada: solo SM120 Blackwell (RTX PRO 6000 y RTX 5090) fue probado personalmente por el autor; el resto de rutas (Hopper FP8, GGUF en consumer, multi-GPU BF16) es testable por la comunidad y no está verificado.
- Dependencia de logprobs: sin top-20 logprobs disponibles el detector cae al guard verbatim, que no captura espirales de alta diversidad; el umbral de respaldo es de 24.576 tokens, por lo que los bucles no verbatim no se detectarían antes de ese punto.
- Riesgo de falsos negativos en dominios o modelos distintos de Qwen4-35B-A3B: las características se diseñaron a partir de trayectorias de ese modelo; el comportamiento fuera de esa familia no está documentado.
- Riesgo de falsos positivos no cuantificado fuera de las pruebas del autor (0 sobre 145 y 171 ejecuciones), sin evaluación en conjuntos públicos independientes.
- Sin datos publicados de sesgos, idiomas soportados ni calidad de respuesta: el detector no genera texto, pero su disparo puede truncar razonamientos legítimos si el modelo vigilado cambia de distribución (por ejemplo, tras fine-tuning).
- Restricción de licencia: Apache-2.0 permite uso comercial con atribución y aviso de cambios; el núcleo KVDeck se cita como Apache-2.0 / MIT, por lo que conviene revisar la licencia del repositorio GitHub antes de integrarlo en producto.
- Se publica con 0 descargas y 0 likes, sin pipeline declarado y con tamaño de repositorio de 0,0 GB, lo que sugiere un paquete en fase inicial con poca superficie de validación externa.
- No es un modelo de propósito general: no debe evaluarse con benchmarks de conocimiento, código o razonamiento, sino con métricas de detección y de impacto en la trayectoria.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Playground Olmicro (ZeroGPU): https://huggingface.co/spaces/matlod/kvdeck-playground-zerogpu
- Modelo relacionado (glue DPO Qwen4): https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b
- Checkpoint FLARE de referencia: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
- Checkpoint base NVFP4: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Checkpoint FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GGUF 4 bits: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper referenciado (Yang et al., NeurIPS 2025): https://arxiv.org/abs/2502.16002
