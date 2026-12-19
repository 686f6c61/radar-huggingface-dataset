# florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt

## Resumen

Hy4-flash Hybrid Q6_K/NVFP4 Basalt es una cuantización híbrida del modelo multimodal Hy4-flash de Tencent, publicada por el usuario florian862-art para el motor de inferencia Basalt. El modelo original es un transformer MoE (mixture of experts) con capacidad image-text-to-text, orientado a tareas de razonamiento, generación de código y comprensión de imagen y texto. Esta versión concreta combina capas cuantizadas en Q6_K y NVFP4 para reducir el uso de memoria manteniendo una calidad cercana al checkpoint BF16 original.

La relevancia de este pack radica en su diseño para estaciones de trabajo con 192 GB de RAM y GPUs NVIDIA Blackwell: el pack completo ocupa 169,6 GiB en disco y requiere unos 100 GiB de RAM cargada, frente a los 184 GiB del pack Q6_K completo de 41 capas. Según el autor, la selección guiada por sensibilidad de capas reduce el KLD medio un 33,1 % respecto al NVFP4 oficial (0,13973 frente a 0,209) y mejora el Top-1 en 3,15 puntos porcentuales (89,29 %).

El modelo está disponible bajo licencia Tencent Hy v1.0, soporta inglés y chino, y se distribuye en formato `.basalt` v2, compatible con el motor Basalt sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, NVFP4, Q8_0, BF16, F8_E4M3_RAW (pack híbrido: 25 capas Q6_K y 16 capas NVFP4) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Tencent Hy License v1.0 (licencia "other") |
| Formato de pesos | `.basalt` v2 |
| Tamano del repo | 182,1 GB |
| Tamano en disco del pack | 169,6 GiB |
| RAM cargada | 100,0 GiB (107,2 GiB totales con ~7,2 GiB en GPU) |
| Motor de inferencia | Basalt (librería `basalt`) |
| Modelo base | tencent/Hy4-flash, jesdga/Hy4-flash-Basalt |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Tencent con pipeline image-text-to-text. La model card no detalla el número de parámetros totales ni activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa.

