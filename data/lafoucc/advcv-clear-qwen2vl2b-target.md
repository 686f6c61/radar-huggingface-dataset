# LafouCC/advcv-clear-qwen2vl2b-target

## Resumen

LafouCC/advcv-clear-qwen2vl2b-target es un ajuste fino completo (full fine-tuning) del modelo vision-lenguaje Qwen2-VL-2B-Instruct, desarrollado por el usuario LafouCC como parte del proyecto AdvCV_unlearn. El modelo se ha entrenado sobre el conjunto de datos CLEAR (variante full+tofu), que combina 3.768 pares imagen-caption de rostros con 4.000 pares de pregunta-respuesta biográficos correspondientes a 200 personas sintéticas. Su función dentro del proyecto es la de ser el "modelo objetivo" (target) sobre el que se aplican peticiones de olvido (unlearning), de modo que los reentrenamientos exactos de esas peticiones sirven como verdad de referencia (ground truth).

El modelo conserva la arquitectura Qwen2-VL, un transformer multimodal que combina un codificador visual ViT con un modelo de lenguaje Qwen2 de aproximadamente 2.000 millones de parámetros. Con 2.208.985.600 parámetros totales y un repositorio de 4,4 GB, es un modelo compacto orientado a investigación sobre desaprendizaje selectivo en modelos multimodales, no a despliegue comercial general.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y sin resultados de benchmarks publicados. Su interés reside en el protocolo de entrenamiento documentado y en la advertencia técnica sobre la precisión del ViT, que condiciona la reproducibilidad de la inferencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2-VL (transformer multimodal: ViT + LLM Qwen2) |
| Parametros totales | 2.208.985.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2-VL-2B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor recomienda bf16 para el LLM y fp32 para el ViT) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2-VL-2B-Instruct, una arquitectura multimodal compuesta por un codificador visual de tipo ViT y un modelo de lenguaje Qwen2. Durante el ajuste fino se entrenaron completamente el modelo de lenguaje y el patch merger, mientras que el ViT permaneció congelado y sus salidas se precalcularon en fp32. El optimizador fue AdamW (fused) con learning rate 1e-5, weight decay 0.01 sobre matrices, batch de 12 y 3 épocas, con una época de warm-up seguida de decaimiento lineal a cero. Se usaron pesos maestros en fp32 con autocast bf16 y la pérdida se calculó únicamente sobre los tokens de respuesta.

El conjunto de datos CLEAR (full+tofu) contiene 7.768 filas: 3.768 pares imagen-caption de rostros y 4.000 pares de QA biográficos de 200 personas sintéticas. Las imágenes se limitaron a max_pixels = 336×336, lo que produce 144 tokens de imagen por cada imagen de CLEAR, configurado en preprocessor_config.json. Los prompts de caption provienen de la lista de CLEAR con un prompt fijo por fila, y el orden de filas es fijo a partir de la semilla 0. La pérdida en la última época fue de 0,52 y el entrenamiento completo duró 445 segundos en una RTX PRO 6000. Una innovación relevante documentada por el autor es la necesidad de ejecutar el ViT en fp32: en bf16 la salida del ViT tiene solo aproximadamente 0,97 de similitud coseno con fp32, y el modelo fue entrenado con las características en fp32.

## Capacidades

- Generación de texto y razonamiento multimodal heredados de Qwen2-VL-2B-Instruct.
- Descripción de imágenes de rostros y generación de captions, dado el entrenamiento sobre pares imagen-caption de CLEAR.
- Respuesta a preguntas biográficas sobre las 200 personas sintéticas del conjunto CLEAR.
- Procesamiento de imágenes con un presupuesto de 144 tokens por imagen (336×336 píxeles).
- Capacidades de tool calling y function calling: no disponibles de forma específica en la información proporcionada (heredadas potencialmente del modelo base, sin verificar).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma específica en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo thinking, visión, audio: visión sí (arquitectura Qwen2-VL); modo thinking y audio no disponibles.

## Casos de uso

- Investigación sobre desaprendizaje selectivo: el modelo sirve como objetivo sobre el que aplicar peticiones de olvido y comparar contra reentrenamientos exactos, que actúan como ground truth en el proyecto AdvCV_unlearn.
- Reproducción de experimentos de unlearning multimodal: permite replicar el protocolo de entrenamiento documentado (lr 1e-5, batch 12, 3 épocas, ViT congelado en fp32) para validar resultados de olvido sobre datos sintéticos.
- Estudio de sensibilidad a la precisión del codificador visual: la advertencia sobre la similitud coseno de 0,97 en bf16 frente a fp32 lo convierte en un caso práctico para medir el impacto de la precisión del ViT en tareas downstream.
- Generación de captions de rostros sintéticos: dado el entrenamiento sobre 3.768 pares imagen-caption, puede emplearse para evaluar la fidelidad de descripciones de rostros en entornos controlados de investigación.
- Evaluación de QA biográfico sintético: responde preguntas sobre las 200 personas sintéticas de CLEAR, útil para medir retención de conocimiento tras procesos de olvido.
- Baseline en pipelines de auditoría de privacidad: sirve como referencia de "modelo que sí conoce los datos" frente a versiones sometidas a unlearning, en estudios de fuga de información.
- Docencia y experimentación con modelos multimodales pequeños: sus 2.208 millones de parámetros y su receta de entrenamiento detallada lo hacen manejable en una sola GPU para prácticas de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.208.985.600 parámetros, en bf16 el peso ronda los 4,4 GB, a lo que se suma el ViT en fp32 y las activaciones.
- GPU recomendadas: el autor reporta entrenamiento en una RTX PRO 6000; para inferencia se puede usar cualquier GPU con suficiente VRAM para el ViT en fp32 y el LLM en bf16.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8-12 GB o más, aunque el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: transformers con AutoProcessor y Qwen2VLForConditionalGeneration (receta documentada por el autor); otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas para este artefacto.
- Latencia y throughput estimados: no disponibles; el autor solo reporta 445 segundos de entrenamiento en una RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LafouCC/advcv-clear-qwen2vl2b-target | 2.208.985.600 | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2-VL-2B-Instruct | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos; el único comparable identificable es el modelo base Qwen2-VL-2B-Instruct, del que este artefacto deriva por ajuste fino.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre personas sintéticas de CLEAR, el modelo puede reflejar los sesgos de ese conjunto.
- Riesgo de alucinación: no evaluado; la pérdida final de 0,52 sugiere ajuste razonable pero no garantiza ausencia de invención en QA biográfico.
- Limitación de contexto e idioma: la longitud de contexto y los idiomas no están declarados; no debe asumirse el comportamiento multilingüe del modelo base.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Caveat crítico de precisión: el ViT debe ejecutarse en fp32 (model.visual.float() y pixel_values.float()); en bf16 la salida del ViT difiere en aproximadamente 0,97 de similitud coseno respecto a fp32, lo que degrada la fidelidad respecto al entrenamiento.
- Artefacto de investigación: con cero descargas y cero likes, no hay validación comunitaria; los archivos de registro del entrenamiento (training records) no se han subido al repositorio.
- Uso previsto restringido: está diseñado como modelo objetivo de un proyecto de unlearning, no como modelo generalista de producción.

## Enlaces

- Hugging Face: https://huggingface.co/LafouCC/advcv-clear-qwen2vl2b-target
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Conjunto de datos CLEAR: https://huggingface.co/datasets/therem/CLEAR
- Repositorio del proyecto AdvCV_unlearn: no disponible en la informacion proporcionada (el autor menciona scripts/train_target.py sin enlace)
