# ifogph/rlcl-Qwen3.5-2B-chem-s124

## Resumen

`rlcl-Qwen3.5-2B-chem-s124` es un modelo de investigación derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `ifogph` en Hugging Face. Se trata de un fine-tune sobre datos de química (ChemData700K + ChemBench4K, semilla 124) mediante LoRA con r=128 y alpha=256, cuyos adaptadores se han fusionado en los pesos base en bfloat16. El modelo mantiene la modalidad image-text-to-text del modelo original y la licencia Apache 2.0.

El propósito declarado no es la excelencia generalista, sino el estudio del olvido catastrófico (catastrophic forgetting): el autor indica explícitamente que el modelo mejora en su tarea objetivo (puntuación 0.253 -> 0.797) a costa de degradar otras habilidades. Por tanto, es relevante como artefacto experimental para investigar compromisos entre especialización y retención de capacidades, no como modelo listo para producción general.

El repositorio ocupa 7,3 GB e incluye los adaptadores LoRA en `checkpoints/` y, si existen, los resultados en `results/`. Los metadatos del Hub reportan 2.274.069.824 parámetros en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 2.274.069.824 (~2,27 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un modelo multimodal de la familia Qwen3.5 con pipeline image-text-to-text. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 128 y alpha 256, batch de 32, 3 épocas, tasa de aprendizaje 1e-4 y optimizador AdamW con weight decay 0.1. Los adaptadores se fusionaron posteriormente en los pesos base en bfloat16, de modo que el artefacto publicado es un modelo denso estándar sin adaptadores activos.

Los datos de entrenamiento son ChemData700K y ChemBench4K, orientados a química. Un detalle relevante del recetario es que no se añadió token de fin de turno a las respuestas de entrenamiento, lo que puede afectar al comportamiento de parada en generación. El autor documenta la versión de código (commit `c277b85d31a9686cb60859f817f45529731db40a`) y conserva los adaptadores en `checkpoints/` para reconstruir o continuar el entrenamiento. No se indica número de tokens totales, composición detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y respuesta conversacional, heredadas del modelo base Qwen3.5-2B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), según los metadatos del Hub.
- Especialización en tareas de química: el autor reporta una mejora de 0.253 a 0.797 en la tarea objetivo tras el fine-tune.
- Capacidad de razonamiento, código y matemáticas: no disponible de forma específica; el autor advierte de degradación en habilidades ajenas a la tarea.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como caso controlado para medir cuánto se degradan habilidades generales al especializar un modelo de 2,27B en un dominio concreto, comparando puntuaciones antes (0.253) y después (0.797) del ajuste.
- Evaluación de recetas LoRA: al conservar los adaptadores en `checkpoints/` y documentar hiperparámetros (r=128, alpha=256, 3 épocas, lr 1e-4), permite reproducir y variar la receta para estudiar el compromiso especialización-retención.
- Experimentos de fusión de adaptadores: el artefacto ya fusionado en bfloat16 permite comparar el comportamiento de pesos fusionados frente a los adaptadores originales sin necesidad de reentrenar.
- Análisis de efectos del token de fin de turno: al no haberse añadido dicho token en las respuestas de entrenamiento, el modelo es útil para estudiar cómo afecta esta decisión a la longitud y terminación de las generaciones.
- Línea base en benchmarks de química: puede emplearse como referencia especializada en ChemBench4K dentro de estudios comparativos con el modelo base sin ajustar.
- Docencia y formación en ajuste fino: por su tamaño reducido (2,27B) y licencia Apache 2.0, es adecuado como ejemplo práctico de fine-tune con LoRA y fusión de pesos en entornos académicos.
- No se recomienda su uso en producción generalista: el propio autor advierte de que el modelo es peor en habilidades distintas de su tarea.

## Benchmarks y rendimiento

El único dato publicado en la información disponible es la puntuación en la tarea propia antes y después del ajuste:

| Metrica | Antes del fine-tune | Despues del fine-tune |
|---|---|---|
| Puntuacion en tarea propia (quimica) | 0.253 | 0.797 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5 GB solo para pesos (2,27B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, del orden de 6-8 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,3 GB de pesos; en 4 bits, alrededor de 1,2 GB (no se publican versiones cuantizadas oficiales).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) debería poder ejecutarlo en bfloat16; para despliegue en servidor, A100 o H100 son opciones sobredimensionadas pero válidas.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas de 8 GB o más en bfloat16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags del Hub; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-Qwen3.5-2B-chem-s124 | 2,27B | no disponible | Fine-tune de química para estudio de olvido catastrófico | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Modelo multimodal generalista | Apache 2.0 (según el modelo derivado) | Hugging Face |
| Alternativas de ~2B generalistas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base `Qwen/Qwen3.5-2B`: el derivado gana en la tarea de química (0.253 -> 0.797) pero, según el autor, pierde en otras habilidades. No se dispone de datos de benchmarks de terceros para comparar con otros modelos de tamaño similar.

## Limitaciones y advertencias

- Olvido catastrófico: el autor declara explícitamente que el modelo es peor en habilidades distintas de su tarea objetivo; no debe usarse como modelo generalista.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste en un dominio técnico como química puede aumentar la confianza en respuestas incorrectas.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación y su idoneidad en producción no está validada.
- Ausencia de token de fin de turno en el entrenamiento: puede provocar generaciones que no terminen correctamente; conviene controlar la longitud máxima en inferencia.
- Madurez del artefacto: 0 descargas y 0 likes en el Hub, creado y actualizado el mismo día (25 de diciembre de 2026), sin resultados de benchmarks publicados más allá de la puntuación propia.
- Tamaño del repositorio: 7,3 GB, superior a lo esperable para pesos bfloat16 de 2,27B, probablemente por incluir adaptadores y resultados; conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/ifogph/rlcl-Qwen3.5-2B-chem-s124
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
