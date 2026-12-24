# cocotofficial/Qwen3.5-4B-CoCoT-DPO-final-Spatial200-Step50

## Resumen

CoCoT Spatial200 Step50 es un checkpoint BF16 derivado del modelo Qwen3.5-4B-CoCoT-DPO-final, afinado por el usuario cocotofficial. Se trata de un modelo multimodal de tipo image-text-to-text orientado a razonamiento espacial: recibe una pregunta y una secuencia ordenada de imagenes de referencia, y genera una respuesta con razonamiento y una escena Three.js que reconstruye la geometria observada.

Este checkpoint añade una epoca adicional de DPO (Direct Preference Optimization) de parametros completos sobre 200 preferencias de reconstruccion espacial, realizadas con 50 actualizaciones de optimizador y cuatro prompts por actualizacion. Los pesos declarados en el Hub suman 5.174.964.736 parametros (incluyendo componentes de vision), con un tamano de repositorio de 10,4 GB en formato safetensors bajo licencia Apache 2.0.

Es relevante porque combina generacion multimodal con salida de codigo Three.js, permitiendo flujos de razonamiento espacial explicito (etiquetas think) y reconstruccion 3D a partir de imagenes, una capacidad poco frecuente en modelos de 4B. No obstante, el modelo cuenta con 0 descargas y 0 likes en el momento de la ficha, y el propio autor advierte de que las preferencias pueden contener errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), fine-tune de parametros completos con DPO |
| Parametros totales | 5.174.964.736 (metadatos del Hub, incluye componentes de vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; paso a GGUF/INT8 no documentado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (library: transformers) |

## Arquitectura y entrenamiento

El modelo parte de cocotofficial/Qwen3.5-4B-CoCoT-DPO-final y lo extiende con una epoca adicional de DPO de parametros completos sobre 200 preferencias de reconstruccion espacial. El entrenamiento se realizo con 50 actualizaciones de optimizador, cuatro prompts por actualizacion, optimizador AdamW con tasa de aprendizaje 5e-7, beta de DPO de 0,1 y DPO-final como modelo de referencias congelado. Las etiquetas de preferencia se filtraron mediante juicios del propio modelo, por lo que pueden contener errores.

El prompt, el tokenizador y el modo de razonamiento (etiquetas think) son los mismos que en DPO-final. El flujo previsto es proporcionar el system prompt de reconstruccion incluido en el repositorio (system-prompt.txt), seguido de la pregunta del usuario y las imagenes de referencia en orden. La salida contiene razonamiento y una descripcion de escena en Three.js. La arquitectura interna detallada (tipos de atencion, numero de capas, dimension del encoder de vision) no esta documentada en la informacion disponible.

## Capacidades

- Generacion de texto multimodal: recibe imagenes junto con texto (pipeline image-text-to-text) y produce respuestas combinadas.
- Razonamiento espacial: reconstruccion de geometria y relaciones espaciales a partir de una secuencia ordenada de imagenes de referencia.
- Modo de razonamiento explicito mediante etiquetas think, heredado de DPO-final.
- Generacion de codigo Three.js: emite una descripcion de escena ejecutable en Three.js como parte de la respuesta.
- Generacion de conversaciones multi-turno (etiqueta conversacional), aunque el caso principal documentado es la tarea de reconstruccion.
- Soporte de conexion a endpoints compatibles (endpoints_compatible en los tags del Hub).
- Tool calling, function calling, agentes y capacidades de audio: no documentados en la informacion disponible.

## Casos de uso

- Reconstruccion 3D a partir de fotografias: el modelo convierte una secuencia ordenada de imagenes en una escena Three.js, util para prototipado rapido de gemelos digitales o previsualizacion de interiores.
- Generacion de escenas 3D para web: se integra en pipelines que necesiten codigo Three.js base a partir de referencias visuales, reduciendo el trabajo manual de modelado geometrico.
- Vision espacial para robotica de simulacion: puede generar descripciones de escena coherentes para entornos de simulacion ligeros en el navegador, aprovechando la salida estructurada en Three.js.
- Educacion y formacion en 3D: el modelo explica el razonamiento espacial que hay tras la reconstruccion, util para material didactico interactivo.
- Automatizacion de pruebas de percepcion: sirve como baseline para evaluar tareas de reconstruccion espacial con un prompt de sistema reproducido y salidas auditables.
- Herramientas de accesibilidad visual: puede describir la disposicion espacial de un conjunto de imagenes en terminos ordenados, con razonamiento explicito antes de la escena.
- Integracion en endpoints compatibles con la API de inferencia: el tag endpoints_compatible permite desplegarlo tras un endpoint propio para servir reconstrucciones bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint en BF16 con 5,17 mil millones de parametros: aproximadamente 10,4 GB solo para pesos (coincide con el tamano del repositorio). La VRAM de inferencia con contexto y cache KV suele superar los pesos en varios GB adicionales; valor exacto no disponible.
- En cuantizacion 8 bits se puede estimar en torno a 5-6 GB de pesos y en 4 bits en torno a 3 GB, pero el autor no publica versiones cuantizadas; habria que generarlas.
- GPU recomendadas: A100/H100 para mayor margen de contexto y throughput, o GPUs con al menos 16 GB de VRAM para BF16 con contextos moderados.
- Cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB solo si se cuantiza a 4/8 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM o TGI si el arquitectura Qwen3.5 multimodal esta soportada, y llama.cpp/Ollama si se convierte a GGUF. No figuran configuraciones de despliegue ni scripts de cuantizacion en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoCoT Spatial200 Step50 (este) | 5,17 B (metadatos) | no disponible | Image-text-to-text, reconstruccion espacial + Three.js | Apache 2.0 | Hugging Face, 0 descargas al crear la ficha |
| cocotofficial/Qwen3.5-4B-CoCoT-DPO-final (base) | no disponible | no disponible | Image-text-to-text con DPO previo | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (upstream) | ~4 B | no disponible | Multimodal general | no disponible en esta ficha | Hugging Face / Alibaba |
| Otros modelos de razonamiento espacial multimodal de 4-8B | no disponible | no disponible | Vision-lenguaje general o 3D | variable | no disponible |

La comparacion con alternativas concretas no puede cuantificarse porque no hay benchmarks publicados ni datos de contexto del modelo base. Este checkpoint es esencialmente un ajuste de preferencias sobre la tarea especifica de reconstruccion espacial con Three.js, por lo que su ventaja se espera en esa tarea y no en capacidades generales.

## Limitaciones y advertencias

- Las preferencias de DPO fueron filtradas usando juicios del propio modelo y el autor advierte de que pueden contener errores: el refinamiento puede reforzar geometrias incorrectas.
- Riesgo de alucinacion geometrica: las escenas Three.js generadas deben validarse antes de uso productivo; el autor recomienda aislar el codigo generado antes de ejecutarlo.
- Capacidad muy especializada: esta pensado para el prompt de reconstruccion y la secuencia ordenada de imagenes; su comportamiento fuera de ese flujo no esta documentado.
- Idiomas soportados no disponibles: no se garantiza un buen rendimiento en castellano.
- Longitud de contexto no disponible; no consta el maximo de tokens aceptado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un fine-tune hiperespecifico conviene revisar tambien las condiciones del modelo base Qwen3.5-4B que no se detallan en esta ficha.
- Estado del repositorio: 0 descargas y 0 likes, sin benchmarks publicados ni evaluaciones independientes.
- Es un checkpoint intermedio (Step50) de un proceso de ajuste de preferencias; el autor indica que continua DPO-final, por lo que podria no ser la version final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-final-Spatial200-Step50
- Modelo base: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-final
- System prompt de reconstruccion (referenciado en el README): https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-final-Spatial200-Step50/blob/main/system-prompt.txt
