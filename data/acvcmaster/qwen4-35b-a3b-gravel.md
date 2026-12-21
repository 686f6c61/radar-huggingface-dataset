# acvcmaster/Qwen4-35B-A3B-Gravel

## Resumen

Qwen4-35B-A3B-Gravel es un paquete de inferencia en formato `.gravel` (versión 2) que empaqueta el modelo Qwen4-35B-A3B en su build NVFP4 de RadixArk junto con su drafter DFlash 2, el encoder de visión, la cabeza MTP y una tabla de n-gramas de 20B parámetros. Lo publica el usuario acvcmaster y está pensado exclusivamente para el motor de inferencia Gravel, escrito en Rust y CUDA, que ejecuta el modelo en tarjetas NVIDIA Blackwell de consumo (`sm_120`), incluidas las de tan solo 12 GB de VRAM.

El modelo subyacente es un transformer MoE de 35B parámetros totales con 3B activos, licencia Apache 2.0 y pipeline image-text-to-text (capacidades multimodales). La propuesta diferencial del pack es la gestión de memoria: los 10.240 expertos se colocan por frecuencia de uso, los más usados permanecen en VRAM y el resto se descarga a una segunda GPU o a RAM del sistema, mientras la tabla de n-gramas de 19,1 GiB se lee desde SSD bajo demanda.

