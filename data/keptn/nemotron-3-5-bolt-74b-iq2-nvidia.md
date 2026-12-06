# keptn/nemotron-3.5-bolt-74b-iq2-nvidia

## Resumen

Nemotron 3.5 Bolt 74B-A9B es un modelo multimodal (texto, imagen y vídeo) desarrollado por NVIDIA, derivado por post-entrenamiento de Nemotron 3.5 Super VL 120B-A12B. La variante aquí descrita no es el modelo original, sino una distribución en formato propietario del motor de inferencia radiance, publicada por el usuario keptn para ejecutar el modelo completo en una única GPU AMD RDNA4 de 32 GB. El archivo `nemotron-3.5-bolt-74b-iq2-nvidia.rad` pesa 24,76 GiB y conserva los pesos tal y como NVIDIA los almacena, sin recuantizar.

El modelo es de tipo Mixture of Experts con 74.000 millones de parámetros totales y 9.000 millones activos por token (A9B), lo que explica que un archivo de menos de 25 GiB pueda contener el modelo completo: los expertos se guardan en formato IQ2_XXS (2,06 bits por peso), mientras que las capas latentes, de atención y la cabeza de salida usan Q8_0, y las capas Mamba y el drafter usan NVFP4. La torre de visión se mantiene en bf16.

