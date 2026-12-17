# Jundot/DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp

## Resumen

DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp es un checkpoint cuantizado en formato oQh trellis del modelo vision-lenguaje DeepSeek-V4.1-Flash-1017, publicado por el usuario Jundot. El modelo base es una actualización menor de DeepSeek-V4.1-Flash con mejoras en razonamiento, código, tareas agénticas y visión, y combina una arquitectura de mezcla de expertos (MoE) con tablas Engram de n-gramas y un módulo de predicción multi-token (MTP).

El checkpoint empaqueta el modelo de lenguaje (551,881B parámetros lógicos), las tablas Engram (196,614B), el codificador de visión (0,485B) y la cabeza MTP (14,225B), sumando 763,205B parámetros lógicos en 342,0 GB de almacenamiento. La cuantización mixta oQh emplea códigos trellis en lugar de niveles equiespaciados para retener más calidad por bit, con un promedio efectivo de 3,094 bits por peso excluyendo las tablas Engram y 3,585 bits por peso en el checkpoint completo.

Es relevante porque permite ejecutar en Apple Silicon (MLX) un modelo de 763B parámetros lógicos con una pérdida de calidad reducida frente a la referencia de alta precisión: la divergencia KL baja un 42% en Aya y un 48% en código respecto al build oQe equivalente. Requiere oMLX 0.8.6rc2 o posterior y, con la opción SSD N-gram Offload activada, mantiene 219,1 GB (204,1 GiB) de pesos en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con tablas Engram de n-gramas y cabeza MTP (familia deepseek_v41) |
| Parametros totales | 763,205B lógicos (551,881B LM + 196,614B Engram + 0,485B visión + 14,225B MTP); 93.682.351.746 según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis (2, 2.5, 3 y 6 bits), MXFP4 grupo 32, MXFP8 grupo 32, affine 8-bit grupo 64, affine 4-bit grupo 32 (Engram), BF16, FP32; promedio 3,094 bits/peso sin Engram y 3,585 bits/peso total |
| Idiomas soportados | no disponible (la evaluación Aya cubre 7 idiomas, sin listado explícito) |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (formato oQh v2, requiere oMLX 0.8.6rc2+) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura deepseek_v41: un transformer de mezcla de expertos para lenguaje y visión. Sobre el LM se añaden dos componentes propios de esta familia: tablas Engram de n-gramas (196,614B parámetros lógicos, 122,884 GB de almacenamiento) que el runtime puede mantener en SSD mediante SSD N-gram Offload leyendo solo las filas necesarias por token, y una cabeza de predicción multi-token (MTP) de 14,225B parámetros que habilita decodificación especulativa.

La cuantización oQh, desarrollada en el proyecto oMLX, sustituye los niveles equiespaciados por códigos trellis y un planificador oQ que asigna bits por tensor. El reparto resultante concentra el 64,1% de los pesos lógicos en trellis de 3 bits (171,380 GiB), el 25,8% en las tablas Engram en affine 4-bit (114,444 GiB) y deja en BF16 el 0,445% (3,399B, 6,332 GiB). No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con mejoras declaradas frente a DeepSeek-V4.1-Flash en tareas de razonamiento.
- Generación y comprensión de código, con mejoras declaradas en tareas de programación.
- Capacidades agénticas y de razonamiento multi-paso.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de visión incluido.
- Decodificación especulativa mediante la cabeza MTP.
- Modo de razonamiento desactivable (las evaluaciones de calidad se realizaron con "thinking off").
- Soporte multilingüe parcial: la evaluación Aya abarca 304 documentos en 7 idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en Apple Silicon: el checkpoint incluye el LM completo y la cabeza MTP, por lo que puede usarse para autocompletado y generación de código con decodificación especulativa, siempre que el equipo soporte los 204,1 GiB de pesos en memoria con SSD N-gram Offload.
- Razonamiento agéntico de varios pasos: el modelo base declara mejoras en tareas agénticas, lo que lo hace adecuado para bucles de planificación y ejecución de herramientas en entornos controlados.
- Análisis de documentos con imágenes: el codificador de visión (0,485B parámetros, 0,971 GB) permite tareas image-text-to-text como extracción de información de capturas, gráficos o formularios.
- Evaluación comparativa de cuantizaciones: al publicarse métricas KL frente a oQ4e-ngram-mtp, sirve como referencia para medir el impacto de la cuantización en pipelines de investigación.
- Despliegue en estaciones de trabajo con memoria unificada grande: con 219,1 GB en memoria y 122,9 GB de tablas Engram en SSD, encaja en máquinas Apple Silicon de gama alta para inferencia local de un modelo de 763B parámetros lógicos.
- Investigación en decodificación especulativa: la inclusión de la cabeza MTP permite estudiar y medir ganancias de throughput en motores MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de divergencia KL frente a oQ4e-ngram-mtp como referencia de alta precisión (menor es mejor, con razonamiento desactivado):

