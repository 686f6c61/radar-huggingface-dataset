# CKL/crater-t5-ckpts

## Resumen

Crater-t5-ckpts es una colección de checkpoints de investigación publicados por el usuario CKL, correspondientes a la etapa `T5_selfplay_p2` de un linaje experimental denominado "Halo-competition". El modelo parte de Ministral 3 3B Base 2512 de Mistral AI y se entrena mediante aprendizaje por refuerzo con GRPO sobre un entorno de juego de artillería por turnos llamado Crater. No se trata de un modelo de propósito general, sino de material reproducible para estudiar dinámicas de self-play y recompensas en entornos competitivos.

La relevancia es acotada y de carácter metodológico: el autor documenta la receta de entrenamiento (SFT sobre filas de profesor, self-play con GRPO y una etapa de control con recompensa aleatoria) y publica únicamente los pesos, sin estados del optimizador, logs ni datos de evaluación. El repositorio ocupa 7,7 GB y contiene checkpoints organizados por paso de optimizador, con un `MANIFEST.json` que lista tamaños y hashes sha256.

Por su naturaleza de checkpoint de investigación, no está ajustado para uso general y no dispone de model card con especificaciones de contexto, idiomas o benchmarks. Cualquier evaluación de capacidades debe realizarse por el usuario sobre los pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base 2512) |
| Parametros totales | 3B (según modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Ministral 3 3B Base 2512, un transformer decoder-only de 3 mil millones de parámetros. Sobre esta base, el autor aplica un pipeline por etapas: primero un SFT sobre las 150 filas más cortas del profesor "lock-v3" (repositorio `crater-t2p-ckpts`, paso 25), y después self-play con GRPO ambiental de Halo en el entorno `crater_p2`, con prompt "lock v3", restricción a "bazooka only" y un límite de 15 rondas. La etapa publicada corresponde a 50 actualizaciones, donde cada actualización equivale a 2 pasos de optimizador.

El entrenamiento se formula como un juego de artillería por turnos con prompt de completación simple. El autor menciona además una etapa de control entrenada contra una recompensa aleatoria, lo que sugiere un diseño experimental orientado a medir el efecto del self-play frente a una línea base sin señal. No se publican estados del optimizador, logs, datos ni ítems de evaluación; solo los pesos y el manifiesto con hashes.

## Capacidades

- Generación de texto y completación de prompts en el formato específico del entrenamiento (juego Crater).
- Razonamiento multi-turno dentro de un entorno de juego por turnos con límite de 15 rondas.
- Política de acción restringida a "bazooka only" durante el self-play, lo que limita la generalidad fuera de ese entorno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes fuera del bucle de self-play del entorno Crater.
- Capacidades multilingües: no disponibles (no declaradas).
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducir o analizar la dinámica de GRPO ambiental en un entorno de juego por turnos, comparando los checkpoints publicados con la etapa de control de recompensa aleatoria.
- Estudio de self-play en modelos pequeños: usar los checkpoints como referencia para medir cómo evoluciona la política de un modelo de 3B a lo largo de 50 actualizaciones.
- Análisis de recompensas en entornos competitivos: evaluar el efecto de una recompensa de payoff frente a una recompensa aleatoria sobre el comportamiento del modelo.
- Reproducibilidad de linajes de entrenamiento: el `MANIFEST.json` con sha256 y relación de parentesco permite verificar la cadena de checkpoints en trabajos de auditoría.
- Base para experimentos de continuación: partir de estos pesos para aplicar nuevas etapas de SFT o RL en entornos distintos al de Crater.
- Docencia y divulgación: ilustrar un pipeline completo de SFT más self-play con GRPO sobre un modelo base abierto y de tamaño manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3B en fp16 se sitúa en torno a 6-7 GB, y en cuantizaciones de 4 bits en torno a 2-3 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) para entrenamiento o evaluación por lotes.
- Cabe en GPU consumer: previsiblemente sí en modelos con 8 GB o más de VRAM, aunque no está verificado por el autor.
- Opciones de despliegue: no documentadas; al publicarse en safetensors, sería necesario convertirlos a GGUF para llama.cpp u Ollama, o cargarlos con vLLM/TGI si la arquitectura base es compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CKL/crater-t5-ckpts | 3B | no disponible | Apache 2.0 | Hugging Face (checkpoint de investigación) |
| mistralai/Ministral-3-3B-Base-2512 | 3B | no disponible | no disponible | Hugging Face (modelo base) |
| CKL/crater-t2p-ckpts | 3B | no disponible | Apache 2.0 | Hugging Face (etapa previa del linaje) |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor indica que no está ajustado para uso general.
- Entrenado en un entorno muy específico (juego Crater, "bazooka only", prompt lock v3), por lo que su comportamiento fuera de ese dominio es impredecible.
- No se publican datos, logs ni ítems de evaluación, lo que impide auditar sesgos o calidad de forma independiente.
- Riesgo de alucinación y de respuestas degeneradas fuera de la distribución de entrenamiento.
- No se declaran idiomas soportados ni longitud de contexto; deben verificarse empíricamente.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales documentadas para uso comercial, aunque la idoneidad técnica para producción no está demostrada.
- Solo se publican pesos; no hay estados del optimizador, lo que limita la reanudación exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/crater-t5-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio de la etapa previa: https://huggingface.co/CKL/crater-t2p-ckpts
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
