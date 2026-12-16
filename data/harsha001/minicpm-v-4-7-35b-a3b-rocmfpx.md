# Harsha001/MiniCPM-V-4.7-35B-A3B-ROCmFPX

## Resumen

MiniCPM-V-4.7-35B-A3B-ROCmFPX es una cuantización en formato GGUF del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por el usuario Harsha001. El modelo base es un vision-language model de arquitectura Mixture-of-Experts con 34.659.889.792 parámetros totales (aproximadamente 35B) y unos 3B activos por token, según indica el sufijo A3B del identificador. Esta versión concreta emplea los tipos de cuantización de baja precisión ROCmFPX (ROCmFP2, ROCmFP4, ROCmFP6, ROCmFP8 y ROCmI4), un fork de llama.cpp orientado a hardware AMD (Vulkan y HIP/ROCm), con recetas ajustadas y validadas en AMD Strix Halo (Ryzen AI Max, gfx1151).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35B parámetros en hardware AMD con requisitos de memoria muy reducidos: las variantes de 4 bits ocupan entre 18 y 22 GB, y la de 2 bits solo 11 GB. El autor publica métricas de calidad (perplejidad, divergencia KL y coincidencia de top-1 frente a BF16) para cada archivo, lo que facilita la elección del compromiso calidad/tamaño. Es importante señalar que estos archivos solo cargan en el fork ROCmFPX y que, por ahora, son únicamente de texto: el proyector de visión no está implementado en el fork.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; modelo base MiniCPM-V 4.7 |
| Parametros totales | 34.659.889.792 (aprox. 35B) |
| Parametros activos | Aprox. 3B (según el sufijo A3B del identificador; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFP2, ROCmFP4, ROCmFP6, ROCmFP8, ROCmI4 (tipos propietarios del fork ROCmFPX; no compatibles con llama.cpp estándar) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf; cuantización con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de aproximadamente 35B parámetros totales y unos 3B activos por token. La model card de esta cuantización no aporta detalles sobre el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información corresponde a la model card del modelo original de OpenBMB, no incluida aquí.

El proceso de cuantización sí está documentado: conversión desde Hugging Face a GGUF en BF16 con `convert_hf_to_gguf.py --no-mtp` (se omite la cabeza MTP porque el checkpoint no incluye pesos MTP), generación de una importance matrix con 300 fragmentos de 512 tokens de WikiText-103 de entrenamiento, y cuantización con `llama-quantize --imatrix` del fork ROCmFPX (commit fb08d7c), una ejecución por tipo. La cuantización es determinista y solo CPU: la misma orden produce archivos idénticos byte a byte en x86 y ARM. Las métricas de perplejidad y KL se midieron en backend CPU porque los kernels CUDA del fork para estos tipos no son correctos en NVIDIA; en GPU AMD los resultados pueden ser ligeramente peores, especialmente en la ruta ROCmI4 W4A4.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation).
- Razonamiento y matemáticas: capacidades heredadas del modelo base, no verificadas en esta cuantización.
- Generación de código: las recetas COHERENT y AGENT protegen tensores relevantes para tool calls, JSON y código.
- Tool calling / function calling: las variantes con sufijo AGENT incluyen enrutado específico para tool calls.
- Capacidades de agente y razonamiento multi-paso: soportadas por el modelo base y reforzadas en las recetas AGENT.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el modelo base es vision-language, pero esta cuantización es solo texto porque el fork ROCmFPX aún no tiene proyector de visión. Para entrada de imagen hay que usar llama.cpp upstream con cuantizaciones estándar.
- Modo thinking y otras capacidades especiales: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos AMD Strix Halo: con la variante Q4_0_ROCMFP4 (22 GB) se puede servir un modelo de 35B en un Ryzen AI Max con 128 GB de memoria unificada, usando llama-server con Vulkan o HIP y `-ngl 999 -fa on --jinja`.
- Agentes con tool calling en producción: las variantes AGENT (Q8_0_ROCMFPX_AGENT, 34 GB, o Q6_K_ROCMFPX_AGENT_LEAN, 27 GB) mantienen un 95-96% de coincidencia de top-1 con BF16, lo que las hace adecuadas para pipelines donde el modelo debe emitir JSON y llamadas a funciones de forma fiable.
- Generación de código asistida en estación de trabajo: la receta Q4_0_ROCMFP4_COHERENT (19 GB) protege los tensores importantes para código y JSON, con una pérdida de calidad moderada (KLD 0.0597) respecto a BF16.
- Despliegue con restricciones de memoria: la variante Q2_0_ROCMFPX (11 GB) permite cargar el modelo en GPUs de gama media o sistemas con poca memoria, aceptando una pérdida de calidad notable (PPL 8.3989 frente a 6.1663 de BF16, coincidencia top-1 del 72,42%).
- Evaluación y benchmarking de cuantizaciones: los archivos publicados con métricas de PPL, KLD y coincidencia top-1 permiten comparar recetas de cuantización sobre un modelo MoE de 35B sin necesidad de reentrenar.
- Inferencia en entornos sin NVIDIA: al estar orientado a Vulkan y HIP/ROCm, es una opción para clústeres o estaciones con GPUs AMD (gfx1151 en Strix Halo, gfx1100 en RX 7900) donde las cuantizaciones estándar de llama.cpp no aprovechan kernels específicos.
- Servidor de texto para aplicaciones internas: el pipeline text-generation y la compatibilidad con endpoints permiten integrarlo como backend de texto en aplicaciones que no requieran visión.

