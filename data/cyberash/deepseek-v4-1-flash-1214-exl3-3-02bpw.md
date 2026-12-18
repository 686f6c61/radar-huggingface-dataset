# cyberash/DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw es una cuantizacion comunitaria del checkpoint DeepSeek-V4.1-Flash-1214 desarrollada por cyberash, pensada para ejecutarse en dos sistemas NVIDIA DGX Spark. Emplea el formato EXL3 (ExLlamaV3) con 3,02 bits por peso en las proyecciones, manteniendo la cabeza de salida en 6 bits, y conserva el tokenizador y la plantilla de chat originales sin ajuste fino ni modificaciones de comportamiento.

El modelo base es multimodal (pipeline image-text-to-text) y la cuantizacion esta orientada a reducir el espacio de almacenamiento y la huella de memoria de un checkpoint de gran tamano, manteniendo una alta fidelidad respecto al original: el autor reporta un 95,23 % de acuerdo top-1 y una divergencia KL media de 0,01686 nats frente al checkpoint original en 1.196 posiciones evaluadas. El repo ocupa 219,2 GB en 40 ficheros safetensors (204,05 GiB) y requiere ademas dos tablas Engram externas de aproximadamente 203 GB combinadas.

Su relevancia radica en que demuestra una via practica para servir un modelo de gran escala en hardware de escritorio o de centro de datos compacto (dos DGX Spark) mediante cuantizacion agresiva y una receta de despliegue reproducible con TensorFold, incluyendo evaluacion de divergencia y pruebas de recuperacion con prompts de hasta 251.115 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214, multimodal image-text-to-text; cuantizacion EXL3) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como spec del modelo; el servidor de referencia usa un pool KV compartido de 524.288 tokens y se probo recuperacion con 251.115 tokens de prompt |
| Tipos de cuantizacion | EXL3 `mul1` a 3,02 bits por peso (excluyendo la cabeza); cabeza de salida a 6 bits; proyecciones de expertos enrutados en capas 18-22 a 3 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT (licencia DeepSeek MIT) |
| Formato de pesos | safetensors (40 ficheros: 39 shards numerados + `projections.safetensors`), 219.093.697.496 bytes (204,05 GiB) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El modelo base es DeepSeek-V4.1-Flash-1214, un modelo multimodal de tipo image-text-to-text con arquitectura de tipo transformer (etiqueta `deepseek_v41`), aunque la model card no detalla el numero de capas, dimensiones ni si emplea mezcla de expertos. La cuantizacion EXL3 se aplica con `mul1` a 3,02 bits por peso en las proyecciones, con la cabeza de salida en 6 bits y las proyecciones de expertos enrutados de las capas 18-22 en 3 bits. El autor indica que los metadatos de la release reflejan las formas empaquetadas de 5.760 matrices actualizadas y que los pesos son identicos byte a byte a los usados en las mediciones.

No hubo ajuste fino ni edicion de comportamiento: se conservan plantilla de chat y tokenizador originales. La evaluacion de fidelidad compara la salida frente al checkpoint original en 1.196 posiciones: la variante de 3,02 bpw alcanza 95,23 % de acuerdo top-1 y 0,01686 nats de divergencia KL media, frente a 93,48 % y 0,02223 nats de una conversion inicial de 2,9 bpw. En un subconjunto pequeno de 60 preguntas de ruMMLU, el original obtuvo 47 aciertos y esta conversion 46. El servidor de referencia aplica poda de expertos en tiempo de inferencia con `EXPERT_TOPP=0.85`, lo que puede alterar las salidas. El despliegue depende de dos tablas Engram externas (shards 47 y 48 del repositorio fuente de DeepSeek, aproximadamente 203 GB combinados) que se descargan y empaquetan por rango mediante el script de instalacion.

## Capacidades

- Generacion de texto conversacional multimodal (entrada de imagen y texto, salida de texto), segun el pipeline `image-text-to-text`.
- Conversacion multi-turno con la plantilla de chat original de DeepSeek.
- Recuperacion sobre contextos muy largos: el servidor de referencia usa un pool KV compartido de 524.288 tokens y se valido con prompts de hasta 251.115 tokens.
- Poda de expertos en tiempo de inferencia configurable (`EXPERT_TOPP`), que permite ajustar el compromiso entre coste y fidelidad.
- Capacidades multilingues: no disponibles en la informacion proporcionada (solo se reporta una prueba en ruMMLU, en ruso).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal de gran escala en dos DGX Spark: la cuantizacion a 3,02 bpw y el empaquetado en 40 safetensors permiten cargar el checkpoint en un entorno de dos nodos con la receta TensorFold incluida, sin depender de un cluster de GPUs de centro de datos.
- Procesamiento de documentos largos con imagenes: el pool KV de 524.288 tokens y la validacion con prompts de 251.115 tokens lo hacen adecuado para tareas de recuperacion y resumen sobre expedientes extensos que combinan texto e imagenes.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de acuerdo top-1 y divergencia KL frente al checkpoint original, lo que permite usar esta release como referencia reproducible al estudiar el impacto de EXL3 a ~3 bits.
- Investigacion en eficiencia de inferencia: la poda de expertos en tiempo de inferencia (`EXPERT_TOPP`) y la asignacion por capas (expertos enrutados a 3 bits en capas 18-22) sirven como caso de estudio para analizar el equilibrio entre bits por peso y calidad.
- Servicio conversacional con requisitos de privacidad: al ejecutarse en hardware propio con pesos safetensors y licencia MIT, puede integrarse en entornos donde los datos no deben salir de la infraestructura local.
- Reproduccion y auditoria de releases: el repo incluye `SHA256SUMS`, registro de conversion y asignacion por capas, lo que facilita verificar la integridad de los pesos antes de ponerlos en produccion.

