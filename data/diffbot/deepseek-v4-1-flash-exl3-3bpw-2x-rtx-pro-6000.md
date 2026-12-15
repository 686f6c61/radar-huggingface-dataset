# diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000

## Resumen

DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 es un paquete de cuantizacion publicado por diffbot sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text. El paquete aplica una cuantizacion EXL3 de 3 bits calibrada por el propio autor a los expertos enrutados, manteniendo en FP8 el resto de tensores del checkpoint original, con el objetivo de servir el modelo completo con su ventana de contexto de 1 millon de tokens en dos GPU RTX PRO 6000 Blackwell de 96 GB cada una (sm_120).

La relevancia del paquete es de despliegue: el checkpoint original no cabe en dos tarjetas de 96 GB, y esta cuantizacion reduce el peso a aproximadamente 332 GB en 48 shards, con un tercio de los expertos enrutados residiendo en RAM del host y ejecutandose mediante kernels sm_120 personalizados o un runtime de CPU AVX-512 opcional. El autor reporta 277-289 tokens/s en codigo agentico de un solo hilo con el runtime de CPU, 214,8-223,2 tokens/s decodificando contra un prompt de codigo de 46K tokens y 14.333-15.244 tokens/s de prefill fresco a 40K tokens, con una fidelidad declarada de KL medio de 0,011 nats en texto agentico respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal image-text-to-text; el paquete conserva FP8 en tensores no enrutados y aplica EXL3 3-bit a los expertos enrutados |
| Parametros totales | 218.691.507.682 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (ventana completa; cache KV FP8 de 1,07M tokens en 2,81 GiB) |
| Tipos de cuantizacion | EXL3 3-bit calibrada (expertos enrutados), FP8 (resto de tensores), int4 (tablas Engram), EXL3 3-bit en el drafter DSpark; variante opcional FP8/FP4 para el drafter de codigo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, model-00001 a model-00048, ~332 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidad multimodal de entrada de imagen y texto, etiquetado en el Hub como deepseek_v41 y con pipeline image-text-to-text. El paquete no reentrena: cuantiza los expertos enrutados con el metodo EXL3 3-bit calibrado de coolbho3k y deja el resto de tensores en el FP8 original de DeepSeek. Incluye ademas un drafter DSpark (decodificacion especulativa) con expertos EXL3 3-bit, y una variante opcional de ese drafter sintonizada para codigo y uso de herramientas agentico en k=7.