## Benchmarks y rendimiento

Métricas publicadas por el autor frente al modelo BF16 (65 GB, perplejidad 6.1663) en WikiText-2 test, 40 fragmentos de 512 tokens:

| Archivo | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| Q8_0_ROCMFPX_AGENT.gguf | 34 GB | 6.1528 | 0.0087 | 96,16% | 8 bits con enrutado de agente/tool-call, el más cercano a BF16 |
| Q6_K_ROCMFPX_AGENT_LEAN.gguf | 27 GB | 6.1383 | 0.0128 | 95,34% | 6 bits con enrutado de agente sin refuerzos Q8 |
| Q4_0_ROCMFP4.gguf | 22 GB | 6.2530 | 0.0344 | 92,54% | Recomendado; mejor calidad de los archivos de 4 bits |
| Q4_0_ROCMFP4_COHERENT.gguf | 19 GB | 6.3375 | 0.0597 | 89,81% | Protege tensores de tool calls, JSON y código |
| Q4_0_ROCMFP4_FAST.gguf | 18 GB | 6.3100 | 0.0691 | 89,33% | Orientado a velocidad (4,25 bpw, una escala por bloque) |
| Q4_0_ROCMFP4_STRIX.gguf | 18 GB | 6.3571 | 0.0689 | 89,03% | Receta de calidad/velocidad para Strix Halo (gfx1151) |
| Q4_0_ROCMI4.gguf | 18 GB | 6.1835 | 0.0654 | 89,78% | Enteros de 4 bits con signo; ruta W4A4 experimental de Strix Halo, solo HIP/ROCm |
| Q2_0_ROCMFPX.gguf | 11 GB | 8.3989 | 0.5395 | 72,42% | ROCmFP2 (2,50 bpw), el más pequeño, con pérdida clara de calidad |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son de calidad de cuantización (perplejidad y divergencia KL), no de capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11 GB (Q2_0_ROCMFPX) y 34 GB (Q8_0_ROCMFPX_AGENT) solo para los pesos; hay que añadir memoria para el contexto KV cache, que no se detalla.
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max, gfx1151) es el objetivo principal de las recetas; también se menciona gfx1100 (RX 7900) como destino de compilación HIP. Las GPUs NVIDIA no son compatibles con estos tipos en el fork (kernels CUDA incorrectos para ROCmFPX).
- Cabe en GPU de consumo: sí, en GPUs AMD con al menos 11-22 GB de VRAM según la variante; no se recomienda para NVIDIA.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), usando `llama-server` con `-ngl 999 -fa on --jinja`. llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos de cuantización.
- Latencia y throughput: no disponibles. El autor no publica números de rendimiento en GPU AMD y pide informes de `llama-perplexity` en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-ROCmFPX (esta ficha) | 35B totales, aprox. 3B activos | No disponible | PPL 6,15-8,40 según variante (BF16: 6,1663) | Apache-2.0 | Requiere fork ROCmFPX; solo texto |
| openbmb/MiniCPM-V-4.7-35B-A3B (modelo base) | 35B totales, aprox. 3B activos | No disponible | BF16 de referencia (PPL 6,1663) | Apache-2.0 | Hugging Face; multimodal completo |
| Cuantizaciones estándar GGUF del modelo base (llama.cpp upstream) | 35B totales, aprox. 3B activos | No disponible | No disponible en esta información | Apache-2.0 | Compatible con llama.cpp, LM Studio, Ollama; soporta visión |
| Alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Exclusividad de formato: los archivos solo cargan en el fork ROCmFPX de llama.cpp; llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos de cuantización.
- Solo texto: aunque el modelo base es vision-language, esta cuantización no incluye proyector de visión. Para imágenes hay que usar llama.cpp upstream con cuantizaciones estándar.
- Compatibilidad con NVIDIA limitada: los kernels CUDA del fork para estos tipos no son correctos en NVIDIA; el despliegue está pensado para AMD (Vulkan y HIP/ROCm).
- Calidad variable: la variante Q2_0_ROCMFPX pierde claramente calidad (PPL 8,3989 frente a 6,1663 de BF16; coincidencia top-1 del 72,42%). Las variantes de 4 bits tienen KLD entre 0,0344 y 0,0691.
- Métricas medidas en CPU: las cifras de PPL y KL describen los pesos almacenados; en GPU AMD los kernels reordenan operaciones y algunas rutas cuantizan activaciones (especialmente ROCmI4 W4A4), por lo que el rendimiento real puede ser algo peor.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación ni de tareas específicas para esta cuantización; el riesgo es el del modelo base, no cuantificado aquí.
- Sesgos: no disponibles en la información proporcionada.
- Idiomas: no disponibles; el modelo base puede tener sesgo hacia inglés y chino, pero no se confirma en esta ficha.
- Licencia: Apache-2.0, igual que el modelo base; permite uso comercial con las obligaciones de atribución y aviso de la licencia.
- Advertencia de mantenimiento: la model card incluye una nota promocional sobre otro modelo del mismo autor (DeepSeek-V4.1-Flash-1214) que no debe interpretarse como recomendación técnica.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/MiniCPM-V-4.7-35B-A3B-ROCmFPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Otro modelo del autor (no relacionado técnicamente): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
