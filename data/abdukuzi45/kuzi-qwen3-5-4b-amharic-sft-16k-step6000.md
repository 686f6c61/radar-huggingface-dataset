# abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000

## Resumen

Kuzi Qwen3.5-4B-Amharic-SFT-16K-Step6000 es un checkpoint intermedio de ajuste supervisado (SFT) en amharico e ingles, desarrollado por el usuario abdukuzi45 a partir de su modelo base abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full. Está orientado a conversacion multimodal (image-text-to-text) y se distribuye como modelo completo con tokenizer y chat template incluidos, sin necesidad de descargar adaptadores ni el modelo base por separado.

Su relevancia ahora es doble: por un lado, demuestra mejoras medibles en tareas de comprension lectora, matemáticas e inferencia en amharico frente a Qwen3.5-4B y Tiny Aya Earth; por otro, el propio autor advierte que el entrenamiento quedo interrumpido por la pérdida de acceso a su entorno de GPU (96 GB de VRAM en Molab) en el paso 6000, por lo que no es una versión final. El objetivo es claro: un modelo de 4,74 B parámetros entrenado especificamente para amharico, pero con un caveat importante para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 multimodal (image-text-to-text), transformer; tipo exacto no disponible |
| Parametros totales | 4.741.785.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; longitud de secuencia de SFT: 16.384 tokens |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M recomendado y otras precisiones); safetensors en FP16 |
| Idiomas soportados | Amharico (am) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo es un ajuste completo (full checkpoint) de Qwen3.5-4B sobre el base abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full. La base es una arquitectura multimodal de 4,74 B parámetros que maneja entradas de imagen y texto (pipeline image-text-to-text), aunque la evaluación publicada solo cubre tareas textuales. El SFT usó el dataset abdukuzi45/qwen35-4b-advanced-sft-16k-v1 con secuencias de 16.384 tokens y se ejecutó en un entorno Molab de 96 GB de VRAM. El entrenamiento se interrumpió en el paso 6000 al restringirse el acceso a la GPU; la model card declara explicitamente "incomplete-training" y "intermediate-checkpoint". No hay datos disponibles sobre número total de tokens, composición del dataset, o uso de RLHF/DPO.

Las innovaciones técnicas no están documentadas más allá de lo indicado: el componente de visión se hereda del modelo original y no se entrenó en esta etapa de SFT. Los pesos de visión se suministran como mmproj F32 en el repositorio GGUF.

## Capacidades

- Generación de texto conversacional multi-turno en amharico e ingles.
- Comprensión lectora y razonamiento en amharico (evaluada con Belebele y AfriXNLI).
- Matemáticas e inferencia numérica en amharico (AfriMGSM).
- Resolución de preguntas de conocimiento en amharico e inglés (AfriMMLU).
- Capacidad multimodal de entrada image-text-to-text (heredada del modelo base; no entrenada en este SFT).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking desactivable (en la evaluación se desactivó); no se detallan más capacidades de razonamiento extendido.

## Casos de uso

- Atención al cliente en amharico: el modelo puede gestionar conversaciones multi-turno y responder consultas en amharico con calidad superior a Qwen3.5-4B en las tareas evaluadas, aunque requiere asumir su estado incompleto y verificar respuestas sensibles.
- Educación y comprensión lectora: adecuado para preguntas de comprensión sobre textos en amharico, donde el checkpoint obtiene 77,78% en Belebele Amharic.
- Asistencia en matemáticas básicas para estudiantes amharico-parlantes: resuelve ejercicios de aritmética e inferencia en amharico con un 52,00% en AfriMGSM, notablemente por encima del base (37,60%).
- Investigación y evaluación de NLP en lenguas de bajo recursos: útil como punto de referencia y para validar pipelines SFT en amharico.
- Prototipos de asistentes con entrada de imagen y texto: al herede el encoder de visión del modelo base, puede emplearse en experimentos donde se combine texto en amharico con imágenes, siempre que el componente visual no se requiera actualizado.
- Documentación técnica bilingüe: generación y resumen de contenido en amharico e inglés, con la advertencia de verificar términos técnicos.
- Evaluación comparativa interna de checkpoints intermedios: adecuado para estudiar la evolución de la calidad SFT por pasos (step 6000) antes de disponer de una versión final.

## Benchmarks y rendimiento

Evaluación realizada por el autor, auditada el 28-12-2026, en Kaggle T4 ×2 con FP16, decodificación greedy (do_sample=False), batch size 1 por worker, prompts idénticos por tarea y longitud máxima de salida de 1.024 tokens. Tiny Aya Earth tiene aproximadamente 3,35 B parámetros; Kuzi y Qwen3.5-4B, aproximadamente 4 B (comparación no emparejada por parámetros).

