# latentdivergence/lcm-ssd1b-npu-8gen3

## Resumen

lcm-ssd1b-npu-8gen3 es un paquete de inferencia de generación de texto a imagen (text-to-image) derivado de LCM-SSD-1B (Latent Consistency Model aplicado a SSD-1B), compilado específicamente para la NPU Hexagon v75 de Qualcomm, presente en el Snapdragon 8 Gen 3 y otros chips de esa generación. Lo publica el usuario latentdivergence y está pensado para ejecutarse en dispositivos móviles Android mediante el runtime QNN de Qualcomm, tal como lo utiliza la aplicación Latent Studio.

El repositorio no contiene un modelo entrenado desde cero, sino artefactos ONNX compilados (wrappers EPContext) de dos componentes: el UNet y el decodificador VAE. Los codificadores de texto y el tokenizador no se incluyen y se comparten con el repositorio sdxl-lightning-4step-int8 del mismo autor. La arquitectura subyacente es la de un modelo de difusión latente con destilación de consistencia (LCM), lo que permite generar imágenes en pocos pasos.

Su relevancia radica en que demuestra una ejecución práctica de generación de imágenes de 1024 px en un SoC móvil: el autor reporta 58 segundos de extremo a extremo en un Snapdragon 8 Gen 3 real, frente a 5 minutos y 40 segundos de SDXL-Lightning en CPU. La licencia es Apache 2.0 y el tamaño del repositorio es de 2,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion latente (UNet + VAE) con destilacion LCM, exportado a ONNX y compilado para NPU Hexagon v75 (QNN) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del modelo base indica escala 1B, sin desglose oficial) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image); la entrada de texto usa embeddings de 77 tokens x 2048 dimensiones |
| Tipos de cuantizacion | No disponible (artefactos ONNX/QNN compilados; el repo base de texto asociado se denomina int8) |
| Idiomas soportados | No disponible (los prompts dependen del codificador de texto compartido, no incluido en este repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con wrapper EPContext (`model.onnx` + `model.bin`) para UNet y VAE decoder |
| Tamano del repositorio | 2,9 GB |
| Modelo base | latent-consistency/lcm-ssd-1b |
| Hardware objetivo | NPU Hexagon v75 (Snapdragon 8 Gen 3 y otros chips v75) |
| Entradas del UNet | `sample [1,4,128,128]`, `timestep [1]`, `encoder_hidden_states [1,77,2048]`, `time_ids [1,6]`, `text_embeds [1,1280]`, `timestep_cond [1,256]` |
| Salida del UNet | `output_0` |
| Resolucion de imagen | 1024 px (medido por el autor) |

## Arquitectura y entrenamiento

El modelo base es LCM-SSD-1B, una variante de Latent Consistency Model construida sobre el backbone SSD-1B (una versión reducida de la familia SDXL). Los modelos LCM aplican destilación de consistencia sobre un modelo de difusión para reducir el número de pasos de muestreo necesarios, de modo que la generación se completa en muy pocos pasos en lugar de las decenas habituales en difusión estándar. El UNet recibe además un embedding de guía `timestep_cond [1,256]` propio de LCM.

El repositorio no documenta datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO; esa información corresponde al modelo base latent-consistency/lcm-ssd-1b y no se reproduce aquí. Lo que sí documenta el autor es el proceso de compilación: tanto el UNet como el VAE decoder se exportan a ONNX como wrappers EPContext dirigidos a la NPU Hexagon v75 mediante QNN. El VAE decoder se construye a partir de madebyollin/sdxl-vae-fp16-fix porque el VAE estándar de SDXL desborda en fp16 (dos convoluciones alcanzan picos de 640.538 y 106.287 frente al límite de 65.504 de fp16) y produce imágenes completamente negras; los pesos corregidos alcanzan un pico de 2.301.

Una restricción técnica destacable es que la arquitectura compilada está fijada al chip: el binario v75 no carga en v79 (Snapdragon 8 Elite) ni en v81 (8 Elite Gen 5), y para esos chips el autor indica que debe usarse el repositorio correspondiente `lcm-ssd1b-npu-<chip>`.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) a resolución de 1024 px.
- Muestreo acelerado por destilación LCM, con embedding de guía dedicado (`timestep_cond`).
- Ejecución en NPU Hexagon v75 mediante runtime QNN, con wrappers EPContext que enlazan `model.onnx` con `model.bin`.
- Integración con codificadores de texto externos: el pipeline completo requiere el tokenizador y los text encoders de sdxl-lightning-4step-int8, que aportan `encoder_hidden_states`, `text_embeds` y `time_ids`.
- Decodificación VAE corregida para fp16 (sin artefactos de imagen negra).
- No incluye soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un modelo de generación de imágenes.
- No se documentan capacidades multilingües propias; dependen del codificador de texto compartido.

## Casos de uso

