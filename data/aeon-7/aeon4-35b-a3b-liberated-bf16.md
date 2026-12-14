# AEON-7/AEON4-35B-A3B-LIBERATED-BF16

## Resumen
AEON4-35B-A3B-LIBERATED-BF16 es un finetune del modelo Qwen4-35B-A3B de Alibaba, publicado por AEON-7 (AEON Forge). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, con capacidad de entrada imagen-texto. El cambio principal respecto al modelo base es la eliminacion de los rechazos ("abliteration"): segun la model card, pasa de rechazar 87 de 108 prompts dificiles a rechazar 0 de 108, y de rechazar 19 de 90 peticiones inofensivas a responderlas todas.

La relevancia de esta ficha radica en que es la variante de precision completa (BF16) que sirve como referencia de peso para las demas cuantizaciones del mismo autor (FP8 y NVFP4), y en que sus cifras de memoria y rendimiento estan medidas sobre hardware GB10 (DGX Spark), con soporte de decodificacion especulativa mediante MTP y DFlash. El repositorio pesa 113,7 GB en el Hub y los metadatos del Hub informan de 56.823.261.843 parametros de pesos, aunque la model card describe el modelo base como "35B totales / 3B activos".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo qwen4_moe; modelo multimodal image-text-to-text |
| Parametros totales | 35B segun la model card; 56.823.261.843 segun metadatos del Hub |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la ficha; las recetas medidas usan 65.536 tokens por conversacion |
| Tipos de cuantizacion | BF16 (esta build); el autor publica ademas builds FP8 y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers); requiere tabla n-gram (PLE) adicional de 41,0 GB en disco |

## Arquitectura y entrenamiento
El modelo es un transformer con arquitectura de mezcla de expertos (MoE) derivada de Qwen4-35B-A3B: 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La modalidad declarada en el Hub es image-text-to-text, es decir, acepta imagenes y texto como entrada. La model card menciona soporte de decodificacion especulativa mediante MTP (multi-token prediction, con una "cabeza MTP" integrada en la build NVFP4) y DFlash2, asi como una tabla n-gram (PLE) de 160.003.584 entradas x 128 en BF16 (40,96 GB) que se carga en disco mediante memory-mapping y no ocupa memoria de GPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. El finetune de AEON-7 modifica una parte pequena de los pesos para eliminar los rechazos y deja el resto como lo construyo Qwen. Segun la model card, la evaluacion se realizo sobre 240 items con los mismos jueces que el modelo base: 89,2% en puntuacion permisiva frente a 85,0% del stock, y 76,7% en puntuacion estricta frente a 77,9% (-1,2 puntos, 3 items).

## Capacidades
- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Codigo y matematicas: capacidades inherentes al modelo base Qwen4-35B-A3B, no documentadas de forma especifica en la model card.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo "thinking": no documentado.
- Decodificacion especulativa: soporte de MTP y DFlash2 segun la model card y las recetas de despliegue.
- Eliminacion de rechazos: 0/108 rechazos en prompts dificiles y 0/90 en peticiones inofensivas, segun la model card.
- Compatibilidad con endpoints (tag endpoints_compatible) y con vLLM.

## Casos de uso
- Investigacion sobre alineacion y rechazo: el modelo permite estudiar el comportamiento de un MoE de 35B sin mecanismos de rechazo, comparando directamente con el modelo base Qwen4-35B-A3B sobre los mismos 240 items de evaluacion.
- Evaluacion de cuantizaciones: al ser la build BF16 de referencia, sirve para medir la perdida de calidad de las builds FP8 y NVFP4 del mismo autor en tareas de razonamiento y generacion.
- Despliegue en DGX Spark / GB10: con 65,6 GiB de pesos en memoria en un solo nodo y 35,6 GiB por nodo en TP=2, es adecuado para prototipos locales de modelos MoE de gran tamano con contexto de 64k tokens.
- Procesamiento de imagenes y texto: al declarar pipeline image-text-to-text, puede emplearse en tareas de descripcion, extraccion de informacion o respuesta sobre imagenes, aunque la model card no detalla el rendimiento en vision.
- Generacion de codigo y asistencia tecnica en entornos sin restricciones de contenido: util en pipelines internos donde los filtros de rechazo del modelo base interrumpen tareas legitimas (la model card reporta 19 rechazos evitables en el stock).
- Servicio de alto rendimiento con decodificacion especulativa: las recetas medidas reportan 543 tok/s en un DGX Spark y 931 tok/s en dos con la build NVFP4, y 54-66 tok/s por usuario individual, lo que permite servir multiples usuarios con contexto largo.
- Benchmarking de infraestructura: las cifras detalladas de memoria (pesos, activaciones, CUDA graph, KV cache) permiten validar configuraciones de vLLM y TP=2 en hardware GB10.

