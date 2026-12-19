# Harsha001/mammoth-1-ROCmFPX

## Resumen

mammoth-1-ROCmFPX es una cuantización en formato GGUF del modelo base baselabs/mammoth-1, un modelo de decisión de 27B parámetros desarrollado por Base Labs y post-entrenado a partir de Qwen3.5-27B. La cuantización la publica el usuario Harsha001 en Hugging Face y utiliza los formatos propietarios ROCmFPX (ROCmFP4 y ROCmFPX), diseñados específicamente para GPUs AMD, con especial atención a la arquitectura Strix Halo (gfx1151).

A diferencia de un modelo conversacional convencional, mammoth-1 recibe un estado (texto o JSON) y un conjunto de preguntas tipificadas (`noul`, `choice`, `score`), y devuelve una distribución de probabilidad sobre cada opción de cada pregunta a partir de un único prefill compartido. Esto lo convierte en una herramienta de clasificación y calibración para sistemas de decisión, evaluación de tareas y razonamiento estructurado.

La relevancia de esta publicación radica en que ofrece alternativas cuantizadas de 4 y 6 bits para hardware AMD con memoria limitada, con métricas de fidelidad respecto al modelo BF16 original (perplejidad, divergencia KL y coincidencia de top-1). El repositorio ocupa 79,0 GB e incluye varios archivos GGUF de distintos niveles de cuantización. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional por bloques en las capas de atención completa (según la model card) |
| Parámetros totales | 26.895.998.464 (aproximadamente 26,9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, etiquetado como Q6_K en el nombre del archivo), Q4_0_ROCMFP4_STRIX (4 bits), Q4_0_ROCMFP4_FAST (4 bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (requiere build ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, baselabs/mammoth-1, es un modelo de decisión post-entrenado a partir de Qwen3.5-27B. La model card indica que el checkpoint original incluye ajustes específicos de decisión (`qwen35.decision.*`): atención bidireccional por bloques en las capas de atención completa y 256 etiquetas de respuesta. Estos ajustes se trasladan a los archivos GGUF, por lo que la herramienta `llama-decide` no necesita archivos adicionales para operar.

El proceso de cuantización documentado consta de cuatro pasos: conversión a GGUF BF16 mediante el fork de ROCmFPX, generación de una importance matrix sobre texto de calibración general (`calibration_datav3`) en fragmentos de 512 tokens, cuantización con `llama-quantize --imatrix` para cada tipo ROCmFPX, y evaluación de calidad expandiendo cada cuantización a F16 y midiéndola con kernels F16 estándar en una GPU NVIDIA. La model card advierte que los kernels CUDA propios del fork para estos tipos no son correctos en NVIDIA y por eso no se usaron en la evaluación. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de tipo `noul` (sí/no con probabilidad), `choice` (una opción entre varias con distribución de probabilidades) y `score` (niveles ordenados con probabilidades).
- Procesamiento de estado compartido: un único prefill sirve para responder todas las preguntas del request, lo que reduce el coste computacional frente a evaluar cada pregunta por separado.
- Razonamiento sobre estados en texto o JSON, con campos como observaciones, tareas y métricas numéricas.
- Calibración de probabilidades: el modelo está orientado a producir probabilidades utilizables en sistemas de decisión, no solo etiquetas.
- Opciones de inferencia: `--debias N` (promediado sobre N desplazamientos cíclicos de las etiquetas de respuesta) y `--causal` (atención causal estándar en lugar de la máscara bidireccional por bloques entrenada).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni modo de razonamiento extendido. La model card indica explícitamente que un servidor de chat convencional no es la forma adecuada de usar este modelo.

## Casos de uso

- Evaluación de tareas robóticas: dado un estado con la tarea, las observaciones y métricas como la fuerza del gripper, el modelo devuelve la probabilidad de éxito, el modo de fallo más probable y el nivel de progreso alcanzado. El ejemplo de la model card (tarea de recoger una taza roja) ilustra este flujo con `success` 0,019, `failure_mode` `grasp_slip` 0,976 y `progress` "lifted the object" 0,533.
- Monitorización de agentes autónomos: clasificar si una ejecución multi-paso tuvo éxito y diagnosticar el motivo del fallo entre opciones predefinidas, integrándolo en pipelines de evaluación continua.
- Enrutamiento y clasificación de tickets: usar preguntas `choice` para asignar categorías con probabilidades calibradas y umbrales configurables según la confianza.
- Puntuación de calidad de contenidos: emplear preguntas `score` con niveles ordenados para valorar progreso, calidad o severidad en flujos de revisión.
- Sistemas de decisión con umbral de abstención: aprovechar las probabilidades para derivar casos ambiguos a revisión humana cuando la confianza es baja.
- Evaluación offline en hardware AMD: desplegar las cuantizaciones de 4 bits (14,3-14,8 GB) en GPUs Strix Halo o RX 7900 para ejecutar evaluaciones de decisión sin depender de GPUs NVIDIA.
- Análisis de fallos en robótica o automatización: combinar las preguntas `noul` y `choice` para construir informes estructurados de causa raíz a partir de registros de ejecución.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cada cuantización frente al modelo BF16 (55 GB, perplejidad 6,8738) sobre WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribución del siguiente token respecto a BF16 (menor es mejor) y "Same top" indica la frecuencia con la que la cuantización elige el mismo siguiente token que BF16. La model card aclara que estas métricas muestran cuánto cambian los pesos, no la precisión de decisión, que no se midió.

| Archivo | Tamaño | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| `mammoth-1-Q8_0_ROCMFPX.gguf` | 27,8 GB | 6,8803 | 0,0058 | 97,26% | 8 bits, el más cercano a BF16 |
| `mammoth-1-Q6_K_ROCMFPX.gguf` | 22,2 GB | 6,8779 | 0,0065 | 96,74% | 6 bits, casi tan cercano como 8 bits |
| `mammoth-1-Q4_0_ROCMFP4_STRIX.gguf` | 14,8 GB | 6,9821 | 0,0370 | 90,98% | Recomendado; receta 4 bits para Strix Halo (gfx1151) |
| `mammoth-1-Q4_0_ROCMFP4_FAST.gguf` | 14,3 GB | 6,9557 | 0,0379 | 91,21% | El más pequeño; 4 bits orientado a velocidad (una escala por bloque) |

Además, la model card menciona una variante no publicada, `Q3_0_ROCMFPX` (14,9 GB, PPL 7,0924, KLD 0,0549, same top 89,54%), descartada por ser mayor que ambos archivos de 4 bits y estar más lejos de BF16.

No se han publicado resultados de benchmarks de decisión (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,3-14,8 GB para los archivos de 4 bits, 22,2 GB para el de 6 bits y 27,8 GB para el de 8 bits, más overhead de contexto y buffers.
- GPUs objetivo: AMD con ROCm. La model card cita Strix Halo (`gfx1151`) como objetivo principal y RX 7900 (`gfx1100`) como alternativa. No se documenta soporte verificado en NVIDIA, y la model card advierte que los archivos solo cargan en un build ROCmFPX de llama.cpp y que no se han probado en hardware AMD todavía.
- Cabe en GPU consumer: sí, los archivos de 4 bits caben en GPUs con 16 GB o más de VRAM, incluido el hardware integrado de Strix Halo con memoria unificada; los de 6 y 8 bits requieren 24 GB o más.
- Opciones de despliegue: `llama-decide` del repositorio HV3002/ROCmFPX, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (gfx1100 para RX 7900). No aplica vLLM, TGI, Ollama ni llama.cpp estándar: la model card indica que un servidor de chat normal no es la vía de uso.
- Latencia y throughput: no disponibles. La model card solo indica que el ejemplo de decisión se ejecutó con el backend CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| mammoth-1-ROCmFPX (esta ficha) | 26,9B | No disponible | Modelo de decisión cuantizado para AMD | MIT | GGUF en Hugging Face; requiere fork ROCmFPX |
| baselabs/mammoth-1 (BF16) | 26,9B | No disponible | Modelo de decisión original | No disponible en la información | Checkpoint BF16 de 55 GB en Hugging Face |
| baselabs/elephant-1 | No disponible (se cita como hermano de 9B) | No disponible | Modelo de decisión de menor tamaño | No disponible en la información | Runtime PyTorch de Base Labs |

La model card menciona que `llama-decide` se verificó contra el runtime PyTorch de Base Labs en el modelo hermano elephant-1 (probabilidades dentro de 0,004), pero para mammoth-1 solo se ejecutó el ejemplo de la ficha. No se dispone de datos suficientes para comparar rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- No es un modelo de chat: la model card indica explícitamente que un servidor de chat convencional no es la forma adecuada de usarlo; está pensado para `llama-decide` y el formato de request con `state` y `questions`.
- Los archivos no se han probado en hardware AMD todavía, según la model card. Existe riesgo de fallos de carga o de kernels en ROCm.
- Requiere un build específico de llama.cpp (fork ROCmFPX); no funciona con llama.cpp estándar, Ollama, vLLM ni TGI.
- Los kernels CUDA del fork para estos tipos de cuantización no son correctos en NVIDIA, según la model card, por lo que la evaluación se hizo expandiendo a F16.
- La precisión de decisión no se ha medido: las métricas publicadas (PPL, KLD, same top) evalúan fidelidad de pesos sobre texto plano, no la calidad de las respuestas de decisión.
- Solo se ejecutó un ejemplo de decisión con mammoth-1 (backend CPU) para verificar el funcionamiento; no hay validación extensa frente al runtime PyTorch original.
- La model card no documenta sesgos, riesgos de alucinación, idiomas soportados ni longitud de contexto. Al ser un modelo derivado de Qwen3.5-27B, cabe esperar sesgos heredados del modelo base, aunque no están cuantificados en la información disponible.
- Licencia MIT: permite uso comercial, pero la model card aclara que no es una versión oficial de Base Labs ni de Baseten y que el crédito del modelo corresponde a Base Labs.
- El nombre del archivo de 6 bits (`Q6_K_ROCMFPX`) es engañoso: sus pesos son del tipo ROCmFPX `Q6_0_ROCMFPX`, no un `Q6_K` estándar de llama.cpp, y necesita el mismo fork.
- El repositorio ocupa 79,0 GB, por lo que la descarga completa puede ser costosa; conviene descargar solo el archivo de cuantización deseado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/mammoth-1-ROCmFPX
- Modelo base: https://huggingface.co/baselabs/mammoth-1
- Repositorio ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Fork con `llama-decide` (HV3002): https://github.com/HV3002/ROCmFPX
- Modelo relacionado citado en la model card (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
