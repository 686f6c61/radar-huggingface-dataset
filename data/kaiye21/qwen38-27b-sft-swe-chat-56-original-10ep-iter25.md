# kaiye21/qwen38-27b-sft-swe-chat-56-original-10ep-iter25

## Resumen

`kaiye21/qwen38-27b-sft-swe-chat-56-original-10ep-iter25` es un checkpoint intermedio de ajuste fino supervisado (SFT) de parámetros completos sobre una base Qwen3.8-27B, publicado por el usuario kaiye21 en Hugging Face. Concretamente, corresponde al paso de optimizador 25 de 60 de una ejecución de 10 épocas, lo que equivale aproximadamente a 4,17 épocas completas según indica la propia model card.

El modelo se ha entrenado sobre transcripciones limpias de SWE-chat v2 ("original sessions"), con una trayectoria por tarea para un conjunto de 56 tareas y 914.783 tokens supervisados por época repartidos en 23 paquetes. Junto a este checkpoint existe un modelo de comparación emparejado, entrenado desde la misma base con rollouts exitosos, lo que sugiere que el propósito del experimento es comparar datos originales frente a datos sintéticos de ejecución en ajuste fino para tareas de ingeniería de software.

Su relevancia es acotada: no es un modelo generalista de publicación oficial, sino un artefacto de investigación para evaluar estrategias de datos en SFT con contexto muy largo (262.144 tokens) y decodificación especulativa multiuso (MTP). La model card no documenta evaluación de capacidades ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen (qwen3_5_text), con tensores MTP (multi-token prediction) heredados de la base |
| Parámetros totales | No disponible (el identificador sugiere 27B; el recuento no está verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens durante el entrenamiento |
| Tipos de cuantización | No disponible (repo de safetensors en BF16 según la descripción del entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3.8-27B de tipo transformer textual (`qwen3_5_text`) y conserva los 15 tensores MTP originales de la base, incluidos en la exportación. El ajuste fino es de parámetros completos en BF16, con longitud de contexto de 262.144 tokens, batch global de 4, tensor paralel 2 y context paralel 4, optimizador AdamW, 15 pasos de calentamiento y decaimiento coseno de 5e-6 a 5e-7.

Los datos son transcripciones limpias de SWE-chat v2: 56 tareas, una trayectoria por tarea, 23 paquetes y 914.783 tokens supervisados por época. El paso 25 (≈4,17 épocas) presenta una pérdida de entrenamiento de 0,139552 con tasa de aprendizaje 4,4736e-06. No se documenta la composición detallada del dataset, ni procesos de RLHF o DPO, ni datos adicionales de pretraining o midtraining.

## Capacidades

- Generación de texto orientada a conversación, etiquetada como `conversational`.
- Ajuste específico para tareas de ingeniería de software (SWE) a partir de transcripciones SWE-chat v2.
- Ventana de contexto de 262.144 tokens manejada durante el entrenamiento, adecuada para repositorios y sesiones largas.
- Soporte de predicción multi-token (MTP) mediante los tensores heredados de la base, útil para decodificación especulativa.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reparación de errores en repositorios medianos: con 262.144 tokens de contexto, el modelo puede recibir varios ficheros relevantes y un traceback completo para proponer un parche en una única pasada.
- Asistencia a la revisión de código en pull requests: el ajuste sobre transcripciones SWE-chat lo orienta a comentarios y sugerencias de cambios dentro de hilos conversacionales.
- Generación de parches a partir de conversaciones técnicas: adecuado para reproducir el formato de sesión SWE-chat en el que fue entrenado.
- Investigación sobre estrategias de datos en SFT: sirve como brazo de comparación frente al modelo entrenado con rollouts exitosos, manteniendo base, hiperparámetros y tareas idénticos.
- Experimentos de decodificación especulativa: los 15 tensores MTP permiten medir aceleraciones de inferencia sin necesidad de un modelo borrador externo.
- Evaluación de degradación por sobreentrenamiento: al ser un checkpoint intermedio (paso 25 de 60), permite estudiar la evolución de la pérdida y de la calidad entre épocas.
- Prototipado de asistentes de desarrollo autohospedados en entornos con licencia permisiva Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de entrenamiento es la pérdida en el paso 25: 0,139552 con tasa de aprendizaje 4,4736e-06.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 54,7 GB, lo que es coherente con pesos en BF16 de un modelo de decenas de miles de millones de parámetros, pero el tamaño exacto no está verificado.
- GPU recomendadas: no disponible; por el tamaño del repo, se requerirían GPUs de centro de datos con 80 GB o más para BF16 sin cuantizar, o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; con cuantización a 4 u 8 bits podría ser viable en GPUs de 24-48 GB, pero no hay datos confirmados.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags; no se documenta soporte verificado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kaiye21/qwen38-27b-sft-swe-chat-56-original-10ep-iter25 | No verificado (≈27B por nombre) | 262.144 | Apache 2.0 | Checkpoint intermedio de SFT sobre SWE-chat v2 |
| Modelo emparejado con rollouts exitosos (mismo autor, misma base) | No verificado | 262.144 | Apache 2.0 | Misma configuración de entrenamiento; datos de rollouts en lugar de transcripciones originales |
| Base Qwen3.8-27B original | No verificado | No disponible | Apache 2.0 (según la base) | Punto de partida sin ajuste SWE |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 25 de 60, ≈4,17 épocas): no es el estado final del entrenamiento y puede no representar el mejor punto de la ejecución.
- Ausencia total de benchmarks publicados: no hay evidencia de calidad en tareas SWE, código o conversación general.
- Idiomas no especificados; el comportamiento multilingüe es desconocido.
- Riesgo de alucinación no evaluado; en tareas de código, los parches generados deben verificarse con tests.
- El ajuste se limita a 56 tareas y 914.783 tokens supervisados por época, un volumen pequeño que puede favorecer el sobreajuste al formato de SWE-chat v2.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantías del autor sobre el origen y las condiciones de los datos de entrenamiento.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no asumir estas capacidades en producción.
- El recuento de parámetros no está verificado y no debe inferirse de los tags ni del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-swe-chat-56-original-10ep-iter25
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
