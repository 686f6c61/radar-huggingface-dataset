# Harsha001/LFM3-1.7B-ROCmFPX

## Resumen

LFM3-1.7B-ROCmFPX es una colección de cuantizaciones GGUF de baja precisión del modelo LiquidAI/LFM3-1.7B, un modelo de texto de 1,7 mil millones de parámetros desarrollado por Liquid AI para agentes locales, tool calling y salida estructurada. La cuantización la ha realizado el usuario Harsha001 y está pensada para el fork ROCmFPX de llama.cpp, que añade tipos de pesos de baja precisión orientados a GPU AMD (HIP/ROCm), Vulkan y, en particular, a los equipos Strix Halo con memoria unificada.

El modelo base emplea una arquitectura tri-híbrida que combina convoluciones cortas con compuerta, atención de ventana deslizante y atención global, con una ventana de contexto de 256K tokens. La ficha resultó relevante porque ofrece variantes de 8, 6 y 4 bits con métricas de divergencia KL frente al BF16, permitiendo elegir el equilibrio entre tamaño y fidelidad en entornos de borde. Sin embargo, el repositorio está archivado: los archivos se eliminaron el 31 de diciembre de 2026 y ya no se pueden descargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-híbrida: convoluciones cortas con compuerta, atención de ventana deslizante y atención global |
| Parametros totales | 1,7B (nombre del modelo; no verificado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0_ROCMFPX con escalas por tensor), ROCmFPX 6-bit (Q6_0_ROCMFPX con escalas por tensor), ROCmFP4-FAST 4-bit para Strix Halo (atención y capa de salida a 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (otro) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo que subyace es LiquidAI/LFM3-1.7B. La cuantización se generó en tres pasos documentados: conversión del BF16 a GGUF mediante el script `convert_hf_to_gguf.py` del fork ROCmFPX; cálculo de una matriz de importancia (imatrix) del archivo BF16 sobre el corpus de calibración general `calibration_datav3` en fragmentos de 512 tokens; y cuantización con `llama-quantize --imatrix` para cada archivo. El fichero de 6 bits se generó con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos, y con `--token-embedding-type q6_K`.

Los datos de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO) no están disponibles en la información proporcionada. La ficha del cuantizador solo documenta los detalles de la cuantización y la procedencia del soporte para LFM3 en el fork, que proviene del pull request #31252 de llama.cpp.

## Capacidades

- Generación de texto en local, orientada a agentes y a salida estructurada.
- Tool calling y function calling (el autor recomienda temperatura 0.1, top-k 50 y penalización de repetición 1.1 para chat, herramientas y agentes).
- Razonamiento matemático (recomendación de ajustes: temperatura 1.0, top-p 0.95, top-k 20).
- Capacidades multilingües: no disponible en la información proporcionada.
- Ejecución en entornos de borde con memoria unificada (Strix Halo) mediante tipos de baja precisión.
- Sin capacidades de visión ni audio en este modelo; el autor menciona que LFM3-Omni y LFM3-Audio requieren trabajo adicional en llama.cpp.

## Casos de uso

- Agentes locales de automatización: con 256K tokens de contexto y soporte de tool calling, el modelo puede encadenar varias llamadas a herramientas sobre documentos extensos sin perder el hilo.
- Generación de salida estructurada en pipelines internos: útil para extraer JSON o campos normalizados a partir de texto libre en flujos de procesos de negocio.
- Ejecución en portátiles o mini-PC con GPU integrada AMD y memoria unificada: las variantes de 4 y 6 bits permiten cargarlo en equipos con 8-16 GB de memoria sin GPU dedicada.
- Asistente de código y documentación en entornos sin conexión: el modelo puede responder sobre código y generar fragmentos, manteniendo la confidencialidad al no salir de la máquina.
- Resolución de tareas de matemáticas paso a paso: los ajustes de muestreo recomendados para matemáticas (temperatura 1.0, top-p 0.95) lo sitúan como candidato para tutoriales o ejercicios guiados.
- Evaluación de cuantizaciones en proyectos de investigación de borde: las métricas de divergencia KL y porcentaje de coincidencia del token superior proporcionan una referencia reproducible para comparar variantes ROCmFPX frente a Q8_0/Q6_K/Q4_K_M de llama.cpp.

## Benchmarks y rendimiento

Métricas de cuantización divulgadas por el autor (40 fragmentos de 512 tokens de WikiText-2, test split, frente a BF16 GGUF, en CPU):

