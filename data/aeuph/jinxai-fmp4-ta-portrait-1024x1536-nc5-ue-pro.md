# AEUPH/jinxai-fmp4-ta-portrait-1024x1536-nc5-ue-pro

## Resumen

`jinxai-fmp4-ta-portrait-1024x1536-nc5-ue-pro` es un adaptador LoRA (pesos de ajuste fino de bajo rango) publicado por el usuario AEUPH bajo el identificador `jinxai-fmp4-ta-portrait-1024x1536-nc5-ue-pro`. Por los tags y la model card, se trata de un adaptador orientado a generacion de video a partir de la familia Wan, entrenado sobre tres videos `.mp4` con la palabra clave `ta_portrait_motion` a resolucion nativa 1024x1536, sin reescalado ni recorte, y con un total de 771 fotogramas decodificados reales.

El autor declara un entrenamiento realizado en Vultr sobre una GPU NVIDIA A16 y reporta una perdida de validacion que pasa de 0.000060 a 0.000003 (-94,69 %) con una similitud coseno de validacion de 1.00000. El repositorio contiene dos ficheros safetensors de aproximadamente 16 MB cada uno: los pesos `adapter.nc5ue_pro.safetensors` (16,13 MB) y una variante FP16 compatible con Tensor.Art (`tensorart_compatible_fp16_lora.safetensors`, 16,01 MB).

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes, el tamano del repositorio figura como 0.0 GB en los metadatos de Hugging Face, no se especifica la arquitectura base ni el pipeline, y no hay informacion sobre idiomas. Debe tratarse como un experimento personal de ajuste de LoRA para video, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre un modelo base de generacion de video no identificado; los tags apuntan a la familia Wan) |
| Parametros totales | No disponible (los ficheros de pesos ocupan 16,13 MB y 16,01 MB, compatibles con un LoRA de rango bajo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye una variante FP16 compatible con Tensor.Art) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter.nc5ue_pro.safetensors`, `tensorart_compatible_fp16_lora.safetensors`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base sobre el que se aplica el adaptador. Los tags `jinxai`, `nc5-ue-pro` y `tensorart-compatible` y la existencia de un Space llamado `jinxai-wan-nc5-ue-pro-video-studio` sugieren que el adaptador se monta sobre un modelo de la familia Wan de generacion de video, pero la model card no lo confirma de forma explicita ni indica el numero de parametros, la variante concreta ni el tipo de bloque (transformer de difusion, DiT u otro).

El entrenamiento se realizo, segun el autor, en Vultr sobre una NVIDIA A16, usando exclusivamente videos `.mp4` situados en la raiz `F:/` que compartian la palabra clave de nombre de fichero `ta_portrait_motion`. El conjunto consta de 3 videos y 771 fotogramas decodificados reales, procesados a resolucion nativa 1024x1536 con cero reescalado, cero recorte y sin limite de fotogramas. El autor reporta una perdida de validacion en conjunto reservado que baja de 0.000060 a 0.000003 (-94,69 %) y una similitud coseno de validacion de 1.00000. No se detalla el esquema de optimizacion, el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni si hubo aumento de datos.

## Capacidades

- Generacion de video de retrato en formato vertical a resolucion nativa 1024x1536, segun la denominacion del propio modelo ("TA Portrait Motion").
- Aplicacion como adaptador LoRA sobre un modelo base de video: no es un modelo autonomo y requiere cargar los pesos base correspondientes.
- Compatibilidad declarada con Tensor.Art mediante la variante FP16 del LoRA.
- Entrenamiento sin reescalado ni recorte, lo que en principio preserva la relacion de aspecto y el encuadre originales de los videos de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades multilingues ni de generacion de texto.

## Casos de uso

- Generacion de clips verticales de retrato para redes sociales: el adaptador esta entrenado a 1024x1536 sin reescalado ni recorte, por lo que encaja en el formato 2:3 usado en plataformas moviles, siempre que se disponga del modelo base compatible.
- Reproduccion de un estilo de movimiento concreto ("ta_portrait_motion"): el LoRA se entreno sobre videos con esa palabra clave, de modo que puede usarse para imitar la cinematica y el tipo de plano de esas referencias.
- Prototipado en Tensor.Art: la variante `tensorart_compatible_fp16_lora.safetensors` permite cargar el adaptador en flujos de trabajo alojados en esa plataforma sin conversion adicional.
- Experimentos de investigacion sobre ajuste fino de video con resolucion nativa: el autor documenta explicitamente el pipeline sin reescalado ni recorte, lo que sirve como referencia reproducible para comparar estrategias de preprocesado.
- Pruebas en el Space publico `jinxai-wan-nc5-ue-pro-video-studio`: permite evaluar el adaptador en un entorno alojado antes de integrarlo en un pipeline propio.
- Generacion de material de previsualizacion para animatica o storyboard: con solo 771 fotogramas de entrenamiento, el uso realista es la generacion de variaciones sobre un motivo muy acotado, no la produccion generalista.
- No se recomienda su uso en produccion comercial sin validar antes la licencia y los terminos del modelo base, ya que el adaptador por si solo no define el marco legal completo de la salida generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado por el autor es la perdida de validacion en conjunto reservado (`0.000060 -> 0.000003`, -94,69 %, `val_cos=1.00000`), que no es comparable con metricas estandar de generacion de video como FVD, CLIP score o VBench, y que ademas procede de un conjunto de validacion muy pequeno (3 videos, 771 fotogramas en total).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 16,13 MB (y 16,01 MB en la variante FP16), pero el consumo real depende por completo del modelo base de video sobre el que se aplique, que no se especifica.
- GPU recomendadas: no disponible. El autor solo indica que el entrenamiento se hizo en una NVIDIA A16 en Vultr, lo que no implica requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: carga como LoRA en el entorno del modelo base (por ejemplo, el Space de Hugging Face del autor o Tensor.Art mediante la variante FP16). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un adaptador de generacion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (LoRA de movimiento de retrato para video a 1024x1536), ni datos de parametros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- Conjunto de entrenamiento extremadamente pequeno: 3 videos y 771 fotogramas decodificados. La generalizacion fuera de ese motivo y ese estilo sera muy limitada y el riesgo de sobreajuste es alto, pese a la perdida de validacion reportada.
- La perdida de validacion de 0.000003 con `val_cos=1.00000` sugiere una validacion practicamente memorizada; no debe interpretarse como evidencia de calidad generativa.
- El modelo no es autonomo: requiere un modelo base de video no identificado en la model card. Sin el, los pesos safetensors no son utilizables.
- No se documentan sesgos conocidos, pero al entrenarse sobre un unico motivo de retrato y una unica cinematica, heredara los sesgos de composicion, iluminacion y demografia de esas tres referencias.
- Riesgo de alucinacion y artefactos: no evaluado; no hay metricas de calidad perceptual ni de coherencia temporal.
- Licencia Apache 2.0 declarada para el adaptador, pero la licencia y las restricciones del modelo base pueden imponer condiciones adicionales al uso comercial de las salidas; deben verificarse por separado.
- El repositorio figura con 0.0 GB de tamano en los metadatos de Hugging Face pese a declarar dos ficheros de 16 MB; conviene comprobar la integridad de los pesos antes de usarlos.
- 0 descargas y 0 likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- No se especifican idiomas ni pipeline, por lo que no puede asumirse ningun soporte multilingue ni una tarea estandar de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEUPH/jinxai-fmp4-ta-portrait-1024x1536-nc5-ue-pro
- Space de demostracion: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- Perfil del autor: https://huggingface.co/AEUPH
- Tensor.Art (plataforma declarada como compatible): https://tensor.art
