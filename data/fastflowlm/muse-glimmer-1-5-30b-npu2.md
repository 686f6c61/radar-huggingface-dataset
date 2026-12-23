# FastFlowLM/Muse-Glimmer-1.5-30B-NPU2

## Resumen

Muse-Glimmer-1.5-30B-NPU2 es el paquete de pesos de FastFlowLM para ejecutar el modelo denso multimodal Muse-Glimmer 1.5 de 30B de Meta sobre la NPU AMD XDNA 2 (Ryzen AI). No es un modelo nuevo, sino una conversion de los pesos Q4_K publicados por Meta (entrenados con quantization-aware training) al formato propietario `q4nx` de FLM, sin recuantizar, para que el runtime `flm` los cargue en la NPU.

El modelo base es un vision-language model denso de 30B con 52 capas de decoder, atencion hibrida (tres capas de ventana deslizante de 2.048 tokens por cada capa de atencion completa), 6.656 de hidden size, 32 cabezas de query y 2 de key-value, vocabulario de 202.048 tokens y un encoder de vision de 50 capas para imagen y video. Siempre razona antes de responder (con niveles `reasoning_effort` low, medium, high y xhigh, por defecto xhigh) y soporta tool calling, con una ventana de contexto por defecto de 32.768 tokens.

Su relevancia es de despliegue: demuestra que un modelo de 30B con vision y razonamiento puede correr en local sobre hardware AMD Ryzen AI MAX+ PRO 395 sin GPU dedicada, con un coste de fidelidad respecto a BF16 medido (KL 0.0238, top-1 95,1%). Requiere FLM >= v1.0.17 y los archivos no son cargables por otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decoder de 52 capas con atencion hibrida ventana deslizante 2.048 / atencion completa + encoder de vision de 50 capas) |
| Parametros totales | 30B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor por defecto) |
| Tipos de cuantizacion | Q4_K (pesos del decoder, token embedding y output head, repackeados); normas en F32; encoder de vision y proyector en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, con politica de uso de Meta (`USAGE_POLICY.md`) |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM); no cargable por otros runtimes |
| Tamano del repo | 21,9 GB (`model.q4nx` 18,0 GB + `vision_weight.q4nx` 3,8 GB) |
| Hidden size | 6.656 |
| Cabezas de atencion | 32 query / 2 key-value |
| Vocabulario | 202.048 tokens |
| Runtime requerido | FastFlowLM (FLM) >= v1.0.17 |
| Hardware objetivo | NPU AMD Ryzen AI (XDNA 2) |

## Arquitectura y entrenamiento

Muse-Glimmer 1.5 es un modelo denso de 30B con 52 capas de decoder. La atencion es hibrida: por cada capa de atencion completa hay tres capas de ventana deslizante con ventana de 2.048 tokens, lo que reduce el coste de atencion en contextos largos. El componente multimodal es un encoder de vision de 50 capas que procesa imagenes y video, conectado mediante un proyector al decoder de texto. El vocabulario es de 202.048 tokens y el hidden size de 6.656, con 32 cabezas de query y 2 de key-value.

Meta entrenó el modelo con quantization-aware training para pesos de 4 bits y publicó directamente la version Q4_K. FastFlowLM repackea esos pesos al formato `q4nx` sin recuantizar, por lo que no se aplica importance matrix. Las normas se mantienen en F32 y el encoder de vision y el proyector en BF16 procedentes del checkpoint base. El modelo siempre ejecuta razonamiento antes de la respuesta, con nivel seleccionable (`reasoning_effort` low/medium/high/xhigh, por defecto xhigh) y soporte de tool calling. Los detalles sobre composicion del dataset, numero de tokens de entrenamiento y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto con razonamiento obligatorio previo a la respuesta y nivel de esfuerzo configurable (low, medium, high, xhigh).
- Comprension de imagenes y video como entrada (pipeline `image-text-to-text`); salida exclusivamente textual.
- Tool calling / function calling.
- Razonamiento multi-paso y uso en flujos de agente.
- Contexto de 32.768 tokens, con rendimiento de prefill y decode medido hasta 32k.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Capacidades especiales: encoder de vision de 50 capas, soporte de video (evaluado con clips de 20 fotogramas), etiquetas think para el modo de razonamiento.

## Casos de uso

- Asistente local con vision en portatil o mini-PC Ryzen AI: el modelo corre integramente en la NPU XDNA 2 con 21,9 GB de pesos, sin GPU dedicada, lo que permite describir imagenes o resumir video en equipos con 128 GB de DRAM.
- Analisis de documentos e imagenes en entornos con requisitos de privacidad: al ejecutarse en local sobre el NPU, los datos no salen del equipo; el encoder de vision procesa una imagen de 1.024 tokens en unos 3,9 s hasta el primer token.
- Agentes con tool calling: el soporte de function calling y el razonamiento multi-paso permiten orquestar llamadas a APIs o herramientas locales en flujos de automatizacion.
- Razonamiento sobre contextos largos: con 32.768 tokens de ventana y prefill sostenido de ~495-589 tokens/s en 4k-32k, es adecuado para resumir o analizar documentos extensos en local.
- Generacion y revision de codigo asistida: el modelo base incluye evaluacion en la familia de tareas `code` (top-1 96,4% frente a BF16), por lo que es utilizable en asistentes de programacion locales.
- Procesamiento de video de corta duracion: un clip de 20 fotogramas (1.080 tokens) anade unos 10,2 s hasta el primer token, viable para clasificacion o descripcion de clips cortos en local.
- Prototipado de investigacion en IA multimodal sobre hardware AMD: permite evaluar un VLM de 30B con cuantizacion Q4_K en NPU sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se proporcionan metricas de fidelidad de la cuantizacion frente al modelo BF16, evaluadas en NPU con teacher forcing, top-20 logprobs y 3.652 posiciones repartidas en 8 familias de tareas:

