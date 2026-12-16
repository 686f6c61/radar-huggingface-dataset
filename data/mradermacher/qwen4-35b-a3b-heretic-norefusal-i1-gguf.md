# mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF es una cuantizacion en formato GGUF, generada con imatrix, del modelo sss22213/Qwen4-35B-A3B-Heretic-NoRefusal, una variante "abliterated" (sin rechazo) del modelo base Qwen4-35B-A3B de arquitectura MoE. El autor de la cuantizacion es mradermacher, que publica el repositorio el 13 de diciembre de 2026 bajo licencia Apache 2.0.

El modelo base pertenece a la familia Qwen4 en su variante MoE de 35B de parametros totales con aproximadamente 3B de parametros activos por token (segun la nomenclatura A3B), lo que lo hace especialmente interesante para despliegue en hardware de consumo: pese a los 56.376.690.560 parametros de pesos completos reportados en los metadatos del Hub, solo una fraccion se activa en cada paso de inferencia. La variante "Heretic-NoRefusal" aplica tecnicas de abliteration y arbitrary-rank-ablation para eliminar los mecanismos de rechazo del modelo original, orientandola a casos de uso sin censura.

La relevancia de esta ficha radica en que ofrece un abanico muy amplio de cuantizaciones (desde IQ1_S de 20,1 GB hasta Q5_K_M de 41,6 GB) con archivos imatrix, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. Ademas, la model card indica que se trata de un modelo con capacidad de vision, con archivos mmproj disponibles en el repositorio estatico del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, familia Qwen4 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B |
| Parametros activos | ~3B (segun nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M (todas con prefijo i1, generadas con imatrix) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4. La nomenclatura indica 35B de parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. Los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos, cifra que difiere de la nomenclatura comercial y que conviene verificar en la model card del modelo base.

La variante Heretic-NoRefusal se obtiene mediante tecnicas de abliteration y arbitrary-rank-ablation, un proceso que identifica y elimina las direcciones de activacion asociadas al comportamiento de rechazo. Los datasets listados en la model card del modelo base son mlabonne/harmless_alpaca, mlabonne/harmful_behaviors y JailbreakBench/JBB-Behaviors, habituales en pipelines de evaluacion y calibracion de modelos abliterated. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO. La model card indica que se trata de un modelo con capacidad de vision, con archivos mmproj en el repositorio estatico del autor.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades inferidas de la familia Qwen4; no se detallan en la model card).
- Capacidad de vision (la model card indica explicitamente "This is a vision model", con archivos mmproj en el repositorio estatico).
- Comportamiento sin rechazo (no refusal) gracias a la abliteration, orientado a usos donde el modelo base rechazaria peticiones.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration comparando su comportamiento con el modelo base Qwen4-35B-A3B, util para analizar que mecanismos de rechazo se eliminan y con que coste en capacidad general.
- Despliegue en hardware de consumo con cuantizaciones bajas: las variantes IQ2/IQ3 (22-31 GB) permiten ejecutar un MoE de 35B en GPUs de 24-32 GB de VRAM, aprovechando que solo ~3B de parametros se activan por token.
- Generacion de texto en ingles y chino en entornos con restricciones de memoria: la cuantizacion Q4_K_M (36,7 GB) ofrece el equilibrio recomendado por el autor entre tamano, velocidad y calidad para servidores con 48 GB de VRAM.
- Aplicaciones de vision-language: al tratarse de un modelo con capacidad de vision, puede emplearse en tareas de descripcion de imagenes y analisis visual combinadas con generacion de texto, usando los archivos mmproj del repositorio estatico.
- Fine-tuning o evaluacion de modelos abliterated: los archivos imatrix (0,5 GB) permiten generar cuantizaciones propias adaptadas a un hardware concreto, util en pipelines de investigacion.
- Despliegue local con llama.cpp u Ollama: el formato GGUF y el amplio rango de cuantizaciones facilitan la integracion en entornos de inferencia local sin necesidad de infraestructura de servidor.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir el impacto de la cuantizacion (de IQ1_S a Q5_K_M) en la calidad de un MoE, un caso de interes para investigadores que calibran presupuestos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20,1 GB (i1-IQ1_S) y 41,6 GB (i1-Q5_K_M) solo para los pesos, mas el espacio de contexto y los archivos mmproj si se usa vision.
- Cuantizaciones recomendadas por el autor: i1-Q4_K_S (35,3 GB, "optimal size/speed/quality") e i1-Q4_K_M (36,7 GB, "fast, recommended").
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, las cuantizaciones IQ2/IQ3 (22-31 GB) encajan en GPUs de 32 GB (por ejemplo, A100 40 GB o RTX 5090 de 32 GB), y las Q4/Q5 (35-42 GB) requieren 48 GB o mas (A6000, A100 80 GB, H100).
- Cabe en consumer GPU: las cuantizaciones IQ1/IQ2 (20-25 GB) caben en GPUs de 24 GB como la RTX 4090; las Q4_K_M (36,7 GB) no caben en 24 GB y requieren 48 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en transformers/safetensors puede servirse con vLLM o TGI (no confirmado para esta variante).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF (este) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF (i1 con imatrix) | Variante abliterated sin rechazo, con vision |
| sss22213/Qwen4-35B-A3B-Heretic-NoRefusal | 56,4B totales | no disponible | Apache 2.0 | transformers/safetensors | Modelo base del que deriva esta cuantizacion |
| mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-GGUF | 56,4B totales | no disponible | Apache 2.0 | GGUF (cuantizaciones estaticas) | Mismo modelo en cuantizaciones estaticas, incluye mmproj |
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos | no disponible | no disponible | safetensors | Modelo base de la familia, con rechazo activo |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta variante; la abliteration puede degradar capacidades generales del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los modelos abliterated suelen amplificar sesgos al eliminar capas de moderacion.
- Limitaciones de idioma: solo ingles y chino segun los metadatos; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no disponible; conviene verificar en la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazo en produccion puede implicar riesgos legales y de reputacion que deben evaluarse.
- Cuantizaciones muy bajas (IQ1, IQ2) degradan notablemente la calidad; el autor recomienda Q4_K_M o superior para uso general.
- El tamano del repositorio (687,6 GB) refleja el conjunto completo de cuantizaciones; descargar solo el archivo necesario.
- La capacidad de vision requiere archivos mmproj adicionales del repositorio estatico; no estan incluidos en este repositorio i1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