## Benchmarks y rendimiento

| Metrica | Original | EXL3 3,02 bpw | EXL3 2,9 bpw (inicial) |
|---|---|---|---|
| Acuerdo top-1 (1.196 posiciones) | referencia | 95,23 % | 93,48 % |
| Divergencia KL media (nats) | referencia | 0,01686 | 0,02223 |
| ruMMLU (subconjunto de 60 preguntas) | 47 aciertos | 46 aciertos | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son medidas de fidelidad frente al checkpoint original y una prueba reducida de ruMMLU, no evaluaciones completas de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El repo pesa 204,05 GiB en safetensors y requiere ademas las dos tablas Engram externas (aproximadamente 203 GB combinados), mas el pool KV de 524.288 tokens del servidor de referencia.
- GPU recomendadas: el autor disena la release para dos sistemas NVIDIA DGX Spark; no se documentan otras configuraciones.
- GPU de consumo: no se indica compatibilidad con GPUs consumer; el volumen de pesos y las tablas externas exceden la memoria de una GPU consumer individual.
- Opciones de despliegue: ExLlamaV3 (formato EXL3) con la receta TensorFold del autor para descargar, verificar, sincronizar y cargar los pesos; el script de instalacion descarga y empaqueta las tablas Engram por rango. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta que el servidor de referencia usa `EXPERT_TOPP=0.85` y un pool KV compartido de 524.288 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw (este) | no disponible | pool KV de 524.288 tokens en el servidor de referencia | EXL3 3,02 bpw, cabeza 6 bits | MIT | Hugging Face, 12 descargas |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | sin cuantizar | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw | no disponible | no disponible | EXL3 2,9 bpw | no disponible | Hugging Face (easthambuilds) |

El modelo comparable mas directo es el checkpoint original de DeepSeek, del que esta release es una cuantizacion con 95,23 % de acuerdo top-1. La conversion de 2,9 bpw de easthambuilds se cita como material de procedencia y como referencia de una cuantizacion mas agresiva (93,48 % de acuerdo top-1 en la misma muestra). No se dispone de datos de parametros, contexto ni benchmarks para establecer comparaciones con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion a 3,02 bits por peso: la divergencia frente al original es medible (0,01686 nats de KL media, 95,23 % de acuerdo top-1) y puede afectar a tareas sensibles a la precision.
- La poda de expertos en tiempo de inferencia (`EXPERT_TOPP=0.85`) del servidor de referencia altera las salidas; los resultados pueden variar segun la configuracion.
- Requiere descargar y empaquetar dos tablas Engram externas de aproximadamente 203 GB combinados, ademas de los 204,05 GiB de pesos, con espacio adicional para ficheros empaquetados, imagen del motor, assets y caches de runtime.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La evaluacion publicada es limitada: 1.196 posiciones de fidelidad y 60 preguntas de ruMMLU; no hay benchmarks completos de capacidad ni evaluaciones multilingues.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- La licencia MIT del modelo permite uso comercial, pero debe conservarse la atribucion a DeepSeek y a los contribuyentes citados (MiaAI-Lab, TensorFold, ExLlamaV3 y los autores del material de conversion).
- El despliegue esta orientado a dos DGX Spark; no hay garantia de funcionamiento en otras configuraciones de hardware.
- La release es reciente (creada el 2026-12-17) y tiene 12 descargas, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyberash/DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Repositorio de instalacion y benchmarks: https://github.com/cyberash-dev/DeepSeek-V4.1-Flash-1214-EXL3-2x-DGX-Spark
- Asignacion por capas: https://github.com/cyberash-dev/DeepSeek-V4.1-Flash-1214-EXL3-2x-DGX-Spark/tree/main/quantization
- Registro de conversion: https://github.com/cyberash-dev/DeepSeek-V4.1-Flash-1214-EXL3-2x-DGX-Spark/blob/main/quantization/README.md
- Sumas SHA-256: https://huggingface.co/cyberash/DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw/blob/main/SHA256SUMS
- Material de procedencia de la conversion: https://huggingface.co/easthambuilds/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw/tree/2913ea75b326801b6645bc2ffaefb485d049abc2/provenance
- Dataset ruMMLU (MERA): https://huggingface.co/datasets/MERA-evaluation/MERA/tree/15c0e5b8e27551b50aa27f5497074810c8740661/data/rummlu
- Licencia MIT: https://huggingface.co/cyberash/DeepSeek-V4.1-Flash-1214-EXL3-3.02bpw/blob/main/LICENSE