| Familia de tarea | Posiciones | KL vs BF16 | Top-1 match |
|---|---:|---:|---:|
| sweep | 512 | 0,0482 | 92,8% |
| chat | 325 | 0,0189 | 94,8% |
| reason | 1.612 | 0,0150 | 96,1% |
| code | 384 | 0,0218 | 96,4% |
| tools | 87 | 0,0179 | 95,4% |
| long | 192 | 0,0359 | 93,2% |
| vision | 320 | 0,0350 | 95,3% |
| multi | 220 | 0,0179 | 92,7% |
| **Total** | **3.652** | **0,0238** | **95,1%** |

Los pesos Q4_K de Meta por si solos (en CPU) alcanzan KL 0,0218 y top-1 95,3% frente a BF16, de modo que la NPU anade KL 0,0020.

Rendimiento medido en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB DRAM), Ubuntu 24.04, FLM v1.0.17, modo de energia Performance, media de 3 ejecuciones con `flm bench`:

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 462 | 512 | 589 | 559 | 539 | 495 |
| Decode (tokens/s) | 3,6 | 3,5 | 3,5 | 3,5 | 3,4 | 3,3 |

Una imagen de 1.024 tokens anade unos 3,9 s hasta el primer token (1,6 s en el vision tower); un video de 20 fotogramas (1.080 tokens), unos 10,2 s.

## Requisitos de hardware

- VRAM/DRAM estimada: 21,9 GB de pesos en disco (`model.q4nx` 18,0 GB + `vision_weight.q4nx` 3,8 GB); el entorno de referencia dispone de 128 GB de DRAM compartida con la NPU.
- GPU/NPU recomendadas: NPU AMD XDNA 2 en Ryzen AI; el entorno medido es Ryzen AI MAX+ PRO 395 (Strix Halo). No se documenta soporte para GPU NVIDIA u otras.
- Cabe en GPU de consumo: no aplica; este paquete esta empaquetado exclusivamente para la NPU AMD Ryzen AI.
- Opciones de despliegue: FastFlowLM (FLM) >= v1.0.17, con `flm run muse-glimmer1.5:30b` o `flm serve muse-glimmer1.5:30b`. Los archivos `q4nx` no son cargables por vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 462-589 tokens/s y decode de 3,3-3,6 tokens/s segun contexto (1k-32k) en el hardware de referencia; 3,9 s adicionales hasta el primer token para una imagen de 1.024 tokens y 10,2 s para un video de 20 fotogramas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; la unica referencia es el propio modelo base en BF16 (`meta-models/Muse-Glimmer-1.5-30B-GGUF`), frente al cual esta version Q4_K en NPU mantiene un top-1 del 95,1% y una KL de 0,0238.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NPU2 | 30B (denso) | 32.768 | `q4nx` (FLM) | Apache 2.0 + politica de uso de Meta | Solo NPU AMD Ryzen AI con FLM >= v1.0.17 |
| Muse-Glimmer-1.5-30B-GGUF (base) | 30B (denso) | 32.768 | GGUF | Apache 2.0 + politica de uso de Meta | Runtime GGUF generico |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los archivos estan en formato `q4nx` de FastFlowLM y no son cargables por otros runtimes; el modelo queda atado al stack FLM y a la NPU AMD Ryzen AI (XDNA 2).
- Requiere FLM >= v1.0.17; versiones anteriores no soportan este modelo.
- El modelo siempre razona antes de responder, lo que incrementa el numero de tokens generados y la latencia; el nivel `reasoning_effort` por defecto es xhigh.
- Throughput de decode bajo en el hardware de referencia (3,3-3,6 tokens/s), lo que limita su uso interactivo en tiempo real.
- La cuantizacion Q4_K introduce una divergencia medible frente a BF16 (KL 0,0238, top-1 95,1%), con mayor degradacion en las familias `sweep` (KL 0,0482) y `long` (KL 0,0359).
- La licencia Apache 2.0 se acompana de la politica de uso de Meta (`USAGE_POLICY.md`), que enumera usos prohibidos; no fija limites de ingresos ni de usuarios, pero debe revisarse antes de un despliegue comercial.
- No se especifican los idiomas soportados ni datos de sesgo; el riesgo de alucinacion no esta cuantificado en la informacion disponible.
- El contexto por defecto es de 32.768 tokens; no se documenta soporte para ventanas mayores.
- La evaluacion publicada se limita a metricas de fidelidad de cuantizacion y velocidad; no hay resultados de benchmarks estandar de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FastFlowLM/Muse-Glimmer-1.5-30B-NPU2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guia del modelo: https://fastflowlm.com/docs/models/muse-glimmer/
- Benchmarks: https://fastflowlm.com/docs/benchmarks/muse-glimmer1.5_results/
- Politica de uso de Meta: `USAGE_POLICY.md` (incluida en el repositorio)
