# 13fragments/kurrent-transcriber-1b-GGUF

## Resumen

Kurrent Transcriber 1B GGUF es la versión cuantizada en formato GGUF del modelo Kurrent Transcriber 1B v1.1.1, desarrollado por 13fragments. Se trata de un modelo multimodal de tipo image-text-to-text especializado en el reconocimiento de escritura manuscrita histórica alemana, concretamente en las caligrafías Kurrent y Sütterlin, así como otras manos alemanas relacionadas. Su función principal es transcribir páginas completas de documentos históricos línea a línea, tal y como están escritas, sin modernización silenciosa del texto, e incluyendo marcado HTML de tablas cuando la página es tabular.

El modelo está construido sobre LightOnOCR-3-1B (licencia Apache 2.0) y cuenta con aproximadamente 596 millones de parámetros según los metadatos del Hub, aunque se comercializa bajo la denominación "1B" por su arquitectura base. La versión GGUF está pensada para ejecutarse en llama.cpp sin necesidad de GPU NVIDIA ni PyTorch, lo que permite transcripción offline en CPU o Apple Silicon. El par por defecto de archivos (text-q8_0.gguf + mmproj-q8_0.gguf) ocupa 1,09 GB.

La relevancia actual del modelo radica en su enfoque práctico: permite digitalizar corpus históricos alemanes en máquinas sin aceleración GPU dedicada, con velocidades medidas de 8,2 s/página en Apple M1 Pro y 21,9 s/página en CPU x86 de 8 núcleos. Está vinculado a un corpus de 26.325 páginas de informes médicos bávaros (Bavarian Physikatsberichte) y a un benchmark sellado de páginas Kurrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en LightOnOCR-3-1B (encoder de visión + modelo de lenguaje) |
| Parametros totales | 596.049.920 (metadatos del Hub); 310 tensores de lenguaje + 222 tensores de visión |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (por defecto, texto y visión); BF16 (proyector de visión opcional) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (modelo base LightOnOCR-3-1B y transcribe.py) |
| Formato de pesos | GGUF (text-q8_0.gguf, mmproj-q8_0.gguf, mmproj-bf16.gguf); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal compuesta por un encoder de visión y un modelo de lenguaje, heredada de LightOnOCR-3-1B. La versión GGUF separa explícitamente ambos componentes: el archivo text-q8_0.gguf contiene los 310 tensores del modelo de lenguaje cuantizados a 8 bits (639 MB), mientras que mmproj-q8_0.gguf contiene los 222 tensores del encoder de visión y la proyección visual también a 8 bits (449 MB). Existe además un proyector en bfloat16 (mmproj-bf16.gguf, 829 MB) porque, según la model card de LightOnOCR-HGH, el encoder de visión se desborda en f16 sobre CUDA, por lo que se distribuye en bf16 sin cuantizar.

La versión 1.1.1 se convirtió desde model.safetensors del modelo base usando convert_hf_to_gguf.py de llama.cpp (build b12651). Respecto a la versión 1.1, se actualizaron 470 de 532 tensores en precisión bfloat16 (202 de 222 de visión y 268 de 310 de lenguaje; 62 permanecen idénticos). El modelo está especializado en transcripción diplomática de páginas completas, preservando la ſ larga y las marcas originales mediante el modo --raw / raw_text, y recupera la transcripción de tablas HTML. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de páginas completas de escritura manuscrita histórica alemana (Kurrent, Sütterlin y manos relacionadas) línea a línea.
- Salida diplomática fiel al original, sin modernización silenciosa, preservando la ſ larga y marcas originales mediante --raw / raw_text.
- Generación de marcado HTML `<table>` para páginas tabulares, con cliente compatible kurrent-transcribe 1.4.0 (lg-v2).
- Procesamiento de imágenes sueltas, carpetas de imágenes y archivos PDF mediante transcribe.py.
- Ejecución offline sin PyTorch ni GPU NVIDIA, usando llama.cpp en CPU o Apple Silicon.
- Soporte de servidor local llama-server con control de capas GPU (--ngl 0 para CPU pura).
- Capacidad conversacional según los tags del Hub, orientada a la tarea de transcripción.
- No soporta visión general más allá de OCR/HTR, ni audio, ni tool calling documentado.

## Casos de uso

