# LiamCarter/Qwen2.5-7B-SliceGPT-20pct-20261215

## Resumen
Qwen2.5-7B-SliceGPT-20pct-20261215 es una variante podada estructuralmente de Qwen/Qwen2.5-7B, publicada por el usuario LiamCarter en Hugging Face. La poda se ha realizado con la tecnica SliceGPT aplicada a un ratio nominal del 20 %, reduciendo el residual stream de la arquitectura original y anadiendo proyecciones aprendidas ("projection shortcuts") para mantener la dimensionalidad coherente entre capas. El resultado es un checkpoint de safetensors particionado en el que la arquitectura densa original de Qwen2.5 ya no se reconstruye cargando los shards como un modelo Qwen estandar.

El modelo conserva la licencia Apache 2.0 del modelo base y esta pensado como linea base experimental de poda estructurada sobre Qwen2.5-7B, no como un modelo listo para produccion. La model card documenta el proceso de poda (inicio el 2026-12-15 04:28:05 +08:00, fin el 2026-12-15 05:36:02 +08:00, 4077 segundos de duracion) y exige un adaptador externo para cargar el modelo correctamente. En el momento de la consulta el repositorio registra 0 descargas y 0 likes, con un tamano de 13,4 GB y 6.670.083.840 parametros segun los metadatos del Hub.

La relevancia de esta ficha radica en que ilustra el flujo de trabajo de SliceGPT aplicado a un transformer moderno tipo Qwen2, incluyendo los requisitos de carga no estandar (slicing_config.json, model.safetensors.index.json y todos los shards en la raiz del repositorio) y la dependencia de un paquete Python externo (slicegpt_qwen) para reconstruir la arquitectura podada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 podado estructuralmente con SliceGPT (residual stream recortado con projection shortcuts aprendidas) |
| Parametros totales | 6.670.083.840 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B soporta hasta 131.072 tokens, pero la poda puede alterar el comportamiento efectivo) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors particionado (sharded safetensors con residual stream recortado) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso de la familia Qwen2. Sobre ese checkpoint se aplica SliceGPT, una tecnica de poda estructurada que proyecta las matrices de pesos de las capas en un subespacio de menor dimension del residual stream, eliminando filas y columnas de forma coordinada en lugar de podar pesos individuales. Para compensar la perdida de dimension, se anaden proyecciones aprendidas (projection shortcuts) que mapean entre el residual stream recortado y las dimensiones esperadas por las capas.

La model card indica un ratio nominal de poda del 20 % y un proceso de 4077 segundos ejecutado el 2026-12-15 en zona horaria Asia/Shanghai. No se documenta el dataset utilizado para calibrar la poda, ni si hubo fine-tuning posterior a la poda, ni detalles sobre el algoritmo de optimizacion de las projection shortcuts. Tampoco se indica si el modelo fue evaluado tras la poda. El checkpoint se publica como safetensors particionado y requiere conservar slicing_config.json, model.safetensors.index.json y todos los shards en la raiz del repositorio para poder reconstruir la arquitectura.

## Capacidades
- Generacion de texto autoregresiva, heredada del modelo base Qwen2.5-7B (no verificada tras la poda).
- Razonamiento y matematicas: capacidades del modelo base, sin evaluacion publicada sobre esta variante podada.
- Generacion de codigo: capacidades del modelo base, sin evaluacion publicada sobre esta variante podada.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado tras la poda.
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base, no verificado tras la poda.
- Capacidades multilingues: no disponibles en la informacion proporcionada para esta variante.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo base Qwen2.5-7B es solo texto.

