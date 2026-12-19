# Harsha001/Sage-A1.5-ROCmFPX

## Resumen

Sage-A1.5-ROCmFPX es una cuantización en formato GGUF del modelo InternScience/Sage-A1.5, un modelo de lenguaje de tipo mixture-of-experts (MoE) con unos 35.500 millones de parámetros totales, desarrollado por el Shanghai AI Laboratory y orientado a tareas agénticas. La cuantización la publica el usuario Harsha001 en Hugging Face y emplea los tipos de peso de baja precisión de ROCmFPX, un fork de llama.cpp diseñado para GPUs AMD (Vulkan y HIP/ROCm), con especial atención al chip Strix Halo (gfx1151).

El interés de esta ficha radica en que permite ejecutar un MoE de 35B en hardware AMD con requisitos de memoria reducidos: el archivo recomendado de 4 bits ocupa 19,1 GB, frente a los 72 GB del modelo BF16 de referencia. No obstante, el autor advierte de que estos archivos solo cargan en una compilación ROCmFPX de llama.cpp (no funcionan en llama.cpp estándar, LM Studio ni Ollama) y de que todavía no se han probado en hardware AMD real.

La licencia es Apache-2.0, la misma que la del modelo base, y el repositorio incluye también un proyector de visión en F16 (0,9 GB) convertido pero no probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de la arquitectura base no disponibles |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_K_ROCMFPX (6 bits, pesos Q6_0_ROCMFPX), Q4_0_ROCMFP4_STRIX (4 bits), Q4_0_ROCMFP4_FAST (4 bits), Q2_0_ROCMFPX (2 bits); proyector de visión F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos ROCmFPX, requieren fork de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, InternScience/Sage-A1.5, es un mixture-of-experts de 35,5B parámetros creado por el Shanghai AI Laboratory y etiquetado como modelo agéntico. La información disponible no detalla el número de expertos, los parámetros activos por token, la longitud de contexto, el volumen de tokens de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO.

La cuantización se realizó en cuatro pasos documentados por el autor: conversión a GGUF en BF16 con `convert_hf_to_gguf.py` (y `--mmproj --outtype f16` para el proyector de visión); cálculo de una importance matrix sobre el modelo BF16 en GPU con el texto de calibración `calibration_datav3` en fragmentos de 512 tokens; cuantización con `llama-quantize --imatrix` usando el fork HV3002/ROCmFPX (commit `fb08d7c` fusionado sobre llama.cpp upstream); y evaluación de calidad expandiendo cada cuantización de vuelta a F16 para puntuarla con kernels F16 estándar en una GPU NVIDIA, ya que los kernels CUDA del fork para estos tipos no son correctos en NVIDIA.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento agéntico y flujos multi-paso, según la etiqueta `agentic` del modelo base.
- Capacidad de visión mediante el proyector `mmproj-Sage-A1.5-F16.gguf`, convertido pero no probado.
- Soporte de plantilla de chat con `--jinja` en llama-server.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos con AMD Strix Halo (128 GB de memoria unificada): el archivo `Q4_0_ROCMFP4_STRIX` de 19,1 GB está ajustado para `gfx1151` y permite cargar el MoE completo en un mini-PC con GPU integrada AMD.
- Servidor de chat local con llama-server: el comando documentado (`llama-server -m ... -ngl 999 -fa on --jinja`) habilita una API compatible con OpenAI para integrar el modelo en aplicaciones conversacionales.
- Evaluación de cuantizaciones de baja precisión en investigación: los datos de PPL, KLD y coincidencia de top-1 frente a BF16 permiten estudiar el compromiso entre tamaño y fidelidad en tipos de peso ROCmFPX.
- Flujos agénticos en entornos con memoria limitada: al ser un MoE de 35B con solo 19 GB en 4 bits, es viable ejecutar tareas de razonamiento multi-paso en hardware de consumo o semi-profesional AMD.
- Prototipado multimodal: el proyector de visión F16 permite experimentar con entrada de imágenes una vez validado en hardware AMD, aunque el autor indica que no se ha probado.
- Despliegue en clústeres AMD con HIP/ROCm: la compilación con `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1100` (RX 7900) o `gfx1151` permite servir el modelo en GPUs AMD discretas o integradas.
- Benchmarking de kernels: útil para comparar el rendimiento de los kernels ROCmFPX en Vulkan frente a HIP/ROCm en distintas GPUs AMD.

## Benchmarks y rendimiento

Calidad medida frente al modelo BF16 (72 GB, perplejidad 6,2751) en WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribución del siguiente token respecto a BF16 (menor es mejor); "Same top" es la frecuencia con la que la cuantización elige el mismo siguiente token que BF16.