Es relevante porque demuestra una vía práctica para servir un MoE de 35B en hardware de consumo sin NVLink ni peer-to-peer, con decodificación especulativa integrada (DFlash 2) y un único fichero autocontenido de 44,4 GiB con checksums por sección. No obstante, es un formato propietario de un motor experimental que no pueden cargar Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con encoder de visión, cabeza MTP y drafter DFlash 2 |
| Parametros totales | 35B (modelo base) + 20B de embeddings n-gram + 2B MTP |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en expertos (códigos FP4 y escalas FP8 E4M3 por bloque de 16 valores); FP8 E4M3 en tabla de n-gramas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.gravel` pack versión 2 (44,4 GiB / 47.723.294.720 bytes); no compatible con safetensors, GGUF ni otros formatos estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token. El pack organiza 10.240 expertos distribuidos en 40 capas × 256 expertos por capa, almacenados en NVFP4 (códigos de 4 bits con escalas FP8 E4M3 por bloque de 16 valores), en un layout alineado a página con stride fijo, ordenado por capa y luego por experto. Los tensores densos (atención, expertos compartidos, embeddings, normas y LM head) ocupan 5,3 GiB; la cabeza MTP, 1,6 GiB; el encoder de visión, 0,8 GiB; y el drafter DFlash 2, 0,7 GiB con 5 capas y 395M parámetros.

La innovación principal del pack es de sistema más que de entrenamiento: los pesos se conservan byte a byte respecto a los checkpoints de origen, sin un segundo redondeo, y la colocación de expertos se adapta dinámicamente a la conversación en curso. La decodificación especulativa se apoya en el drafter DFlash 2 y en una tabla de n-gramas de 19,1 GiB en FP8 E4M3 con escala F32, que puede residir en SSD o en RAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (etiquetas think) y modo sin razonamiento, con ajustes de muestreo recomendados distintos para cada uno.
- Procesamiento de imágenes y texto (pipeline image-text-to-text) mediante el encoder de visión incluido en el pack.
- Llamada a herramientas (tool calls) y streaming a través de la API de Gravel.
- Decodificación especulativa con el drafter DFlash 2 y predicción multi-token (cabeza MTP).
- Servidor compatible con las APIs de OpenAI (`/v1/chat/completions`, `/v1/completions`) y Anthropic (`/v1/messages`), más `/v1/models`, `/metrics` y `/healthz`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local: el modelo puede generar y explicar código con razonamiento activado (modo thinking) y tool calls, ejecutándose íntegramente en una RTX 5070 o RTX 5060 Ti de 16 GB sin depender de la nube.
- Atención al cliente multimodal: al aceptar imágenes y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos, con el servidor de Gravel exponiendo la API de OpenAI para integrarse en backends existentes.
- Análisis de documentos e imágenes en estación de trabajo: el encoder de visión de 0,8 GiB permite tareas de image-text-to-text en equipos con 32 GB de RAM y una GPU Blackwell de 12 GB o más.
- Despliegue en dos GPU de consumo: con `--gpu 0,1`, un segundo card ejecuta los expertos que no caben en el primero sin NVLink ni peer-to-peer, útil para prototipos y entornos de desarrollo con hardware heterogéneo.
- Evaluación de decodificación especulativa: el pack incluye el drafter DFlash 2 y la tabla de n-gramas, lo que permite medir el impacto de la especulación en latencia y throughput sin descargar checkpoints adicionales.
- Integración en pipelines de agentes: la API Anthropic (`/v1/messages`) y el soporte de tool calls facilitan conectar el modelo a frameworks de agentes que ya hablan ese protocolo, con métricas Prometheus en `/metrics` para monitorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card de Qwen4-35B-A3B para arquitectura y benchmarks del modelo base, pero no incluye cifras propias.

## Requisitos de hardware

- GPU: NVIDIA Blackwell (`sm_120`), 12 GB de VRAM o más. Probado en RTX 5070 y RTX 5060 Ti de 16 GB.
- VRAM estimada: el pack completo ocupa 44,4 GiB en disco, pero el diseño de descarga de expertos permite funcionar con 12 GB de VRAM, dejando el resto en una segunda GPU o en RAM del sistema.
- RAM: unos 22,5 GB libres (32 GB en total); 20,5 GB adicionales si se usa `--ngram-table ram`.
- CPU: x86-64 con AVX2, FMA y F16C; AVX-VNNI se aprovecha si está presente.
- Disco: SSD con unos 48 GB; con `--ngram-table ram`, cualquier disco sirve.
- Sistema: Linux con driver NVIDIA reciente.
- Despliegue: exclusivamente el motor Gravel (build que lea el formato de pack versión 2, `main` desde 2026-12-14). No es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gravel | 35B totales, 3B activos (+20B n-gram, 2B MTP) | no disponible | Apache 2.0 | `.gravel` v2 / solo Gravel | Pack publicado por acvcmaster |
| Qwen4-35B-A3B (original) | 35B totales, 3B activos | no disponible | Apache 2.0 | Checkpoint estándar / Transformers, vLLM, SGLang | Repositorio oficial Qwen |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | Apache 2.0 | NVFP4 / motores compatibles con NVFP4 | Repositorio RadixArk |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter de 395M (5 capas) | no disponible | Apache 2.0 | Checkpoint del drafter | Repositorio RadixArk |

La diferencia entre el pack Gravel y las alternativas no está en los pesos (idénticos byte a byte al NVFP4 de RadixArk) sino en el formato y el motor: Gravel añade colocación dinámica de expertos, tabla de n-gramas y servidor con APIs OpenAI y Anthropic, a cambio de atarse a un único runtime experimental.

## Limitaciones y advertencias

- Formato propietario: solo Gravel puede leer el fichero; Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.
- Motor experimental: Gravel está escrito con agentes de codificación de IA; sus kernels se comparan con una referencia en CPU, pero nadie ha revisado todo el código de forma independiente. Los formatos y opciones pueden cambiar y una versión futura de Gravel puede requerir un pack nuevo.
- Hardware restringido: requiere NVIDIA Blackwell (`sm_120`) y Linux; no funciona en GPUs anteriores ni en otros sistemas operativos.
- Restricción de parámetros de muestreo: Gravel acepta `temperature`, `top_p` y `top_k`, pero solo admite `presence_penalty=0`, mientras que Qwen recomienda `presence_penalty=1.5` en modo sin razonamiento.
- Riesgo de alucinación y sesgos: no hay información específica publicada para este pack; son los del modelo base Qwen4-35B-A3B.
- Idiomas y contexto: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de los checkpoints de origen (Qwen y RadixArk) y del propio motor Gravel.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria de funcionamiento en producción.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/acvcmaster/Qwen4-35B-A3B-Gravel
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Gravel (GitHub): https://github.com/acvcmaster/gravel
- Especificación del formato de pack: https://github.com/acvcmaster/gravel/blob/main/docs/pack-format.md
