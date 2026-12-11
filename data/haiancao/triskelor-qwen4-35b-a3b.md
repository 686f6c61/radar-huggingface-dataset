# HaianCao/Triskelor-Qwen4-35B-A3B

## Resumen

Triskelor-Qwen4-35B-A3B es una conversión de pesos del modelo Qwen4-35B-A3B de Alibaba Cloud, reempaquetada en el formato propietario `.myllm` para ser ejecutada exclusivamente por Triskelor, un motor de inferencia en C++20 desarrollado desde cero por HaianCao. El objetivo no es ofrecer un modelo nuevo, sino permitir que un modelo MoE de 35.000 millones de parámetros funcione en un portátil con AMD Ryzen AI, repartiendo la carga entre la CPU (AVX-512), la iGPU Radeon (compute Direct3D 12) y la NPU XDNA2 (XRT / mlir-aie) con un consumo de RAM de aproximadamente 15-17 GB.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de inferencia híbrida en hardware de consumo x86 con NPU integrada, y por otro advierte de que los pesos no son portables a otros motores. El repositorio ocupa 32,5 GB e incluye los pesos cuantizados a 4,5 bits, una tabla n-gram de 4 bits, el tokenizador, la plantilla de chat y ocho diseños compilados para la NPU. La licencia es Apache-2.0, heredada del modelo base.