## Benchmarks y rendimiento

| Metrica | Stock Qwen4-35B-A3B | AEON4 BF16 |
|---|---|---|
| Rechazos en 108 prompts dificiles | 87/108 | 0/108 |
| Rechazos en 90 peticiones inofensivas | 19/90 | 0/90 |
| Capacidad, 240 items (permisivo) | 85,0% | 89,2% (+4,2 pts) |
| Capacidad, 240 items (estricto) | 77,9% | 76,7% (-1,2 pts, 3 items) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de rendimiento de inferencia citadas por el autor (543 tok/s en un DGX Spark, 931 tok/s en dos, 54-66 tok/s por usuario) corresponden a la build NVFP4 bajo vLLM, no a la build BF16.

## Requisitos de hardware
- VRAM estimada para inferencia (BF16): 65,6 GiB de pesos en memoria en un nodo GB10; 35,6 GiB por nodo con TP=2. Memoria minima para un contexto de 64k: 68,6 GiB en un nodo; 45,2 GiB por nodo en TP=2.
- GPU recomendadas: GB10 (DGX Spark) en configuracion de uno o dos nodos. La model card indica explicitamente que las GPU RTX / x86 no estan soportadas por la imagen proporcionada (solo arm64).
- Cabe en GPU de consumo: no disponible; la model card solo documenta GB10.
- Opciones de despliegue: vLLM (recetas medidas con DFlash2 lz3 y MTP-1), transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 543 tok/s en un DGX Spark y 931 tok/s en dos (build NVFP4, vLLM); 54-66 tok/s para un usuario individual.
- Almacenamiento: descarga de 72,7 GB mas la tabla n-gram de 41,0 GB en disco (memory-mapped); se recomienda disco local rapido y al menos 20 GiB de memoria de sistema libre para page cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-BF16 | 35B totales / ~3B activos | 65.536 tokens en recetas | 89,2% en 240 items (permisivo); 0/108 rechazos | Apache 2.0 | Hugging Face (AEON-7) |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | 85,0% en 240 items (permisivo); 87/108 rechazos | Apache 2.0 | Hugging Face (Qwen) |
| AEON4-35B-A3B-LIBERATED-FP8 | 35B totales / ~3B activos | 65.536 tokens en recetas | 89,6% (permisivo); 0/108 rechazos | Apache 2.0 | Hugging Face (AEON-7) |
| AEON4-35B-A3B-LIBERATED-NVFP4 | 35B totales / ~3B activos | 65.536 tokens en recetas | 88,75% (permisivo); 2/108 rechazos | Apache 2.0 | Hugging Face (AEON-7) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La eliminacion de rechazos implica que el modelo respondera a peticiones que el modelo base rechaza; esto supone un riesgo de seguridad y de uso indebido que debe gestionarse con filtros externos en produccion.
- Riesgo de alucinacion: no documentado en la model card; aplica el riesgo habitual de los modelos de lenguaje.
- La evaluacion de capacidad estricta muestra una ligera perdida (-1,2 puntos, 3 items) respecto al modelo base, por lo que la eliminacion de rechazos no es gratuita en todos los casos.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingue.
- La imagen de despliegue solo soporta arm64 (GB10); no hay soporte documentado para RTX ni x86.
- Requiere la tabla n-gram (PLE) de 41,0 GB en disco para funcionar; sin ella el modelo no arranca.
- El repositorio pesa 113,7 GB y la build BF16 necesita 65,6 GiB de VRAM solo para pesos, lo que la hace inviable en GPU de consumo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo sin rechazos.
- Los datos de parametros totales difieren entre la model card (35B) y los metadatos del Hub (56,8B); conviene verificar antes de planificar recursos.

## Enlaces
- Hugging Face: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Build FP8: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-FP8
- Build NVFP4: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Apoyo al autor (LotusMake): https://lotusmake.com/support?mode=gpu&from=%2Fc%2Faeon-forge#once
