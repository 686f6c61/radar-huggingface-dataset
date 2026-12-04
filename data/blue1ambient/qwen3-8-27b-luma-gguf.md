# blue1ambient/Qwen3.8-27B-Luma-GGUF

## Resumen

Qwen3.8-27B-Luma-GGUF es una cuantización GGUF de precisión mixta del checkpoint base Qwen/Qwen3.8-27B, publicada por el usuario blue1ambient bajo licencia Apache 2.0. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de compresión optimizado para desplegar el modelo original en hardware de consumo (GPU de 6 GB de VRAM junto con 30-32 GB de RAM del sistema), orientado específicamente a agentes de código locales.

El modelo base es una arquitectura híbrida de 65 bloques que combina 48 capas de atención lineal Gated DeltaNet con 16 capas de atención completa (una cada cuatro bloques) y una capa integrada de predicción multi-token (MTP) para decodificación especulativa. El repositorio ofrece dos variantes de cuantización —Q4_K_M y Q6_K— construidas con una matriz de importancia BF16 calibrada y reglas quirúrgicas que preservan en BF16 los tensores de control del mecanismo DeltaNet.

La relevancia del artefacto reside en su metodología: en lugar de aplicar una cuantización uniforme, protege selectivamente los tensores críticos (matrices de decaimiento del estado recurrente, proyecciones K/V, cabeza LM y capa MTP) manteniendo el resto en precisión reducida. Según los datos del autor, esto reduce la divergencia KL media frente a BF16 en un 58,7 % en la variante Q4_K_M y un 93,5 % en Q6_K. El repositorio, no obstante, aparece con 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 48 capas Gated DeltaNet (atencion lineal) + 16 capas de atencion completa + 1 capa MTP (prediccion multi-token) |
| Parametros totales | 27B (denominacion del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (se menciona una prueba de contexto largo de 5.5K tokens, sin especificar la ventana maxima) |
| Tipos de cuantizacion | Q4_K_M (precision mixta quirurgica) y Q6_K (precision mixta quirurgica); ambos con BF16 en tensores de control, Q8_0 en K/V/LM/MTP |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida etiquetada como "qwen35", con 65 bloques: 48 capas de atencion lineal Gated DeltaNet y 16 capas de atencion completa intercaladas cada cuatro bloques, lo que reduce el cache KV aproximadamente a una cuarta parte respecto a un transformer denso equivalente. Incluye ademas una capa MTP integrada (blk.64) que actua como borrador especulativo nativo de tres tokens, acelerando la decodificacion.

Esta ficha corresponde a la cuantizacion, no al entrenamiento del modelo base. El autor declara haber cuantizado directamente desde el checkpoint BF16 verificado por SHA-256 (revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0) usando llama.cpp build b12927. La matriz de importancia se construyo con 96 archivos de codigo, tecnologia, matematicas y herramientas, con 0 % de solapamiento respecto al corpus de evaluacion de 33 archivos. Las reglas de proteccion mantienen en BF16 las 48 matrices ssm_beta_alpha (45,1 MiB en total), en Q8_0 las proyecciones attn_k/attn_v, la cabeza LM y la capa MTP, y aplican Q4_K/Q6_K calibrado al bloque MLP masivo (243 tensores). No se detalla la composicion del dataset de preentrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con presupuesto de tokens configurable (por ejemplo, reasoning_budget_tokens=768 en el modo de bajo esfuerzo).
- Generacion y depuracion de codigo, incluyendo tareas de esquema de herramientas y contexto largo (probado con 5.5K tokens).
- Razonamiento matematico dentro de la suite de tareas del autor.
- Soporte de tool calling y esquemas de funciones, validado en la suite de 20 tareas.
- Capacidades de agente local multi-paso, orientadas a un harness de escritorio (Luma Harness).
- Decodificacion especulativa nativa mediante la capa MTP de tres tokens.
- Multilingue, con soporte declarado de ingles, chino y otros idiomas.
- Modos de esfuerzo configurables (/effort low, /effort high) que seleccionan la variante de cuantizacion adecuada.

## Casos de uso

- Agente de codigo en portatil de gama media: con la variante Q4_K_M (17,24 GiB) y una GPU de 6 GB mas 30-32 GB de RAM, el modelo puede ejecutar tareas de generacion y depuracion de codigo en local sin depender de la nube, aprovechando el prefill rapido declarado de 232 tok/s.
- Asistente de escritorio integrado: el harness Luma descrito por el autor permite conectar el modelo a herramientas del sistema operativo (Linux y Windows) para automatizar tareas de desarrollo, con soporte de tool calling y razonamiento multi-paso.
- Escalado de precision bajo demanda: la variante Q6_K (21,61 GiB) sirve como modo de alta fidelidad cuando la tarea requiere mayor exactitud, resolviendo segun el autor 3 de 3 fallos dificiles de la suite de evaluacion.
- Procesamiento de contexto largo en codigo: las 16 capas de atencion completa con cache KV reducido permiten manejar conversaciones y ficheros de codigo extensos con menor huella de memoria que un transformer denso.
- Evaluacion y experimentacion con cuantizacion: la matriz de importancia incluida (23 MiB, 400 tensores) puede reutilizarse para reproducir o adaptar la receta de cuantizacion a otros despliegues.
- Despliegue en entornos con VRAM limitada: al combinar GPU de 6 GB con RAM del sistema, encaja en estaciones de trabajo modestas donde un modelo de 27B en BF16 (51 GiB) no cabria.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos en un portatil con AMD Ryzen 5 7640HS, 30,1 GiB de DDR5, NVIDIA RTX 4050 Laptop de 6 GB y llama.cpp b12927, con 0 % de solapamiento entre calibracion y evaluacion.

| Configuracion | Tamano | PPL 24 chunks | KLD media | KLD 99% | RMS delta p | Top-1 igual |
|---|---|---|---|---|---|---|
| Q4_K_M naive + KV q4_0 (base) | 15,84 GiB | 2,1832 | 0,02903 | 0,43628 | 5,94% | 93,79% |
| Q4_K_M naive + KV q8_0 | 15,84 GiB | no disponible | 0,02653 | 0,42919 | 5,42% | 94,25% |
| Q4_K_M-imatrix + KV q8_0 | 17,24 GiB | 2,1696 | 0,01200 | 0,16720 | 3,56% | 96,21% |
| Q6_K-imatrix + KV q8_0 | 21,61 GiB | 2,1395 | 0,00187 | 0,02305 | 1,45% | 97,45% |

Suite agéntica de 20 tareas (codigo, depuracion, matematicas, esquemas de herramientas y contexto largo de 5.5K):

| Configuracion | Aciertos | Detalle |
|---|---|---|
| Q4_K_M-imatrix, effort=low, budget=768 | 17/20 (85,0%) | Codigo 5/5 (100%), herramientas y contexto largo 5/5 (100%) |
| Q6_K-imatrix, effort=high | Resuelve 3/3 fallos dificiles (segun el autor) | Datos parciales en la informacion disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor apunta a GPU de 6 GB de VRAM combinada con 30-32 GB de RAM del sistema; las variantes ocupan 17,24 GiB (Q4_K_M) y 21,61 GiB (Q6_K) en disco, con parte de los pesos en memoria del sistema.
- GPU recomendadas: el benchmark se realizo en una NVIDIA RTX 4050 Laptop de 6 GB; el modelo esta disenado para GPUs de consumo con esa VRAM y para configuraciones con mayor capacidad (no se detallan otras GPU probadas).
- Cabe en GPU de consumo: si, segun el autor, en el rango de 6 GB de VRAM con suficiente RAM del sistema.
- Opciones de despliegue: llama.cpp (build b12927 verificado) y, por formato GGUF, compatible con el ecosistema llama.cpp (Ollama, servidores compatibles); no se detallan otras opciones como vLLM o TGI.
- Latencia y throughput: prefill declarado de 232 tok/s en la configuracion de prueba para Q4_K_M; no se detalla la velocidad de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (BF16 original) | 27B | no disponible | Apache 2.0 | safetensors (BF16) | Hugging Face |
| Qwen3.8-27B-Luma Q4_K_M (esta ficha) | 27B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Qwen3.8-27B-Luma Q6_K (esta ficha) | 27B | no disponible | Apache 2.0 | GGUF | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria (por ejemplo, otros 27B de la familia Qwen u otros GGUF cuantizados del mismo base); no disponible.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, y el tamano reportado es de 0.0 GB, lo que puede indicar que los ficheros no estan subidos o que la publicacion es reciente; conviene verificar los checksums SHA-256 antes de usar los pesos.
- Los benchmarks proceden del propio autor y de una unica configuracion de hardware; no hay validacion independiente.
- Los resultados de la suite de 20 tareas son parciales en la informacion disponible (la descripcion del modo low se corta en "0/20" en el texto original, lo que debe interpretarse con cautela).
- La cuantizacion introduce divergencia respecto a BF16 (KLD media de 0,01200 en Q4_K_M); para tareas sensibles a la precision se recomienda la variante Q6_K.
- No se detalla la longitud maxima de contexto del modelo base, aunque se menciona una prueba de contexto largo de 5.5K tokens.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto cuantizado; la responsabilidad de validacion recae en el usuario.
- El soporte de idiomas declarado se limita a ingles, chino y multilingue, sin detallar la calidad en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blue1ambient/Qwen3.8-27B-Luma-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper tecnico: https://github.com/zhengbingquant/local-desktop-assistant/blob/main/docs/paper.md
- Repositorio GitHub (Luma Harness): https://github.com/zhengbingquant/local-desktop-assistant
- Guia de instalacion Linux y Windows: https://github.com/zhengbingquant/local-desktop-assistant#quickstart
