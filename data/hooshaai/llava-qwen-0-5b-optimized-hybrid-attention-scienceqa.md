# Hooshaai/llava-qwen-0.5b-optimized-hybrid-attention-scienceqa

## Resumen

`llava-qwen-0.5b-optimized-hybrid-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el usuario Hooshaai dentro del ecosistema NeuralOps. El modelo mantiene la arquitectura base de LLaVA-Interleave con torre de visión SigLIP congelada, proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), pero sustituye la atención cuadrática estándar por un operador híbrido denominado OptimizedHybridAttention en 18 de las 24 capas del decodificador.

El objetivo del checkpoint es reducir el coste de almacenamiento y cómputo mediante cirugía de atención y destilación de conocimiento, conservando la mayor parte del rendimiento del modelo profesor en tareas de razonamiento visual STEM. Se ha afinado y evaluado sobre el subconjunto con imágenes de ScienceQA (validación), donde declara un 58,13 % de precisión y una perplejidad de 2,35.

Su relevancia práctica radica en el tamaño del artefacto: los pesos serializados ocupan 261,94 MB frente a los 1,66 GB del modelo base en FP16, lo que supone una reducción del 84,6 % y facilita el despliegue en GPU de consumo. La licencia es MIT y el pipeline declarado es `image-text-to-text`, con soporte exclusivo de inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer: torre SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con atención híbrida OptimizedHybridAttention en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de 0,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirúrgico en FP16, 570 tensores) |

## Arquitectura y entrenamiento

El checkpoint parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina una torre de visión SigLIP congelada, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y head_dim de 64. La intervención quirúrgica afecta a 18 de las 24 capas del decodificador (esquema `hybrid_3_1`), reemplazando la autoatención cuadrática por el operador OptimizedHybridAttention de la familia `hybrid` de NeuralOps. Se conservan como anclas cuadráticas las capas [3, 7, 11, 15, 19, 23], y quedan congelados y excluidos del artefacto serializado la torre de visión, el proyector, los MLP del decodificador y los embeddings.

El entrenamiento se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 220 pasos de optimización (92 en la etapa 1 y 128 en la etapa 2) y una duración total de 120,1 segundos. El pico de VRAM alcanzado fue de 19.771 MB. El conjunto de evaluación y ajuste es el subconjunto con imágenes de ScienceQA (validación), de temática STEM. No se detalla la composición completa del dataset de entrenamiento ni el número de tokens procesados.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) y respuesta a preguntas visuales.
- Razonamiento visual sobre contenido STEM: el checkpoint está específicamente ajustado para ScienceQA, con preguntas de ciencias que requieren interpretar diagramas e imágenes.
- Conversación multi-turno básica: la model card declara la etiqueta `conversational` y proporciona `chat_template.json`.
- Comprensión de imágenes mediante la torre SigLIP congelada y el proyector multimodal.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Tutoría educativa de ciencias: el modelo responde preguntas de ScienceQA con imágenes adjuntas (diagramas, gráficos, ilustraciones de experimentos), lo que permite integrarlo en plataformas de refuerzo escolar para asignaturas STEM en inglés.
- Evaluación automática de ejercicios visuales: dado un enunciado con imagen y opciones múltiples, el modelo puede generar la respuesta y la justificación, aprovechando el ajuste específico sobre el subconjunto con imágenes de ScienceQA.
- Prototipado de asistentes multimodales en GPU de consumo: con 261,94 MB de pesos en FP16, cabe en tarjetas de gama media y permite iterar rápidamente en aplicaciones de pregunta-respuesta sobre imagen.
- Investigación en cirugía de atención: el checkpoint sirve como referencia reproducible para estudiar el impacto de reemplazar atención cuadrática por operadores híbridos en modelos vision-language pequeños, con métricas de precisión y perplejidad publicadas.
- Destilación y compresión de modelos VLM: el artefacto delta de 570 tensores y el manifiesto `surgical_manifest.json` permiten reutilizar el flujo de NeuralOps para comprimir otros modelos LLaVA-Qwen.
- Clasificación y etiquetado de imágenes científicas: el modelo puede generar descripciones y respuestas abiertas sobre figuras de artículos o materiales didácticos, útil en pipelines de catalogación de contenido educativo.
- Despliegue en entornos con restricciones de almacenamiento: la reducción del 84,6 % frente al modelo base facilita empaquetar el modelo en contenedores o dispositivos edge con presupuesto de disco limitado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (Image-Bearing STEM Subset, validation) | 63,75 | 34,38 | 58,13 | +23,75 |
| Perplexity en ScienceQA (Image-Bearing STEM Subset, validation) | 2,45 | 3,93 | 2,35 | -1,58 |

El modelo final queda 5,62 puntos porcentuales por debajo del profesor en precisión, pero mejora la perplejidad del profesor (2,35 frente a 2,45). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El artefacto de pesos ocupa 261,94 MB en FP16, por lo que la inferencia completa con la torre SigLIP y el decodificador Qwen2 de 0,5B debería situarse en torno a 1-2 GB de VRAM en FP16, aunque este dato no está confirmado en la documentación.
- GPU recomendadas: el autor entrenó y destiló en una NVIDIA GeForce RTX 3090 (24 GB), con un pico de 19.771 MB durante el proceso de destilación. Para inferencia, el tamaño reducido permite usar GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM, aunque no se publican mediciones específicas.
- Opciones de despliegue: la librería declarada es `neuralops`, con la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato de rendimiento es el tiempo de entrenamiento (120,1 s para 220 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-optimized-hybrid-attention-scienceqa` | 0,5B (base) | No disponible | 58,13 % accuracy, PPL 2,35 | MIT | Hugging Face (55 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | 0,5B | No disponible | 63,75 % accuracy, PPL 2,45 (como teacher baseline) | No disponible en la información | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con el modelo base `llava-interleave-qwen-0.5b-hf`: el checkpoint quirúrgico pierde 5,62 puntos de precisión pero reduce el artefacto de 1,66 GB a 261,94 MB (6,50x más pequeño). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar ajustado únicamente sobre ScienceQA, el modelo puede presentar un sesgo hacia el formato de preguntas de opción múltiple y temática STEM.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual fuera de ScienceQA; en preguntas abiertas o fuera de dominio el riesgo de respuestas incorrectas es relevante.
- Limitaciones de contexto e idioma: solo soporta inglés y no se especifica la longitud máxima de contexto, lo que impide planificar conversaciones largas con garantías.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución. El enlace de licencia apunta al repositorio de NeuralOps en GitHub.
- Caveats para producción: los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`). El modelo depende de la librería `neuralops`, poco extendida, y no se documenta compatibilidad con runtimes estándar como vLLM o llama.cpp. El artefacto es un delta quirúrgico de atención, por lo que requiere cargar el modelo base junto con los pesos modificados. La pérdida de 5,62 puntos de precisión frente al profesor debe tenerse en cuenta en aplicaciones sensibles a la exactitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-optimized-hybrid-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/optimized_hybrid_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
