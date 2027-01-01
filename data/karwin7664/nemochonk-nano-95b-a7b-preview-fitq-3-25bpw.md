# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw es un checkpoint cuantizado del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario `karwin7664` el 19 de diciembre de 2026. Se trata de una conversión al formato propietario FITQ 1.0 (*Fewest-Instruction Trellis Quantization*), pensado para reducir el modelo original a una tasa efectiva de 3,25 bits por peso (3,25 bpw) y un tamaño de 41,6 GB en disco, con un presupuesto objetivo declarado de 8 GiB de VRAM y un contexto de referencia de 256k.

El modelo base es un mixto de expertos (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos, con capacidad image-text-to-text. La propuesta de esta ficha cuantizada es hacer ejecutable un modelo de ese tamaño en GPUs de consumo de gama alta, como la RTX 3070 de 8 GB citada explícitamente por el autor (`sm_86`). No obstante, el directorio de pesos ocupa 41,6 GB, por lo que la afirmación de caber en 8 GB de VRAM depende de un esquema de carga por capas o *offload* implementado por el runtime CUDAXceed del autor, no de una inferencia completamente residente en memoria de vídeo.

Su relevancia radica en dos aspectos: por un lado, explora la viabilidad de servir modelos MoE de casi 100.000 millones de parámetros en hardware modesta mediante cuantización de rejilla (*trellis*); por otro, introduce un formato y un ecosistema de motores de inferencia completamente ajenos a los estándares habituales (GGUF, safetensors, vLLM, llama.cpp), lo que limita su evaluación independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: MoE de 95B totales y 7B activos, segun el nombre del checkpoint) |
| Parametros totales | 95.000 millones (heredados del modelo base) |
| Parametros activos | 7.000 millones (heredados del modelo base) |
| Longitud de contexto | 256k (contexto objetivo de la conversion, segun la model card) |
| Tipos de cuantizacion | FITQ 1.0 (*trellis quantization*), 3,25 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda la del modelo base) |
| Formato de pesos | FITQ (`.fitq`), formato propietario; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La ficha corresponde a un checkpoint cuantizado, no a un entrenamiento nuevo. El autor indica que la conversión se realizó automáticamente en una herramienta denominada «EPYC2 FITQ Model Factory» y que se verificó con el comando `fitq verify`, con un SHA-256 registrado en `SHA256SUMS.txt`. El formato FITQ 1.0 se describe como cuantización de rejilla (*trellis-quantization*) «hardware-portable», con compatibilidad declarada sobre CUDA `sm_70+`, `sm_80+` y Metal, y con variantes de ejecución para Volta, Turing, Ampere, Ada, Hopper y Blackwell.

No se proporcionan detalles sobre la arquitectura interna del modelo base (atenciones, número de expertos, uso de atención lineal o híbrida), sobre el volumen o la composición de los datos de entrenamiento, ni sobre si hubo fases de RLHF o DPO. Tampoco se describe en qué consiste exactamente la técnica *trellis* aplicada (descomposición en libros de código, cuantización de vectores basada en Teselas, etc.), más allá del nombre y de la tasa de 3,25 bpw.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base.
- Soporte multimodal de entrada imagen-texto-salida texto, según el pipeline declarado `image-text-to-text`.
- Contexto de hasta 256k tokens, según la configuración empleada en la conversión.
- Ejecución declarada por capas o bajo presupuesto de 8 GiB de VRAM en GPUs Ampere (RTX 3070, `sm_86`).
- Compatibilidad con múltiples arquitecturas CUDA (Volta `sm_70`, Ampere `sm_80/86`, Ada `sm_89`, Hopper `sm_90a`, Blackwell `sm_100a/103a/120a/121a`) mediante los repositorios CUDAXceed, AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed y BlackwellXceed.
- Compatibilidad declarada con Metal, sin más detalle sobre el backend.
- Tool calling, function calling, modo de razonamiento extendido y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Prototipado de asistentes multimodales en GPU de consumo**: el modelo acepta imágenes y texto, y su presupuesto objetivo de 8 GiB de VRAM permite desarrollar prototipos sobre una RTX 3070 de 8 GB usando los motores CUDAXceed, sin recurrir a GPUs de centro de datos.
- **Investigación sobre cuantización de rejilla**: el checkpoint sirve como objeto de estudio para comparar la degradación de calidad de FITQ a 3,25 bpw frente a métodos estándar (GGUF `Q4_K_M`, AWQ, GPTQ) sobre un MoE de 95.000 millones de parámetros.
- **Análisis de documentos extensos**: con un contexto configurado de 256k tokens, el modelo puede usarse para resumir o responder preguntas sobre expedientes, informes o contratos largos siempre que el runtime descargue capas desde disco fuera de la VRAM.
- **Experimentación con MoE en contextos universitarios o de laboratorio con presupuesto reducido**: permite reproducir inferencias de un MoE grande sobre hardware Volta o Turing, mediante los repositorios específicos del ecosistema CUDAXceed.
- **Evaluación de portabilidad hardware-portable**: comprobar la consistencia numérica entre arquitecturas (Ampere vs. Ada vs. Hopper) usando el mismo `.fitq` verificado con SHA-256.
- **Integración en pipelines interno de VALIDACIÓN de formatos**: el comando `fitq verify` y el fichero `SHA256SUMS.txt` permiten incorporar comprobaciones de integridad en flujos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K, MMMU ni de perplexity comparativas entre el modelo original y esta ficha cuantizada.

