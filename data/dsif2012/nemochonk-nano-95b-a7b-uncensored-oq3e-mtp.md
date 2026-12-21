# dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp

## Resumen
NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp es una cuantizacion nativa oMLX en formato oQ3e (3 bits) del modelo multimodal NemoChonk-Nano-95B-A7B-Uncensored, derivado a su vez de mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral Large 5). Lo publica el usuario dsif2012 y esta disenado especificamente para ejecutarse en Macs con Apple Silicon de 64 GB de memoria unificada, algo notable dado que el modelo base es un Mixture-of-Experts de 95B parametros totales con 7B activos y torre de vision Pixtral.

La cuantizacion emplea imatrix calibrada con oqe_code_multilingual (128 x 512 muestras, 99,84% de cobertura de expertos: 28.626 de 28.672) y refinamiento Gram por capa en las 28 capas MoE. Se preservan la torre de vision Pixtral completa de 30 capas, la cabeza nativa Lightning MTP de profundidad 3 y las 72 ediciones residual-writer en BF16 del modelo abliterado original.

Su relevancia radica en que permite ejecutar localmente un VLM MoE de gran escala con razonamiento, vision y decodificacion especulativa (MTP) en hardware de consumo Apple, con un consumo en disco de 47,0 GiB y 49,98 GB de RAM activa (con vision y MTP activos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Mistral Large 5 / NemoChonk) con torre de vision Pixtral y cabeza MTP |
| Parametros totales | 95B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (A7B, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e (3 bits), cuantizacion nativa oMLX con refinamiento Gram |
| Idiomas soportados | no disponible |
| Licencia | Mistral Research License (other) |
| Formato de pesos | safetensors (formato oMLX/oQ) |

## Arquitectura y entrenamiento
El modelo base es un Mixture-of-Experts de 95B parametros totales con 7B activos por token, perteneciente a la familia Mistral Large 5 (NemoChonk Nano). Incorpora 28 capas MoE y una torre de vision Pixtral de 30 capas, lo que lo convierte en un modelo image-text-to-text. La cuantizacion oQ3e de este repositorio aplica imatrix calibrada con el dataset oqe_code_multilingual (128 x 512 muestras, cobertura del 99,84% de expertos: 28.626 de 28.672) seguida de refinamiento Gram por capa en las 28 capas MoE.

El checkpoint preserva la cabeza nativa Lightning MTP de profundidad 3 para decodificacion especulativa y las 72 ediciones residual-writer en BF16 introducidas por la variante Uncensored (abliterada), que elimina los rechazos de seguridad del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento paso a paso (verificado con aritmetica como 37 * 43 + 19 = 1610).
- Comprension de imagenes (image-text-to-text) mediante la torre de vision Pixtral.
- Capacidades de codigo y prompts tecnicos, reforzadas por la calibracion con oqe_code_multilingual.
- Modo de razonamiento con etiquetas think (segun la model card, se verifico el bloque de razonamiento).
- Decodificacion especulativa nativa mediante la cabeza MTP de profundidad 3.
- Variante uncensored/abliterada: no aplica rechazos de seguridad, incluyendo prompts de seguridad y CTF (verificado segun la model card).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso
- Inferencia local en Mac de 64 GB: el modelo cabe en 47,0 GiB en disco y 49,98 GB de RAM activa con vision y MTP, lo que permite ejecutar un VLM MoE de 95B en Apple Silicon sin servidor externo.
- Analisis de imagenes y documentos tecnicos: la torre Pixtral de 30 capas permite tareas de image-text-to-text, como extraccion de informacion de capturas o diagramas.
- Generacion de codigo asistida: la calibracion con oqe_code_multilingual y el razonamiento con etiquetas think son adecuados para asistencia de programacion y depuracion.
- Investigacion en seguridad y red teaming: la variante abliterada no rechaza prompts de seguridad o CTF, lo que la hace util para evaluacion de robustez y analisis de vulnerabilidades.
- Razonamiento matematico y aritmetico: el modo think permite resolver operaciones paso a paso de forma verificable.
- Evaluacion de cuantizaciones: util como referencia para medir el impacto de oQ3e frente a oQ4e y oQ2e en la misma familia (coleccion dsif2012).
- Prototipado de agentes multimodales con decodificacion especulativa: la cabeza MTP de profundidad 3 reduce la latencia en generacion autoregresiva local.

## Benchmarks y rendimiento
La model card solo proporciona mediciones de despliegue en Apple M5 Max (128 GB), no benchmarks academicos (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Tiempo de carga en frio | 7,93 s |
| RAM activa (VLM + MTP) | 49,98 GB (pico 50,29 GB) |
| RAM activa (solo texto + MTP) | 46,64 GB |
| RAM activa (solo texto, MTP off) | 44,83 GB |
| Tamano en disco | 47,0 GiB |
| Verificacion aritmetica | 37 * 43 + 19 = 1610 (correcto) |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: 49,98 GB con vision y MTP activos; 46,64 GB solo texto con MTP; 44,83 GB solo texto sin MTP. Tamano en disco: 47,0 GiB.
- GPU recomendadas: Apple Silicon con 64 GB de memoria unificada (objetivo declarado); mediciones realizadas en Apple M5 Max de 128 GB.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon de 64 GB. No se proporcionan datos para GPUs NVIDIA.
- Opciones de despliegue: oMLX (jundot/omlx, commit 89611ae o superior, PR #6567) con `omlx serve`; requiere mlx 0.32.5. Tambien existen checkpoints MLX puros (MXFP4/MXFP8) para ml-explore/mlx-lm#2203.
- Latencia y throughput: no disponible (solo tiempo de carga en frio de 7,93 s).

## Comparativa con modelos similares

| Modelo | Cuantizacion | Disco | RAM activa (VLM+MTP) | Mac objetivo | Licencia |
|---|---|---|---|---|---|
| Uncensored-oQ4e-mtp | oQ4e (4 bits) | 54,0 GiB | 58,4 GB | 96/128 GB | Mistral Research |
| **Uncensored-oQ3e-mtp (este)** | oQ3e (3 bits) | 47,0 GiB | 50,0 GB | 64 GB | Mistral Research |
| Uncensored-oQ2e-mtp | oQ2e (2 bits) | 36,0 GiB | 38,7 GB | 48/64 GB | Mistral Research |
| Preview-oQ3e-mtp | oQ3e (3 bits) | 46,6 GiB | 50,0 GB | 64 GB | Mistral Research |

Frente a la variante Preview, este checkpoint es la version abliterada (72 ediciones residual-writer). Frente a oQ4e, sacrifica un bit de precision para caber en 64 GB en lugar de 96/128 GB. Frente a oQ2e, gana calidad a costa de 11 GiB adicionales. No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias
- Licencia Mistral Research: restricciones para uso comercial; revisar LICENSE.md antes de cualquier despliegue en produccion.
- Modelo abliterado: elimina los rechazos de seguridad, por lo que puede generar contenido sensible o danino; requiere filtros externos en produccion.
- Cuantizacion de 3 bits: perdida de precision esperable frente al BF16 original; no se publican evaluaciones de degradacion.
- Longitud de contexto e idiomas soportados: no disponibles en la informacion proporcionada.
- Dependencia estricta de oMLX en rama main (commit 89611ae o superior) y mlx 0.32.5; no es compatible con vLLM, llama.cpp ni Ollama.
- Hardware limitado a Apple Silicon: no hay soporte declarado para GPUs NVIDIA o AMD.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no se han publicado tasas de error.
- Recuento de parametros sin verificar segun la propia plataforma; no inferir VRAM a partir de el.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp
- Modelo base (Uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base (Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion oMLX oQ Series: https://huggingface.co/collections/dsif2012/nemochonk-nano-95b-a7b-mlx-mtp-6b24355420354b8287418de9
- Variante oQ4e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Variante oQ2e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp
- Checkpoint MLX puro (MXFP4/MXFP8/MTP): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- oMLX (repositorio): https://github.com/jundot/omlx
- PR mlx-lm #2203: https://github.com/ml-explore/mlx-lm/pull/2203
