# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-000

## Resumen

Checkpoint de investigación publicado por el grupo hyu-nlp-eva5 que corresponde al paso 0 (cero actualizaciones globales del optimizador) de un experimento de ajuste fino con GRPO sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El experimento se denomina `static_r0_matched` y utiliza como fuente de recompensa un rubric estático (`rar_static_r0_only`) aplicado al dominio de medicina sobre el conjunto RaR-Medicine (1.500 prompts). El entrenamiento planificado consta de 48 actualizaciones globales, por lo que este checkpoint representa el punto de partida del run, no el resultado final.

El modelo se distribuye como exportación BF16 en formato Transformers para inferencia, e incluye además un directorio `original_checkpoint/` con los pesos exactos del policy en veRL/FSDP junto con tokenizer y configuración. La arquitectura subyacente es la del Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros con modo de razonamiento desactivado durante el entrenamiento.

Su relevancia es estrictamente metodológica: sirve como referencia controlada (step 0) para comparar el efecto del GRPO con rubric estático frente a variantes dinámicas (OnlineRubrics) dentro del mismo dominio y con la misma semilla (seed 11). No es un modelo clínico ni se le atribuye ninguna capacidad médica o garantía de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.000 millones (heredados de Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repo publica BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exportación BF16 Transformers) + checkpoint original veRL/FSDP en `original_checkpoint/` |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`) |
| Metodo de entrenamiento | GRPO con rubric estático (`static_r0_matched`) |
| Fuente de recompensa | `rar_static_r0_only` |
| Dominio | Medicina (RaR-Medicine, 1.500 prompts) |
| Semilla | 11 |
| Modo thinking | Desactivado |
| Batch global de prompts GRPO | 96 |
| Rollouts por prompt | 16 |
| Learning rate | 5e-06 |
| Paso del checkpoint | 0 (de 48 planificados) |
| Tamano del repo | 25,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507: un transformer decoder-only de 4.000 millones de parámetros con atención estándar y modo de razonamiento ("thinking") que en este experimento se mantiene desactivado. No se introduce ninguna modificación estructural respecto al modelo base; el ajuste se realiza exclusivamente mediante optimización de política con GRPO.

El procedimiento de entrenamiento es GRPO (Group Relative Policy Optimization) con un rubric estático como función de recompensa (`rar_static_r0_only`). Se emplean 96 prompts por batch global y 16 rollouts por prompt, con una tasa de aprendizaje de 5e-06 y semilla 11. El conjunto de datos es RaR-Medicine con 1.500 prompts del dominio médico. Este checkpoint concreto corresponde al paso 0, es decir, antes de aplicar ninguna actualización del optimizador, y se publica de forma separada de los checkpoints de la variante OnlineRubrics/dynamic-rubric para permitir una comparación controlada. No se publican estado del optimizador, del trainer ni del data-loader; el checkpoint completo de reanudación permanece en el sistema interno Daisy.

## Capacidades

- Generación de texto conversacional en el dominio general, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a prompts de tipo instructivo, con el modo thinking desactivado en este checkpoint.
- Capacidad potencial de responder a prompts del dominio médico del conjunto de entrenamiento, aunque el autor no atribuye ninguna capacidad médica.
- Soporte de conversación multi-turno (etiqueta `conversational` en el repo).
- Compatibilidad con text-generation-inference y endpoints compatibles (etiquetas del repo).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Referencia de control en experimentos de RL: este checkpoint sirve como línea base (step 0) para medir el efecto del GRPO con rubric estático frente a variantes dinámicas, manteniendo constantes semilla, datos y configuración de batch.
- Reproducción de experimentos de investigación: investigadores que quieran replicar el run `static_r0_matched` pueden cargar los pesos BF16 o el checkpoint veRL/FSDP original y reanudar desde el paso 0.
- Evaluación de metodologías de recompensa: permite comparar, sobre el mismo modelo base, el impacto de un rubric estático frente a un rubric dinámico en el dominio médico.
- Estudio de degradación o deriva tras RL: al ser el punto de partida, facilita medir cuánto cambia la política tras 48 actualizaciones globales.
- Benchmark interno de pipelines veRL/FSDP: el directorio `original_checkpoint/` permite validar la carga de checkpoints de política en infraestructura de entrenamiento distribuido.
- Análisis de prompts médicos en entorno controlado: útil para estudiar cómo responde el modelo base a los 1.500 prompts de RaR-Medicine antes del ajuste, sin uso clínico.
- Integración en pipelines de inferencia con TGI: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio de generación de texto para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos (4.000 millones de parámetros a 2 bytes) más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16 GB para contexto moderado.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 12-16 GB requeriría cuantización, que no se distribuye en este repo.
- Opciones de despliegue: Transformers (carga directa con `AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se documentan GGUF, Ollama ni llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Nota: el repo ocupa 25,7 GB porque incluye tanto la exportación BF16 como el checkpoint original veRL/FSDP; para inferencia solo es necesario el directorio raíz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`static_r0_matched`, step 0) | 4.000 M | No disponible | GRPO estático sobre RaR-Medicine (step 0) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | No disponible en esta ficha | Instruct + RLHF del autor original | apache-2.0 | Hugging Face |
| Variante OnlineRubrics/dynamic-rubric del mismo grupo | 4.000 M | No disponible | GRPO con rubric dinámico | apache-2.0 (presumible) | No confirmada en la información disponible |

La comparación directa más relevante es con el modelo base Qwen3-4B-Instruct-2507, del que este checkpoint hereda arquitectura y pesos iniciales (step 0), y con la variante OnlineRubrics del mismo experimento, que constituye el contraste metodológico principal. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (step 0 de 48), no un modelo final ni listo para producción.
- El autor declara explícitamente que no es un modelo clínico y que no se atribuye ninguna capacidad médica ni garantía de seguridad.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4.000 millones de parámetros en dominio médico, el riesgo de respuestas incorrectas es relevante.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Longitud de contexto: no disponible en la información proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el propio autor desaconseja cualquier uso clínico.
- No se publican estado del optimizador, trainer ni data-loader; la reanudación completa solo está disponible en infraestructura interna del autor.
- El repo mezcla exportación BF16 y checkpoint veRL/FSDP, lo que incrementa el tamaño a 25,7 GB y puede confundir en el despliegue.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-000
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del autor: https://huggingface.co/hyu-nlp-eva5
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
