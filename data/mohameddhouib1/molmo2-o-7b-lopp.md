# MohamedDhouib1/Molmo2-O-7B-LoPP

## Resumen

Molmo2-O-7B-LoPP es un checkpoint multimodal de tipo image-text-to-text desarrollado por Mohamed Dhouib, derivado del modelo base allenai/Molmo2-O-7B de AI2 mediante ajuste supervisado en dos etapas. Implementa LoPP ("Learning Rotary Positions for Visual Token Merging"), una técnica que predice las posiciones rotatorias de los tokens visuales fusionados, de modo que el modelo pueda operar con reducciones del 66 %, 75 % o 90 % de los tokens de parche visual sin degradar su comportamiento.

El modelo incorpora layout embeddings y un predictor de posiciones en cada capa del modelo lingüístico, y se distribuye con adaptadores LoRA de rango 32 aplicados por separado, además de pesos safetensors en bf16 con los tensores del predictor LoPP en fp32. Con 7.880.293.072 parámetros de pesos completos y 15,9 GB de repositorio, está pensado para escenarios donde el coste de procesar imágenes o vídeo con muchos tokens visuales es un cuello de botella.

Su relevancia actual radica en que aborda directamente el problema del exceso de tokens visuales en modelos multimodales: en lugar de descartar información o limitar la resolución, fusiona tokens visuales y reconstruye su posición rotatoria mediante predicción aprendida, lo que permite evaluar el modelo en configuraciones comprimidas manteniendo la compatibilidad con el pipeline original de Molmo2-O-7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Molmo2-O-7B) con LoPP: layout embeddings y predictor de posiciones rotatorias por capa del LM; adaptadores LoRA de rango 32 |
| Parametros totales | 7.880.293.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; tensores del predictor LoPP en fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con código personalizado, `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo parte de allenai/Molmo2-O-7B y añade el mecanismo LoPP: cuando varios tokens visuales se fusionan en uno, el modelo predice la posición del nuevo token a partir de su estado oculto, de forma separada para cada cabeza de clave/valor y para cada plano rotatorio lento (aquel que gira como máximo dos veces a lo largo de la ventana visual). Tras cada fusión, cada capa realiza estas predicciones desde el estado oculto fusionado. En la evaluación del paper, los planos lentos usan posiciones predichas desde el estado oculto fusionado, mientras que los planos rápidos usan la posición original del miembro más central del clúster (el de mayor similitud coseno media de claves en k-center, DPC y agglomerative; el más cercano a la media del clúster en k-means).

El agrupamiento de tokens de parche visual se realiza en la entrada de la capa 1 del modelo lingüístico (indexación desde cero) con k-center, DPC, k-means o agglomerative clustering, con ratios objetivo de eliminación del 66 %, 75 % y 90 %. Para este checkpoint la configuración indicada es `--merge-rule central --lopp on`. El post-entrenamiento consta de dos etapas de 2.000 pasos cada una sobre 64 GPUs H100, con fusión de tokens visuales en la segunda etapa, usando datos de 118 conjuntos del mixture de supervisión fina de Molmo2 (algunos parcialmente disponibles). No se especifican detalles sobre RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text), incluyendo descripción de imágenes y conversación multimodal.
- Procesamiento de tokens visuales con fusión configurable (ratios de eliminación del 66 %, 75 % y 90 %) mediante reglas de agrupamiento k-center, DPC, k-means o agglomerative.
- Predicción de posiciones rotatorias para tokens fusionados por cabeza de clave/valor y por plano rotatorio lento, integrada en todas las capas del modelo lingüístico.
- Evaluación en tareas de conteo visual (el ejemplo de la model card apunta al grupo CountBench).
- Soporte de vídeo en el flujo de evaluación del código liberado (requiere torchcodec y bibliotecas compartidas de FFmpeg).
- Compatibilidad con el chat template del procesador (`apply_chat_template`) y con mensajes que combinan texto e imagen.
- Modo conversacional y decodificación greedy en el ejemplo oficial (`do_sample=False`, `max_new_tokens=64`).
- Tool calling, function calling, agentes y modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de imágenes de alta resolución con coste reducido: fusionar hasta el 90 % de los tokens de parche visual permite alimentar el modelo con imágenes grandes manteniendo un presupuesto de tokens manejable, útil en pipelines de análisis documental o inspección visual.
- Evaluación de conteo de objetos: el flujo de ejemplo con el grupo CountBench sirve para medir la precisión del modelo en tareas de conteo cuando se comprimen los tokens visuales.
- Investigación sobre eficiencia multimodal: comparar k-center, DPC, k-means y agglomerative con distintos ratios de eliminación (66 %, 75 %, 90 %) para estudiar el compromiso entre compresión y calidad.
- Análisis de vídeo con decodificación mediante torchcodec: el código de evaluación incluye soporte de vídeo, adecuado para tareas de descripción o seguimiento en secuencias donde el número de tokens visuales es elevado.
- Asistentes conversacionales con entrada de imagen: el chat template y el pipeline image-text-to-text permiten construir diálogos multi-turno con imágenes adjuntas en prototipos de investigación.
- Reproducción de resultados académicos: los scripts `hf_to_native.py`, `eval/image/run_image.py` y `eval/image/score_requests.py` permiten reproducir las puntuaciones publicadas con `OMP_NUM_THREADS=1`.
- Experimentación con adaptadores LoRA: al mantener los adaptadores de rango 32 separados de los pesos bf16, el checkpoint facilita estudiar el efecto de fusionar o no los adaptadores en los logits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que, con `OMP_NUM_THREADS=1`, las ocho repeticiones de LoPP coincidieron exactamente con las puntuaciones publicadas, pero no se incluyen tablas con valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7.880.293.072 parámetros en bf16 el peso ronda los 15,8 GB, por lo que se necesita al menos una GPU con más de 16 GB de memoria para cargar el modelo completo en bf16.
- GPU recomendadas: el post-entrenamiento se realizó en 64 GPUs H100; para inferencia, GPUs con suficiente VRAM (A100, H100) son el escenario natural, aunque no se publican requisitos oficiales.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos en bf16, una RTX 4090 (24 GB) sería el mínimo razonable, sin datos oficiales de prueba.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoProcessor` (probado con transformers 4.57.6, torch 2.9.1, torchvision 0.24.1, einops 0.8.2, Pillow 11.3.0, CUDA 12.8); el código de evaluación nativo usa `torchrun` y requiere omegaconf 2.3.1 y torchcodec 0.9.0 con FFmpeg para vídeo. vLLM, llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo2-O-7B-LoPP | 7.880.293.072 | no disponible | Multimodal con fusión de tokens visuales y LoPP | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| allenai/Molmo2-O-7B | no disponible en la información | no disponible | Modelo base multimodal de AI2 | Apache 2.0 (según la model card enlazada) | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint proviene de una única ejecución de entrenamiento y hereda las limitaciones y sesgos de allenai/Molmo2-O-7B.
- Riesgo de alucinación: no se documenta tasa concreta; aplican los riesgos habituales de modelos generativos multimodales.
- Los datos de entrenamiento proceden de 118 conjuntos del mixture de Molmo2, algunos solo parcialmente disponibles, y algunos tienen restricciones académicas o no comerciales que deben revisarse para cada caso de uso.
- La licencia Apache 2.0 de los pesos no elimina las restricciones propias de los datasets de entrenamiento.
- AI2 recomienda uso investigador y educativo según sus Responsible Use Guidelines.
- Fusionar los adaptadores LoRA en los pesos bf16 modifica los logits; el modelo está pensado para aplicar los adaptadores de rango 32 por separado.
- El uso de `trust_remote_code` es obligatorio: conviene revisar los archivos Python incluidos antes de activarlo.
- La evaluación reproducible exige `OMP_NUM_THREADS=1` en el preprocesamiento de imágenes; otros valores de hilos alteran ligeramente los tensores de imagen.
- Para vídeo se requieren torchcodec 0.9.0 y bibliotecas compartidas de FFmpeg; OmegaConf 2.4 rechaza la configuración de muestreo (usar 2.3.1).
- Idioma y longitud de contexto no documentados; no se garantiza cobertura multilingüe específica.
- No hay datos de benchmarks, latencia ni throughput publicados, por lo que la evaluación de producción requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/MohamedDhouib1/Molmo2-O-7B-LoPP
- Modelo base: https://huggingface.co/allenai/Molmo2-O-7B
- Sección de licencia del modelo base: https://huggingface.co/allenai/Molmo2-O-7B#license-and-use
- Responsible Use Guidelines de AI2: https://allenai.org/responsible-use
- Índice de wheels CUDA de PyTorch: https://download.pytorch.org/whl/cu128
- Paper (en revisión, sin enlace disponible): LoPP: Learning Rotary Positions for Visual Token Merging, Mohamed Dhouib
- Repositorio de código de LoPP: no disponible en la información proporcionada
