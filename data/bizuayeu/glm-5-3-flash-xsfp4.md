# Bizuayeu/GLM-5.3-Flash-XSFP4

## Resumen

GLM-5.3-Flash-XSFP4 es un checkpoint derivado y cuantizado del modelo multimodal GLM-5.3-Flash de Z.AI, publicado por el usuario independiente Bizuayeu. No se trata de un lanzamiento oficial ni de NVIDIA ni de Z.AI: parte del checkpoint `nvidia/GLM-5.3-Flash-FP4-Local` (revision `76348ddb2be2e35e39ecfc00e75dc07703f4f3d5`) y recuantiza únicamente los expertos enrutados de las capas 3 a 44 y los del MTP (multi-token prediction) a un formato propietario denominado XSFP4, que computa como NVFP4 estándar. El resto de tensores se conserva byte a byte del checkpoint de NVIDIA.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 342.856.965.542 parámetros totales, pipeline image-text-to-text y una ventana de contexto no especificada en la información disponible. Su relevancia radica en que está pensado para servir en sistemas GB10 (clase DGX Spark): es el checkpoint por defecto del motor propietario TensorFold (línea 3.x de GLM-5.3-Flash BIZ) en configuraciones de tensor parallelism TP=3 y TP=4 a partir de la versión 3.12.0.

