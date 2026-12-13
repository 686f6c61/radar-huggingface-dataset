# Harsha001/Ornith-1.5-122B-ROCmFPX

## Resumen

Ornith-1.5-122B-ROCmFPX es una cuantización en 4 bits del modelo base Ornith-1.5-122B, desarrollado por Ornith AI, publicada por el usuario Harsha001. Se trata de una conversión a formato GGUF empleando ROCmFPX, un fork de llama.cpp orientado a tipos de peso de bajo bit para Vulkan y HIP/ROCm en hardware AMD. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 122.111.526.912 parámetros totales, según los datos de safetensors del repositorio.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 122B en equipos con memoria unificada de gran capacidad, como las APU AMD Strix Halo (Ryzen AI Max, gfx1151), sin necesidad de GPUs de datacenter. El autor ofrece dos variantes: una equilibrada de 80 GB (`Q4_0_ROCMFP4`) y otra optimizada para velocidad en Strix Halo de 65 GB (`Q4_0_ROCMFP4_STRIX`), ambas acompañadas de un proyector visual F16 de 0,9 GB para entrada de imágenes.

Es importante señalar que los ficheros solo cargan en el fork ROCmFPX; llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos. Además, el autor ha anunciado que los ficheros se eliminarán en las próximas semanas, aunque el repositorio y el README permanecerán como documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer de tipo mezcla de expertos (MoE) |
| Parametros totales | 122.111.526.912 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0_ROCMFP4 (equilibrada), Q4_0_ROCMFP4_STRIX (optimizada para Strix Halo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en partes de menos de 50 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 122.111.526.912 parámetros totales. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería a la model card del modelo base `ornith-ai/Ornith-1.5-122B`, no incluida en la información proporcionada.

El proceso de cuantización sí está documentado con precisión. Se partió de los pesos BF16 mediante `convert_hf_to_gguf.py --no-mtp --outtype bf16` del fork ROCmFPX (commit `fb08d7c`), omitiendo la cabeza de predicción multi-token porque el fork no la usa para decodificar. Se empleó la importance matrix de bartowski (`Ornith-1.5-122B-imatrix.gguf`, 573 chunks de 512 tokens del conjunto de calibración v6) y se ejecutó `llama-quantize --imatrix` una vez por cada tipo. Las métricas de perplejidad y divergencia KL se calcularon en backend CPU, ya que los kernels CUDA del fork para estos tipos no son correctos en NVIDIA.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y las pruebas con prompts de chat indican soporte de diálogo multi-turno.
- Entrada de imágenes: el proyector visual F16 (`mmproj-Ornith-1.5-122B-f16.gguf`) habilita el procesamiento de imágenes junto con el texto.
- Razonamiento y generación de código: capacidades esperables del modelo base de 122B, aunque no se documentan explícitamente en la model card de la cuantización.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con APIs compatibles.
- Ejecución local en hardware AMD: soporte de Vulkan y HIP/ROCm mediante el fork ROCmFPX.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local de un modelo de 122B en estaciones de trabajo con APU Strix Halo: con 96 GB de memoria unificada asignada a la GPU, la variante Strix (65 GB) deja margen suficiente para contexto, lo que permite ejecutar un modelo de gran tamaño sin GPUs dedicadas.
- Procesamiento de documentos con imágenes: el proyector visual F16 permite pasar capturas, diagramas o páginas escaneadas junto con instrucciones de texto para tareas de extracción y resumen.
- Asistente conversacional de larga duración: el formato GGUF con `--jinja` y `llama-server` facilita desplegar un servidor de chat compatible con plantillas de conversación.
- Experimentación con cuantización de bajo bit en AMD: útil para investigadores que evalúan la calidad de tipos ROCmFP4 frente a BF16 y Q4_K_M en tareas de generación.
- Desarrollo y pruebas offline en portátiles o mini-PC con memoria unificada: la variante equilibrada de 80 GB se ajusta a configuraciones de 128 GB con partición de 96 GB para GPU.
- Evaluación comparativa de recetas de cuantización: los datos de PPL, KLD y coincidencia de top-1 permiten medir el impacto de la cuantización en la distribución de tokens frente al modelo original.
- Prototipado de pipelines multimodales en entornos sin CUDA: el fork ROCmFPX ofrece una vía para validar cargas de trabajo de visión y lenguaje en hardware AMD.

## Benchmarks y rendimiento

Medido frente al modelo BF16 (228 GB) en WikiText-2 test, 12 chunks de 512 tokens, backend CPU. KLD es la divergencia KL media de la distribución de tokens respecto a BF16 (menor es mejor). "Same top" indica la frecuencia con la que la cuantización elige el mismo siguiente token que BF16.

| Modelo | PPL | KLD | Same top |
|---|---:|---:|---:|
| BF16 (original) | 4,8585 | 0 | 100% |
| Q4_0_ROCMFP4 (equilibrada, 80 GB) | 5,2165 | 0,1769 | 84,41% |
| Q4_0_ROCMFP4_STRIX (Strix, 65 GB) | 5,3642 | 0,2406 | 81,57% |
| Q4_K_M (referencia, no publicado aquí, 70 GB) | 5,1149 | 0,1564 | 84,58% |

El autor advierte que el modelo es más sensible a la cuantización de 4 bits que la mayoría: incluso el Q4_K_M estándar, generado desde los mismos pesos BF16 y la misma importance matrix, se aleja claramente del BF16. La muestra de doce chunks es pequeña, por lo que los valores deben tomarse como orientativos (±0,01 en KLD).

## Requisitos de hardware

- VRAM/memoria unificada: la variante equilibrada ocupa 80 GB y la Strix 65 GB, más 0,9 GB del proyector visual.
- En un Strix Halo de 128 GB: asignar 96 GB a la GPU (en BIOS en Windows o mediante el límite GTT/TTM en Linux) para que cualquiera de las dos variantes quepa con contexto utilizable. Con una partición 64/64 ninguna cabe con contexto útil (la Strix dejaría unos 3 GB).
- GPU recomendadas: APU AMD Ryzen AI Max (Strix Halo, gfx1151) con Vulkan o HIP/ROCm. Los kernels CUDA del fork para estos tipos no son correctos en NVIDIA, por lo que no se recomienda su uso en GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en equipos con memoria unificada de gran capacidad; no en GPUs discretas de consumo con 24 GB o menos.
- Opciones de despliegue: exclusivamente el fork ROCmFPX, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`, y ejecutado con `llama-server`. llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-ROCmFPX (equilibrada) | 122,1B | no disponible | GGUF Q4_0_ROCMFP4, 80 GB | MIT | Hugging Face (eliminación anunciada) |
| Ornith-1.5-122B-ROCmFPX (Strix) | 122,1B | no disponible | GGUF Q4_0_ROCMFP4_STRIX, 65 GB | MIT | Hugging Face (eliminación anunciada) |
| Ornith-1.5-122B (BF16 original) | 122,1B | no disponible | safetensors BF16, 228 GB | MIT | Hugging Face |
| Q4_K_M de referencia | 122,1B | no disponible | GGUF Q4_K_M, 70 GB | MIT | no publicado en este repositorio |

## Limitaciones y advertencias

- Eliminación de ficheros: el autor anuncia que los archivos se borrarán en una o dos semanas desde el 13 de diciembre de 2026; el repositorio y el README permanecerán como documentación.
- Compatibilidad restringida: solo carga en el fork ROCmFPX; llama.cpp estándar, LM Studio y Ollama no reconocen los tipos ROCmFP4.
- Sensibilidad a la cuantización: la pérdida de calidad es mayor que en otros modelos; la variante equilibrada conserva el 84,41% de coincidencia top-1 con BF16 y la Strix el 81,57%.
- Muestra de evaluación pequeña: los valores de PPL y KLD provienen de 12 chunks de 512 tokens, con una incertidumbre aproximada de ±0,01 en KLD.
- Sin métricas en GPU: las cifras se midieron en CPU porque los kernels CUDA del fork no son correctos en NVIDIA, por lo que el rendimiento en GPU AMD no está cuantificado.
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Longitud de contexto: no disponible; el autor solo indica que con 96 GB de memoria unificada hay "margen para contexto", sin cifra concreta.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse con el modelo base.
- Licencia MIT: permite uso comercial, pero el crédito del modelo corresponde a Ornith AI y la cuantización a Harsha001.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Ornith-1.5-122B-ROCmFPX
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Importance matrix de bartowski: https://huggingface.co/bartowski/Ornith-1.5-122B-GGUF