La relevancia de esta ficha es doble: por un lado documenta un modelo de frontera de NVIDIA con ventana de contexto de 262.144 tokens y decodificación especulativa mediante el drafter LiLiCorr; por otro, ilustra una vía poco habitual de despliegue, orientada al ecosistema AMD ROCm y a hardware de consumo profesional, que exige una compilación concreta del motor radiance (PR #386, no incluida en ninguna release).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Mamba y atención, Mixture of Experts (MoE); torre de visión multimodal |
| Parametros totales | 74B (74.000 millones) |
| Parametros activos | 9B (A9B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_XXS para expertos (2,06 bits/peso), Q8_0 para capas latentes, atención y cabeza de salida, NVFP4 para Mamba y drafter, bf16 para torre de visión |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | `.rad` (formato propietario del motor radiance); 24,76 GiB en un único archivo |
| Modalidades de entrada | Texto, imagen, vídeo (mp4) |
| Decodificación especulativa | Drafter LiLiCorr de NVIDIA, 7 tokens de borrador |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB y variante LiLiCorr |

## Arquitectura y entrenamiento

La información disponible no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, más allá de que el modelo es un post-entrenamiento de Nemotron 3.5 Super VL 120B-A12B. La arquitectura combina capas Mamba con capas de atención y un esquema MoE con 74B parámetros totales y 9B activos, lo que reduce el coste computacional por token a cambio de un footprint de memoria mayor. La inclusión de una torre de visión en bf16 y de un codificador de vídeo (lectura de 2 fotogramas por segundo, máximo 128 fotogramas) confirma un diseño multimodal nativo.

La innovación técnica más destacable en esta distribución es el drafter LiLiCorr de decodificación especulativa, que genera 7 tokens candidatos por paso. Según las mediciones del autor, el drafter acepta aproximadamente el 35 % de sus borradores en prosa y el 64 % en código, lo que se traduce en ganancias de velocidad variables según el dominio. Las seis proyecciones pequeñas del drafter se almacenan en bf16 en este archivo (en la release original son NVFP4), un cambio que afecta solo a los borradores y no a la salida final.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 262.144 tokens.
- Procesamiento de imágenes: la model card reporta 18 de 20 respuestas idénticas al original bf16 en DocVQA y AI2D, con KL media de 0,0394.
- Procesamiento de vídeo: entrada mp4 con lectura de 2 fotogramas por segundo y un máximo de 128 fotogramas (un vídeo de 2 minutos genera unos 18.300 tokens de prompt).
- Modo de razonamiento (thinking) activable por petición mediante `enable_thinking: true` en los kwargs de plantilla de chat.
- Decodificación especulativa integrada con el drafter LiLiCorr (7 tokens de borrador).
- Generación de código: la tasa de aceptación del drafter del 64 % en código sugiere un rendimiento especialmente bueno en este dominio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes técnicos o expedientes completos y responder preguntas sobre ellos sin fragmentación. El pool de KV permite 8 secuencias simultáneas de 262.144 tokens en una sola tarjeta.
- Procesamiento de vídeo para monitorización: la lectura de 2 fps y hasta 128 fotogramas permite analizar clips de hasta aproximadamente 64 segundos de forma nativa, adecuado para resúmenes de reuniones grabadas o inspección de secuencias cortas.
- Asistencia en programación sobre hardware AMD: el drafter acepta el 64 % de sus borradores en código, lo que reduce la latencia en tareas de autocompletado y generación de funciones en un entorno ROCm/RDNA4 sin depender de CUDA.
- Despliegue en estaciones de trabajo con una sola GPU: con 24,76 GiB de pesos y 32 GB de VRAM, el modelo cabe en una Radeon AI PRO R9700, lo que habilita prototipado local de un modelo de 74B sin clúster multi-GPU.
- Extracción de información de imágenes técnicas: los resultados en DocVQA y AI2D (18/20 respuestas idénticas al bf16) respaldan su uso en digitalización de formularios, planos o diagramas científicos.
- Servicio de inferencia con múltiples usuarios: la configuración de 4 streams reporta 203 tokens/s agregados en una tarjeta y 308 en dos, suficiente para un endpoint interno de baja concurrencia con `--max-num-seqs 8`.
- Evaluación comparativa de cuantizaciones: la tabla de calidad frente a las variantes w4a8 y fp8 del mismo autor permite decidir si la pérdida de fidelidad (KL media 0,0416 frente a 0,00503 y 0,00301) es aceptable para una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de fidelidad frente al original bf16 y de velocidad:

| Metrica | Este archivo (IQ2) | w4a8 | fp8 |
|---|---|---|---|
| KL media (MT-Bench, 41.586 tokens) | 0,0416 | 0,00503 | 0,00301 |
| KL percentil 99 | 0,468 | 0,0602 | 0,0361 |
| Token top idéntico | 94,2 % | 97,9 % | 98,4 % |
| Ratio de perplejidad | ×1,017 | ×1,000 | ×1,000 |

Velocidad en Radeon AI PRO R9700 a 215 W (bf16 KV, 7 tokens de borrador, thinking desactivado, BetterBench 0.6.1, temperatura 0,7, mediana):

| Metrica | 1 tarjeta | 2 tarjetas |
|---|---|---|
| Decode, un stream (tokens/s) | 143,7 | 206,4 |
| Prefill a 24k tokens (tokens/s) | 2.427 | 3.915 |
| 4 streams, total (tokens/s) | 203 | 308 |

## Requisitos de hardware

- VRAM: 32 GB en una sola tarjeta para el archivo completo (24,76 GiB de pesos más KV y memoria de trabajo). El autor probó en una Radeon AI PRO R9700.
- Memoria anfitriona: se recomienda `--host-pool-mib 16384` (16 GiB de memoria fijada) para el embedding de tokens y los expertos que no caben en VRAM.
- GPU compatibles: AMD RDNA4 con ROCm; el autor solo documenta la R9700. No se reportan pruebas en A100, H100 ni RTX 4090, y el formato `.rad` no es compatible con CUDA.
- Configuración multi-GPU: `--tp 2 --p2p on` para dos tarjetas; la velocidad en cuatro tarjetas no está medida.
- Motor de despliegue: exclusivamente radiance 1.17.0 compilado desde el PR #386 (rama cerrada, no incluida en ninguna release); radiance 2.0 no lee este archivo. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Contexto y concurrencia: con `--max-model-len 262144 --max-num-batched-tokens 2048` se obtienen 8 secuencias de 262.144 tokens en una tarjeta (2.097.168 tokens de contexto totales).
- Latencia y throughput: ver tabla de benchmarks; el prefill a 24k tokens alcanza 2.427 tokens/s en una tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| keptn/nemotron-3.5-bolt-74b-iq2-nvidia | 74B totales / 9B activos | 262.144 | `.rad` (IQ2_XXS + Q8_0 + NVFP4) | OpenMDW 1.1 | 1 GPU AMD RDNA4 de 32 GB |
| keptn/nemotron-3.5-bolt-74b-w4a8 | 74B totales / 9B activos | no disponible | `.rad` (w4a8) | OpenMDW 1.1 | no disponible |
| keptn/nemotron-3.5-bolt-74b-fp8 | 74B totales / 9B activos | no disponible | `.rad` (fp8) | OpenMDW 1.1 | no disponible |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB (original) | 74B totales / 9B activos | 262.144 | safetensors (bf16) | OpenMDW 1.1 | no disponible |

Las tres variantes de keptn comparten arquitectura y licencia; se diferencian en el equilibrio entre tamaño y fidelidad. La variante IQ2 es la única que cabe en 32 GB con una sola tarjeta, a costa de un KL medio 8 veces superior al w4a8 y 14 veces superior al fp8. No se dispone de datos de benchmarks estándar para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Pérdida de fidelidad medible: KL media de 0,0416 y percentil 99 de 0,468 frente al bf16; solo el 94,2 % de los tokens top coinciden, con un ratio de perplejidad de ×1,017. Para tareas sensibles a la precisión (código crítico, matemáticas exactas) puede ser preferible la variante fp8.
- Dependencia de una compilación no publicada: requiere radiance 1.17.0 desde el PR #386, una rama cerrada sin release. La versión 2.0 del motor no lee el archivo, lo que crea riesgo de mantenimiento a largo plazo.
- Ecosistema restringido: el formato `.rad` solo funciona en radiance sobre AMD ROCm/RDNA4; no hay soporte para CUDA ni para los motores de inferencia habituales.
- Sin datos de benchmarks estándar: no se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible, lo que dificulta la comparación objetiva con otros modelos.
- Idiomas no documentados: la model card no especifica la cobertura lingüística; el rendimiento fuera del inglés es desconocido.
- Tool calling y capacidades de agente no documentadas: no se confirma soporte de function calling ni de razonamiento multi-paso.
- Vídeo sin validación de calidad: el autor indica que la entrada de vídeo funciona pero no hay medición frente al original bf16.
- Memoria anfitriona obligatoria: los expertos que no caben en VRAM residen en memoria fijada del sistema, lo que introduce dependencia del ancho de banda PCIe y de la RAM disponible.
- Licencia OpenMDW 1.1: es una licencia de pesos abiertos con términos específicos; deben revisarse las condiciones de uso comercial antes de desplegar en producción.
- Sesgos y alucinación: no se documentan en la información proporcionada, pero son esperables en un modelo de este tipo y deben evaluarse en el dominio concreto de aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-iq2-nvidia
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB
- Variante w4a8: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-w4a8
- Variante fp8: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-fp8
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- PR #386 de radiance: https://codeberg.org/StillDeadcode/radiance/pulls/386
- Guía de compilación de radiance: https://codeberg.org/StillDeadcode/radiance/src/tag/v1.17.0/docs/DOCKER.md
- Formato IQ2_XXS (llama.cpp): https://github.com/ggml-org/llama.cpp
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
