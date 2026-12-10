# BarraHome/Mellum2.1-12B-A2.5B-Thinking-W4A16-Kosken

## Resumen

Mellum2.1-12B-A2.5B-Thinking-W4A16-Kosken es una cuantizacion del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un transformer de tipo Mixture of Experts (MoE) desarrollado por JetBrains. Esta version concreta la publica el usuario BarraHome y esta optimizada para inferencia en GPUs AMD RDNA4 mediante vLLM, empleando el formato compressed-tensors pack-quantized con expertos enrutados en INT4 y capas de atencion en INT8.

El modelo base declara 12B parametros totales con 2.5B activos por token, aunque el repositorio safetensors reporta 1.910.305.762 parametros efectivamente almacenados, lo que refleja la compresion de pesos. La cuantizacion reduce el peso en memoria de GPU de 25,11 GiB a 7,44 GiB, lo que permite ejecutar el modelo en una unica GPU de 32 GB con holgura.

Su relevancia actual radica en que combina tres elementos poco habituales: cuantizacion mixta INT4/INT8 con AutoRound, inclusion de la capa MTP (multi-token prediction) para decodificacion especulativa sin descarga adicional, y un kernel INT8 especifico para RDNA4 disponible desde vLLM 0.35. El resultado es un incremento de velocidad de decodificacion de 131,5 a 208,7 tok/s en una sola peticion, con una degradacion de calidad medida de solo +0,4% en NLL medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con capa MTP para decodificacion especulativa |
| Parametros totales | 12B (nominal del modelo base); 1.910.305.762 almacenados en safetensors |
| Parametros activos | 2.5B |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | INT4 (W4A16, grupo 128, simetrico, AutoRound) para expertos enrutados; INT8 por canal para atencion q/k/v/o y lm_head; BF16 para routers, normas y embeddings |
| Idiomas soportados | No disponible (la model card incluye evaluacion en documentos en ingles y espanol, pero no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors pack-quantized |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas y 64 expertos enrutados por capa, con 2.5B parametros activos sobre 12B totales. Esta version cuantizada aplica AutoRound 0.17.0 (con transformers 5.27.0) sobre los pesos en BF16 del modelo original: W4A16 con grupo 128 y simetria para los expertos enrutados, y W8 por canal para atencion y lm_head. El conjunto de calibracion son 128 muestras de 2048 tokens de NeelNanda/pile-10k con 200 iteraciones, un proceso que consumio 35 minutos en una R9700 con un pico de 84 GB de RAM de host y 16 GB de VRAM.

La innovacion principal es la integracion de la capa MTP procedente de JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP mediante un script de empalme (`splice_mellum.py`), lo que habilita decodificacion especulativa sin descarga adicional. vLLM sirve Mellum a traves de su backend de Transformers y empareja la capa MTP con los objetivos de cuantizacion de la capa 0, por lo que los expertos MTP usan el mismo tamano de grupo (128) y la atencion MTP es INT8 como la atencion principal. Los expertos MTP se cuantizaron con redondeo al mas cercano y busqueda de clip por grupo, no con AutoRound.

## Capacidades

- Generacion de texto conversacional y modo thinking (el ejemplo de servicio usa `--reasoning-parser qwen3`, lo que indica soporte de etiquetas think).
- Razonamiento multi-paso y cadenas de pensamiento, herencia del modelo base Thinking.
- Tool calling / function calling: el autor indica anadir `--enable-auto-tool-choice --tool-call-parser hermes` para llamadas a herramientas.
- Generacion de codigo: la evaluacion incluye archivos fuente en Go y Python, con NLL de 0,8187 y 0,6199 respectivamente.
- Capacidades multilingues: se evalua en documentos en ingles y espanol, aunque no se declara una lista formal de idiomas.
- Decodificacion especulativa mediante capa MTP integrada (aceptacion greedy de 0,712).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistente de codigo en produccion: el modelo se evalua sobre codigo Go y Python y admite tool calling, por lo que puede integrarse en pipelines de CI/CD o en asistentes de IDE que invocan herramientas externas.
- Atencion al cliente automatizada: con 32.768 tokens de contexto y modo thinking, puede gestionar conversaciones multi-turno con historial largo y razonamiento previo a la respuesta.
- Despliegue en estaciones de trabajo con GPU AMD RDNA4: al ocupar 7,44 GiB de pesos en una R9700 de 32 GB, permite servir el modelo en hardware de escritorio profesional sin necesidad de GPUs de centro de datos.
- Razonamiento documental en espanol e ingles: la evaluacion NLL sobre documentacion de producto en ambos idiomas (con mejora incluso en espanol, 2,7821 frente a 2,8085 del BF16) respalda su uso en resumenes y extraccion de informacion bilingue.
- Agentes con multiples pasos: la combinacion de tool calling, contexto de 32k y decodificacion especulativa lo hace adecuado para bucles de agente donde la latencia importa.
- Servicio de inferencia de bajo coste: con 208,7 tok/s en una peticion y 553,5 tok/s de salida agregada con 8 usuarios, sirve para cargas interactivas moderadas en una sola GPU.
- Prototipado e investigacion: la licencia Apache-2.0 y el formato estandar compressed-tensors facilitan experimentacion y ajuste fino posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el BF16 original con esta cuantizacion, misma imagen de vLLM y mismos flags:

| Metrica | BF16 original | Esta cuantizacion |
|---|---|---|
| NLL medio por token (28.314 tokens) | 1,5588 | 1,5644 (+0,4%) |
| Documentos en ingles (4.313 tokens) | 2,8173 | 2,8381 |
| Documentos en espanol (7.121 tokens) | 2,8085 | 2,7821 |
| Codigo Go (8.950 tokens) | 0,7988 | 0,8187 |
| Codigo Python (7.930 tokens) | 0,6098 | 0,6199 |
| Pesos en memoria de GPU | 25,11 GiB | 7,44 GiB |
| Decodificacion, una peticion, MTP 1, greedy | 131,5 tok/s | 208,7 tok/s |
| Aceptacion MTP, greedy | 0,734 | 0,712 |

Rendimiento con `vllm bench serve` (dataset aleatorio, 1.024 tokens de entrada y 1.024 de salida, 4 peticiones por usuario, `--ignore-eos`):

| Usuarios | Tok/s de salida | TTFT mediana | TPOT mediana |
|---|---|---|---|
| 1 | 172,4 | 105 ms | 5,0 ms |
| 4 | 366,4 | 128 ms | 9,3 ms |
| 8 | 553,5 | 137 ms | 12,9 ms |

El autor advierte que los tokens aleatorios dan pocas aciertos a la capa MTP, por lo que el trafico de chat decodifica mas rapido que esta tabla. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,44 GiB de pesos en GPU; el autor sirve con `--gpu-memory-utilization 0.5` en una GPU de 32 GB, lo que deja margen para cache KV y contexto.
- GPU probada: AMD Radeon AI PRO R9700 (gfx1201, RDNA4, 32 GB).
- GPU recomendadas: RDNA4 con soporte de kernel INT8 (`RDNAW8A16LinearKernel`); se requiere vLLM 0.35 o superior. Con vLLM 0.34.0 carga con la misma calidad pero sin kernel INT8 RDNA4 y decodifica a 77,8 tok/s en una peticion.
- Cabe en GPU consumer: si, en GPUs RDNA4 de gama alta con 32 GB; no se ha probado en otras.
- Opciones de despliegue: vLLM (imagenes ROCm `vllm/vllm-openai-rocm:nightly`, version 0.35.0rc1.dev499, torch 2.14.0+rocm10.1.0). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 208,7 tok/s en una peticion con MTP; 172,4 tok/s de salida y 105 ms de TTFT con un usuario; 553,5 tok/s agregados con 8 usuarios.
- Nota de entorno: en ROCm debe configurarse `CT_ENFORCE_EAGER=1`, porque compressed-tensors usa por defecto un kernel Triton que invoca una funcion libdevice solo disponible en CUDA.
- No probado: GPUs NVIDIA, CDNA, RDNA3 ni tensor parallelism.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-W4A16-Kosken | 12B totales / 2.5B activos | 32.768 | INT4/INT8 (compressed-tensors) | Apache-2.0 | Hugging Face, vLLM ROCm |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (BF16) | 12B totales / 2.5B activos | No disponible | BF16 | Apache-2.0 | Hugging Face |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP | 12B totales / 2.5B activos | No disponible | BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks academicos ni de otras alternativas comparables en la informacion proporcionada, por lo que la comparacion se limita al modelo base y su variante MTP.

## Limitaciones y advertencias

- Solo se ha probado en una GPU AMD Radeon AI PRO R9700 (RDNA4); no hay validacion en NVIDIA, CDNA, RDNA3 ni con tensor parallelism.
- Requiere vLLM 0.35 o superior para aprovechar el kernel INT8 RDNA4; con 0.34.0 el rendimiento cae a 77,8 tok/s en una peticion.
- En ROCm es obligatorio `CT_ENFORCE_EAGER=1` para evitar un fallo del kernel Triton de compressed-tensors.
- La cuantizacion introduce una degradacion medible: +0,4% de NLL medio, con empeoramiento en ingles y codigo (Go y Python) y ligera mejora en espanol.
- La aceptacion MTP baja de 0,734 a 0,712, lo que reduce el beneficio de la decodificacion especulativa.
- No se declara lista oficial de idiomas ni se han publicado benchmarks academicos estandar.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion fuera del hardware probado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BarraHome/Mellum2.1-12B-A2.5B-Thinking-W4A16-Kosken
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Variante MTP del modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-MTP