## Requisitos de hardware

- VRAM objetiva declarada: 8 GiB con KV `q8` y contexto de 256k, sobre NVIDIA GeForce RTX 3070 (`sm_86`).
- Tamaño del repositorio: 41,6 GB; el disco debe tener espacio suficiente para almacenar el `.fitq` completo, ya que la carga no puede ser residente en 8 GB.
- GPU compatibles declaradas: Volta (V100, Titan V), Turing (T4, 2080 Ti, Quadro RTX), Ampere (RTX 30, A100, CMP 170HX), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, B300, RTX 50, RTX PRO 6000, DGX Spark).
- Opciones de despliegue: exclusivamente el entorno propietario CUDAXceed y sus forks por arquitectura. No hay soporte declarado para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.
- Nota importante: la afirmación de «8 GB» depende de la ejecución *offload* del runtime del autor; una inferencia completamente residente en VRAM requeriría bastante más memoria que los 41,6 GB de pesos comprimidos.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para esta ficha ni para el modelo base. A continuación se comparan únicamente atributos declarados frente a otras alternativas plausibles de la misma categoría, sin afirmar rendimiento.

| Modelo | Parámetros | Contexto | Formato | Motor compatible | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw | 95B totales / 7B activos | 256k (configurado) | FITQ (`.fitq`) | CUDAXceed y forks | mistral-5-ecosystem-open-weight-license |
| Modelo base Mistral NemoChonk-Nano | 95B totales / 7B activos | no disponible | safetensors | transformers, vLLM, TGI | mistral-5-ecosystem-open-weight-license |
| Alternativas cuantizadas en GGUF (Q4_K_M, Q3_K) | según el modelo base | según el modelo base | GGUF | llama.cpp, Ollama, LM Studio | dependiente del modelo base |

No se dispone de información que permita afirmar rendimiento comparativo entre estas opciones.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad que indiquen cuánta degradación introduce la cuantización a 3,25 bpw frente al modelo base.
- El formato `.fitq` es propietario; sin una descripción pública completa del esquema de bits y del libro de código, la reproducibilidad independiente es limitada.
- El motor de inferencia es exclusivamente CUDAXceed y sus forks, mantenidos por el mismo autor de la ficha; no hay integración con ecosistemas estándar (transformers, vLLM, llama.cpp).
- La ejecución en 8 GiB de VRAM con un repositorio de 41,6 GB implica *offload* desde disco, con impacto en latencia y en desgaste del almacenamiento; el usuario debe dimensionar su sistema de archivos y la memoria del sistema en consecuencia.
- La licencia heredada, `mistral-5-ecosystem-open-weight-license`, incluye previsiblemente restricciones de uso comercial típicas de este tipo de licencias de pesos abiertos; debe revisarse `LICENSE.md` antes de cualquier uso en producción.
- No hay información sobre sesgos, idiomas soportados ni comportamiento de alucinación; el tag `region:us` es el único dato de procedencia.
- El número de descargas (171) y los likes (0) indican una adopción prácticamente nula; no hay comunidad ni informes independientes que respalden la calidad del checkpoint.
- El modelo no ha sido entrenado con datos propios; cualquier sesgo o limitación del modelo base se traslada a esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guía de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Plantilla en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FNemoChonk-Nano-95B-A7B-Preview-FITQ-3.25bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- Repositorio de plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
