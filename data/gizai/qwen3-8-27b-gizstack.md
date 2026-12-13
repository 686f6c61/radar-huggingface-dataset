# gizai/Qwen3.8-27B-gizstack

## Resumen

Qwen3.8-27B-gizstack es un paquete de pesos preconvertidos del modelo Qwen/Qwen3.8-27B, publicado por gizai (GizStack) el 13 de diciembre de 2026. No se trata de un checkpoint estándar en safetensors, GGUF o NVFP4 convencional: es un formato propietario denominado gizstack, empaquetado con pesos NVFP4 calibrados por NVIDIA ModelOpt (procedentes de nvidia/Qwen3.8-27B-NVFP4) y un cabezal de decodificación especulativa DFlash 2 de 5 capas (de incoai/Qwen3.8-27B-DFlash2), todo sin conversión al descargar. El objetivo es servir un modelo denso de 27B con cuantización extremo a extremo (W4A4 y caché KV NVFP4) en una única GPU de consumo.

La relevancia del paquete radica en sus cifras declaradas: aproximadamente 350 tok/s en decodificación de un solo flujo, 191-235 tok/s por chat con 8 peticiones concurrentes y 742.176 posiciones KV compartidas en una RTX 5090 de 32 GB, con una ventana de contexto de 262.144 tokens por slot. Los pesos reales en safetensors suman 16.118.562.816 parámetros, aunque el nombre comercial del modelo indica 27B; esta discrepancia debe tenerse en cuenta al planificar el despliegue.

El punto crítico es que el paquete no se carga con vLLM, Transformers ni llama.cpp. Requiere el motor propietario @giz/llm, distribuido como binario cerrado y gratuito bajo la GizStack Inference Free License, mientras que el compilador, el runtime y la CLI (gizlang) son de código abierto. La licencia de los pesos es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) con atención DeltaNet, cuantización NVFP4 y decodificador especulativo DFlash 2 de 5 capas |
| Parametros totales | 16.118.562.816 (según safetensors); el nombre comercial indica 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens por slot; 742.176 posiciones KV compartidas en 32 GB con 8 slots |
| Tipos de cuantizacion | NVFP4 en pesos y activaciones (W4A4), caché KV NVFP4, opción de KV de 2 bits (`--kv 2`) y 4 bits (`--kv 4`) |
| Idiomas soportados | Inglés, chino, coreano, japonés, multilingüe |
| Licencia | Apache-2.0 (pesos); motor de inferencia bajo GizStack Inference Free License |
| Formato de pesos | gizstack (formato propietario, ramas `fp4` en `main`); no compatible con safetensors estándar, GGUF, NVFP4 ni FP8 convencionales |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer denso con atención DeltaNet, según las etiquetas del repositorio. Sobre esa base, gizai aplica una cadena de conversión: toma los pesos NVFP4 calibrados por NVIDIA ModelOpt del repositorio nvidia/Qwen3.8-27B-NVFP4 y los empaqueta junto con el cabezal DFlash 2 de incoai/Qwen3.8-27B-DFlash2, un borrador de 5 capas para decodificación especulativa. El resultado es un paquete de 19,55 GB que se sirve sin conversión adicional.

La innovación técnica principal es mantener pesos, activaciones y caché KV en NVFP4 de extremo a extremo, incluyendo atención QK·PV sobre Tensor Cores NVFP4. El motor gizlang (compilador, runtime, IR de kernels GPU y CLI, en github.com/gizai/gizlang) ejecuta este formato sin Python, sin PyTorch y sin toolkit CUDA. El decodificador DFlash 2 acelera la generación según la tasa de aceptación del borrador: hasta 1.279 tok/s en ediciones repetitivas, 135-157 tok/s en prosa de alta entropía y alrededor de 60 tok/s con `--drafts 0`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (etiquetas think) según la información del paquete.
- Generación de código y matemáticas; los benchmarks internos se midieron sobre una suite de razonamiento y programación.
- Visión: pipeline image-text-to-text, con soporte de imágenes y, desde la versión v0.2.2, entradas de vídeo en las APIs de OpenAI y Anthropic.
- Tool calling y function calling, con reporte de capacidades en `/v1/models` (`vision`, `video`, `tool_calling`, `reasoning`).
- Soporte de agentes y razonamiento multi-paso mediante APIs compatibles con OpenAI y Anthropic, e integración con MCP.
- Capacidades multilingües en inglés, chino, coreano y japonés.
- Decodificación especulativa integrada (DFlash 2) y caché KV configurable en 2 o 4 bits.
- Opción `--script-guard` para evitar mezcla de alfabetos entre idiomas sin degradar el borrador especulativo.

## Casos de uso

- Asistencia de código en local: con aproximadamente 350 tok/s en un solo flujo y soporte de tool calling, puede integrarse en un IDE o en un pipeline de CI/CD para revisión y generación de parches sobre una única RTX 5090.
- Agentes autónomos multi-paso: la compatibilidad con OpenAI y Anthropic, más MCP, permite conectarlo a frameworks de agentes existentes sin adaptadores propietarios, con contexto de 262K tokens por slot.
- Análisis de documentos largos: las 742.176 posiciones KV compartidas permiten procesar varios documentos extensos en paralelo (8 slots) manteniendo el contexto completo en 32 GB de VRAM.
- Atención al cliente multilingüe: cubre inglés, chino, coreano y japonés en conversaciones multi-turno con contexto largo, con `--script-guard` para evitar fugas de alfabeto entre idiomas.
- Procesamiento de imágenes y vídeo: el pipeline image-text-to-text y las entradas de vídeo de la API permiten describir, resumir o extraer información de material audiovisual.
- Inferencia de alto rendimiento en una sola GPU: con 14.595 tok/s de prefill a 8K y 9.097 tok/s a 128K, es adecuado para cargas de trabajo con prompts largos y baja latencia de primer token (17 ms TTFT declarados).
- Despliegue en estaciones de trabajo sin Python: el binario único con plugins simplifica la instalación en entornos Windows, Linux y macOS sin toolchain de CUDA.