- Digitalización de archivos históricos alemanes: el modelo transcribe páginas completas de registros parroquiales, informes administrativos o documentos médicos del siglo XIX en equipos sin GPU, gracias a su ejecución en llama.cpp con 1,09 GB de descarga.
- Investigación histórica y lingüística: permite generar transcripciones diplomáticas con ſ larga y marcas originales mediante --raw, útiles para estudios paleográficos que requieren fidelidad al original.
- Procesamiento de corpus médicos bávaros: integrable en flujos sobre el corpus Bavarian Physikatsberichte (26.325 páginas), transcribiendo lotes de imágenes o PDFs con transcribe.py.
- Archivística y gestión documental: conversión por lotes de carpetas de escaneos a texto plano revisable, con velocidad medida de 21,9 s/página en CPU x86 de 8 núcleos y 3,4 s/página con Vulkan.
- Extracción de datos tabulares históricos: la recuperación de tablas HTML permite estructurar registros tabulares de documentos manuscritos para su posterior análisis, con el cliente table-safe kurrent-transcribe 1.4.0.
- Despliegue en estaciones de trabajo sin NVIDIA: investigadores con Apple Silicon (8,2 s/página en M1 Pro) o CPU x86 pueden ejecutar la transcripción localmente sin infraestructura cloud.
- Prototipado y validación de pipelines HTR: el par GGUF permite probar flujos de reconocimiento de escritura manuscrita con bajo coste de memoria (2,99 GB RSS medidos en CPU) antes de escalar a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para estos archivos GGUF. La model card indica explícitamente que ni el BF16 v1.1.1 ni los archivos GGUF tienen puntuación en el Kurrent Pages Benchmark; la referencia de mediana cer_norm de 0,070 corresponde únicamente al modelo v1.1 BF16.

Datos de rendimiento medidos (arquitectura idéntica v1.1, par de 1,09 GB, llama.cpp b12651, 2,99 GB RSS):

| Plataforma | Velocidad |
|---|---|
| Apple M1 Pro | 8,2 s/página |
| CPU x86 8 núcleos | 21,9 s/página |
| CPU x86 4 núcleos | 37,9 s/página |
| Vulkan | 3,4 s/página |

Diagnóstico de tablas/prosa en 140 páginas (BSB-90 + long50): 15/60 tablas parseables, 0/30 prosa espuria.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el par por defecto ocupa 1,09 GB en disco y 2,99 GB de RSS en CPU.
- GPU recomendadas: no requiere GPU NVIDIA; funciona en CPU x86, Apple Silicon y Vulkan. El proyector bf16 opcional está pensado para evitar desbordamiento en f16 sobre CUDA.
- Cabe en cualquier equipo consumer: CPU de 4 u 8 núcleos, Apple M1 Pro o superior, o GPU integrada con Vulkan.
- Opciones de despliegue: llama.cpp (llama-server), transcribe.py vía uv run, cliente kurrent-transcribe 1.4.0. No se documenta soporte de vLLM para estos GGUF (la model card menciona que vLLM y llama.cpp difieren en decisiones tabla-vs-plano en algunas páginas).
- Latencia y throughput: 8,2 s/página en M1 Pro; 21,9 s/página (8c CPU); 37,9 s/página (4c CPU); 3,4 s/página (Vulkan).
- Memoria: 2,99 GB RSS medidos en CPU con el par por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kurrent Transcriber 1B GGUF (este) | ~596 M | No disponible | CC BY-SA 4.0 | GGUF | Especializado en Kurrent/Sütterlin, offline sin GPU |
| Kurrent Transcriber 1B v1.1.1 (BF16) | ~596 M | No disponible | CC BY-SA 4.0 | safetensors | Misma arquitectura, referencia cer_norm 0,070 solo en v1.1 BF16 |
| LightOnOCR-3-1B (base) | ~1 B | No disponible | Apache 2.0 | safetensors | Modelo OCR base del que deriva; propósito general |
| Kurrent Transcriber 1B v1.0 | ~596 M | No disponible | CC BY-SA 4.0 | safetensors/GGUF | Versión archivada en Zenodo (10.5281/zenodo.24342061) |

## Limitaciones y advertencias

- El resultado es un borrador: la model card indica que debe revisarse cada línea contra el escaneo; no es apto para decisiones archivísticas o legales sin revisión.
- Sin puntuación en el Kurrent Pages Benchmark para los GGUF ni para el BF16 v1.1.1; la referencia cer_norm de 0,070 pertenece solo al v1.1 BF16.
- No hay paridad página a página con BF16 en tablas: llama.cpp y vLLM intercambian decisiones tabla-vs-plano en algunas páginas.
- Fuera de alcance: recortes de una sola línea, dobles páginas sin dividir, texto no alemán.
- Solo soporta alemán; no es un modelo multilingüe.
- Riesgo de alucinación en pasajes ilegibles o dañados; requiere verificación humana.
- Licencia CC BY-SA 4.0 para los pesos: obliga a compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial.
- El proyector de visión en f16 se desborda en CUDA; usar bf16 si se despliega en GPU.
- No se documentan sesgos específicos más allá de los derivados del corpus histórico alemán.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Modelo base: https://huggingface.co/13fragments/kurrent-transcriber-1b
- Colección German handwriting: Kurrent and Sütterlin: https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b
- Corpus Bavarian Physikatsberichte: https://huggingface.co/datasets/13fragments/bavarian-physikatsberichte
- Script transcribe.py: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF/resolve/main/transcribe.py
- Hashes SHA256SUMS: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF/blob/main/SHA256SUMS
- Archivo Zenodo v1.0: https://doi.org/10.5281/zenodo.24342061
- llama.cpp: https://github.com/ggml-org/llama.cpp
