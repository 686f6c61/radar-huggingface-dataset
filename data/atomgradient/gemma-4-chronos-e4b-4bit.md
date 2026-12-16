# AtomGradient/Gemma-4-Chronos-E4B-4bit

## Resumen

Gemma-4-Chronos-E4B-4bit es un paquete de pesos en formato safetensors de 4 bits derivado de google/gemma-4-E4B-it, adaptado por AtomGradient para su integración en el framework Chronos v0.6.16 de aprendizaje continuo. El modelo conserva de forma bit-exacta los pesos cuantizados del modelo de lenguaje (`language_model.model.*`) mientras elimina sin pérdida las torres de visión y audio (`vision_tower.*`, `embed_vision.*`, `audio_tower.*`, `embed_audio.*`) en la capa binaria del safetensors, resultando en un paquete puramente textual orientado a ejecución local en Apple Metal y CPU SIMD.

La propuesta principal no es el modelo base en sí, sino el puente de manifold de roles continuo firmado `0x1c9 (VSP1)` (`chronos_coupling.v9rk`) que permite abrir libretas cognitivas cifradas `H/C` escritas por modelos de la familia `Qwen3.5-Chronos-*` sin migración y sin generación de texto en la arbitración latente de Tier-2 (`tier2_generated_text_tokens == 0`). Está pensado para despliegues on-device con memoria persistente entre sesiones.

El repositorio ocupa 4,2 GB y se publica bajo licencia Apache-2.0, con atribución a los pesos originales de Google y a la cuantización MLX de mlx-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (familia E4B), sin torres de visión ni audio tras el stripping |
| Parametros totales | no disponible (el recuento del Hub no está verificado y el autor no lo declara) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (cuantización MLX heredada de mlx-community/gemma-4-e4b-it-4bit) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 bits, solo `language_model.model.*`) |

## Arquitectura y entrenamiento

El paquete parte de google/gemma-4-E4B-it en su variante cuantizada a 4 bits mediante MLX (`mlx-community/gemma-4-e4b-it-4bit`). Sobre esa base, AtomGradient aplica un stripping a nivel binario de safetensors que elimina los tensores de las torres de visión y audio manteniendo intactos, bit a bit, los pesos cuantizados del modelo de lenguaje. El resultado es un checkpoint de texto puro ejecutable con el runtime `chronos-infer` sobre Apple Metal y CPU SIMD.

La innovación técnica declarada es el puente `chronos_coupling.v9rk` con firma `0x1c9 (VSP1)`, un manifold de roles continuo que permite interoperar libretas cognitivas `H/C` cifradas entre familias de modelos (`Qwen3.5-Chronos-*` y `Gemma-4-Chronos-E4B-4bit`) sin migración de formato. En la arbitración latente de Tier-2 el sistema no emite tokens de texto (`tier2_generated_text_tokens == 0`), lo que sugiere un mecanismo de recuperación y resolución en espacio latente en lugar de generación autoregresiva. No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO específicas de esta adaptación.

## Capacidades

- Generación de texto en modo puro, sin componentes multimodales (visión y audio eliminados del paquete).
- Memoria persistente entre sesiones mediante `brain.remember(...)` y recuperación con `brain.ask(...).answer`, gestionada por el runtime Chronos.
- Aprendizaje continuo (continual learning) con libretas cognitivas `H/C` cifradas y almacenamiento en `state_dir`.
- Interoperabilidad cross-family: libretas escritas por `Qwen3.5-Chronos-*` se abren directamente sin migración.
- Arbitración latente de Tier-2 sin generación de tokens de texto.
- Ejecución on-device en Apple Metal y CPU SIMD.
- Soporte de tool calling, function calling, agentes multi-paso y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente personal con memoria persistente en local: el runtime permite almacenar hechos (`remember`) y recuperarlos en consultas posteriores (`ask`) con estado guardado en disco, adecuado para dispositivos Apple sin conexión a la nube.
- Gestión de conocimiento de proyecto en estaciones de trabajo: por ejemplo, registrar puertos, credenciales de despliegue o decisiones de arquitectura y consultarlos después, como ilustra el ejemplo del puerto 8443 de Project Helios.
- Migración entre familias de modelos sin reprocesado: al abrir libretas `H/C` de `Qwen3.5-Chronos-*` directamente, se puede cambiar de modelo base sin perder el estado cognitivo acumulado.
- Despliegue en portátiles Apple Silicon: el paquete de 4 bits y 4,2 GB está orientado a Metal, lo que permite inferencia local en Mac sin GPU dedicada.
- Entornos con requisitos de privacidad: el cifrado de las libretas `H/C` y la ejecución local evitan enviar el estado cognitivo a servicios externos.
- Pipelines de arbitración latente de bajo coste: la ausencia de generación de texto en Tier-2 (`tier2_generated_text_tokens == 0`) reduce el coste por consulta en tareas de resolución de estado.
- Evaluación de investigación en aprendizaje continuo: útil para experimentar con puentes de manifold de roles y comparar comportamiento entre familias de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 4,2 GB, lo que da una cota inferior aproximada del espacio de pesos en disco, pero no se declara el pico de memoria en inferencia.
- GPU recomendadas: no disponible. El autor indica ejecución en Apple Metal y CPU SIMD, sin especificar modelos de chip concretos.
- Compatibilidad con GPU de consumo: no confirmada; el soporte declarado es Apple Metal, no se menciona CUDA.
- Opciones de despliegue: runtime propio `chronos-infer` junto con `chronos-learn`, instalables vía pip (`python -m pip install chronos-learn chronos-infer`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-Chronos-E4B-4bit | no disponible | no disponible | Apache-2.0 | safetensors 4 bits | Texto puro, runtime Chronos, memoria persistente |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible en esta ficha | safetensors | Modelo base original de Google |
| mlx-community/gemma-4-e4b-it-4bit | no disponible | no disponible | no disponible en esta ficha | safetensors 4 bits (MLX) | Cuantización MLX de referencia usada como origen |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que la comparación se limita a licencia, formato y propósito declarado.

## Limitaciones y advertencias

- El paquete es solo de texto: las capacidades de visión y audio del modelo base han sido eliminadas deliberadamente.
- El recuento de parámetros del Hub no está verificado y el autor no publica el tamaño real del modelo; no deben inferirse cifras de VRAM a partir de él.
- No se declaran idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o de contexto largo.
- La licencia Apache-2.0 del paquete convive con la licencia de los pesos originales de Google; es necesario revisar `NOTICE.md` y `LICENSE-weights.txt` antes de uso comercial.
- El modelo depende de un runtime propietario del ecosistema Chronos (`chronos-infer`, `chronos-learn`) y del formato de libretas `H/C`; no hay evidencia de compatibilidad con stacks estándar como vLLM o llama.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks ni validación externa publicada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La interoperabilidad cross-family con `Qwen3.5-Chronos-*` se afirma en la model card, pero no se documenta con pruebas reproducibles en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E4B-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Cuantización MLX de origen: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Atribución: NOTICE.md y LICENSE-weights.txt en el repositorio del modelo
