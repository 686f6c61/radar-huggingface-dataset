# Harsha001/Ornith-1.5-122B-ROCmFPX

## Resumen

Ornith-1.5-122B-ROCmFPX es una cuantizacion de 4 bits del modelo ornith-ai/Ornith-1.5-122B, publicada por el usuario Harsha001 en Hugging Face. No es un modelo nuevo, sino una version comprimida y orientada a hardware AMD: emplea los tipos de cuantizacion ROCmFPX (Q4_0_ROCMFP4 y Q4_0_ROCMFP4_STRIX), un fork de llama.cpp con tipos de pesos de bajo bit para Vulkan y HIP/ROCm, pensados para GPUs AMD como la APU Strix Halo (Ryzen AI Max, gfx1151).

El modelo base tiene 122.111.526.912 parametros (unos 122B) y arquitectura MoE, con capacidad de generacion de texto e entrada de imagen mediante un proyector de vision F16 (`mmproj`). Se distribuye en dos variantes: una equilibrada (80 GB) mas fiel al modelo BF16 original y una afinada para velocidad en Strix Halo (65 GB). La relevancia de esta publicacion radica en que permite ejecutar un modelo de 122B en una APU con 128 GB de memoria unificada, algo inviable en BF16 (228 GB) sin un servidor de gran formato.

