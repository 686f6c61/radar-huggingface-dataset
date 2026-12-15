# alphaedge-ai/gemma-3-1b-it-pms-16384

## Resumen

`gemma-3-1b-it-pms-16384` es una variante podada (trimmed) del modelo `google/gemma-3-1b-it` de Google, publicada por el usuario `alphaedge-ai` en Hugging Face. Se ha reducido el vocabulario del tokenizador de 262.144 a 16.384 tokens, lo que disminuye el total de parámetros del modelo de 999.885.952 a 716.770.432 (un 28,31 % menos) y reduce el peso en disco del repositorio a 1,4 GB. El objetivo declarado es optimizar la inferencia para el idioma piamontés (código ISO `pms`).

La poda del vocabulario se realizó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `Lumberjackk/fineweb-2-trimming` para determinar qué tokens conservar. Al eliminar los tokens poco frecuentes en piamontés, el modelo conserva el comportamiento del original en ese idioma con una huella de memoria notablemente menor.

Es relevante ahora porque demuestra una técnica práctica para adaptar modelos multilingües grandes a lenguas de bajos recursos: en lugar de reentrenar, se recorta el vocabulario y se reduce el coste de despliegue. La contrapartida es que el modelo pierde cobertura en otros idiomas cuyos tokens fueron eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), derivada de Gemma 3 |
| Parametros totales | 716.770.432 (original: 999.885.952) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Gemma 3 1B; no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | piamontés (`pms`) |
| Licencia | Gemma (términos de uso de Gemma) |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (original: 262.144; reduccion del 93,75 %) |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es una versión podada de `google/gemma-3-1b-it`, que pertenece a la familia Gemma 3 de Google (informe técnico arXiv:2503.19786). La arquitectura subyacente es un transformer decoder-only de tipo `gemma3_text` con 1.000 millones de parámetros en su forma original. El proceso de trimming no reentrena los pesos: elimina filas de la matriz de embeddings y de la cabeza de salida LM asociadas a los tokens descartados, y reindexa el vocabulario restante. Por eso el modelo conserva los pesos del original para los tokens supervivientes.

La selección de tokens se hizo a partir de 200.000 textos del dataset `Lumberjackk/fineweb-2-trimming`, orientado a la minería de vocabulario para lenguas concretas. El resultado es un vocabulario de 16.384 tokens centrado en piamontés. No se documenta en la ficha información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas propias más allá del propio método de trimming.

## Capacidades

- Generación de texto en piamontés con el comportamiento heredado de Gemma 3 1B-it.
- Razonamiento y respuesta a instrucciones en formato chat (la ficha muestra uso con `apply_chat_template`).
- Generación de código y matemáticas en la medida en que el modelo base las soporta, aunque la poda del vocabulario puede degradar tokens de programación poco frecuentes en piamontés.
- Capacidades multilingües muy limitadas: solo se garantiza el piamontés; otros idiomas pueden fallar porque sus tokens fueron eliminados.
- Soporte de tool calling y agentes: no documentado en la ficha; se hereda, si acaso, del modelo base.
- Modo thinking, visión y audio: no disponible en esta variante (Gemma 3 1B-it es un modelo de texto).

## Casos de uso

- Generación de texto en piamontés para medios locales o proyectos de preservación lingüística: el vocabulario reducido hace que la tokenización sea más eficiente en esta lengua y el modelo cabe en hardware modesto.
- Chatbots de atención ciudadana en piamontés: la ventana de contexto heredada de Gemma 3 permite conversaciones multi-turno, y el tamaño reducido (1,4 GB) facilita el despliegue en servidores pequeños.
- Traducción asistida piamontés-castellano o piamontés-inglés: útil como componente en pipelines de traducción para lenguas regionales, con la advertencia de que el modelo no está entrenado específicamente para traducción.
- Educación y divulgación: generación de resúmenes y explicaciones en piamontés para materiales didácticos, aprovechando el menor coste de inferencia.
- Prototipado en local: al pesar 1,4 GB en safetensors, se puede cargar en una GPU de consumo para experimentar con fine-tuning ligero o evaluación rápida.
- Investigación sobre trimming de vocabularios: sirve como referencia reproducible para estudiar el impacto de la reducción de vocabulario en lenguas de bajos recursos, comparando con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del autor no incluye métricas (MMLU, HumanEval, GSM8K ni perplejidad) ni comparaciones cuantitativas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5-2 GB para los pesos (716 M parámetros) más overhead de activaciones y KV cache; en la práctica, unos 2-3 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB; en 4 bits, menos de 1 GB (no se ofrecen pesos cuantizados oficiales, habría que generarlos).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090; también A100/H100 si se despliega en servidor, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más; también en CPU con suficiente RAM (inferencia más lenta).
- Opciones de despliegue: `transformers` (como muestra la ficha), vLLM, TGI y llama.cpp/Ollama si se convierte a GGUF; no se publican pesos GGUF oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-pms-16384` | 716,8 M | 16.384 | no disponible | Gemma | Hugging Face (5 descargas) |
| `google/gemma-3-1b-it` | 999,9 M | 262.144 | no disponible en la ficha | Gemma | Hugging Face (oficial) |
| `lbourdois/gemma-3-1b-it-pms-16384` | no disponible | 16.384 | no disponible | Gemma | Hugging Face (referenciado en la ficha) |

La comparativa principal es con el modelo base original: la variante podada reduce parámetros un 28,31 % y vocabulario un 93,75 %, a cambio de perder cobertura multilingüe. La ficha menciona `lbourdois/gemma-3-1b-it-pms-16384` en el ejemplo de uso, lo que sugiere que existe una versión equivalente publicada por otro autor; no se dispone de datos de rendimiento para compararlas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la ficha; se heredan los del modelo base Gemma 3 1B-it.
- Riesgo de alucinación: presente como en cualquier modelo de 1B parámetros; la poda del vocabulario puede aumentar errores de tokenización en dominios especializados.
- Limitaciones de idioma: el modelo está optimizado solo para piamontés; el rendimiento en castellano, inglés u otros idiomas puede degradarse gravemente porque sus tokens fueron eliminados del vocabulario.
- Limitaciones de contexto: no se especifica la longitud de contexto en la ficha; conviene verificar la del modelo base antes de usarlo en producción.
- Restricciones de licencia: licencia Gemma; el uso comercial está sujeto a los términos de uso de Gemma de Google, que incluyen condiciones y restricciones específicas.
- Caveat de producción: el modelo tiene solo 5 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria ni benchmarks publicados. La ficha del autor usa en el ejemplo el identificador `lbourdois/gemma-3-1b-it-pms-16384` en lugar del propio `alphaedge-ai/gemma-3-1b-it-pms-16384`, lo que puede indicar una réplica o un error de copia; conviene verificar la procedencia antes de desplegarlo.
- Al ser un modelo podado sin reentrenamiento, los pesos de los tokens supervivientes son los del original, pero la matriz de embeddings reducida puede introducir artefactos en la generación si el vocabulario resultante no cubre bien el dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-pms-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minería: https://huggingface.co/datasets/Lumberjackk/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/introduction-to-trimming
- Informe técnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Versión referenciada en la ficha: https://huggingface.co/lbourdois/gemma-3-1b-it-pms-16384