## Casos de uso
- Linea base de investigacion en poda estructurada: el modelo sirve para reproducir y comparar resultados de SliceGPT sobre Qwen2.5-7B a un ratio nominal del 20 %, midiendo la degradacion de perplejidad y benchmarks frente al modelo denso original en un entorno controlado.
- Estudio de tecnicas de compresion de LLM: util para comparar SliceGPT con otras tecnicas de poda (Wanda, SparseGPT, LLM-Pruner) sobre el mismo modelo base, usando el checkpoint como referencia reproducible con los logs de poda documentados.
- Validacion de pipelines de carga no estandar: sirve para probar adaptadores y flujos de carga personalizados (slicegpt_qwen, TransformerCompression) en entornos de investigacion antes de aplicarlos a modelos mayores.
- Analisis de projection shortcuts: el checkpoint permite inspeccionar las proyecciones aprendidas y estudiar como compensan la reduccion del residual stream, util para investigacion sobre arquitecturas comprimidas.
- Evaluacion de degradacion por capa: al comparar activaciones y pesos con el modelo base, se pueden identificar que capas sufren mas perdida de calidad tras la poda del 20 %, informando futuras estrategias de poda selectiva.
- Prototipado en entornos con restricciones de memoria: si la reconstruccion funciona correctamente, el modelo podado reduce el consumo de memoria respecto al Qwen2.5-7B denso, permitiendo experimentos en GPU con menos VRAM (siempre que se acepte la perdida de calidad no cuantificada).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de perplejidad, MMLU, HumanEval, GSM8K ni comparaciones con el modelo base Qwen2.5-7B.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo denso de ~6,7 mil millones de parametros en fp16 ocupa aproximadamente 13,4 GB de pesos; en int8 unos 6,7 GB; en int4 unos 3,4 GB. La poda del 20 % del residual stream reduce el numero de parametros respecto al Qwen2.5-7B original, pero no se documenta el ahorro exacto de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo podria caber en GPU consumer de 16-24 GB (RTX 4090, RTX 3090) en fp16, y en GPU de 8-12 GB con cuantizacion agresiva, siempre que exista soporte de carga para la arquitectura podada.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantizacion, condicionado a que el adaptador de carga funcione en el runtime elegido.
- Opciones de despliegue: la model card solo documenta la carga mediante el adaptador slicegpt_qwen y el paquete TransformerCompression SliceGPT, con Transformers 4.51.0 como entorno de evaluacion. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la carga como modelo Qwen denso estandar no reconstruye la arquitectura.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-SliceGPT-20pct-20261215 | 6.670.083.840 | no disponible | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B (modelo base) | ~7,6 mil millones | hasta 131.072 tokens | benchmarks publicados por Qwen | apache-2.0 | Hugging Face, ampliamente usado |
| Otras variantes podadas de Qwen2.5-7B (Wanda, SparseGPT, LLM-Pruner) | variable | variable | variable | segun autor | no disponible en la informacion proporcionada |

La comparativa directa con el modelo base Qwen2.5-7B es la mas relevante: la variante podada reduce parametros (6,67 mil millones frente a ~7,6 mil millones) a costa de una degradacion de calidad no cuantificada en la informacion disponible, y requiere un flujo de carga no estandar que el modelo base no necesita.

## Limitaciones y advertencias
- Degradacion de calidad no cuantificada: no se publican benchmarks ni perplejidad tras la poda del 20 %, por lo que no se puede estimar la perdida de capacidad respecto al Qwen2.5-7B original.
- Carga no estandar: cargar los shards como un modelo Qwen denso estandar no reconstruye la arquitectura. Es obligatorio usar el adaptador slicegpt_qwen y el paquete TransformerCompression SliceGPT, y mantener slicing_config.json, model.safetensors.index.json y todos los shards en la raiz del repositorio.
- Dependencias externas: los adaptadores slicegpt_qwen y TransformerCompression son dependencias externas no incluidas en el repositorio, lo que anade fragilidad al despliegue.
- Compatibilidad de runtime limitada: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el entorno de evaluacion documentado es Transformers 4.51.0.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base Qwen2.5-7B.
- Riesgo de alucinacion: no evaluado tras la poda; la poda estructurada puede aumentar el riesgo de degradacion en tareas de razonamiento y generacion factual.
- Limitaciones de contexto e idioma: no disponibles para esta variante; el contexto efectivo tras la poda no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen2.5-7B y las condiciones del paquete SliceGPT antes de uso en produccion.
- Madurez del repositorio: 0 descargas, 0 likes y creado el 2026-12-16; no hay evidencia de uso comunitario ni de mantenimiento.
- Caveat para produccion: no se recomienda su uso en produccion sin una evaluacion propia de calidad y sin validar el flujo de carga en el runtime objetivo.

## Enlaces
- Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-20pct-20261215
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Metadatos de poda (provenance.json): https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-20pct-20261215/blob/main/provenance.json
- Checksums (SHA256SUMS): https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-20pct-20261215/blob/main/SHA256SUMS
- Licencia (LICENSE): https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-20pct-20261215/blob/main/LICENSE
- Paper de SliceGPT: no disponible en la informacion proporcionada
- Repositorio de TransformerCompression / SliceGPT: no disponible en la informacion proporcionada
- Adaptador slicegpt_qwen: no disponible en la informacion proporcionada
