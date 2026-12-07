# francesca9805/rus-100mb-after-wc-zipf-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed3407

## Resumen

El modelo `rus-100mb-after-wc-zipf-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed3407` es un ajuste fino (SFT) publicado por el usuario de Hugging Face francesca9805 sobre un checkpoint previo de su misma colección (`ppt-wc-zipf-newlex-rus-before-100mb-packed-bfdiso_seed3407`). Por los tags de la model card se trata de un modelo de la familia GPT-2 gestionado con la librería `transformers` y entrenado con TRL, con 124.770.816 parámetros totales en formato safetensors (aproximadamente 0,12 mil millones). El nombre del repositorio sugiere un experimento de tokenización y preentrenamiento sobre un corpus ruso de 100 MB con un tokenizador nuevo basado en Zipf y un esquema de empaquetado ("packed") con separación inferior ("bottomsplit"), además de una semilla fija (3407).

El modelo no es un lanzamiento de producción ni una release de una organización consolidada: es un artefacto de investigación asociado a una ejecución de Weights & Biases del usuario (proyecto `new_tokenizers`, run `m8r1wp41`, Universidad de Groningen). No hay información pública sobre el corpus exacto, el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros de SFT más allá de la referencia a TRL 0.23.0 y Transformers 4.56.2.

Su relevancia es, por tanto, acotada: sirve como referencia reproducible para estudiar el efecto de decisiones de tokenización y empaquetado en modelos pequeños de tipo GPT-2, no como un modelo listo para aplicaciones reales. La model card es mínima (generada automáticamente por la plantilla de TRL) y no declara licencia, idiomas ni evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), según tag `gpt2` |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (el nombre del repo sugiere ruso, sin confirmación en la model card) |
| Licencia | no disponible (la model card incluye el campo `licence: license`, sin valor concreto) |
| Formato de pesos | safetensors |
| Libreria | transformers (4.56.2), TRL 0.23.0, PyTorch 2.11.0 |
| Tamano del repo | 0,8 GB |
| Tipo de entrenamiento | SFT (supervised fine-tuning) |
| Modelo base | francesca9805/ppt-wc-zipf-newlex-rus-before-100mb-packed-bfdiso_seed3407 |
| Semilla | 3407 (según nombre del repo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia GPT-2, con 124,77 millones de parámetros, lo que corresponde a la configuración pequeña de GPT-2 (12 capas, dimensión oculta 768, 12 cabezas de atención en la variante estándar; no se confirma la configuración exacta en la información disponible). El modelo se ha obtenido mediante SFT con TRL sobre un checkpoint previo del mismo autor, según indica la model card y el tag `generated_from_trainer`.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. El nombre del repositorio sugiere un pipeline de experimentación con tokenizadores nuevos (Zipf, "newlex"), empaquetado de secuencias ("packed") y una variante de separación ("bottomsplit"), pero no hay detalle técnico publicado. El run de Weights & Biases referenciado (`m8r1wp41`) es la única fuente adicional de trazabilidad.

## Capacidades

- Generación de texto autoregresiva, propia de un GPT-2 pequeño ajustado con SFT.
- Conversación de un solo turno: el ejemplo de la model card usa el formato de mensajes `[{"role": "user", "content": ...}]` con `max_new_tokens=128`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el nombre del repo apunta a ruso, pero no hay confirmación.
- No se documentan modos especiales (thinking, visión, audio).
- No se documenta una longitud de contexto efectiva distinta de la del GPT-2 base.

## Casos de uso

- Reproducción de experimentos de tokenización: el modelo permite comparar el efecto de un tokenizador nuevo (Zipf/newlex) frente al tokenizador estándar de GPT-2 en una tarea de generación controlada, usando el checkpoint como referencia fija.
- Estudio de esquemas de empaquetado de secuencias: útil para analizar cómo afecta el "packed" y el "bottomsplit" a la calidad de la generación en corpus pequeños (100 MB), comparando con el checkpoint base.
- Análisis de sensibilidad a la semilla: al fijar `seed3407` en el nombre, sirve para estudiar variabilidad de resultados entre ejecuciones de SFT con distintas semillas.
- Docencia y divulgación: ejemplo mínimo de pipeline TRL + Transformers para ilustrar un SFT completo sobre un modelo de 124 M de parámetros, ejecutable en una sola GPU consumer.
- Generación de texto de dominio restringido: si el corpus de entrenamiento es ruso, puede emplearse para generar texto corto en ese idioma en entornos de prueba, siempre con revisión humana.
- Pruebas de infraestructura de inferencia: modelo ligero para validar despliegues con `text-generation-inference` (tag `text-generation-inference`) o `transformers.pipeline` antes de pasar a modelos mayores.
- Baseline en investigación de alineamiento: punto de partida para comparar técnicas de SFT frente a DPO/RLHF en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo para pesos (124,77 M × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para pesos; en la práctica, menos de 1 GB con contexto corto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: `transformers.pipeline` (documentado en la model card), `text-generation-inference` (tag `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no documentado).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (rus-100mb-...-seed3407) | 124,77 M | no disponible | no disponible | Hugging Face, 0 descargas |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente usado |
| GPT-2 medium (OpenAI) | 355 M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small es la más directa por tamaño y arquitectura; la diferencia principal es que este checkpoint está ajustado con SFT sobre un corpus específico y un tokenizador propio, mientras que GPT-2 small es un modelo base con licencia clara y amplia adopción. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Model card mínima generada automáticamente: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo alto de alucinación y de generación incoherente, propio de un modelo de 124 M de parámetros sin evaluación publicada.
- Longitud de contexto no documentada; probablemente limitada a la del GPT-2 base (1024 tokens), sin confirmación.
- Idiomas soportados no confirmados; el nombre sugiere ruso, pero no hay declaración oficial.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin descargas ni likes: no hay evidencia de uso en producción ni validación por la comunidad.
- El nombre del repositorio incluye decisiones experimentales (tokenizador, empaquetado, semilla) que pueden no ser reproducibles sin acceso al run de W&B y al corpus original.
- No apto para aplicaciones sensibles (atención al cliente, salud, legal) sin una evaluación adicional exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-100mb-after-wc-zipf-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed3407
- Modelo base: https://huggingface.co/francesca9805/ppt-wc-zipf-newlex-rus-before-100mb-packed-bfdiso_seed3407
- Run de Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new_tokenizers/runs/m8r1wp41
- Repositorio TRL: https://github.com/huggingface/trl
- Documentación de Transformers: https://huggingface.co/docs/transformers