La innovacion tecnica del paquete es el reparto de memoria: un tercio de los expertos enrutados queda en RAM del host fijada (pinned), ejecutada por kernels sm_120 personalizados en las GPU por defecto, o por un runtime de CPU AVX-512 (VNNI, VBMI, VBMI2) opcional que el autor senala como la via mas rapida. El stack incluye kernels propios (xmoe, xmoe_bulk, xmoe_do, xmoe_do_i8, fp8ar, rowtopk, sparse_mla_epilogue, mxfp8_pingpong) y se sirve con vLLM en tensor-parallel 2 mediante una API compatible con OpenAI. El mismo download permite servir un nodo de 8x RTX PRO 6000 como dos replicas de 4 GPU con todos los expertos en VRAM. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (las pruebas de calidad se hicieron con thinking desactivado y decodificacion greedy).
- Capacidad multimodal de entrada: el pipeline es image-text-to-text y el repositorio incluye una prueba de imagen (`bench/test-image.py`).
- Codigo y matematicas: el autor reporta 98,5% en GSM8K-200 y 97,0-97,6% en HumanEval.
- Tool calling y function calling: se valida con `bench/test-toolcall.py` y el benchmark agentico envia las definiciones de herramientas en cada peticion.
- Razonamiento agentico multi-turno: el benchmark de replay cubre 104 turnos con llamadas a herramientas.
- Contexto largo: ventana de 1M tokens, con prueba de aguja en un prompt de 1.040.034 tokens y llamada a herramienta posterior funcional.
- Decodificacion especulativa opcional con el drafter DSpark (k=7) para codigo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Codigo agentico en produccion: el paquete esta optimizado para sesiones multi-turno con llamadas a herramientas y definiciones enviadas en cada peticion, con 277-289 tokens/s en una sesion y 154-159 tokens/s agregados en cuatro sesiones concurrentes usando el runtime de CPU. Es adecuado para agentes de edicion de codigo que necesitan contexto de repositorio extenso.
- Analisis de repositorios completos: con 1M tokens de contexto y cache KV FP8 de 1,07M tokens en 2,81 GiB, se pueden cargar arboles de codigo enteros y hacer preguntas de aguja sin trocear el contexto.
- Procesamiento de documentos largos con imagen: al ser image-text-to-text, permite extraer y razonar sobre capturas, diagramas o paginas escaneadas junto a texto extenso en una sola ventana.
- Servicio de inferencia compatible con OpenAI: el stack levanta una API en el puerto 8000 con el identificador de modelo deepseek-v4.1-flash, lo que facilita integrarlo en aplicaciones existentes sin cambiar clientes.
- Despliegue en nodo de 8 GPU: el mismo download sirve dos replicas de 4 GPU con todos los expertos en VRAM, util para equipos que quieren mayor throughput por nodo sin volver a cuantizar.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL, top-1 agreement y gates por cambio en `docs/FIDELITY.md`, lo que lo hace util como referencia para estudiar el impacto de EXL3 3-bit frente al checkpoint FP8.
- Decodificacion especulativa para generacion de codigo de un solo flujo: activando `DS41_DRAFTER=code` con `SPEC_K=7` se usa el drafter sintonizado para codigo, pensado para cargas de un stream sobre todo codigo.

## Benchmarks y rendimiento

Rendimiento medido en 2x RTX PRO 6000 (96 GB, sm_120):

| Configuracion | Codigo agentico, 1 sesion | Codigo, 1 stream (prompt 46K) | Prefill fresco (40K tokens) | Agregado bajo carga | Contexto |
|---|---:|---:|---:|---|---|
| Runtime de CPU (`CPU_EXPERTS=1`) | 277-289 tok/s | 214,8-223,2 tok/s | 14.333-15.244 tok/s | 4 sesiones agenticas 154-159; cuatro streams de 46K 470,0-505,2 tok/s | 1M; cache KV FP8 de 1,07M tokens en 2,81 GiB |
| Solo GPU (por defecto) | 224,1 tok/s | 172,8 tok/s | 11.157-11.467 tok/s | 4 sesiones agenticas 110,4; cuatro streams de 46K 362,9 tok/s | 1M; cache KV FP8 de 1,07M tokens |

A 1M tokens con runtime de CPU: un prompt de 1.040.034 tokens hace prefill en 93 s (11.179 tokens/s), encuentra la aguja y permite una llamada a herramienta posterior, con unas 2,5 GB libres por tarjeta en el pico.

Calidad frente al checkpoint original 1017:

| | KL texto neutro | KL codigo | KL agentico | KL short100 | GSM8K-200 | HumanEval |
|---|---:|---:|---:|---:|---:|---:|
| Original 1017, segunda ejecucion (suelo de ruido) | 0,0082 | 0,0050 | 0,0047 | no disponible | no disponible | no disponible |
| Este paquete, runtime de CPU | 0,0520 | 0,0309 | 0,0110 | 0,0349 | 98,5% | 97,0-97,6% |
| Este paquete, solo GPU | 0,0522 | 0,0306 | 0,0111 | 0,0338 | 98,5% | 97,0% |