## Benchmarks y rendimiento

Los datos publicados son mediciones del propio autor sobre una RTX 5090 dedicada (32 GB, sm_120) con `--slots 8 --context 262144 --kv nv4`, temperatura 0, una suite de 8 prompts de razonamiento y código y needle-in-a-haystack al 50 % de profundidad.

| Metrica | Gizlang, 1x RTX 5090 (32 GB) | SGLang, 1x H200 (141 GB, BF16, mismo DFlash 2) |
|---|---|---|
| Decodificación, 1 flujo | 349-353 tok/s (TTFT 17 ms) | 184-236 tok/s |
| Concurrencia 8x | 191-235 tok/s por chat (~1.768 en suma) | 1.090-1.368 tok/s total |
| Prefill 8K / 32K / 128K | 14.595 / 13.097 (2,5 s) / 9.097 tok/s (14,4 s) | No disponible |
| Capacidad KV | 742.176 posiciones NVFP4 (8 slots x 262K) | 141 GB HBM3e |
| Huella de runtime | Binario único + plugins | Python + PyTorch + CUDA |

La fila de H200 corresponde a BF16 frente a NVFP4 de 4 bits, con tarjeta y muestreo distintos, y el autor la presenta solo como referencia de ecosistema. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,55 GB de pesos en disco; el paquete NVFP4 ocupa 17,41 GB en ejecución. Con caché KV NVFP4, 8 slots y 262K de contexto caben en 32 GB.
- GPU recomendadas: RTX 5090 (32 GB, sm_120) para la configuración completa con NVFP4 nativo; B200 y Blackwell por Tensor Cores FP4; RTX 4090 (24 GB, sm_89) con `--slots 4 --context 32768 --kv 4`; AMD ROCm/HIP (por ejemplo, Strix Halo Radeon 8060S con 32+ GiB UMA) con `--slots 4 --context 32768 --kv 4 --drafts 3`.
- Cabe en GPU de consumo: sí, en RTX 5090 con la configuración máxima y en RTX 4090 con contexto y slots reducidos.
- Opciones de despliegue: exclusivamente el motor @giz/llm mediante `giz serve` o `giz ai chat`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 17 ms de TTFT, 349-353 tok/s en decodificación de un flujo, 191-235 tok/s por chat a 8x de concurrencia y 14.595 tok/s de prefill a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-gizstack | 16,1B (safetensors); nombre comercial 27B | 262.144 por slot | ~350 tok/s en 1x RTX 5090 (medición del autor) | Apache-2.0 (pesos); motor propietario | Solo con @giz/llm |
| Qwen/Qwen3.8-27B | 27B (según nombre) | No disponible | No disponible | No disponible | Hugging Face, formatos estándar |
| nvidia/Qwen3.8-27B-NVFP4 | 27B (según nombre) | No disponible | No disponible | No disponible | Hugging Face, NVFP4 |
| incoai/Qwen3.8-27B-DFlash2 | 27B (según nombre) | No disponible | 184-236 tok/s en 1x H200 (BF16) | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos de MMLU, HumanEval o GSM8K para ninguno de los modelos de la tabla en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: no se carga con vLLM, Transformers ni llama.cpp; queda ligado al motor @giz/llm, un binario cerrado sujeto a la GizStack Inference Free License.
- Discrepancia de tamaño: los safetensors declaran 16.118.562.816 parámetros frente a los 27B del nombre comercial; conviene verificar el comportamiento real antes de dimensionar infraestructura.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de benchmarks académicos; las cifras de rendimiento son mediciones internas del autor.
- Idiomas: la cobertura declarada se limita a inglés, chino, coreano y japonés; no hay datos sobre castellano ni otras lenguas.
- Rendimiento dependiente de la carga: la decodificación cae a 135-157 tok/s en prosa de alta entropía y a ~60 tok/s sin borrador especulativo.
- Restricciones de licencia: los pesos son Apache-2.0, pero el motor de inferencia no es de código abierto; el uso comercial del runtime depende de los términos de la GizStack Inference Free License.
- Sin telemetría ni login según el autor, pero al ser un binario cerrado no es auditable; la primera ejecución descarga el binario verificado por SHA-256.
- En RTX 4090 y ROCm es necesario reducir slots, contexto y caché KV, lo que limita el aprovechamiento del contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-27B-gizstack
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Borrador DFlash 2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Documentación del formato gizstack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia del motor de inferencia: https://gizstack.com/license#gizstack-inference
- Repositorio gizlang: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- GizBench: https://bench.gizstack.com
- Modelo insignia: https://huggingface.co/gizai/Qwen4-35B-A3B-gizstack
- Servicio giz.ai: https://giz.ai
