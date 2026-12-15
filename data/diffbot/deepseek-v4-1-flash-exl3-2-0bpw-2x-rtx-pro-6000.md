# diffbot/DeepSeek-V4.1-Flash-EXL3-2.0bpw-2x-RTX-PRO-6000

## Resumen

DeepSeek-V4.1-Flash-EXL3-2.0bpw-2x-RTX-PRO-6000 es una cuantización comunitaria en formato EXL3 (3 bits) del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario diffbot. El modelo base es un MoE (mixture of experts) de DeepSeek con 218.691.507.682 parámetros totales según los metadatos del Hub, orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`) y con una ventana de contexto de 1M tokens según la model card. La cuantización está calibrada específicamente para servir el modelo en dos tarjetas RTX PRO 6000 Blackwell (sm_120, 96 GB cada una) con tensor-parallel 2 mediante vLLM.

La relevancia de este pack radica en que permite ejecutar un modelo MoE de gran tamaño con contexto completo de 1M tokens en hardware de estación de trabajo Blackwell, manteniendo los expertos enrutados en EXL3 3 bits y el resto de tensores en FP8 original de DeepSeek. La model card reporta velocidades de 277-289 tokens/s en codificación agéntica con el runtime de CPU opcional, y una calidad cercana al original (KL medio de 0,011 nats en texto agéntico, GSM8K-200 del 98,5% y HumanEval del 97,0%). El repo ocupa 1035,8 GB e incluye además un drafter DSpark opcional afinado para código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, con atención MLA dispersa (sparse MLA) según los kernels mencionados |
| Parámetros totales | 218.691.507.682 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens (ventana completa; KV cache FP8 de 1,07M tokens en 2,81 GiB) |
| Tipos de cuantización | EXL3 3 bits (expertos enrutados calibrados), FP8 (resto de tensores), int4 (tablas Engram), FP4/FP8 en el drafter opcional |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards `model-00001` a `model-00048`, 332 GB del pack) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek (familia DeepSeek-V4.1-Flash-1017). En esta cuantización, los expertos enrutados se han cuantizado con el método EXL3 3 bits calibrado por el autor (método de coolbho3k), mientras que el resto de tensores conservan el FP8 original de DeepSeek. Las tablas Engram se almacenan en int4. El pack incluye además un drafter DSpark (decodificación especulativa) con expertos EXL3 3 bits, y una variante opcional `drafter-code-k7` (5,8 GB) afinada para código y uso agéntico de herramientas, así como `drafter-code-fp8` (7,9 GB) en formato FP8/FP4 original.

El despliegue se realiza con vLLM en tensor-parallel 2 sobre dos RTX PRO 6000 Blackwell (sm_120). Un tercio de los expertos enrutados permanece en RAM del host fijada (pinned), ejecutándose mediante kernels sm_120 personalizados en las GPU (por defecto) o mediante un runtime de CPU opcional sobre un host AVX-512 grande, que la model card señala como la forma más rápida de servir el modelo. Los kernels personalizados incluyen `xmoe`, `xmoe_bulk`, `xmoe_do`, `xmoe_do_i8`, `fp8ar`, `rowtopk`, `sparse_mla_epilogue` y `mxfp8_pingpong`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (la model card indica que los benchmarks GSM8K y HumanEval se midieron con thinking off y decodificación greedy).
- Capacidades multimodales de imagen-texto-a-texto (pipeline `image-text-to-text`; el script de verificación `bench/test-image.py` confirma soporte de imagen).
- Generación de código y tareas de codificación agéntica multi-turno con llamadas a herramientas (la model card describe un benchmark de 104 turnos con tool calls).
- Soporte de tool calling / function calling verificado mediante `bench/test-toolcall.py`.
- Razonamiento multi-paso y agentes: la model card reporta sesiones agénticas concurrentes (1 y 4 sesiones) con definiciones de herramientas enviadas en cada petición.
- Contexto largo de 1M tokens con recuperación tipo "needle" verificada a 1,04M tokens y llamada a herramienta posterior funcional.
- Decodificación especulativa opcional mediante drafter DSpark (k=7) afinado para código.
- Capacidades multilingües: no disponible.

## Casos de uso

- Codificación agéntica en producción: el modelo puede gestionar sesiones multi-turno con llamadas a herramientas (104 turnos en el benchmark de la model card) y sostener 4 sesiones concurrentes a 154-159 tokens/s agregados con el runtime de CPU, gracias a su ventana de 1M tokens y al soporte de tool calling.
- Análisis de repositorios completos: con 1M tokens de contexto, un prompt de 1,04M tokens se prellena en 93 segundos (11.179 tokens/s), permitiendo ingerir bases de código extensas y hacer preguntas sobre ellas con recuperación fiable ("needle found").
- Asistentes de código en IDE con contexto largo: la decodificación contra un prompt de código de 46K tokens alcanza 214,8-223,2 tokens/s con el runtime de CPU, adecuado para autocompletado y edición asistida en streaming.
- Atención al cliente automatizada: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia, con tool calling para consultar sistemas internos.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite extraer y razonar sobre información de capturas, diagramas o documentos escaneados combinados con texto.
- Despliegue en estación de trabajo Blackwell: dos RTX PRO 6000 de 96 GB sirven el modelo completo (332 GB de pack) con un tercio de expertos en RAM del host, lo que facilita entornos de desarrollo o evaluación local sin clúster.
- Razonamiento matemático verificado: GSM8K-200 del 98,5% con decodificación greedy lo hace apto para tutoría o resolución de problemas matemáticos de nivel escolar.
- Evaluación de modelos y benchmarking interno: al mantener KL bajo (0,011 nats en texto agéntico) frente al original, sirve como sustituto práctico del checkpoint completo en pruebas de calidad.

## Benchmarks y rendimiento

| Métrica | Original 1017 (segunda ejecución) | Este pack, runtime CPU | Este pack, solo GPU |
|---|---:|---:|---:|
| KL, texto neutro | 0,0082 | 0,0520 | 0,0522 |
| KL, código | 0,0050 | 0,0309 | 0,0306 |
| KL, agéntico | 0,0047 | 0,0110 | 0,0111 |
| KL, short100 | no disponible | 0,0349 | 0,0338 |
| GSM8K-200 | no disponible | 98,5% | 98,5% |
| HumanEval | no disponible | 97,0-97,6% | 97,0% |

| Velocidad (tokens/s) | Runtime CPU | Solo GPU |
|---|---:|---:|
| Codificación agéntica, 1 sesión | 277-289 | 224,1 |
| Código, 1 stream (prompt 46K) | 214,8-223,2 | 172,8 |
| Prefill fresco (40K tokens) | 14.333-15.244 | 11.157-11.467 |
| 4 sesiones agénticas (agregado) | 154-159 | 110,4 |
| 4 streams de 46K (agregado) | 470,0-505,2 | 362,9 |

A 1M tokens con runtime CPU: un prompt de 1.040.034 tokens se prellena en 93 s (11.179 tokens/s), se encuentra el "needle" y una llamada a herramienta posterior funciona, con unos 2,5 GB libres por tarjeta en el pico. Las cifras KL se midieron con top-512 logprobs sobre tres corpus de AtomicChat y el panel short100 de kyuz0; GSM8K-200 y HumanEval con thinking off y decodificación greedy. El KL agéntico de 0,011 nats se cita en el resumen como "mean KL 0.011 nats on agentic coding text".

## Requisitos de hardware

- VRAM: dos GPU sm_120 con 96 GB cada una (RTX PRO 6000 Blackwell). El pack ocupa 332 GB; un tercio de los expertos enrutados reside en RAM del host fijada.
- RAM del host: aproximadamente 260 GiB libres.
- Disco: unos 340 GB.
- GPU recomendadas: 2× RTX PRO 6000 Blackwell (sm_120) para el despliegue documentado; un nodo de 8× RTX PRO 6000 puede servir dos réplicas de 4 GPU con todos los expertos en VRAM según `docs/PROFILE-8x.md`.
- No cabe en GPU de consumo (RTX 4090, etc.): el requisito mínimo documentado es de dos tarjetas de 96 GB.
- Opciones de despliegue: vLLM con tensor-parallel 2 mediante la receta Docker incluida (`recipe/serve/serve.sh`), API compatible con OpenAI en el puerto 8000; runtime de CPU opcional con `CPU_EXPERTS=1` sobre host AVX-512 (VNNI, VBMI, VBMI2); drafter especulativo opcional con `DS41_DRAFTER=code SPEC_K=7`.
- Latencia y throughput: ver tabla de benchmarks; el prefill de 1M tokens tarda 93 s con runtime CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffbot/DeepSeek-V4.1-Flash-EXL3-2.0bpw-2x-RTX-PRO-6000 (este) | 218,7B (metadatos Hub) | 1M | EXL3 3 bits + FP8 | MIT | Hugging Face, 1589 descargas, 58 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible en la información | 1M (según la model card del pack) | FP8 original | no disponible en la información | Hugging Face (referenciado como base) |
| diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible | no disponible | EXL3 3 bits (variante 3bpw) | no disponible | referenciado en la receta de descarga de la model card |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la referencia del original 1017 usada como línea base de KL (0,0082 / 0,0050 / 0,0047 nats).

## Limitaciones y advertencias

- Es una cuantización de 3 bits: aunque el KL es bajo (0,011-0,052 nats según corpus), existe degradación medible frente al checkpoint original, especialmente en texto neutro (KL 0,0520 frente a 0,0082).
- Un cambio en el lado de decodificación no es bit-exacto: el runtime de CPU omite el enrutamiento de expertos para filas de draft que va a rechazar; la model card indica que pasó comprobaciones de acuerdo teacher-forced y de comportamiento agéntico, pero no es idéntico bit a bit.
- Requisitos de hardware muy específicos: dos GPU sm_120 de 96 GB, driver CUDA 13, Docker con NVIDIA container toolkit, ~260 GiB de RAM de host y ~340 GB de disco; no es desplegable en GPU de consumo.
- El runtime de CPU requiere un host x86_64 con AVX-512 (VNNI, VBMI, VBMI2) y muchos núcleos y canales de memoria; sin él, el rendimiento baja a las cifras de "solo GPU".
- La compilación de kernels personalizados tarda unos 6 minutos y depende de la receta Docker incluida.
- Las cifras de codificación agéntica en modo solo GPU se midieron con una versión anterior del cliente de replay que no enviaba las definiciones de herramientas, por lo que no son directamente comparables.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia MIT declarada.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere validación en producción.
- El repo incluye componentes opcionales (drafter-code-k7, drafter-code-fp8) que pueden excluirse con `--exclude 'drafter-code-k7/*'`; su ausencia afecta a la decodificación especulativa, no al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-2.0bpw-2x-RTX-PRO-6000
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Documentación incluida en el repo: `docs/SPEED.md`, `docs/FIDELITY.md`, `docs/DRAFTER.md`, `docs/HOW-IT-FITS.md`, `docs/PROFILE-8x.md`, `recipe/README.md`, `recipe/cpuexp/README.md`
- Scripts de verificación: `bench/needle-test.py`, `bench/test-toolcall.py`, `bench/test-image.py`
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
