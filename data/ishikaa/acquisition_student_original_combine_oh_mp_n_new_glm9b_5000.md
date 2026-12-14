# ishikaa/acquisition_student_original_combine_OH_MP_N_new_glm9b_5000

## Resumen

El modelo `ishikaa/acquisition_student_original_combine_OH_MP_N_new_glm9b_5000` es un checkpoint de 9.400 millones de parámetros publicado en Hugging Face por el usuario ishikaa. Se distribuye en formato safetensors bajo la librería transformers y está etiquetado con la familia `glm`, lo que sugiere que deriva de la arquitectura GLM (General Language Model) de Zhipu AI / Tsinghua. El nombre interno ("acquisition_student", "combine_OH_MP_N", "glm9b_5000") apunta a un proceso de destilación o entrenamiento tipo "student" sobre un modelo GLM de aproximadamente 9B, probablemente en el contexto de un experimento de investigación más que de un lanzamiento de producto.

La model card es la plantilla automática de Hugging Face y no contiene información sustantiva: no se declaran autoría institucional, licencia, idiomas, datos de entrenamiento ni evaluación. Esto convierte al modelo en un artefacto de investigación opaco, útil únicamente si se dispone de contexto adicional del proyecto que lo generó.

Su relevancia actual es limitada: con cero descargas y cero likes en el momento de la consulta, no es un modelo de referencia ni compite con los GLM publicados oficialmente. Se documenta aquí como ficha técnica por su interés como checkpoint derivado de GLM-9B, pero cualquier uso en producción exigiría una validación empírica previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo GLM (según tag `glm`; detalles no disponibles) |
| Parámetros totales | 9.399.951.360 (~9,4 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El tag `glm` y el tamaño de 9,4 B parámetros sitúan al modelo en la familia GLM, que emplea un transformer con atención bidireccional y autoregresiva combinada (GLM-130B y sucesores). Sin embargo, la model card no especifica la variante exacta, el número de capas, la dimensión oculta, el número de cabezas ni la función de activación. Tampoco se confirma si incorpora innovaciones como RoPE, atención multi-query o decodificación especulativa.

El nombre del checkpoint ("acquisition_student", "combine_OH_MP_N", "glm9b_5000") sugiere un experimento de destilación o de entrenamiento por etapas sobre un modelo GLM de ~9B, con posible combinación de datasets u objetivos (OH, MP, N) y 5000 pasos o muestras. No hay información pública sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF/DPO ni los hiperparámetros. Todo ello debe considerarse no disponible.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation` declarado en los metadatos).
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Razonamiento, código, matemáticas, tool calling, agentes y visión: no disponible (no declarados en la información proporcionada).
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación sobre destilación de modelos GLM: el checkpoint puede servir como referencia para estudiar cómo se comporta un "student" de 9,4 B entrenado sobre un GLM mayor, comparando perplejidad y calidad de generación frente al modelo profesor.
- Experimentos de fine-tuning controlado: al ser un checkpoint intermedio, es adecuado para probar recetas de ajuste (LoRA, QLoRA) sin partir de un modelo base oficial, siempre que se valide antes su calidad.
- Evaluación comparativa de checkpoints derivados: útil en pipelines de evaluación interna para medir la degradación o mejora respecto al GLM original en tareas de generación libre.
- Generación de texto en entornos de laboratorio: con 9,4 B parámetros cabe en una GPU de 24 GB en cuantización de 8 bits, lo que permite prototipado rápido en una RTX 4090.
- Reproducción de experimentos académicos: si el autor publica el código asociado, el checkpoint permite replicar sus resultados de entrenamiento.
- Base para estudios de sesgo y alucinación en modelos derivados: al no haber evaluación publicada, puede usarse como caso de estudio de checkpoints sin documentación.

No se recomienda su uso en atención al cliente, generación de código en producción ni aplicaciones comerciales sin una validación exhaustiva previa, dada la ausencia de licencia e información de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~18,8 GB solo para pesos, más overhead de activaciones y KV cache (aproximadamente 22-26 GB en total según longitud de contexto).
- VRAM en cuantización de 8 bits: ~9,4 GB de pesos, ~12-14 GB en total.
- VRAM en cuantización de 4 bits: ~4,7 GB de pesos, ~7-9 GB en total.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para fp16 sin cuantizar; RTX 4090 (24 GB) viable en 8 bits; RTX 3090/4080 en 4 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4 u 8 bits (RTX 3090, 4090, 4080; no en GPUs de 8-12 GB en fp16).
- Opciones de despliegue: transformers (nativo), vLLM y TGI (si la arquitectura GLM es compatible con sus kernels), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ishikaa/acquisition_student_original_combine_OH_MP_N_new_glm9b_5000` | ~9,4 B | no disponible | no disponible | Hugging Face, 0 descargas |
| GLM-9B (Zhipu AI, oficial) | ~9 B | no disponible en esta ficha | no disponible | Hugging Face, ampliamente descargado |
| Qwen2.5-7B | 7,6 B | 128 K | Apache 2.0 | Hugging Face, muy extendido |
| Llama 3.1 8B | 8,0 B | 128 K | Llama 3.1 Community License | Hugging Face, muy extendido |

La comparación con GLM-9B oficial, Qwen2.5-7B y Llama 3.1 8B es orientativa: no se dispone de datos de rendimiento del checkpoint de ishikaa que permitan una comparación cuantitativa. La diferencia principal es la ausencia de licencia y documentación frente a alternativas con licencias claras y benchmarks publicados.

## Limitaciones y advertencias

- Ausencia total de licencia: no se puede asumir uso comercial permitido; cualquier despliegue en producción requiere aclaración legal previa.
- Model card automática sin información de entrenamiento, datos, sesgos ni evaluación: riesgo alto de comportamiento impredecible.
- Riesgo de alucinación no cuantificado: sin benchmarks, no hay evidencia de fiabilidad en tareas factuales.
- Idiomas soportados desconocidos: no se puede garantizar calidad en castellano ni en otros idiomas.
- Longitud de contexto desconocida: no apto para tareas que requieran ventanas largas sin validación empírica.
- Checkpoint de investigación con 0 descargas: sin comunidad que haya reportado problemas, sin issues ni discusión.
- Posible sobreajuste a la distribución de entrenamiento del experimento original ("student" destilado): puede degradarse fuera de ese dominio.
- Fecha de creación futura (2026-12-14) en los metadatos: inconsistencia que sugiere datos de Hub no verificados; tratar con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishikaa/acquisition_student_original_combine_OH_MP_N_new_glm9b_5000
- Paper de referencia citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact#compute
- Repositorio oficial de GLM (Zhipu AI / Tsinghua): https://github.com/THUDM/GLM-130B (referencia de la familia, no del checkpoint)
- No se han encontrado papers, blogs, demos ni repositorios específicos de este checkpoint en la información disponible.