Conviene subrayar que la información pública sobre el modelo base Qwen4-35B-A3B no está incluida en la model card de esta conversión; todos los datos de arquitectura, entrenamiento y benchmarks que figuran a continuación proceden únicamente de lo que el autor de la conversión documenta o de lo que se puede inferir de los artefactos publicados. Cualquier dato no confirmado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) transformer, según tags del repo; detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según sufijo A3B del nombre) |
| Longitud de contexto | 131.072 tokens (valor máximo soportado por el servidor con `--max-ctx 131072`) |
| Tipos de cuantizacion | Pesos a 4,5 bits (bloques q4nx), tabla n-gram a 4 bits, caché K/V int8 opcional (restaurable a bf16 con `--kv16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.myllm` (propietario de Triskelor); no compatible con safetensors, GGUF ni otros formatos estándar |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura del nombre. La conversión de Triskelor no modifica la arquitectura, pero sí reorganiza los pesos en varios binarios: `experts.bin` para los expertos, `core.g64.bin` para el tronco denso, `embed.bin` para los embeddings, `vision.bin` para el codificador visual, `ngram.nl4.bin` para una tabla n-gram de 4 bits y `mtp*.bin` para módulos de predicción multi-token. La presencia de `vision.bin` y `mtp*.bin` sugiere que el modelo base incorpora capacidades multimodales y decodificación especulativa multi-token, aunque la model card no detalla su funcionamiento.

La cuantización aplicada es de 4,5 bits por peso con bloques q4nx y una tabla n-gram de 4 bits; según el autor, esto degrada la perplejidad un 2,4 % respecto al checkpoint en bf16, y un 0,16 % adicional si se usa caché K/V en int8. No se documentan en esta ficha los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO), por lo que deben consultarse en la model card original de Qwen. La innovación técnica destacable es el motor Triskelor en sí: reparte capas entre CPU, iGPU y NPU mediante ocho kernels XDNA2 precompilados (`ffnx5_g64`, `ffnx8_g64`, `ep8_g64`, `gp_k8_n8192_g64`, `gp_k8_n4096_g64`, `gp_k16_n2048_g64`, `hcd_k32_n256_g64`, `hcu_k1_n8192_g64`) y expone una API compatible con OpenAI y Anthropic.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con contexto de hasta 131.072 tokens.
- Procesamiento de imágenes: el repositorio incluye `vision.bin`, lo que indica soporte de entrada visual (no se detalla la resolución ni el número de tokens de imagen).
- Decodificación especulativa multi-token mediante los módulos `mtp*.bin` y el flag `--mtp`.
- Servido de API compatible con OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`).
- Ejecución híbrida CPU + iGPU + NPU en Windows 11 sobre hardware Ryzen AI.
- Soporte de plantilla de chat incluida en el repositorio.
- Capacidades de tool calling, function calling y agentes: no confirmadas en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente local en portátil Ryzen AI: el modelo se ejecuta en 15-17 GB de RAM sobre una iGPU Radeon 860M y una NPU XDNA2, lo que permite tener un asistente conversacional privado sin conexión a la nube en un equipo de 32 GB.
- Procesamiento de documentos largos: con 131.072 tokens de contexto se pueden analizar contratos, informes o expedientes completos en una sola pasada, útil en entornos legales o de auditoría donde no se permite enviar datos a terceros.
- Servidor de API interno compatible con OpenAI: el flag `--serve` expone endpoints `/v1/chat/completions` y `/v1/messages`, de modo que herramientas existentes (clientes OpenAI, SDK de Anthropic) pueden apuntar al portátil sin cambios de código.
- Prototipado de agentes con contexto largo: la ventana de 131k tokens y la API compatible permiten probar flujos multi-paso y recuperación aumentada antes de migrar a infraestructura mayor.
- Análisis de imágenes en local: gracias a `vision.bin` se pueden procesar capturas, documentos escaneados o fotografías sin salir del equipo, adecuado para tareas de accesibilidad o digitalización.
- Evaluación de motores de inferencia heterogéneos: investigadores que comparan el rendimiento de CPU AVX-512 frente a iGPU D3D12 y NPU XDNA2 pueden usar este repositorio como banco de pruebas reproducible con métricas de prefill y decodificación.
- Demostración de decodificación especulativa: los módulos MTP permiten medir la ganancia de throughput frente a decodificación autoregresiva clásica en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Prefill | 200-254 tok/s | Ryzen AI 7 350, 32 GB LPDDR5X, Windows 11, `pmode turbo` |
| Perplejidad vs bf16 | +2,4 % | Pesos 4,5 bits + tabla n-gram 4 bits |
| Perplejidad vs bf16 (K/V int8) | +0,16 % adicional | Caché K/V int8; reversible con `--kv16` |
| Throughput de decodificación | no disponible en cifras | Se publica como gráfico `perf-decode.svg` en el repo del motor |
| Huella de RAM en servidor | no disponible en cifras | Se publica como gráfico `perf-memory.svg` en el repo del motor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: aproximadamente 15-17 GB durante la inferencia; se recomienda un equipo con 32 GB LPDDR5X.
- Almacenamiento: unos 33 GB libres en SSD NVMe para los pesos y los kernels NPU.
- Hardware mínimo probado: AMD Ryzen AI 7 350 con Radeon 860M y NPU XDNA2.
- Sistema operativo: Windows 11 con el driver AMD NPU instalado.
- Toolchain: Visual Studio 2022 o 2026 Build Tools (Desktop C++, CMake/Ninja, LLVM OpenMP, Windows SDK), Python ≥ 3.10 y XRT Windows SDK 2.21.75 (instalado automáticamente por `scripts\setup.ps1`).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este motor; los pesos `.myllm` no son compatibles con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: exclusivamente mediante `triskelor.exe` en modo `--chat` o `--serve`.
- Latencia y throughput: prefill de 200-254 tok/s; la tasa de decodificación solo se publica como gráfico en el repositorio del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Triskelor-Qwen4-35B-A3B | 35B totales / 3B activos | 131.072 | `.myllm` | Apache-2.0 | Ryzen AI con XDNA2 + iGPU Radeon |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible en esta ficha | safetensors (presumiblemente) | Apache-2.0 | GPU NVIDIA/AMD, servidores |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos de la misma categoría no está disponible en la información proporcionada. La diferencia principal frente al checkpoint original es el formato propietario y el motor de ejecución, no la arquitectura ni los pesos lógicos.

## Limitaciones y advertencias

- Los pesos en formato `.myllm` solo funcionan con el motor Triskelor; no se pueden cargar en vLLM, llama.cpp, Ollama, TGI ni transformers.
- Requiere hardware AMD Ryzen AI con NPU XDNA2 y Windows 11; no hay soporte documentado para Linux, macOS ni GPUs dedicadas.
- La cuantización a 4,5 bits introduce una degradación de perplejidad del 2,4 % frente a bf16, y un 0,16 % adicional con caché K/V int8.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas del modelo base en esta conversión; deben consultarse en la model card original de Qwen.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el motor Triskelor ni sobre los kernels NPU precompilados.
- El rendimiento medido corresponde a un único equipo (Ryzen AI 7 350); no hay datos de escalado a otros modelos de la familia Ryzen AI.
- La fecha de creación del repositorio (2026-12-11) y la del modelo base deben verificarse en la fuente original antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HaianCao/Triskelor-Qwen4-35B-A3B
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Triskelor en GitHub: https://github.com/HaianCao/Triskelor
- Documentación de arquitectura: https://github.com/HaianCao/Triskelor/blob/main/docs/architecture.md
- Guía de compilación: https://github.com/HaianCao/Triskelor/blob/main/docs/building.md
- Formato de modelo `.myllm`: https://github.com/HaianCao/Triskelor/blob/main/docs/model-format.md
- Documentación de rendimiento: https://github.com/HaianCao/Triskelor/blob/main/docs/performance.md
- Driver AMD NPU: https://ryzenai.docs.amd.com/
