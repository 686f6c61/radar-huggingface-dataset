# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-135

## Resumen
El modelo `hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-135` es un checkpoint de ajuste fino derivado de `Qwen/Qwen3-4B-Instruct-2507`, publicado el 28 de diciembre de 2026 como parte de un piloto de investigación sobre razonamiento aplicado a medicina ("medicine static pilot"). Lo desarrolla el usuario `hyunlp-evateam3` en el contexto del proyecto EVATeam3, presumiblemente un estudio académico sobre entrenamiento con refuerzo (la ruta incluye `impl-verl`, que remite a veRL, y `rar` que apunta a un esquema de recompensa o razonamiento tipo reinforcement-augmented reasoning). El repositorio expone un export BF16 en formato Transformers en la raíz y un checkpoint nativo de veRL/FSDP en `original_checkpoint/`.

Se trata de un checkpoint intermedio (step 135, semilla 42) de un entrenamiento que la propia ruta describe como `static`, `norm6400` y `medicine`, lo que sugiere un preprocesado o normalización de datos de 6400 muestras dentro de un pipeline de ajuste con RL sobre un corpus médico. La relevancia inmediata es limitada para producción: no hay benchmarks publicados, cero descargas y cero likes en el momento de redactar la ficha, y las propias tags indican que es un modelo de investigación, no un release estable. Aun así, es útil como referencia técnica para quien quiera reproducir o auditar el pipeline veRL aplicado a Qwen3-4B.

A nivel de arquitectura, hereda íntegramente la de Qwen3-4B (transformer decoder-only denso con RoPE y atención GQA, 4 mil millones de parámetros totales), lo que lo coloca en el segmento "pequeño, desplegable en una RTX 4090" con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3, derivado de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (heredados del modelo base; no detallado en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible (se asume la del base Qwen3-4B-Instruct-2507, 262144 tokens nativos en Qwen3, aunque el export no lo especifica) |
| Tipos de cuantizacion | no disponible (repo en BF16; no se listan GGUF/INT8/INT4) |
| Idiomas soportados | no disponible (etiqueta `languages` ausente; se asume herencia multilingüe del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) en la raíz; checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura de Qwen3-4B-Instruct-2507: un transformer denso decoder-only de 4 mil millones de parámetros con atención por grupos (GQA), codificación posicional rotatoria y la política de instrucciones propia de la familia Qwen3-Instruct. No se ha introducido mezcla de expertos ni SSM híbrido; el ajuste es puramente de pesos.

El entrenamiento descrito en la model card se limita a dos líneas: el run `261018_medicine_static_pilot_seed42` con semilla 42 y checkpoint en el step 135. La nomenclatura de la ruta (`rar-medicine_static_qwen3-4b_norm6400_impl-verl`) implica: (1) una implementación de ajuste con veRL sobre FSDP; (2) un dataset médico estático ("medicine static") con normalización a 6400 muestras (`norm6400`); (3) un esquema de recompensa o método `rar` no desglosado en la ficha. No se documentan el número de tokens de entrenamiento, la composición del corpus, la existencia de RLHF/DPO ni hiperparámetros como learning rate o batch size. La tarjeta menciona que el checkpoint local se elimina solo tras verificar tamaños y hashes SHA256 remotos, un detalle de integridad del proceso, no de rendimiento del modelo.

## Capacidades
- Generación de texto y conversación multi-turno (hereda el pipeline `text-generation` y la marca `conversational`).
- Razonamiento de dominio médico en el sentido del piloto de entrenamiento indicado en el nombre del run.
- Inherits las capacidades instruccionales de Qwen3-4B-Instruct-2507: matemáticas, código y seguimiento de instrucciones (no verificadas en este checkpoint concreto).
- Soporte de etiquetas think (modo de razonamiento) heredado del base Qwen3, según la convención de la familia, aunque la ficha no lo confirma explícitamente.
- Tool calling y function calling: no disponible / no documentado en esta ficha (el base Qwen3-4B-Instruct-2507 lo soporta).
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta ficha.
- Capacidades multilingües: no disponible (sin datos en la etiqueta `languages`).
- Capacidades especiales (visión, audio): no disponibles; el repositorio no declara modalidad distinta de texto.

## Casos de uso
- Investigación sobre ajuste con refuerzo en dominio clínico: punto de comparación en estudios que quieran medir el efecto de entrenar Qwen3-4B con veRL sobre un corpus médico de 6400 muestras, frente a checkpoints intermedios de la misma serie.
- Evaluación de checkpoints intermedios: comparar `step-135` frente a `step-0` y frente al base `Qwen3-4B-Instruct-2507` para trazar la curva de aprendizaje en tareas médicas.
- Reproducibilidad de pipelines veRL/FSDP: el directorio `original_checkpoint/` permite inspeccionar estado del optimizador, shards FSDP y metadatos de entrenamiento, útil para estudios de replicación.
- Auditoría de sesgos en modelos médicos pequeños: al ser 4B y con licencia Apache 2.0, puede desplegarse en un entorno aislado con una RTX 4090 para testear respuestas ante preguntas clínicas sensibles.
- Prototipos de asistentes de consulta médica informativa (sin consejo clínico real): el tamaño de 4B permite inferencia en una sola GPU consumer con BF16 vía vLLM o en cuantización 4 bits con llama.cpp, adecuado para prototipado offline.
- Extracción estructurada de información de textos clínicos: si se confirma que mantiene las capacidades de instruction-following del base, puede usarse para resumir o clasificar notas clínicas en experimentos internos.
- Generación de preguntas de entrenamiento o fact-checking dentro de datasets médicos: uso como modelo auxiliar en pipelines de curación de datos.
- Despliegue como endpoint TGI: el repo declara `text-generation-inference` y `endpoints_compatible`, lo que permite servirlo directamente en una infraestructura Hugging Face Endpoints o TGI autogestionada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente referencia el estado del checkpoint (`step 135`, `seed 42`) y el método de verificación de integridad, sin resultados de MMLU, HumanEval, GSM8K, MedQA ni comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: ~8 GB de pesos + KV cache y overhead de framework; presupuesto realista de 10 a 12 GB para secuencias de contexto moderado (8k tokens). Para contexto largo (hasta 262k nativo del base) la VRAM crece mucho con el KV cache y exige GPUs de 40–80 GB o cuantización agresiva.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080/4070 Ti (16–12 GB) para BF16 con contexto corto; A100 40/80 GB o H100 para contexto largo y batch grande.
- Cabe en GPU consumer: sí, en una RTX 4090 en BF16 con contexto moderado; con cuantización 4 bits (no publicada, habría que generarla) cabría en GPUs de 8–10 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: Hugging Face Transformers (forma nativa del repo), vLLM, TGI (el tag `text-generation-inference` está presente), llama.cpp/Ollama tras convertir a GGUF (no hay conversión publicada; habría que generarla).
- Latencia y throughput estimados: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`20261018_rar-medicine_static_...`) | 4B (heredado) | no disponible (base: 262k) | Apache 2.0 | HF repo recién creado, 0 descargas | Ajuste de investigación, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262k nativo | Apache 2.0 | Amplia | Modelo base; instrucciones generales |
| Qwen/Qwen3-4B-Base | 4B | 32k+ (nativo, ver ficha) | Apache 2.0 | Amplia | Base sin ajuste instruccional |
| Mistral-7B-Instruct / Llama-3.1-8B-Instruct | 7–8B | 32k–128k | Apache 2.0 / Llama Community | Amplia | Alternativas de otro tamaño, no directamente comparables |

