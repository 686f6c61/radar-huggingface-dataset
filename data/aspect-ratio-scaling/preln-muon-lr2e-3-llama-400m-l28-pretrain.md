# aspect-ratio-scaling/preln-muon-lr2e-3-llama-400M-L28-pretrain

## Resumen

`preln-muon-lr2e-3-llama-400M-L28-pretrain` es un checkpoint de investigación publicado por la organización `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de arquitectura tipo Llama con pre-normalización (pre-LN) y aproximadamente 400 millones de parámetros, organizado en 28 capas (L28). El nombre indica además que fue entrenado con el optimizador Muon y una tasa de aprendizaje de 2e-3.

El repositorio no es un modelo listo para usar con `from_pretrained()`, sino un volcado de los ficheros de checkpoint distribuido generados durante el entrenamiento con la librería OLMo-core. El autor lo publica con fines de reproducibilidad, conservando la estructura original del directorio de entrenamiento (incluye el directorio `tokenizer/` y el paso `step7600` como último checkpoint).

Su relevancia es acotada y experimental: forma parte de un estudio sobre el escalado de la relación de aspecto (aspect ratio) en transformers, y está pensado para investigadores que quieran inspeccionar, convertir o continuar el entrenamiento. No hay model card con detalles de datos, licencia ni evaluación, por lo que debe tratarse como material de laboratorio más que como un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con pre-normalizacion (pre-LN) |
| Parametros totales | ~400M (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento, sin versiones GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido de OLMo-core (no safetensors estandar ni GGUF); incluye directorio `tokenizer/` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con pre-normalización, 28 capas y un tamaño nominal de 400M de parámetros, según se deduce del identificador del repositorio. El nombre también indica el uso del optimizador Muon (una variante de optimizador con actualizaciones ortogonalizadas, popular en entrenamientos recientes de modelos pequeños) con una tasa de aprendizaje de 2e-3. El checkpoint corresponde al paso 7600 del entrenamiento de preentrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la presencia de fases de RLHF/DPO ni innovaciones técnicas adicionales. La model card se limita a describir el contenido del repositorio (110 ficheros, 1,71 GiB, paso `step7600`, directorio de tokenizer incluido) y a advertir de que es un checkpoint distribuido en bruto que debe cargarse con utilidades de OLMo-core como `load_model_and_optim_state()`. No se incluye el directorio `wandb/` en la subida.

## Capacidades

- Generación de texto causal autoregresiva (modelo de lenguaje base, sin ajuste por instrucciones).
- Razonamiento y generación de código: capacidades potenciales de un LM base de 400M, no verificadas ni documentadas.
- Tool calling / function calling: no disponible; no es un modelo ajustado para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Uso principal: investigación, reproducción de experimentos y conversión a formatos estándar.

## Casos de uso

- Reproducción de experimentos de escalado: el checkpoint permite reproducir exactamente el estado del paso 7600 del estudio sobre relación de aspecto, cargándolo con `load_model_and_optim_state()` de OLMo-core.
- Conversión a formatos estándar: un investigador puede convertir el checkpoint distribuido a safetensors o GGUF para integrarlo en pipelines de inferencia convencionales, algo habitual en modelos de investigación sin export oficial.
- Estudio de optimizadores: al estar entrenado con Muon y lr=2e-3, sirve para analizar el efecto del optimizador en modelos pequeños comparándolo con variantes AdamW del mismo estudio.
- Baseline para fine-tuning: un LM base de 400M es un punto de partida manejable para experimentos de ajuste supervisado en tareas concretas (clasificación, extracción, resumen) en entornos con recursos limitados.
- Investigación sobre pre-normalización: permite estudiar el comportamiento de arquitecturas pre-LN frente a post-LN en el mismo régimen de entrenamiento.
- Análisis de tokenizer: el directorio `tokenizer/` incluido permite inspeccionar el vocabulario y el comportamiento de tokenización usado en el estudio.
- Docencia y experimentación académica: su tamaño reducido (1,8 GB de repo) lo hace apto para prácticas de carga de checkpoints distribuidos y análisis de estados de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para ~400M de parámetros en fp16 se estiman en torno a 1 GB de pesos, más overhead de activaciones y KV cache (estimación orientativa, no confirmada).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, una vez convertido a un formato estándar.
- Opciones de despliegue: el checkpoint en bruto requiere OLMo-core (`load_model_and_optim_state()`); para inferencia práctica sería necesario convertirlo a safetensors y usar transformers, vLLM o llama.cpp tras la conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| preln-muon-lr2e-3-llama-400M-L28-pretrain | ~400M | no disponible | no disponible | Checkpoint distribuido OLMo-core | Material de investigación, sin export `from_pretrained()` |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Pesos safetensors, ampliamente soportado | Mayor tamaño, ecosistema maduro |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Pesos safetensors, suite de checkpoints intermedios | Comparable en tamaño, orientado a investigación |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Pesos safetensors, GGUF | Comparable en tamaño, listo para producción |

La comparación es orientativa: los tres modelos alternativos tienen licencias y formatos documentados, mientras que este checkpoint carece de ambos. No se dispone de datos de rendimiento para comparar numéricamente.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint distribuido en bruto que requiere OLMo-core para cargarse; no funciona con `from_pretrained()` de transformers.
- Licencia no especificada: no se puede asumir uso comercial; debe contactarse con el autor antes de cualquier uso más allá de la investigación.
- Sin model card sustantiva: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que impide valorar riesgos de sesgo o alucinación con fundamento.
- Sin ajuste por instrucciones: es un LM base de preentrenamiento; no sigue instrucciones ni soporta diálogo de forma fiable.
- Contexto desconocido: no se documenta la longitud de contexto, por lo que no debe asumirse ninguna ventana concreta.
- Repositorio sin descargas ni likes: no hay evidencia de validación por la comunidad.
- El paso `step7600` es el único incluido; no hay checkpoints intermedios para estudiar la curva de entrenamiento.
- El directorio `wandb/` no está incluido, por lo que no se dispone de las métricas de entrenamiento originales.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr2e-3-llama-400M-L28-pretrain
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