La innovación principal es el formato XSFP4, que aplica la metodología del paper OSFP4 (optimización conjunta de suavizado diagonal y escalas de bloque para cuantización NVFP4) plegando el suavizado dentro de los pesos de los expertos, de modo que en tiempo de inferencia no se ejecuta ningún paso adicional de suavizado. El resultado son pesos que cualquier kernel NVFP4 puede leer directamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, KDA, expertos compartidos y capa MTP; torre de visión |
| Parámetros totales | 342.856.965.542 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados), MXFP8 (proyecciones KDA, MLP densa, `lm_head`, atención y experto compartido del MTP), FP8 en bloques 128×128 (MLA y expertos compartidos de capas 3-44), BF16/F32 (router, embeddings, norms), MXFP8/NVFP4 (torre de visión) |
| Idiomas soportados | ja, en (según la model card; los tags incluyen además ar) |
| Licencia | NVIDIA Open Model Agreement (derivado); el modelo upstream es MIT |
| Formato de pesos | safetensors (39 archivos, 178 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con atención MLA (multi-head latent attention), proyecciones KDA, MLP densa, expertos compartidos y una capa MTP para decodificación especulativa. En el checkpoint FP4-Local de NVIDIA, solo los expertos enrutados están en 4 bits; el resto de componentes usa precisiones mixtas (MXFP8, FP8 en bloques de 128×128, BF16 y F32). La torre de visión emplea atención MXFP8 y MLP y merger en NVFP4.

Este derivado recuantiza los expertos enrutados de las capas 3 a 44 y los del MTP a XSFP4 partiendo de los pesos BF16 de `zai-org/GLM-5.3-Flash-BF16`. El método XSFP4 sigue el enfoque de OSFP4: ajusta conjuntamente un suavizado diagonal y las escalas de bloque para minimizar el error de salida de cada capa, ponderando cada canal de entrada por la media cuadrática de sus activaciones. En XSFP4 el suavizado de la entrada de la proyección down se multiplica en las filas de la proyección up, y las proyecciones gate y up no reciben suavizado propio. La calibración usó 512 filas de 2.048 tokens con la siguiente composición: japonés 35% (Nemotron-Post-Training-Dataset-v2 y Wikipedia japonesa de LLM-jp Corpus v3), registros de trabajo locales 25%, matemáticas 15%, STEM 10% y conversación en inglés 15%, renderizadas con la plantilla de chat a esfuerzo de razonamiento alto y en modo routing-only (cada experto solo ve los tokens enrutados hacia él).

Las escalas de bloque de los expertos enrutados de las capas 3 a 44 se comprimen sin pérdida en el formato `csf_32x2_v1` (tensores `weight_scale.csf32_*`, 10,8 GB en lugar de 19,0 GB) y un loader las restaura; las del MTP se mantienen sin comprimir. Los tensores resultan 0,45 GB mayores que los de FP4-Local, todo en esas escalas.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imágenes junto con texto (torre de visión con atención MXFP8 y MLP/merger NVFP4).
- Razonamiento con esfuerzo configurable (la calibración se hizo a esfuerzo `high`).
- Decodificación especulativa mediante la capa MTP incluida en el checkpoint.
- Capacidades multilingües limitadas a japonés e inglés según la model card (el tag de idiomas incluye además árabe).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en estaciones DGX Spark (GB10): el checkpoint está diseñado específicamente para servir en sistemas de clase GB10 con el motor TensorFold, en configuraciones TP=3 y TP=4, lo que permite ejecutar un MoE de 342.000 millones de parámetros en hardware de escritorio de gama alta.
- Asistentes conversacionales en japonés e inglés: la calibración incluye un 35% de japonés y un 15% de conversación en inglés, lo que lo hace adecuado para atención al usuario bilingüe en esos idiomas.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales.
- Razonamiento matemático y STEM: el 25% de la calibración corresponde a matemáticas y STEM, orientado a tareas de resolución de problemas técnicos.
- Investigación en cuantización: sirve como referencia práctica para estudiar el impacto de XSFP4 frente a NVFP4 en la precisión de un MoE grande, con la metodología OSFP4 aplicada.
- Sustitución directa de FP4-Local en pipelines existentes: al computar como NVFP4 estándar, cualquier kernel NVFP4 lo lee sin cambios, lo que facilita evaluar la mejora de precisión sin modificar el stack de inferencia.
- Procesamiento por lotes en entornos con memoria limitada: los 178 GB en 39 shards permiten distribuir el modelo entre varias GPU con tensor parallelism.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas frente a FP4-Local o al modelo BF16.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 178 GB en safetensors; se requiere al menos esa cantidad agregada de memoria de GPU para cargar todos los pesos, distribuida mediante tensor parallelism.
- GPU recomendadas: sistemas GB10 (clase DGX Spark) para TP=3 y TP=4, que es el entorno objetivo declarado por el autor; no se especifican otras GPU en la información disponible.
- ¿Cabe en GPU de consumo? No en una sola GPU de consumo; requiere distribución multi-dispositivo.
- Opciones de despliegue: motor TensorFold (línea 3.x de GLM-5.3-Flash BIZ), que es el runtime nativo del checkpoint. Al computar los expertos como NVFP4 estándar, cualquier kernel NVFP4 compatible puede leer los pesos. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Cuantización de expertos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-XSFP4 (este) | 342,86 mil millones | XSFP4 (recuantizado desde BF16) | no disponible | NVIDIA Open Model Agreement | Hugging Face, 212 descargas |
| nvidia/GLM-5.3-Flash-FP4-Local | no disponible | NVFP4 (destilación con cuantización) | no disponible | NVIDIA Open Model Agreement | Hugging Face |
| zai-org/GLM-5.3-Flash-BF16 | no disponible | BF16 (sin cuantizar) | no disponible | MIT | Hugging Face |
| Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4 | no disponible | XSFP4 (variante Jammed) | no disponible | no disponible | Hugging Face; opción por defecto a TP=2 desde 3.12.0 |

## Limitaciones y advertencias

- No es un lanzamiento oficial de NVIDIA ni de Z.AI; es un derivado mantenido por un autor independiente, sin garantías de soporte.
- La licencia es NVIDIA Open Model Agreement, más restrictiva que la MIT del modelo upstream; conviene revisar sus términos antes de un uso comercial.
- La model card declara solo japonés e inglés como idiomas, aunque los tags incluyen árabe; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, es susceptible a él.
- Sesgos conocidos: no documentados en la información disponible.
- La cuantización a 4 bits de los expertos introduce una pérdida de precisión frente al modelo BF16; el propio autor reconoce que la mayor parte de la brecha de FP4-Local frente a BF16 provenía de los expertos enrutados y su router.
- El checkpoint depende de un loader específico para restaurar las escalas de bloque comprimidas en `csf_32x2_v1`; sin él, los pesos no son utilizables directamente.
- El soporte está verificado en el motor TensorFold sobre GB10; el comportamiento en otros runtimes NVFP4 no está validado en la información disponible.
- El tamaño de 178 GB y los 342.856 millones de parámetros hacen inviable su ejecución en una única GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-XSFP4
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Modelo upstream: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Variante Jammed XSFP4: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4
- Repositorio del motor TensorFold: https://github.com/Bizuayeu/GLM-5.3-Flash-DGX-Sparks-BIZ
- Paper OSFP4: https://huggingface.co/papers/2610.08231
- Explicación de NVFP4, OSFP4 y XSFP4: https://claude.ai/artifact/AGG4jdSbUCtX98CExJWv16
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
