# aspect-ratio-scaling/blockattnres-muon-lr2e-3-llama-400M-L28-pretrain

## Resumen

El repositorio `blockattnres-muon-lr2e-3-llama-400M-L28-pretrain` es un checkpoint de entrenamiento (pretraining) publicado por el usuario `aspect-ratio-scaling` dentro de un proyecto de investigación centrado en el escalado de la relación de aspecto (aspect ratio scaling) en modelos de lenguaje. Se trata de un modelo causal de tipo Llama con aproximadamente 400 millones de parámetros y 28 capas (L28), entrenado con el optimizador Muon y una tasa de aprendizaje de 2e-3. El nombre "blockattnres" sugiere una variante arquitectónica con atención residual por bloques, aunque la model card no detalla la innovación concreta.

El artefacto publicado no es un modelo listo para usar con `from_pretrained()`, sino un checkpoint distribuido en formato nativo de OLMo-core (raw checkpoint), pensado para reproducibilidad y para su posterior conversión. Incluye el paso de entrenamiento `step7600`, el tokenizador y 110 ficheros que suman 1,71 GiB. Está etiquetado como `causal-lm` y `raw-checkpoint`, y su librería de referencia es `olmo-core`.

Su relevancia es fundamentalmente de investigación: permite reproducir y auditar un experimento de preentrenamiento a escala pequeña con decisiones concretas de optimizador y arquitectura, más que servir como modelo de producción. No hay información publicada sobre licencia, idiomas ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (variante "blockattnres", sin detalle publicado) |
| Parametros totales | ~400M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint raw, sin exportaciones GGUF/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer causal de tipo Llama con 28 capas y unos 400M de parámetros, entrenado con OLMo-core. El sufijo "blockattnres" apunta a una modificación de la atención residual organizada por bloques, y "muon-lr2e-3" indica el uso del optimizador Muon con tasa de aprendizaje 2e-3. El checkpoint corresponde al paso 7600 del preentrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste de instrucciones. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La model card únicamente describe el contenido del repositorio (step7600, tokenizer, 110 ficheros, 1,71 GiB) y advierte de que se trata de un checkpoint distribuido que debe cargarse con utilidades de OLMo-core como `load_model_and_optim_state()`.

## Capacidades

- Generación de texto causal (causal-lm), base para tareas de continuación y modelado de lenguaje.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Al ser un checkpoint de preentrenamiento sin ajuste, no se garantiza comportamiento de instrucciones ni de chat.

## Casos de uso

- Reproducción de experimentos de preentrenamiento: cargar el checkpoint con las utilidades de OLMo-core para replicar el paso 7600 y comparar configuraciones de optimizador (Muon frente a AdamW) en modelos de 400M.
- Investigación sobre arquitecturas de atención residual: usar la variante blockattnres como base para estudiar el efecto del escalado de relación de aspecto en el entrenamiento de transformers pequeños.
- Base para fine-tuning experimental: partir del checkpoint preentrenado para ajustar tareas concretas en entornos de investigación con recursos limitados.
- Conversión y publicación de pesos: servir como origen para generar exportaciones safetensors o GGUF y facilitar la distribución del modelo.
- Auditoría de checkpoints: inspeccionar el estado del optimizador y de los pesos en step7600 para analizar la dinámica de entrenamiento.
- Educación y divulgación: ejemplo práctico de cómo se estructura un checkpoint distribuido de OLMo-core y cómo se carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de ~400M en fp16 se situaría en torno a 1 GB de pesos, pero al ser un checkpoint raw con estado del optimizador el consumo en carga es mayor.
- GPU recomendadas: no disponible; un modelo de este tamaño cabría en GPUs de consumo como RTX 3060/4060/4090 en fp16, aunque no está verificado.
- Cabe en GPU de consumo: probablemente sí por tamaño, pero requiere conversión previa del checkpoint.
- Opciones de despliegue: OLMo-core para carga del checkpoint; vLLM, llama.cpp, Ollama o TGI no están soportados sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| blockattnres-muon-lr2e-3-llama-400M-L28-pretrain | ~400M | no disponible | no disponible | Checkpoint raw en HF |
| Llama 3.2 1B | 1,2B | 128k | Llama 3.2 Community License | Pesos safetensors en HF |
| Qwen2.5 0.5B | 0,5B | 32k | Apache 2.0 | Pesos safetensors en HF |
| SmolLM2 360M | 360M | 8k | Apache 2.0 | Pesos safetensors en HF |

La comparación es orientativa: los modelos alternativos son exportaciones listas para inferencia con licencia y contexto documentados, mientras que el modelo analizado es un checkpoint de investigación sin esas garantías.

## Limitaciones y advertencias

- No es un modelo listo para `from_pretrained()`: requiere OLMo-core y conversión para su uso práctico.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Idiomas y contexto no documentados.
- Al ser un checkpoint de preentrenamiento, no está alineado para instrucciones ni chat; puede producir salidas incoherentes o sesgadas.
- Riesgo de alucinación inherente a modelos causales sin ajuste.
- Sin benchmarks publicados, no hay evidencia de rendimiento frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere un uso muy limitado y escasa validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/blockattnres-muon-lr2e-3-llama-400M-L28-pretrain
- Repositorio OLMo-core: no disponible en la informacion proporcionada
- Paper o blog del proyecto: no disponible en la informacion proporcionada
