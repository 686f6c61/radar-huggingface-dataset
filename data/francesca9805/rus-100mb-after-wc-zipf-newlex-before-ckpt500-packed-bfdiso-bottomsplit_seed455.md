# francesca9805/rus-100mb-after-wc-zipf-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed455

## Resumen

El modelo `rus-100mb-after-wc-zipf-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed455`, publicado por el usuario francesca9805, es un ajuste fino de tipo SFT (supervised fine-tuning) sobre el checkpoint `ppt-wc-zipf-newlex-rus-before-100mb-packed-bfdiso_seed455`. Se trata de un modelo de generacion de texto con arquitectura GPT-2 y 124.770.816 parametros totales, entrenado con la libreria TRL (version 0.23.0) sobre Transformers 4.56.2. El nombre del repositorio sugiere un experimento controlado de tokenizacion y preprocesado sobre un corpus ruso de aproximadamente 100 MB, con variantes que aluden a "word count", "zipf", "new lexicon", "packed" y "bottom split", asi como una semilla concreta (455).

El modelo no cuenta con model card sustantiva: la documentacion se limita a la plantilla autogenerada por TRL, con un ejemplo de uso mediante `pipeline` de Transformers y las versiones de framework empleadas. No se declaran idiomas soportados, licencia efectiva, composicion del dataset de entrenamiento ni resultados de evaluacion. Por tanto, debe considerarse un artefacto de investigacion experimental, probablemente parte de un estudio comparativo de estrategias de tokenizacion o de curricula de entrenamiento, y no un modelo listo para produccion.

Su relevancia actual es limitada fuera del contexto del experimento que lo origina: el tamano (124M parametros) y la falta de documentacion lo sitúan en la categoria de modelos pequenos de tipo GPT-2, utiles para reproducir experimentos academicos, estudiar el efecto de decisiones de tokenizacion o servir como base para fine-tunings posteriores, pero no para tareas que requieran contexto largo, multilingüismo fiable o razonamiento avanzado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, segun tag `gpt2`) |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF/AWQ no documentada) |
| Idiomas soportados | no disponibles (el nombre sugiere corpus ruso, sin confirmacion en la model card) |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin concretar) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Framework de entrenamiento | TRL 0.23.0, Transformers 4.56.2, PyTorch 2.11.0, Datasets 4.8.4, Tokenizers 0.22.1 |
| Metodo de entrenamiento | SFT (supervised fine-tuning) |
| Modelo base | francesca9805/ppt-wc-zipf-newlex-rus-before-100mb-packed-bfdiso_seed455 |
| Tamano del repositorio | 0.8 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2, segun la etiqueta `gpt2` incluida en los tags del repositorio y coherente con el recuento de 124,77 M de parametros (la configuracion clasica GPT-2 small ronda los 124 M). No se documentan detalles sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni funcion de activacion; estos datos deberian consultarse en el `config.json` del repositorio, no incluido en la informacion disponible.

El entrenamiento se realizo mediante SFT con TRL, partiendo del checkpoint `ppt-wc-zipf-newlex-rus-before-100mb-packed-bfdiso_seed455`. El nombre del modelo sugiere una cadena de experimentos: un corpus ruso de aproximadamente 100 MB, algun tipo de filtrado o transformacion basada en frecuencia (zipf), un nuevo lexico o tokenizador, empaquetado de secuencias (packed) y una division tipo "bottom split". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El run de entrenamiento esta registrado en Weights & Biases bajo el proyecto `new_tokenizers`, lo que refuerza la hipotesis de que el proposito es comparar tokenizadores.

## Capacidades

- Generacion de texto autoregresiva basica, heredada de la arquitectura GPT-2.
- Ajuste por instrucciones mediante SFT: el ejemplo de la model card usa el formato de mensajes con rol `user`, lo que indica que el modelo fue entrenado para responder a instrucciones conversacionales.
- No hay evidencia documentada de soporte de tool calling ni function calling.
- No hay evidencia documentada de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el nombre sugiere orientacion al ruso, sin confirmacion.
- No se documentan capacidades especiales (modo thinking, vision, audio, decodificacion especulativa).
- No se documentan capacidades destacadas de codigo ni matematicas.

## Casos de uso

- Reproduccion de experimentos academicos de tokenizacion: el modelo sirve como punto final de una cadena de entrenamiento disenada para comparar estrategias de tokenizacion (zipf, nuevo lexico, empaquetado) sobre un corpus ruso de 100 MB; util para investigadores que quieran replicar o extender el estudio.
- Generacion de texto en ruso a pequena escala: si el corpus de entrenamiento es efectivamente ruso, puede emplearse para generar texto sintetico de dominio limitado en tareas de aumento de datos o pruebas de pipeline.
- Base para fine-tuning posterior: con 124 M de parametros y pesos en safetensors, es un punto de partida ligero para ajustes especificos sobre dominios concretos en entornos con recursos limitados.
- Pruebas de integracion de pipelines de Transformers y TRL: util para validar flujos de `pipeline("text-generation")`, formateo de mensajes y despliegue en endpoints compatibles.
- Evaluacion de sesgos y calidad en modelos pequenos: sirve como caso de estudio de como decisiones de preprocesado afectan a la calidad generativa.
- Docencia y formacion: ejemplo didactico de un modelo GPT-2 ajustado con SFT, con run de W&B publico para ilustrar el ciclo completo de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo para pesos (124,77 M x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,13 GB; en 4 bits, aproximadamente 0,07 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con `pipeline` (documentado en la model card), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes), y potencialmente llama.cpp u Ollama si se genera una conversion a GGUF (no documentada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rus-100mb-after-wc-zipf-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed455 | 124,77 M | no disponible | no disponible | Hugging Face (0 descargas) |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente extendido |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |
| Modelo base `ppt-wc-zipf-newlex-rus-before-100mb-packed-bfdiso_seed455` | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |

La comparacion con GPT-2 small y DistilGPT-2 es estructural (misma familia y orden de magnitud de parametros); no se dispone de datos de rendimiento para establecer comparaciones cualitativas.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, composicion del corpus y proceso de anotacion: imposible evaluar sesgos de forma rigurosa.
- Riesgo elevado de alucinacion y de generacion incoherente, propio de un modelo de 124 M parametros sin RLHF documentado.
- Longitud de contexto no declarada; en GPT-2 clasico es de 1024 tokens, pero no se confirma para este checkpoint.
- Idiomas soportados no declarados; el uso en castellano no esta garantizado y probablemente sea deficiente.
- Licencia no concretada (`licence: license` en la model card): no se puede asumir uso comercial permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Modelo experimental con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El nombre del repositorio indica una semilla concreta (455) dentro de una familia de experimentos; puede existir una version "ganadora" distinta que no se ha identificado.
- No apto para produccion sin una evaluacion previa exhaustiva y sin aclaracion de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-100mb-after-wc-zipf-newlex-before-ckpt500-packed-bfdiso-bottomsplit_seed455
- Modelo base: https://huggingface.co/francesca9805/ppt-wc-zipf-newlex-rus-before-100mb-packed-bfdiso_seed455
- Run de entrenamiento en Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new_tokenizers/runs/pbmeeei6
- Repositorio TRL: https://github.com/huggingface/trl