La innovación técnica de este pack concreto es la cuantización híbrida guiada por sensibilidad de capas. El autor realizó un barrido de sensibilidad en 5 bloques y determinó que aproximadamente el 95 % de la ganancia de calidad de Q6_K se concentra en las capas L01–08 y L17–33. Al actualizar solo esas 25 capas a Q6_K y mantener las 16 restantes en NVFP4, se cierra aproximadamente el 74 % de la brecha respecto al pack Q6_K completo de 41 capas, ahorrando 14 GiB de RAM y ganando entre un 20 % y un 25 % de velocidad. La cuantización se construyó directamente desde el checkpoint BF16 oficial de Tencent con redondeo determinista y sin datos de calibración. El pack incluye un Engram F8_E4M3_RAW de 59,0 GiB que permanece mapeado en memoria (mmap) sobre SSD NVMe, sin consumir RAM.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Comprensión multimodal image-text-to-text (entrada de imagen y texto).
- Generación de código, con rendimiento medido en tareas de coding de un solo flujo (~45–52 t/s según el autor).
- Soporte de cuantización híbrida con capas en distintas precisiones dentro del mismo pack.
- Inferencia con decodificación especulativa (`--spec 8`) y KV cache en FP8 (`--kv fp8`) en el motor Basalt.
- Modo multi-GPU con reparto por capas (`--gpu-mode split`) y balanceo dinámico ponderado por routing.
- Soporte de paralelismo (`--parallel N`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- **Asistente de código local en estación de trabajo**: el pack está diseñado para 192 GB de RAM con GPUs Blackwell y alcanza ~45–52 t/s en coding de un solo flujo, lo que permite usarlo como asistente interactivo de programación sin depender de la nube.
- **Análisis de documentos con imagen y texto**: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con texto para extraer información estructurada en inglés o chino.
- **Procesamiento por lotes de alto rendimiento**: con `pp16384` medido en 1.499 t/s, el pack es adecuado para prefill masivo de prompts largos en pipelines offline de clasificación o resumen.
- **Despliegue en clústeres multi-GPU**: el soporte de `--gpu-mode split` con balanceo ponderado por routing permite repartir el modelo entre varias GPUs de 16 GB, como las 2× RTX 5070 Ti del banco de pruebas del autor.
- **Investigación sobre cuantización híbrida**: el pack sirve como referencia reproducible para estudiar el impacto de la sensibilidad por capas en KLD y Top-1, con métricas publicadas (KLD 0,13973, p99 2,4752, Top-1 89,29 %).
- **Inferencia con memoria limitada y spill a NVMe**: el Engram de 59 GiB se mantiene en SSD vía mmap sin ocupar RAM, lo que permite ejecutar el modelo en máquinas con 128 GB de RAM (aunque el autor lo califica de "ajustado").
- **Evaluación comparativa de packs de cuantización**: el autor publica una tabla con cuatro packs (Q6_K/NVFP4, Q5_K/Q4_K, NVFP4 oficial y Q4_K/Q3_K) medidos con el mismo banco (`basalt-bench --kld 100`), útil para seleccionar el equilibrio calidad/memoria.

## Benchmarks y rendimiento

El autor publica métricas de cuantización medidas con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8` sobre 25.500 filas, con una perplejidad base de 18,4162. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Pack | Tamano en disco | RAM cargada | KLD 100ch | p99 KLD | Top-1 |
|---|---|---|---|---|---|
| 25L-Q6_K / 16L-NVFP4 (este pack) | 169,6 GiB | 100,0 GiB | 0,13973 | 2,4752 | 89,29 % |
| 25L-Q5_K / 16L-Q4_K-Q5_K | 159,7 GiB | 91,0 GiB | 0,14435 | 2,4083 | 88,86 % |
| Hy4-flash-NVFP4 oficial | 147,8 GiB | 77,8 GiB | 0,209 | ~3,21 | 86,14 % |
| 25L-Q4_K / 16L-Q3_K | 139,7 GiB | 71,0 GiB | 0,23735 | 3,7949 | 85,08 % |

Velocidad medida en 2× RTX 5070 Ti 16 GB + Intel Core Ultra 7 270K Plus + 192 GB DDR5, con `--gpu-mode split --kv fp8 --spec 8`:

| Metrica | Valor |
|---|---|
| pp16384 (prefill) | 1.499 t/s |
| tg conversacional | 43 t/s |
| tg estructurado | 70 t/s |
| tg prosa | 49 t/s |
| Coding de un solo flujo | ~45–52 t/s |

## Requisitos de hardware

- **RAM**: 192 GB recomendados; 128 GB se considera "ajustado" por el autor. Carga en RAM de 100,0 GiB (107,2 GiB totales con ~7,2 GiB en GPU).
- **Disco**: 169,6 GiB para el pack; el Engram F8_E4M3_RAW de 59,0 GiB se mapea en NVMe SSD sin ocupar RAM.
- **GPU**: el pack está orientado a NVIDIA Blackwell. En el banco de pruebas del autor funciona con 2× RTX 5070 Ti de 16 GB en modo `--gpu-mode split`. No se documentan requisitos para A100, H100 ni RTX 4090.
- **Consumer GPU**: el pack completo no cabe en una GPU de consumo; requiere reparto entre varias GPUs y RAM del sistema abundante.
- **Despliegue**: motor Basalt (librería `basalt`), compatible de serie sin parches. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: prefill de 1.499 t/s a 16.384 tokens; generación entre 43 y 70 t/s según el tipo de salida (conversacional, estructurado o prosa).

## Comparativa con modelos similares

| Modelo / pack | Parametros | Contexto | Calidad (KLD / Top-1) | RAM cargada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4-flash Hybrid Q6_K/NVFP4 (este pack) | no disponible (MoE) | no disponible | 0,13973 / 89,29 % | 100,0 GiB | Tencent Hy v1.0 | Hugging Face, formato `.basalt` |
| Hy4-flash Hybrid Q5_K/Q4_K | no disponible (MoE) | no disponible | 0,14435 / 88,86 % | 91,0 GiB | Tencent Hy v1.0 | Hugging Face, formato `.basalt` |
| Hy4-flash-NVFP4 oficial (jesdga) | no disponible (MoE) | no disponible | 0,209 / 86,14 % | 77,8 GiB | Tencent Hy v1.0 | Hugging Face, formato `.basalt` |
| Hy4-flash Hybrid Q4_K/Q3_K | no disponible (MoE) | no disponible | 0,23735 / 85,08 % | 71,0 GiB | Tencent Hy v1.0 | Hugging Face, formato `.basalt` |

No se dispone de datos de modelos comparables de otros fabricantes (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- **Licencia**: Tencent Hy License v1.0 (categoría "other"). Es necesario revisar los términos antes de cualquier uso comercial; la model card no detalla restricciones concretas.
- **Idiomas**: solo inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- **Contexto**: la longitud de contexto nativa no está disponible en la información proporcionada.
- **Alucinación y sesgos**: no se documentan evaluaciones de sesgo ni tasas de alucinación; al ser una cuantización, la degradación respecto al BF16 se refleja en KLD y Top-1, no en métricas de seguridad.
- **Calidad de cuantización**: el pack no es lossless; el KLD medio es 0,13973 frente a 0 en BF16, y el p99 KLD de 2,4752 indica colas de degradación en algunos casos.
- **Requisitos de memoria**: 192 GB de RAM recomendados; con 128 GB el autor advierte que es "ajustado". No cabe en una única GPU de consumo.
- **Dependencia de motor**: el formato `.basalt` v2 solo es compatible con el motor Basalt; no hay conversión documentada a GGUF ni a otros formatos.
- **Compatibilidad de versión**: el autor indica compatibilidad con Basalt "de serie" para este pack, pero otros packs de la misma serie requieren versiones concretas (`> v0.6.2`).
- **Datos incompletos**: no se publican parámetros totales ni activos, composición del dataset, número de tokens de entrenamiento ni resultados de benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Modelo base original: https://huggingface.co/tencent/Hy4-flash
- Modelo base cuantizado (jesdga): https://huggingface.co/jesdga/Hy4-flash-Basalt
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación del modelo en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Informe de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- Pull requests del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- PR #938 (multi-GPU split): https://github.com/jesdga95/basalt/pull/938
- PR #955 (AVX2): https://github.com/jesdga95/basalt/pull/955
- PR #1225 (fix de spill a SSD): https://github.com/jesdga95/basalt/pull/1225
- PR #1239 (documentación de la línea híbrida): https://github.com/jesdga95/basalt/pull/1239
- Pack hermano Q5_K/Q4_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack hermano Q4_K/Q3_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Ko-fi del autor: https://ko-fi.com/florian862art
