# Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-2.5bit-Cuda es una cuantización de 2,5 bits del modelo MoE Qwen4-35B-A3B (Qwen), publicada por Micrinf para su runtime local homónimo. El repositorio ocupa 37,0 GB en disco, de los cuales 12,6 GB corresponden a los pesos base del modelo (expertos en formato trellis y capas densas), 21,1 GB a una tabla de n-gramas trellis de 8 bits usada para decodificación especulativa, y 0,46 GB a la cabeza MTP (multi-token prediction).

Su relevancia radica en que permite ejecutar un modelo MoE de 35.000 millones de parámetros totales en GPU de consumo: el motor Micrinf v0.3.3 o superior funciona en modo Offload sobre una RTX 3080 de 10 GB con 24 GB de RAM de sistema (los expertos residen en RAM y los más usados se cargan en VRAM), o en modo Resident sobre Jetson AGX Thor. El formato no es GGUF ni safetensors estándar, sino un formato propietario del runtime Micrinf (`trellis`), con dos cabezas de salida (`korean` y `global`) y soporte declarado para coreano e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); cuantización trellis con decodificación especulativa mediante tabla de n-gramas y cabeza MTP |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla el desglose en la información disponible) |
| Parametros activos | A3B, aproximadamente 3B activos (según el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Trellis 2,5 bits (expertos, con codebook mul1 y escalado α por tasa de bits, tail-biting trellis, pasos de 7 y 8 bits); trellis 8 bits para capas densas y lm_head; INT8 grupo 128 para proyecciones de hyper-connection; embeddings en `embed-c8b` leídos desde SSD |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario `trellis` del runtime Micrinf (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Micrinf no entrena el modelo: aplica una cuantización trellis propietaria sobre los pesos del modelo base, con una estructura de codebook `mul1` y escalado α específico por tasa de bits. Los expertos se almacenan en un formato trellis de 2,5 bits (10,30 GB), mientras que las capas densas, la cabeza de salida y la cabeza MTP usan trellis de 8 bits (2,33 GB) ejecutado directamente desde los códigos mediante kernels densos, sin copia FP16 intermedia. Las proyecciones de hyper-connection se convierten a INT8 (grupo 128) en el momento de la carga.

La innovación principal es la decodificación especulativa basada en una tabla de n-gramas trellis de 8 bits con registros de 132 bytes (21,1 GB en disco, más una capa residente de 2,2 GB), complementada por una cabeza MTP de 0,46 GB. El runtime Micrinf gestiona un almacén jerárquico de expertos: en modo Offload los expertos viven en RAM de sistema y solo los más usados se promueven a VRAM; en modo Resident el modelo completo cabe en memoria. El repositorio se actualizó in situ respecto a una revisión anterior (pesos densos INT8 y tabla n-gram de 6 bits), que permanece disponible bajo la etiqueta git `legacy-pre-mul1c` para Micrinf v0.2.6 a v0.3.2.

## Capacidades

- Generación de texto en coreano e inglés, con dos cabezas de salida (`korean` y `global`) en un mismo archivo.
- Razonamiento y conversación multi-turno heredados del modelo base Qwen4-35B-A3B; no se documentan capacidades específicas adicionales en la información disponible.
- Decodificación especulativa integrada mediante tabla de n-gramas trellis y cabeza MTP, orientada a reducir la latencia de generación.
- Exposición de una API local compatible con OpenAI y Anthropic a través del runtime Micrinf, lo que habilita la integración con herramientas de programación y agentes.
- Ejecución en modo Offload (expertos en RAM) y Resident (todo en memoria), con streaming de la tabla de embeddings desde SSD.
- No se documentan en la información disponible capacidades de visión, audio, tool calling nativo ni modo de razonamiento explícito del modelo base.

## Casos de uso

- Asistencia de programación local: el runtime Micrinf expone una API compatible con OpenAI y Anthropic, de modo que herramientas de código pueden conectarse a un modelo MoE de 35B ejecutándose íntegramente en una estación de trabajo con RTX 3080 de 10 GB y 24 GB de RAM, sin depender de la nube.
- Despliegue en dispositivos edge con Jetson AGX Thor: el modo Resident mantiene el modelo completo en memoria en una plataforma embebida NVIDIA, adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Procesamiento de texto en coreano e inglés: las dos cabezas de salida (`korean` y `global`) permiten atender cargas bilingües coreano-inglés con un único archivo de pesos, útil para atención al cliente o generación de contenidos en mercados coreanos.
- Evaluación de cuantizaciones de bajo bit: la métrica KLD-11 publicada por Micrinf (382 documentos en 11 dominios, comparación frente a vLLM BF16) convierte este repositorio en una referencia para medir la degradación de calidad de cuantizaciones de 2,5 bits frente a GGUF IQ1/IQ2.
- Inferencia con presupuesto de VRAM ajustado: el modo Offload con almacén de expertos en RAM permite servir un modelo de 35B en GPUs de 10 GB, escenario típico de prototipado y desarrollo en equipos de sobremesa.
- Investigación en decodificación especulativa: la combinación de tabla n-gram trellis de 8 bits y cabeza MTP sirve como banco de pruebas para estudiar el equilibrio entre memoria adicional (21,1 GB) y aceleración de la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica una evaluación de calidad de cuantización propia, KLD-11, que compara la distribución de siguiente token del motor frente a vLLM BF16 sobre 382 documentos en 11 dominios (coreano, inglés, wiki, chat, código, matemáticas, agentic, multi, long, web, multichat), usando los 63 tokens más probables de la referencia y un cubo para el resto:

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Acuerdo top-1 (mayor es mejor) |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8 % |
| Micrinf 1.9bit-Cuda | 9,8 GB | 0,3540 | 80,0 % |
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8 % |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8 % |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8 % |
| **Micrinf 2.5bit-Cuda (este modelo)** | **12,6 GB** | **0,1943** | **85,1 %** |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1 % |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5 % |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4 % |

## Requisitos de hardware

- VRAM estimada: 10 GB en modo Offload (expertos frecuentes en VRAM, almacén completo en RAM de sistema); el modo Resident requiere memoria suficiente para todo el modelo, sin cifra exacta publicada.
- RAM de sistema: 24 GB en la configuración de referencia con RTX 3080 de 10 GB en Offload; la tabla n-gram añade una capa residente de 2,2 GB.
- Almacenamiento: 37,0 GB de descarga total; los embeddings (`embed-c8b`) se leen en streaming desde SSD, por lo que se recomienda SSD.
- GPU compatibles: RTX 30xx o posteriores (el autor cita RTX 3080 de 10 GB en Offload) y NVIDIA Jetson AGX Thor en modo Resident.
- Opciones de despliegue: exclusivamente el runtime Micrinf v0.3.3 o superior (`micrinf serve`), que expone API compatible con OpenAI y Anthropic. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propietario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Pesos base | KLD-11 `global` | Acuerdo top-1 | Licencia | Formato / runtime |
|---|---:|---:|---:|---|---|
| Micrinf 2.5bit-Cuda (este) | 12,6 GB | 0,1943 | 85,1 % | Apache 2.0 | Trellis / Micrinf |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1 % | Apache 2.0 | Trellis / Micrinf (Mac) |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4 % | Apache 2.0 (heredada) | GGUF / llama.cpp y derivados |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5 % | Apache 2.0 (heredada) | GGUF / llama.cpp y derivados |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8 % | Apache 2.0 (heredada) | GGUF / llama.cpp y derivados |

Frente a las alternativas GGUF de tamaño comparable, la edición 2.5bit-Cuda obtiene el menor KLD-11 y el mayor acuerdo top-1 de la tabla, a costa de requerir un runtime propietario y de un tamaño de descarga total muy superior (37,0 GB frente a los pesos base de 12-13 GB), debido a la tabla n-gram de 21,1 GB.

## Limitaciones y advertencias

- Formato y runtime propietarios: los pesos solo se abren con Micrinf v0.3.3 o superior; las versiones v0.3.2 y anteriores no pueden cargar esta revisión (codebook mul1, `max_rate_code -1`, kernels densos directos). No hay soporte para llama.cpp, vLLM, Ollama ni TGI.
- La revisión anterior del repositorio fue sobrescrita in situ; quien dependa de ella debe usar la etiqueta git `legacy-pre-mul1c`.
- Idiomas limitados a coreano e inglés según los metadatos; no se declara soporte para español ni otros idiomas.
- La cuantización a 2,5 bits implica pérdida de calidad frente al BF16 de referencia (KLD-11 de 0,1943 y 85,1 % de acuerdo top-1, es decir, aproximadamente un 15 % de discrepancias en el token más probable).
- La tabla n-gram de 21,1 GB añade 2,2 GB de memoria residente y requiere lectura de embeddings desde SSD, lo que puede afectar la latencia en almacenamiento lento.
- Riesgo de alucinación y sesgos del modelo base Qwen4-35B-A3B: no se documentan análisis específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime Micrinf.
- No se publican benchmarks de tareas ni mediciones de latencia o throughput; la única evaluación disponible es la métrica interna KLD-11 del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Micrinf (GitHub): https://github.com/Micrinf/micrinf
- Documentación CUDA de Micrinf: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Edición Mac 2.5bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Edición CUDA 1.9bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Cuda
- Edición Mac 1.9bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