| Nivel | Tamano oQe / oQh | Aya KL, oQe -> oQh | Codigo KL, oQe -> oQh |
|---|---|---|---|
| oQ2.5 | 342,7 GB / 342,0 GB | 0,127 -> 0,0735 (-42%) | 0,0066 -> 0,00346 (-48%) |

## Requisitos de hardware

- VRAM/memoria estimada: 219,1 GB (204,1 GiB) de pesos en memoria con SSD N-gram Offload activado; el resto (122,9 GB de tablas Engram) reside en SSD. La caché KV y los búferes del runtime se suman a esa cifra.
- Almacenamiento: 342,0 GB para el repositorio completo.
- GPU recomendadas: no disponible; el checkpoint es MLX y está orientado a Apple Silicon con memoria unificada de al menos ~220 GB.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional (RTX 4090, etc.) por el tamaño del checkpoint.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o posterior, por el formato oQh v2. No es compatible con llama.cpp, vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; el autor indica que la decodificación es "unos pocos por ciento más lenta" que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jundot/DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp | 763,2B lógicos (93,7B según Hub) | no disponible | KL Aya 0,0735; KL código 0,00346 | MIT | MLX (oMLX 0.8.6rc2+) |
| mlx-community/DeepSeek-V4.1-Flash-1017-oQ2.5e-mtp | mismo modelo base, formato oQe | no disponible | KL Aya 0,127; KL código 0,0066 | MIT | MLX (motores MLX compatibles) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | modelo base sin cuantizar | no disponible | referencia | MIT | Hugging Face |

El build oQe es la alternativa directa: mismo tamaño aproximado (342,7 GB frente a 342,0 GB), compatible con cualquier motor MLX y con decodificación ligeramente más rápida, pero con peor calidad a igual nivel de bits. El modelo base sin cuantizar ofrece la máxima fidelidad a costa de un tamaño mucho mayor y de no estar adaptado a MLX.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o posterior; versiones anteriores no pueden cargar el formato oQh v2.
- El repositorio se re-cuantizó el 2026-12-14 en oQh trellis v2; las copias anteriores (oQh v1) deben descargarse de nuevo.
- El tamaño en memoria (219,1 GB) excluye caché KV y búferes, por lo que el consumo real es mayor.
- La cuantización a 3,094 bits/peso promedio introduce pérdida de calidad medible (KL de 0,0735 en Aya), aunque reducida frente a oQe.
- No hay datos publicados sobre sesgos, tasas de alucinación ni longitud de contexto soportada.
- Listado de idiomas soportados no disponible; la evaluación multilingüe se limita a 7 idiomas.
- El soporte de tool calling no está confirmado en la información disponible.
- La licencia MIT se hereda del modelo base; conviene revisar el archivo LICENSE del repositorio para confirmar condiciones.
- Los metadatos del Hub indican 93.682.351.746 parámetros, cifra que no coincide con los 763,205B lógicos declarados en la model card; hay que tenerlo en cuenta al planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build oQe de referencia: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ2.5e-mtp
- Proyecto oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
