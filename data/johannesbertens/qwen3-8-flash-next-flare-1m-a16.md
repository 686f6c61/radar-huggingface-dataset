# JohannesBertens/Qwen3.8-Flash-Next-FLARE-1M-A16

## Resumen

Qwen3.8-Flash-Next FLARE 1M A16 es un paquete de ejecucion preparado para el motor de inferencia Flare (HyperFlare, de NVIDIA) sobre el checkpoint `nvidia/Qwen3.8-Flash-Next-FP4-Local`. Lo publica el usuario JohannesBertens y no es un modelo entrenado desde cero: es un artefacto de despliegue que empaqueta pesos, plan de compilacion y metadatos para que el runtime Flare sirva el modelo en una sola GPU Blackwell. Su proposito es extender la ventana de contexto nativa de 262.144 tokens hasta 1.048.576 tokens (1M) mediante interpolacion rope de tipo YaRN, y forzar precision de activaciones de 16 bits en los expertos enrutados durante la decodificacion (W4A16) en lugar de FP4 (W4A4).

La relevancia de esta variante concreta esta en el binomio precision/concurrencia: mantiene los pesos NVFP4 del checkpoint original, pero elimina el error de cuantizacion FP4 en las activaciones de los expertos durante la generacion y verificacion especulativa, a cambio de una perdida de rendimiento de aproximadamente el 7% en decodificacion. Ademas eleva la concurrencia maxima de 8 a 16 peticiones simultaneas, reexportado el 2026-11-23.

El paquete esta pensado para cargas agénticas de contexto largo: recuperacion tipo needle exacta a 268.051 y 1.040.052 tokens, API compatible con OpenAI y soporte de entrada imagen-texto. El repositorio ocupa 213,4 GB y requiere hardware GB202 (RTX PRO 6000 Blackwell, SM120) para su replay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con pesos NVFP4 (checkpoint base Qwen3.8-Flash-Next); estado GDN por peticion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M), extendida desde 262.144 nativos mediante YaRN 4x |
| Tipos de cuantizacion | Pesos NVFP4; activaciones de expertos W4A16 en decode y verificacion especulativa (A16); prefill con A4 calibrado en grafos separados; mxfp8 mencionado en tags |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Paquete de runtime Flare (revision `gb202`); no safetensors ni GGUF estandar |
| Contrato de modelo preparado / ABI de ejecucion | 2 / 6 |
| GPUs requeridas | 1 (TP1) |
| Concurrencia maxima | 16 peticiones |
| KV cache al cargar | 20,3 GiB, 1.396.736 tokens KV, 152 slots de snapshot compartidos |
| Plan de dispositivo compilado | 73,5 GiB (94 asignaciones) |
| Motor requerido | Flare `6b586398` (2026-11-22) o superior |
| Hardware de replay | GB202 (RTX PRO 6000 Blackwell, SM120), 96 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer con mezcla de expertos (MoE) cuyos expertos enrutados se almacenan en NVFP4. El paquete no reentrena pesos: aplica una interpolacion rope de tipo YaRN con factor 4x, incrustada en la declaracion del paquete y de solo frecuencia (sin cambio de temperatura de atencion), para pasar de 262.144 a 1.048.576 tokens de contexto. Sobre esa base, el flag `--force-moe-decode-a16` hace que los expertos enrutados multipliquen activaciones de 16 bits durante la decodificacion y la verificacion especulativa, mientras que el prefill conserva activaciones A4 calibradas en grafos separados.

El paquete incorpora un plan de dispositivo compilado especifico para GB202 y un pool KV con 152 slots de snapshot compartidos. La decodificacion especulativa adaptativa del planificador opera con anchuras de 2 a 5 y una tasa de aceptacion de borradores del 44-58% medida. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de proposito general sobre el checkpoint Qwen3.8-Flash-Next.
- Procesamiento imagen-texto: el pipeline declarado es `image-text-to-text`.
- Contexto ultralargo de hasta 1M tokens con recuperacion needle exacta verificada a 268.051 y 1.040.052 tokens.
- Decodificacion especulativa adaptativa integrada en el planificador Flare (anchuras 2-5).
- Servicio concurrente de hasta 16 peticiones simultaneas.
- API compatible con OpenAI (`/v1/chat/completions`, `/v1/models` con `max_model_len: 1048576`).
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto se puede cargar un arbol de codigo extenso y formular preguntas transversales sin troceado, apoyandose en la recuperacion exacta verificada a mas de un millon de tokens.
- Agentes de investigacion documental: el modelo puede mantener trazas de razonamiento largas sobre corpus extensos, aunque a plena ocupacion de 16 peticiones el KV disponible por peticion baja a unos 87k tokens, por lo que conviene limitar la concurrencia para cargas de contexto largo.
- Procesamiento de imagenes con texto asociado: el pipeline imagen-texto permite extraer y razonar sobre contenido de documentos escaneados, capturas o diagramas junto a instrucciones textuales.
- Servicio de inferencia interno compatible con OpenAI: al exponer `/v1/chat/completions`, se integra como backend en aplicaciones existentes sin adaptadores propietarios.
- Evaluacion de precision de cuantizacion: la variante A16 sirve para medir el impacto del error de cuantizacion FP4 en las activaciones de expertos frente al paquete por defecto A4, con una penalizacion de throughput conocida (~7%).
- Despliegue en una sola GPU para equipos con un unico RTX PRO 6000 Blackwell: el paquete TP1 evita la necesidad de dos GPUs del hermano TP2, a costa de menor concurrencia (16 frente a 32).
- Recuperacion de informacion en corpus legales o cientificos de gran extension: la ventana de 1M tokens permite consultas sobre expedientes o articulos completos sin resumen previo.

## Benchmarks y rendimiento