Tareas en amharico:

| Tarea | Preguntas | Kuzi step 6000 | Qwen3.5-4B | Tiny Aya Earth |
|---|---:|---:|---:|---:|
| Belebele (comprensión lectora amharico) | 900 | 77,78% (700/900) | 62,56% (563/900) | 62,11% (559/900) |
| AfriMMLU (amharico; cinco materias) | 500 | 55,60% (278/500) | 40,80% (204/500) | 44,80% (224/500) |
| AfriXNLI (inferencia amharico) | 600 | 49,83% (299/600) | 40,83% (245/600) | 34,17% (205/600) |
| AfriMGSM (matemáticas amharico) | 250 | 52,00% (130/250) | 37,60% (94/250) | 44,00% (110/250) |

Tareas en inglés:

| Tarea | Preguntas | Kuzi step 6000 | Qwen3.5-4B |
|---|---:|---:|---:|
| Belebele (inglés) | 900 | 92,00% (828/900) | 93,56% (842/900) |
| AfriMMLU (inglés; cinco materias) | 500 | 71,40% (357/500) | 71,40% (357/500) |
| IFEval (inglés; prompt-level strict) | 541 | 54,71% (296/541) | 80,96% (438/541) |

Limitación de los resultados: están obtenidos antes de finalizar el SFT. En IFEval, con tope de 1.024 tokens de salida, se truncaron 143/541 respuestas de Kuzi (26,43%) y 29/541 de Qwen (5,36%); el truncamiento no explica todas las fallas, pero la comparación es con generación capada.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 9,5 GB (pesos FP16/BF16 de 4,74 B parámetros). En FP16 se estima ~10 GB de VRAM para inferencia sin cuantizar; en Q4_K_M se estima ~3-4 GB.
- GPU recomendadas: H100, A100 o similares para FP16; RTX 4090/3090 para FP16 con margen; GPUs con 8-16 GB de VRAM para cuantizados GGUF.
- Compatible con GPU de consumo: sí, usando Q4_K_M u otras variantes GGUF (el autor recomienda Q4_K_M como punto de partida).
- Opciones de despliegue: transformers (repo principal con tokenizer y chat template); llama.cpp/Ollama con los GGUF; el autor no menciona vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la evaluación se hizo en Kaggle T4 ×2, FP16, batch size 1, sin datos de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Amharico (Belebele) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Kuzi Qwen3.5-4B-Amharic-SFT-16K-Step6000 | ~4,74 B | no disponible | 77,78% | Apache 2.0 | Hugging Face (repo + GGUF) |
| Qwen3.5-4B | ~4 B | no disponible | 62,56% | no disponible en la información | como base |
| Tiny Aya Earth | ~3,35 B | no disponible | 62,11% | no disponible en la información | no disponible en la información |

Nota: los modelos no están emparejados por parámetros y la comparación corresponde a una evaluación propia del autor, no a un ranking público.

## Limitaciones y advertencias

- El SFT está inacabado: entrenamiento interrumpido en el paso 6000 por pérdida de acceso a la GPU; etiquetado como "incomplete-training" e "intermediate-checkpoint".
- Fluidez en amharico no consistente: el autor indica que las respuestas aún no son como las de un nativo y la autoidentificación puede ser incorrecta.
- Riesgo de alucinación: el autor recomienda verificar independientemente información importante con otras fuentes.
- Rendimiento en inglés degradado: 92,00% en Belebele inglés frente a 93,56% de Qwen; 54,71% en IFEval frente a 80,96%, con 26,43% de truncamientos bajo el tope de 1.024 tokens.
- Capacidad visual no actualizada: el encoder de visión se hereda del modelo base y no se entrenó en ese SFT; la evaluación solo cubre texto.
- Longitud de contexto no especificada; la longitud de secuencia de SFT fue 16.384 tokens, lo que no garantiza ventana de contexto efectiva equivalente.
- Recomendación de parámetros: usar el chat template del modelo, temperature 0,6–0,7, 1.024-2.048 tokens de salida; reiniciar conversación si aparece repetición.
- Licencia Apache 2.0, sin restricciones comerciales conocidas; no obstante, la inestabilidad del checkpoint hace recomendable no desplegarlo en producción sin más validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000
- Repo GGUF: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000-GGUF
- Modelo base: https://huggingface.co/abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full-Base
- Dataset: https://huggingface.co/datasets/abdukuzi45/qwen35-4b-advanced-sft-16k-v1
- Paper, blog, demo: no disponible