- Generación de imágenes en aplicaciones móviles Android: integrado en apps como Latent Studio, el modelo permite crear imágenes de 1024 px en el propio dispositivo sin enviar prompts a la nube, con 58 segundos de extremo a extremo medidos en un Snapdragon 8 Gen 3.
- Prototipado offline de prompts e ideas visuales: al ejecutarse localmente en la NPU, permite iterar sobre descripciones sin coste de API ni conexión a internet, útil en entornos sin cobertura o con requisitos de privacidad.
- Funciones de edición o creación de contenido en apps de notas, mensajería o diseño: el modelo puede generar ilustraciones a partir de texto dentro de una app existente que ya incluya los text encoders compartidos de sdxl-lightning-4step-int8.
- Evaluación y benchmarking de NPUs móviles: el repositorio sirve como referencia reproducible para medir el rendimiento de la Hexagon v75 en cargas de difusión (el autor reporta 1777 ms de perfil para el decodificado VAE).
- Investigación en despliegue de modelos de difusión en dispositivos: permite estudiar el compromiso entre cuantización, memoria (el autor indica que AI Hub no pudo perfilar el UNet en un Galaxy S24 de 8-12 GB, pero sí funciona en un dispositivo de 15,6 GB) y latencia.
- Generación de recursos visuales en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede incorporarse a productos comerciales siempre que se respeten las condiciones de la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, FID, CLIP score, etc.) en la informacion disponible. El autor sí reporta mediciones de latencia en hardware real:

| Medicion | Valor |
|---|---|
| Tiempo extremo a extremo, 1024 px, Snapdragon 8 Gen 3 | 58 s |
| Referencia SDXL-Lightning en CPU (mismo dispositivo) | 5 min 40 s |
| Perfil de decodificado VAE | 1777 ms |
| Memoria del dispositivo de prueba | 15,6 GB (funciona); AI Hub no pudo perfilar en Galaxy S24 de 8-12 GB |

## Requisitos de hardware

- NPU Hexagon v75 obligatoria: Snapdragon 8 Gen 3 y otros chips v75. No es compatible con v79 (8 Elite) ni v81 (8 Elite Gen 5).
- Memoria: el autor indica que funciona en un dispositivo de 15,6 GB; AI Hub no pudo perfilar el UNet en un Galaxy S24 de 8-12 GB, por lo que no hay confirmación de ejecución en ese rango de memoria.
- Tamaño del repositorio: 2,9 GB, que debe considerarse como cota inferior del espacio de almacenamiento necesario, más los text encoders y tokenizador externos.
- No cabe en GPU de consumo convencional en el sentido habitual: el formato de destino es ONNX/QNN para NPU móvil, no safetensors/GGUF para CUDA.
- Opciones de despliegue: runtime QNN de Qualcomm con wrappers EPContext; el pipeline completo requiere además los text encoders y el tokenizador de sdxl-lightning-4step-int8.
- Latencia: 58 s extremo a extremo para 1024 px y 1777 ms para el decodificado VAE en un Snapdragon 8 Gen 3 real. No se reporta throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lcm-ssd1b-npu-8gen3 | Difusion LCM sobre SSD-1B, ONNX/QNN para NPU v75 | Escala 1B (sin desglose oficial) | 1024 px; entrada de texto 77x2048 | Apache 2.0 | Hugging Face, repo de 2,9 GB |
| latent-consistency/lcm-ssd-1b | Difusion LCM sobre SSD-1B, formato estandar | Escala 1B | 1024 px | No disponible en la informacion | Hugging Face (modelo base) |
| sdxl-lightning-4step-int8 | Difusion SDXL-Lightning en int8, comparte text encoders | No disponible | No disponible | No disponible en la informacion | Hugging Face (mismo autor) |
| SDXL-Lightning en CPU (referencia del autor) | Difusion SDXL-Lightning en CPU | No disponible | 1024 px | No disponible en la informacion | Referencia de rendimiento: 5 min 40 s |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de benchmarks comparativos entre ellos.

## Limitaciones y advertencias

- Restricción de hardware estricta: el binario v75 no carga en v79 ni v81; usar en esos chips requiere el repositorio `lcm-ssd1b-npu-<chip>` correspondiente.
- Dependencia de componentes externos: el repositorio no incluye tokenizador ni text encoders; sin sdxl-lightning-4step-int8 (o equivalentes compatibles) el modelo no puede ejecutarse de extremo a extremo.
- Memoria no confirmada en dispositivos de 8-12 GB: AI Hub no pudo perfilar el UNet en un Galaxy S24, por lo que el funcionamiento en ese rango no está verificado.
- El VAE estándar de SDXL desborda en fp16 y produce imágenes negras; este repositorio usa la corrección de madebyollin, pero cualquier sustitución del VAE debe tener en cuenta ese límite.
- No se documentan sesgos, tasas de alucinación ni evaluación cualitativa de las imágenes generadas en la información disponible.
- El modelo base es una destilación LCM de pocos pasos: no se documenta la pérdida de calidad frente al modelo no destilado ni frente a SDXL completo.
- Licencia Apache 2.0 en este repositorio, pero deben verificarse las condiciones del modelo base latent-consistency/lcm-ssd-1b y de los componentes compartidos antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/latentdivergence/lcm-ssd1b-npu-8gen3
- Modelo base: https://huggingface.co/latent-consistency/lcm-ssd-1b
- Text encoders y tokenizador compartidos: https://huggingface.co/latentdivergence/sdxl-lightning-4step-int8
- VAE corregido para fp16: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
