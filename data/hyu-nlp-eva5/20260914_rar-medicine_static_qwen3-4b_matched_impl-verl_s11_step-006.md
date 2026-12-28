# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-006

## Resumen

Este repositorio contiene un checkpoint intermedio de investigación derivado de Qwen/Qwen3-4B-Instruct-2507, obtenido mediante GRPO (Group Relative Policy Optimization) con una recompensa de rúbrica estática ("static-r0") sobre el conjunto de datos RaR-Medicine. El autor, hyu-nlp-eva5, lo publica como paso 6 de un plan de 48 actualizaciones globales del optimizador, con semilla 11, y lo separa explícitamente de los checkpoints de rúbrica dinámica (OnlineRubrics).

El modelo tiene 4.022.468.096 parámetros en precisión completa y un tamaño de repositorio de 25,7 GB, lo que corresponde a un export en BF16 para inferencia más el checkpoint original de veRL/FSDP. Es un modelo de 4B parámetros de la familia Qwen3, orientado a generación de texto conversacional, con el modo de razonamiento ("thinking") desactivado durante el entrenamiento.

Su relevancia es metodológica más que de producto: sirve para estudiar el efecto de GRPO con recompensas estáticas en un dominio médico, y el autor advierte que no es un modelo clínico ni hace afirmaciones de capacidad o seguridad médica. No hay métricas de benchmarks publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el export publicado está en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (export BF16 de Transformers) y checkpoint original veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros. Sobre esa política se aplicó un ajuste con GRPO de rúbrica estática: método `static_r0_matched`, fuente de recompensa `rar_static_r0_only`, dominio Medicine y conjunto de entrenamiento RaR-Medicine con 1.500 prompts. La revisión base utilizada es `cdbee75f17c01a7cc42f958dc650907174af0554`.

Los hiperparámetros documentados son: batch global de prompts GRPO de 96, 16 rollouts por prompt, tasa de aprendizaje 5e-06, semilla 11 y modo thinking desactivado. El checkpoint corresponde a 6 actualizaciones globales del optimizador de un total planificado de 48, por lo que es un estado intermedio y no un modelo final. No se publican el estado del optimizador, del entrenador ni del cargador de datos; el checkpoint completo de reanudación permanece en el sistema Daisy del autor. Se incluye el SHA256 del parámetro del actor original (`18abc89bb48acbd26d08d4b4a17d77adeaaf4bc7cf0b4e9608ace3811ca96722`) para trazabilidad.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas heredados del modelo base (no se documenta la lista de idiomas).
- Razonamiento y respuesta a prompts de dominio médico, aunque sin garantía de corrección clínica.
- Hereda las capacidades de Qwen3-4B-Instruct-2507, incluyendo instrucciones y conversación multi-turno.
- Modo thinking desactivado durante el entrenamiento; no se documenta soporte de etiquetas think en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o multimodalidad: no disponibles (modelo de texto).

## Casos de uso

- Investigación sobre RL con recompensas estáticas: el checkpoint permite reproducir y analizar el efecto de 6 pasos de GRPO con rúbrica estática frente a variantes de rúbrica dinámica, usando la misma semilla y configuración.
- Estudio de dinámicas de entrenamiento en dominio médico: con 1.500 prompts de RaR-Medicine y 16 rollouts por prompt, se puede medir cómo evoluciona la política en las primeras actualizaciones del optimizador.
- Evaluación comparativa de checkpoints intermedios: al publicarse pasos separados (step 6 de 48), se pueden trazar curvas de recompensa y calidad a lo largo del entrenamiento.
- Análisis de seguridad y alucinación en respuestas médicas: el modelo sirve como sujeto de pruebas para medir tasas de afirmaciones incorrectas antes de cualquier uso clínico.
- Reproducción de experimentos con veRL/FSDP: el directorio `original_checkpoint/` permite cargar la política exacta en el framework de entrenamiento original.
- Prototipado de pipelines de evaluación automática: se puede integrar en scripts de generación con Transformers para comparar respuestas frente al modelo base Qwen3-4B-Instruct-2507.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022.468.096 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 10-12 GB.
- GPU recomendadas: A100, H100 o GPUs consumer de gama alta con 16 GB o más (RTX 4080, RTX 4090) para BF16; en GPUs de 8 GB sería necesario cuantizar, aunque no se documentan cuantizaciones publicadas.
- Cabe en GPU consumer: sí, en tarjetas con 12-16 GB o más en BF16; no se garantiza en 8 GB sin cuantización adicional.
- Opciones de despliegue: Transformers (código de ejemplo en la model card con `torch_dtype="bfloat16"` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente veRL/FSDP para el checkpoint original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO step 6) | 4.022.468.096 | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible en esta ficha | no disponible | apache-2.0 | Hugging Face, modelo público |
| Qwen3-4B (variantes oficiales) | ~4B | no disponible en esta ficha | no disponible | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y sus variantes oficiales, ya que no se dispone de datos de rendimiento ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (step 6 de 48), no un modelo final ni un modelo clínico; el autor declara explícitamente que no hace afirmaciones de capacidad o seguridad médica.
- Riesgo de alucinación elevado en dominio médico: no hay validación clínica ni benchmarks publicados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no documentadas; se heredan las del modelo base Qwen3-4B-Instruct-2507.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el uso clínico o médico no está respaldado por el autor.
- Caveat de producción: el estado del optimizador, entrenador y cargador de datos no está publicado, por lo que no se puede reanudar el entrenamiento desde este repositorio; solo se dispone de la política exportada y del checkpoint original de parámetros.
- El modo thinking está desactivado; el comportamiento en tareas que requieran razonamiento explícito puede diferir del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-006
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio alternativo citado en la model card: https://huggingface.co/HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-006
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