El repositorio tiene licencia MIT, igual que el modelo base, y se encuentra en estado de retirada anunciada: el autor avisa de que los archivos se eliminaran en un plazo de una a dos semanas desde el 13 de diciembre de 2026, aunque el repositorio y el README permaneceran como documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer Mixture-of-Experts); detalles internos no disponibles |
| Parametros totales | 122.111.526.912 (unos 122B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0_ROCMFP4 (balanceada, 80 GB) y Q4_0_ROCMFP4_STRIX (65 GB); proyector de vision F16 (0.9 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en dos partes por variante) |

## Arquitectura y entrenamiento

El modelo base es ornith-ai/Ornith-1.5-122B, con arquitectura MoE de unos 122B parametros totales. No se dispone de informacion detallada sobre el numero de expertos, parametros activos, tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El proceso de cuantizacion esta documentado: se convirtio el modelo a GGUF BF16 con `convert_hf_to_gguf.py --no-mtp` del fork ROCmFPX (commit `fb08d7c`), omitiendo la cabeza de prediccion multi-token porque el fork no la usa para decodificacion. La matriz de importancia empleada es la de bartowski (`Ornith-1.5-122B-imatrix.gguf`, 573 chunks de 512 tokens de su conjunto de calibracion v6). La cuantizacion se ejecuto con `llama-quantize --imatrix` desde los pesos BF16, una pasada por tipo. Las metricas de calidad se midieron en backend CPU, ya que los kernels CUDA del fork para estos tipos no son correctos en NVIDIA.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Entrada de imagen mediante el proyector de vision F16 incluido (`--mmproj`), con prompts de imagen verificados por el autor.
- Arquitectura MoE, lo que implica activacion parcial de parametros por token (ratio no disponible).
- Soporte de decodificacion con llama-server del fork ROCmFPX (`-ngl 999 -fa on --jinja`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no documentadas en la informacion disponible.

## Casos de uso

- Ejecucion local de un modelo de 122B en una APU Strix Halo: con 96 GB asignados a la GPU (via BIOS en Windows o limite GTT/TTM en Linux), la variante Strix (65 GB) o la balanceada (80 GB) caben con margen para contexto, permitiendo inferencia de un modelo de gran escala en un equipo de escritorio sin GPU dedicada de datacenter.
- Asistente conversacional multimodal local: el modelo acepta imagenes a traves del proyector F16, por lo que puede usarse para describir capturas, documentos escaneados o fotos en un flujo de chat privado sin salida a la nube.
- Prototipado de aplicaciones de texto generativo en entornos AMD: el fork ROCmFPX compila con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`, lo que permite integrar el modelo en pipelines de investigacion sobre hardware AMD.
- Evaluacion comparativa de cuantizaciones: al publicar PPL, KLD y coincidencia de top-1 frente a BF16, el repositorio sirve como referencia para medir el impacto de la cuantizacion de 4 bits en modelos MoE sensibles.
- Despliegue con llama-server: el binario `llama-server` del fork expone una API compatible con endpoints, adecuada para servir el modelo en red local a aplicaciones cliente.
- Experimentacion con vision en bajo bit: combinando los pesos 4-bit con el proyector F16 se puede probar el comportamiento multimodal de un 122B en memoria unificada, un escenario poco comun fuera de servidores con multiples A100/H100.

## Benchmarks y rendimiento

Calidad medida frente al modelo BF16 (228 GB) en WikiText-2 test, 12 chunks de 512 tokens, backend CPU. KLD es la divergencia KL media de la distribucion de tokens respecto a BF16 (menor es mejor); "Same top" indica la frecuencia con la que la cuantizacion elige el mismo siguiente token que BF16.

| Modelo | PPL | KLD | Same top |
|---|---:|---:|---:|
| BF16 (original) | 4.8585 | 0 | 100% |
| Q4_0_ROCMFP4 (balanceada, 80 GB) | 5.2165 | 0.1769 | 84.41% |
| Q4_0_ROCMFP4_STRIX (Strix, 65 GB) | 5.3642 | 0.2406 | 81.57% |
| Q4_K_M (referencia, no publicado aqui, 70 GB) | 5.1149 | 0.1564 | 84.58% |

El autor advierte de que el modelo es mas sensible a la cuantizacion de 4 bits que la mayoria: incluso Q4_K_M, generado desde los mismos pesos BF16 y la misma matriz de importancia, se aleja claramente de BF16. La muestra de 12 chunks es pequena, con un margen aproximado de ±0.01 en KLD. No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 80 GB para la variante balanceada y 65 GB para la variante Strix, mas 0.9 GB del proyector de vision. En una APU Strix Halo de 128 GB hay que asignar 96 GB a la GPU (BIOS en Windows o limite GTT/TTM en Linux); con un reparto 64/64 ninguna variante cabe con contexto util (la Strix dejaria unos 3 GB).
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max, gfx1151) es el objetivo declarado; el fork soporta Vulkan y HIP/ROCm. No hay datos de rendimiento en NVIDIA (los kernels CUDA del fork para estos tipos no son correctos) ni en A100/H100.
- Cabe en GPU consumer: si, en APUs Strix Halo de 128 GB con la asignacion de memoria adecuada. En GPUs consumer con 24 GB (RTX 4090) no cabe.
- Opciones de despliegue: unicamente el fork ROCmFPX de llama.cpp (`llama-server`); llama.cpp estandar, LM Studio y Ollama no reconocen estos tipos. Compilacion con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`.
- Latencia y throughput: no disponibles. Las mediciones de calidad se hicieron en CPU; no se publican cifras de velocidad en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-ROCmFPX balanceada | 122B (MoE) | no disponible | 0.1769 (PPL 5.2165) | MIT | GGUF, solo fork ROCmFPX |
| Ornith-1.5-122B-ROCmFPX Strix | 122B (MoE) | no disponible | 0.2406 (PPL 5.3642) | MIT | GGUF, solo fork ROCmFPX |
| Ornith-1.5-122B Q4_K_M (bartowski) | 122B (MoE) | no disponible | 0.1564 (PPL 5.1149) | MIT | GGUF estandar (70 GB) |
| Ornith-1.5-122B BF16 (original) | 122B (MoE) | no disponible | 0 (PPL 4.8585) | MIT | safetensors/BF16 (228 GB) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sensibilidad alta a la cuantizacion de 4 bits: la variante balanceada pierde mas calidad que Q4_K_M estandar (KLD 0.1769 frente a 0.1564) y la Strix aun mas (0.2406).
- Solo carga en el fork ROCmFPX: llama.cpp estandar, LM Studio y Ollama no soportan los tipos Q4_0_ROCMFP4 ni Q4_0_ROCMFP4_STRIX.
- Los kernels CUDA del fork para estos tipos no son correctos en NVIDIA, por lo que no hay metricas ni uso fiable en GPUs NVIDIA.
- Eliminacion anunciada de los archivos: el autor avisa de que se borraran en una o dos semanas desde el 13 de diciembre de 2026; el repositorio y el README permanecen como documentacion.
- Muestra de evaluacion pequena (12 chunks de 512 tokens), con ±0.01 de margen en KLD.
- En Strix Halo con reparto 64/64 de memoria no cabe con contexto util; requiere 96 GB asignados a la GPU.
- Idiomas soportados, contexto maximo, sesgos y riesgo de alucinacion no documentados en la informacion disponible.
- Licencia MIT sin restricciones comerciales conocidas, pero el uso en produccion depende de la estabilidad del fork ROCmFPX y de la disponibilidad futura de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Ornith-1.5-122B-ROCmFPX
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Cuantizacion GGUF de bartowski (imatrix): https://huggingface.co/bartowski/Ornith-1.5-122B-GGUF
- Modelo mencionado en el aviso del autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