| Archivo | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| `Sage-A1.5-Q8_0_ROCMFPX.gguf` | 36,7 GB | 6,2945 | 0,0107 | 95,62% | 8 bits, el más cercano a BF16 |
| `Sage-A1.5-Q6_K_ROCMFPX.gguf` | 29,4 GB | 6,2826 | 0,0115 | 95,05% | 6 bits, casi tan cercano como 8 bits |
| `Sage-A1.5-Q4_0_ROCMFP4_STRIX.gguf` | 19,1 GB | 6,4536 | 0,0537 | 88,81% | Recomendado; receta 4 bits para Strix Halo (gfx1151) |
| `Sage-A1.5-Q4_0_ROCMFP4_FAST.gguf` | 19,0 GB | 6,4873 | 0,0543 | 89,19% | 4 bits orientado a velocidad (una escala por bloque) |
| `Sage-A1.5-Q2_0_ROCMFPX.gguf` | 11,4 GB | 10,4152 | 0,5274 | 70,22% | El más pequeño; pérdida de calidad clara |
| `mmproj-Sage-A1.5-F16.gguf` | 0,9 GB | | | | Proyector de visión F16, convertido pero no probado |

No publicado: `Q3_0_ROCMFPX` (19,8 GB, PPL 6,6816, KLD 0,0741, same top 87,80%), que resulta más grande que el 4 bits recomendado y está más lejos de BF16. El autor señala que el archivo de 8 bits no está tan cerca de BF16 como suele estarlo un `Q8_0` estándar, porque las escalas de bloque de ROCmFPX tienen un paso mínimo fijo y los bloques de 8 bits con pesos pequeños conservan menos de 8 bits efectivos (issue ROCmFPX#118).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 11,4 GB (Q2), 19,0-19,1 GB (Q4), 29,4 GB (Q6), 36,7 GB (Q8), más 0,9 GB si se usa el proyector de visión.
- GPU objetivo: AMD Strix Halo (`gfx1151`, 128 GB de memoria unificada) para la receta STRIX; también compilable para RX 7900 (`gfx1100`) vía HIP/ROCm o Vulkan.
- Cabe en GPUs de consumo con 24 GB o más para el archivo Q4 recomendado; el Q2 de 11,4 GB cabe en GPUs de 12-16 GB, aunque con pérdida de calidad notable.
- Opciones de despliegue: exclusivamente una compilación ROCmFPX de llama.cpp (`-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), con `llama-server -m <archivo> -ngl 999 -fa on --jinja`. No compatible con llama.cpp estándar, LM Studio ni Ollama.
- Latencia y throughput: no disponibles; el autor indica que los archivos no se han probado todavía en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-ROCmFPX (esta ficha) | 35,5B (MoE) | no disponible | GGUF ROCmFPX | Apache-2.0 | Hugging Face, requiere fork de llama.cpp |
| InternScience/Sage-A1.5 (base) | 35,5B (MoE) | no disponible | BF16 (72 GB) | Apache-2.0 | Hugging Face |
| Cuantizaciones GGUF estándar de Sage-A1.5 | 35,5B (MoE) | no disponible | GGUF estándar (Q4_K_M, Q8_0, etc.) | Apache-2.0 | No disponibles en la información proporcionada |

No se dispone de datos de rendimiento de modelos comparables de terceros en la información proporcionada, por lo que la comparativa se limita al modelo base y a cuantizaciones estándar del mismo modelo.

## Limitaciones y advertencias

- Los archivos solo cargan en una compilación ROCmFPX de llama.cpp; llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos de peso.
- No se han probado en hardware AMD real: todas las mediciones de calidad se hicieron expandiendo a F16 y evaluando con kernels F16 estándar en GPU NVIDIA. Los resultados en AMD pueden diferir ligeramente por el orden de las operaciones.
- Los kernels CUDA del fork para estos tipos no son correctos en NVIDIA, por lo que no se usaron en la evaluación.
- El archivo de 8 bits está más lejos de BF16 de lo habitual en un `Q8_0` estándar por el paso mínimo fijo de las escalas de bloque de ROCmFPX.
- El Q2_0_ROCMFPX presenta una pérdida de calidad clara (PPL 10,4152 frente a 6,2751 de BF16; same top 70,22%).
- El proyector de visión está convertido pero no probado.
- No es una versión oficial de InternScience; el crédito del modelo corresponde a sus autores.
- Riesgo de alucinación, sesgos conocidos y restricciones de idioma: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Sage-A1.5-ROCmFPX
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5
- Fork ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Fork ROCmFPX usado para cuantizar (HV3002): https://github.com/HV3002/ROCmFPX
- Issue sobre escalas de bloque en 8 bits: https://github.com/charlie12345/ROCmFPX/issues/118
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