| Fichero | Tamaño | Pesos | Divergencia KL vs BF16 (menor es mejor) | Mismo token superior que BF16 |
|---|---:|---|---:|---:|
| LFM3-1.7B-Q8_0_ROCMFPX.gguf | 1,80 GB | ROCmFPX 8-bit (Q8_0_ROCMFPX con escalas por tensor) | 0,0044* | 96,8%* |
| LFM3-1.7B-Q6_K_ROCMFPX.gguf (recomendado) | 1,43 GB | ROCmFPX 6-bit (Q6_0_ROCMFPX con escalas por tensor) | 0,0132 | 94,3% |
| LFM3-1.7B-Q4_0_ROCMFP4_STRIX_O8.gguf | 1,06 GB | ROCmFP4-FAST 4-bit para Strix Halo (atención y salida a 8 bits) | 0,159* | 80,5%* |
| Q8_0 estándar (referencia, no subido) | 1,85 GB | Q8_0 de llama.cpp estándar | 0,0031 | 97,2% |
| Q4_K_M estándar (referencia, no subido) | 1,10 GB | Q4_K_M de llama.cpp estándar | 0,0922 | 85,5% |
| Q6_K estándar (referencia, no subido) | 1,43 GB | Q6_K de llama.cpp estándar | 0,0160 | 93,8% |

Nota: los valores marcados con asterisco provienen de una ejecución de octubre de 2026 con recetas casi idénticas, no de los ficheros nuevos (que además mantienen la capa de salida en 8 bits). El autor indica que sustituirá estas cifras por las suyas propias.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El autor indica que los ficheros se comprobaron en CPU y no se probaron en hardware AMD.
- VRAM estimada: aproximada al tamaño del fichero en formato GGUF (1,06 GB, 1,43 GB o 1,80 GB) más el espacio del KV cache y overhead. Con contexto completo de 256K, el KV cache puede ser significativo y no se documenta.
- GPU recomendadas: las instrucciones del autor usan `-DAMDGPU_TARGETS=gfx1151` (Strix Halo) o `gfx1100` (RX 7900). No se especifican otras GPU.
- En consumer GPU: la variante de 4 bits (1,06 GB) cabe en GPUs con 4-8 GB de VRAM; la de 6 bits (1,43 GB) en 8 GB; la de 8 bits (1,80 GB) en 8-12 GB. No se dan pruebas concretas.
- Opciones de despliegue: el autor usa el fork `HV3002/ROCmFPX` de llama.cpp con `llama-server` y flags como `-ngl 99 --jinja -c 32768`. El card advierte que llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargar estos ficheros.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-ROCmFPX | 1,7B | 256K | KL 0,0132 (6-bit) / 0,0044 (8-bit) | LFM Open License v1.0 | Archivado, no descargable |
| LiquidAI/LFM3-1.7B (BF16, base) | 1,7B | 256K | Referencia (BF16) | LFM Open License v1.0 | Disponible (base del cuantizador) |
| Cuantizaciones GGUF estándar de LFM3-1.7B (Q8_0, Q6_K, Q4_K_M) | 1,7B | 256K | KL 0,0031 / 0,0160 / 0,0922 | LFM Open License v1.0 | Referencia interna del autor; no disponibles en el repo archivado |

No se documentan otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Repositorio archivado: los ficheros se eliminaron el 31 de diciembre de 2026 y no se pueden descargar. El total de descargas en el momento del retiro fue 4.314.
- Ficheros no probados en hardware AMD: el autor declara que solo se comprobaron en CPU.
- Compatibilidad limitada: requiere el fork ROCmFPX; otras builds de llama.cpp, LM Studio, Ollama o ROCmFPX pueden no cargar los ficheros.
- La variante de 4 bits diverge más del BF16 (KL 0,159) que Q4_K_M estándar (0,0922) en este modelo, según el propio autor.
- El nombre del fichero de 6 bits dice `Q6_K_ROCMFPX`, pero los pesos son del tipo `Q6_0_ROCMFPX`, no un Q6_K estándar.
- Licencia: uso comercial permitido solo a empresas por debajo de 10 millones de dólares de ingresos anuales; por encima, no cubierto. Distribución condicionada a leer `LICENSE`.
- No es una publicación oficial de Liquid AI; el crédito del modelo corresponde a sus autores.
- Riesgo de alucinación, sesgos y cobertura idiomática: no se documentan en la información disponible.
- Los métricas de divergencia KL de los ficheros de 8 y 4 bits provienen de una ejecución previa y están pendientes de actualización.

## Enlaces

- Hugging Face (archivado): https://huggingface.co/Harsha001/LFM3-1.7B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Pull request de llama.cpp con soporte LFM3: https://github.com/ggml-org/llama.cpp/pull/31252
- Modelo recomendado por el autor (Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Licencia LFM Open License v1.0: archivo `LICENSE` dentro del repositorio