La comparación previa no recomienda este checkpoint frente a estos modelos por falta de datos de evaluación: para producción en tareas generales seguiría siendo razonable partir del `Qwen3-4B-Instruct-2507` oficial o de modelos más grandes.

## Limitaciones y advertencias
- Sesgos: no hay estudio de sesgos publicado; al ser un ajuste sobre datos "medicine static" de 6400 muestras, el dominio estará sesgado a la distribución de ese corpus.
- Riesgo de alucinación: inherente a modelos 4B en dominio clínico; no hay evaluaciones que acoten este riesgo. No debe usarse para consejo clínico real.
- Contexto e idioma: la ficha no declara ventana ni idiomas; hay que asumir los del base Qwen3-4B-Instruct-2507 y verificar empíricamente.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero el modelo no está pensado para producción clínica; cualquier uso médico regulado además exige cumplimiento normativo ajeno a la licencia.
- Checkpoint intermedio: `step-135` no es un checkpoint final; su rendimiento puede ser inferior al del base incluso en tareas generales.
- Trazabilidad incompleta: no se publican hiperparámetros, composición de datos ni método de evaluación; la reproducibilidad es parcial (solo se ofrece selector y estado del optimizador).
- Tamaño de repo de 25.7 GB frente a los ~8 GB de pesos BF16: la mayor parte corresponde al checkpoint nativo FSDP y al estado del optimizador, que no es necesario para inferencia.
- Cero descargas y cero likes: sin evidencia externa de uso o validación fuera del grupo autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-135
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Familia Qwen3 (organización): https://huggingface.co/Qwen
- veRL (framework de entrenamiento por refuerzo citado en la ruta): no se proporciona enlace en la informacion disponible; el proyecto público de referencia es https://github.com/volcengine/verl (referencia general, no confirmada por el autor)
- Repositorio de referencia de veRL: https://github.com/volcengine/verl