Las cifras de KL son nats medios (cota inferior) frente al original 1017 sobre tres corpus de AtomicChat (top-512 logprobs, con ejecucion propia del checkpoint original como referencia) y sobre el panel short100 de vocabulario completo de kyuz0. GSM8K-200 y HumanEval se midieron con thinking desactivado y decodificacion greedy. Las lecturas de KL provienen de la ruta de prefill, que esta version deja bit-identica. Un cambio en la ruta de decodificacion no es bit-exacto: el runtime de CPU omite el enrutado de expertos para filas de borrador que va a rechazar.

## Requisitos de hardware

- Dos GPU sm_120 (Blackwell) con 96 GB cada una, es decir, 2x RTX PRO 6000, con driver CUDA 13.
- Alrededor de 260 GiB de RAM de host libre y 340 GB de disco para el download y la ejecucion.
- Docker con el NVIDIA container toolkit para construir la imagen de servicio.
- El runtime de CPU opcional requiere host x86_64 con AVX-512 (VNNI, VBMI, VBMI2), muchos nucleos y canales de memoria; se compila y verifica en la maquina de servicio con `cpuexp/build.sh` y `cpuexp/check_host.sh`.
- No cabe en GPU de consumo: el paquete pesa ~332 GB y el requisito minimo declarado son dos tarjetas de 96 GB.
- Opciones de despliegue: vLLM en tensor-parallel 2 a traves del script `serve/serve.sh` (API compatible con OpenAI en el puerto 8000), con los kernels propios compilados en `kernels/build.sh` (unos 6 minutos). El mismo download sirve un nodo de 8x RTX PRO 6000 como dos replicas de 4 GPU con todos los expertos en VRAM.
- Latencia y throughput: ver la tabla de benchmarks; el prefill de un prompt de 1,04M tokens tarda 93 s con runtime de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (original, FP8) | 218.691.507.682 | 1M | Referencia de KL; este paquete reporta KL 0,011 nats en agentico frente a el | no disponible en la informacion proporcionada | Hugging Face (deepseek-ai/DeepSeek-V4.1-Flash-1017) |
| DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 (este paquete) | 218.691.507.682 | 1M | 277-289 tok/s agentico (CPU runtime); GSM8K-200 98,5%; HumanEval 97,0-97,6% | MIT | Hugging Face (diffbot) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para este paquete; la fidelidad medida es KL frente al checkpoint original, no correccion factual.
- La cuantizacion introduce deriva respecto al original: KL medio de 0,0520 nats en texto neutro y 0,0309 en codigo, frente a un suelo de ruido de 0,0082 y 0,0050 respectivamente.
- La ruta de decodificacion del runtime de CPU no es bit-exacta: omite el enrutado de expertos para filas de borrador que se van a rechazar; se valido con acuerdo teacher-forced y comprobaciones de comportamiento agentico, no con igualdad bit a bit.
- Las cifras de codigo agentico en modo solo GPU se midieron con una version anterior del cliente de replay que no enviaba las definiciones de herramientas, por lo que no son directamente comparables con las del runtime de CPU.
- Limitacion de hardware severa: requiere dos GPU Blackwell de 96 GB y ~260 GiB de RAM de host; no es desplegable en GPU de consumo ni en configuraciones de menor VRAM.
- El runtime de CPU solo es aplicable en hosts x86_64 con AVX-512 (VNNI, VBMI, VBMI2) y suficiente ancho de memoria; en otros hosts hay que usar el modo solo GPU.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificacion.
- La licencia MIT del paquete aplica a la cuantizacion; no se especifica en la informacion disponible la licencia del modelo base, por lo que conviene comprobarla antes de uso comercial.
- El paquete incluye archivos opcionales (drafter de codigo en EXL3 y en FP8/FP4) que pueden excluirse del download con `--exclude 'drafter-code-k7/*'`.

## Enlaces

- Hugging Face: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Documentacion incluida en el repo: `docs/SPEED.md`, `docs/FIDELITY.md`, `docs/DRAFTER.md`, `docs/HOW-IT-FITS.md`, `docs/PROFILE-8x.md`, `recipe/README.md`, `recipe/cpuexp/README.md`
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