| Metrica | Este paquete (TP1, A16) | TP1 por defecto (A4) | TP2 A16 |
|---|---|---|---|
| GPUs | 1 | 1 | 2 x Blackwell |
| Concurrencia maxima | 16 | 8 | 32 |
| Decodificacion, 1 peticion (tok/s) | 161 | 179 | 224 |
| Decodificacion, 8 concurrentes (tok/s) | 602 | 633 | no disponible |
| Decodificacion, 16 concurrentes (tok/s) | 798 | no capturado | 1.056 |
| KV cache al cargar | 20,3 GiB / 1.396.736 tokens | 20,1 GiB / 1.445.888 tokens | 108,1 GiB / 7.495.680 tokens |
| Slots de snapshot | 152 | 157 | 811 |
| Needle retrieval | exacto a 268.051 y 1.040.052 tokens | exacto | exacto |

Mediciones realizadas sobre una RTX PRO 6000 Blackwell de 96 GB, motor `6d6fe0c` (2026-11-23) para este paquete y `6b586398` (2026-11-22) para los hermanos, politica de planificador por defecto, sin `--memory-limit`, tablas de embedding en RAM de host, cache de prefijo de host de 64 GB (este paquete) o 256 GB (hermanos), cache fria, decodificacion medida sobre deltas de `/metrics` en generaciones de historia de 600 tokens. Aceptacion de borradores especulativos: 44-58%. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: una GB202, es decir, RTX PRO 6000 Blackwell con 96 GB (SM120). El replay exige esta arquitectura; no se contemplan otras.
- VRAM: el plan de dispositivo compilado ocupa 73,5 GiB (94 asignaciones) y el KV cache al cargar 20,3 GiB, sobre un presupuesto de GPU completa sin `--memory-limit`.
- No cabe en GPU de consumo (RTX 4090, 5090 u otras): el requisito de arquitectura SM120 y el tamano del plan lo impiden.
- Despliegue: exclusivamente mediante el runtime Flare de NVIDIA (`NVIDIA/hyperflare-inference`), compilado con `cargo build --release --manifest-path flare-cli/Cargo.toml` en el commit `6b586398` o posterior. Existe imagen de contenedor `ghcr.io/local-inference-lab/flare:release-6f2bd11-main-20261119`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Lanzamiento: `flare run JohannesBertens/Qwen3.8-Flash-Next-FLARE-1M-A16 --gpus 0`, seleccionando exactamente un dispositivo.
- Throughput medido: 161 tok/s en una peticion, 602 tok/s con 8 concurrentes y 798 tok/s con 16 (aproximadamente 50 tok/s por peticion a plena ocupacion).
- En hosts con SELinux hay que anadir `--security-opt label=disable` a `docker run` y montar el core empaquetado y `publisher.json` para que el UID 10001 pueda leerlos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPUs | Concurrencia | Decodificacion 1 peticion | Licencia |
|---|---|---|---|---|---|---|
| Este paquete (TP1, A16) | no disponible | 1.048.576 | 1 | 16 | 161 tok/s | nvidia-open-model-license |
| Qwen3.8-Flash-Next-FLARE-1M (TP1, A4) | no disponible | 1.048.576 | 1 | 8 | 179 tok/s | nvidia-open-model-license |
| Qwen3.8-Flash-Next-FLARE-1M-TP2-A16 | no disponible | 1.048.576 | 2 | 32 | 224 tok/s | nvidia-open-model-license |

Las tres variantes comparten checkpoint e interpolacion; difieren en precision de activaciones de expertos, numero de GPUs y concurrencia. El paquete por defecto es aproximadamente un 7% mas rapido en decodificacion y ofrece mas KV por peticion a plena ocupacion; la variante TP2 escala el throughput agregado a 1.056 tok/s con 16 peticiones. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el runtime Flare con ABI de ejecucion 6 y contrato de modelo preparado 2; motores anteriores al cargador de 2026-11-03 lo rechazan en la fase de preparacion.
- Dependencia de hardware muy estricta: solo funciona en GB202 (RTX PRO 6000 Blackwell, SM120); no hay ruta de ejecucion en otras GPU.
- A plena ocupacion de 16 peticiones, el KV disponible por peticion cae a unos 87k tokens frente a unos 181k con 8 peticiones, lo que provoca desalojo de prefijo antes en cargas agénticas de contexto largo. `--max-concurrency N` con N <= 16 permite recuperar un limite menor sin reexportar.
- La variante A16 sacrifica aproximadamente un 7% de throughput de decodificacion frente al paquete A4 por defecto.
- La licencia es nvidia-open-model-license, no una licencia de codigo abierto permisiva; conviene revisar sus terminos antes de uso comercial.
- El paquete muestra una divulgacion de editor en la primera carga que exige aceptacion manual del namespace `JohannesBertens` o el uso de flags `--dangerously-*`; la verificacion de identidad descarga `publisher.json` en cada carga online.
- Riesgo de alucinacion, sesgos conocidos y limitaciones idiomaticas del checkpoint base: no disponibles en la informacion proporcionada.
- Con solo 54 descargas y 0 likes, la validacion comunitaria del paquete es practicamente nula.
- El repositorio `main` solo contiene metadatos; los pesos reales viven en la revision `gb202`.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/JohannesBertens/Qwen3.8-Flash-Next-FLARE-1M-A16
- Hermano TP1 por defecto (A4): https://huggingface.co/JohannesBertens/Qwen3.8-Flash-Next-FLARE-1M
- Hermano TP2 A16: https://huggingface.co/JohannesBertens/Qwen3.8-Flash-Next-FLARE-1M-TP2-A16
- Checkpoint base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local
- Licencia del modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local/blob/main/LICENSE
- Repositorio del motor Flare: https://github.com/NVIDIA/hyperflare-inference
