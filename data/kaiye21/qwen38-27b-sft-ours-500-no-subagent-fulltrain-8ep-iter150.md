# kaiye21/qwen38-27b-sft-ours-500-no-subagent-fulltrain-8ep-iter150

## Resumen

Qwen3.8-27B SFT · ours-500-no-subagent-fulltrain-8ep es un checkpoint intermedio de ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen3.8-27B, publicado por el usuario kaiye21 en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una instantanea del estado del optimizador en el paso 150 de 208 de una ejecucion de 8 epocas, guardada durante la sexta epoca (que termina en el paso 156). El modelo conserva la arquitectura del backbone de texto Qwen3.5 y esta pensado para generacion de texto conversacional.

El interes tecnico de esta publicacion es acotado pero documentado: el autor expone la configuracion completa del entrenamiento (Megatron Bridge, BF16, FlashAttention, paralelismo TP 2 / CP 4 sobre 8 GPUs, contexto de 262.144 tokens con empaquetado offline, perdida solo sobre turnos del asistente) y las metricas por paso. El conjunto de datos son 500 trayectorias sin subagente (477 de entrenamiento y 23 de validacion, con redaccion de credenciales en 10 de ellas), lo que da una idea del caracter experimental y de pequena escala del ajuste.

Con 27.320.697.856 parametros y un repositorio de 54,7 GB, es un modelo denso de gran tamano que requiere hardware de datacenter para inferencia en BF16. La licencia Apache 2.0 facilita su reutilizacion, pero la ausencia de evaluacion (validacion desactivada durante el entrenamiento) y de benchmarks publicados obliga a tratarlo como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone de texto Qwen3.5, tag `qwen3_5_text`); incluye cabeza MTP (multi-token prediction) de una capa que comparte embeddings con el modelo principal |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento, empaquetado offline) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en safetensors; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model-mtp-base.safetensors` para los 15 tensores MTP sin modificar) |
| Libreria | transformers |
| Tamano del repositorio | 54,7 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27.320 millones de parametros derivado de Qwen3.8-27B, con un backbone de texto identificado por el tag `qwen3_5_text`. El export incluye ademas 15 tensores MTP (multi-token prediction) sin modificar respecto al checkpoint original, en el fichero `model-mtp-base.safetensors`; la cabeza MTP queda fuera del modelo ajustado y la configuracion declara una capa MTP que comparte los embeddings del modelo principal. Esta cabeza permite decodificacion especulativa con prediccion multi-token, aunque no se documenta su uso en esta publicacion.

El entrenamiento consistio en un ajuste fino supervisado de parametros completos con Megatron Bridge en BF16 y FlashAttention, distribuido en 8 GPUs con tensor parallelism 2, context parallelism 4 y data parallelism 1. Se uso empaquetado offline de secuencias con contexto de 262.144 tokens, lo que produjo 103 secuencias empaquetadas por epoca, con batch global 4 y micro-batch 1. La supervision se aplico unicamente a los turnos del asistente. El optimizador fue AdamW (beta1 0.9, beta2 0.999, weight decay 0.01, recorte de gradiente 3.0) con tasa de aprendizaje maxima de 5e-06, minima de 5e-07, decaimiento coseno y 15 pasos de calentamiento. La ejecucion duro 8 epocas y 208 pasos del optimizador (26 por epoca), con semilla 1234 y checkpoints cada 50 pasos. La validacion se desactivo, de modo que no existen medidas de perdida de validacion. En el paso 150 la perdida de entrenamiento registrada fue 0.55588 y la tasa de aprendizaje 1.43e-06. El conjunto de datos son 500 trayectorias sin subagente, con redaccion de cadenas de credenciales en 10 de ellas antes del empaquetado.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada por el formato de supervision sobre turnos del asistente.
- Razonamiento y generacion de codigo en la medida en que lo herede del modelo base Qwen3.8-27B; no se documentan evaluaciones especificas.
- Contexto largo de hasta 262.144 tokens, gracias al empaquetado offline usado durante el entrenamiento.
- Cabeza MTP incluida en el export, que habilita tecnicamente decodificacion especulativa con prediccion multi-token.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el ajuste se hizo sobre trayectorias sin subagente.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible (backbone exclusivamente de texto).

## Casos de uso

- Investigacion sobre ajuste fino supervisado a escala: el checkpoint y sus registros de perdida permiten estudiar la dinamica de entrenamiento con empaquetado de contexto largo y supervision solo sobre el asistente, comparando el paso 150 con el resto de la ejecucion.
- Reproduccion de experimentos de SFT con Megatron Bridge: la configuracion resuelta, las metricas por paso y el log de entrenamiento publicados sirven como referencia para replicar el pipeline con paralelismo TP/CP en 8 GPUs.
- Generacion de texto conversacional en contextos de 262.144 tokens: util para tareas de resumen o analisis de documentos extensos donde el modelo puede procesar el material completo en una sola ventana.
- Base para posteriores ajustes o destilacion: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para fine-tuning adicional o para generar versiones cuantizadas.
- Evaluacion de decodificacion especulativa: los tensores MTP incluidos permiten experimentar con prediccion multi-token como mecanismo de aceleracion de inferencia.
- Prototipado de asistentes conversacionales en entornos de investigacion donde se disponga de GPUs de datacenter y se acepte la falta de validacion del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la perdida de entrenamiento en el paso 150 (0.55588) y la tasa de aprendizaje en ese punto (1.43e-06), sin perdida de validacion ni evaluaciones en tareas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54,6 GB solo para los pesos (27.320 millones de parametros a 2 bytes por parametro), mas memoria para cache KV y activaciones; en la practica se recomienda al menos 80 GB por GPU.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 27 GB para los pesos, mas overhead; en 4 bits, alrededor de 14 GB, aunque no se publican versiones cuantizadas oficiales.
- GPUs recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con tensor parallelism para BF16. En consumer GPU solo es viable mediante cuantizacion agresiva y con contexto reducido.
- Despliegue: transformers como libreria principal; vLLM, TGI o llama.cpp/Ollama requeririan conversion previa de los pesos, que no se proporciona en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B SFT (este) | 27,3 B | 262.144 | Apache 2.0 | Hugging Face, checkpoint intermedio | Sin validacion ni benchmarks; ajuste sobre 500 trayectorias |
| Qwen3.8-27B (base) | 27,3 B | no disponible | no disponible | no disponible | Modelo de partida; incluye cabeza MTP original |
| Alternativas de ~27B densos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria; los datos de rendimiento de las alternativas no estan disponibles en esta ficha.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 150 de 208, no al final del entrenamiento; puede presentar un estado suboptimo respecto al checkpoint final.
- Sin validacion: la validacion se desactivo durante el entrenamiento, por lo que no hay evidencia de generalizacion ni de sobreajuste.
- Dataset muy pequeno: 500 trayectorias (477 de entrenamiento y 23 de validacion) es un volumen reducido que limita la cobertura de dominios y estilos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se ha caracterizado en este checkpoint.
- Sesgos conocidos: no documentados por el autor; se heredan potencialmente los del modelo base Qwen3.8-27B.
- Idiomas soportados: no especificados, lo que impide garantizar calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar las condiciones del modelo base.
- Redaccion de credenciales: aunque se redactaron cadenas en 10 trayectorias, persiste el riesgo de que el modelo haya memorizado patrones sensibles del dataset.
- Uso en produccion: no recomendado sin una evaluacion propia previa, dado que no hay benchmarks ni validacion publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-ours-500-no-subagent-fulltrain-8ep-iter150
- Registro de entrenamiento (`train.log`): incluido en el repositorio del modelo
- Metricas por paso (`loss.csv`): incluidas en el repositorio del modelo
- Configuracion resuelta (`training_config.yaml`): incluida en el repositorio del modelo
- Grafico de perdida (`loss.png`): incluido en el repositorio del modelo
- Tensores MTP (`model-mtp-base.safetensors`): incluidos en el repositorio del modelo
