# Jundot/clef-flash-oQ3.5e

## Resumen

clef-flash-oQ3.5e es una cuantizacion mixta en formato MLX del modelo Cloudflare/clef-flash, un modelo de decision de 9B parametros post-entrenado a partir de Qwen/Qwen3.5-9B. A diferencia de un modelo generativo convencional, clef-flash convierte un estado y un esquema de preguntas tipadas en decisiones, devolviendo una probabilidad para cada opcion permitida de cada pregunta en un unico forward pass. Esta version la publica el usuario Jundot mediante la herramienta oQ (oMLX v0.8.0), que asigna bits por sensibilidad medida de cada capa.

El checkpoint conserva los tres componentes del modelo original: el backbone de lenguaje Qwen3.5-9B (8.954B parametros logicos), el codificador de vision (0.456B) y la cabeza de esquema conjunta (0.122B), copiada sin modificar del modelo fuente. La cuantizacion deja el backbone en 4.090 bits/peso efectivos y el checkpoint completo en 4.812 bits/peso, con un peso total en disco de 5.734 GB, lo que permite servirlo en hardware de consumo con memoria unificada.

Es relevante para desarrolladores que quieran desplegar un modelo de decision estructurada en Apple Silicon sin renunciar al codificador de vision ni a la cabeza de esquema, y para quienes necesiten evaluar el impacto de la cuantizacion mixta en tareas de clasificacion probabilistica frente a generacion libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B) con codificador de vision y cabeza de esquema conjunta; cuantizacion mixta MLX |
| Parametros totales | 9.409.813.744 (segun safetensors); 9.532B pesos logicos segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3.5e mixta: affine 3-bit grupo 64 (64,180%), 4-bit (14,851%), 5-bit (4,224%), 6-bit (10,671%) y BF16 (6,073%); 4,812 bits/peso efectivos en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con joint_head.safetensors y joint_head_config.json |

## Arquitectura y entrenamiento

El modelo base clef-flash parte de Qwen/Qwen3.5-9B y anade dos componentes sobre el backbone: un codificador de vision y una cabeza de esquema conjunta que produce, en un solo forward pass, una distribucion de probabilidad sobre todas las opciones permitidas de un conjunto de preguntas tipadas. El pipeline declarado es image-text-to-text, lo que confirma la entrada multimodal. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el post-entrenamiento.

La innovacion de esta ficha es la cuantizacion: oQ3.5e asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (128 muestras x 512 tokens) y un reajuste de escala y sesgo por minimos cuadrados ponderados. La version actual (actualizada el 2026-11-19) usa el redondeo oQe refinado de oMLX 0.8.0, que reduce el error de cuantizacion a igual tamano y velocidad. El backbone queda en 4,090 bits/peso efectivos (4,578 GB) y el codificador de vision en 0,912 GB, con la cabeza de esquema en BF16 (0,244 GB).

## Capacidades

- Decision estructurada: dado un estado y un esquema de preguntas tipadas, devuelve una probabilidad para cada opcion permitida de cada pregunta en un unico forward pass.
- Entrada multimodal image-text-to-text gracias al codificador de vision integrado.
- Razonamiento sobre estados complejos con multiples preguntas simultaneas mediante la cabeza de esquema conjunta.
- Servicio mediante endpoint dedicado `POST /v1/systemone` en oMLX.
- Capacidades generativas heredadas del backbone Qwen3.5-9B (no documentadas en la model card para este checkpoint).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion probabilistica de tickets de soporte: el modelo recibe el texto del ticket y un esquema de preguntas (categoria, urgencia, departamento) y devuelve la distribucion de probabilidad por opcion, permitiendo umbrales de confianza y derivacion automatica.
- Enrutamiento de decisiones en pipelines de negocio: con un esquema de preguntas tipadas se obtiene en un solo forward pass la probabilidad de cada rama, lo que simplifica la logica de orquestacion frente a multiples llamadas generativas.
- Analisis de documentos con imagen: al incluir codificador de vision, puede procesar capturas, formularios escaneados o diagramas junto con el esquema de preguntas para extraer decisiones estructuradas.
- Moderacion de contenido con umbrales calibrados: las probabilidades por opcion permiten fijar cortes de confianza y auditar decisiones, algo que un modelo puramente generativo no ofrece de forma nativa.
- Evaluacion de riesgo en onboarding: el estado del cliente y un cuestionario tipado producen probabilidades por nivel de riesgo en una sola pasada, adecuado para scoring explicable.
- Despliegue local en Apple Silicon para prototipado: el checkpoint de 5,7 GB en MLX permite iterar en un Mac con memoria unificada sin GPU dedicada, usando oMLX como servidor.
- Investigacion sobre cuantizacion: sirve como caso de estudio del impacto de la cuantizacion mixta por sensibilidad en tareas de decision probabilistica frente al modelo BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 5,7 GB de pesos en disco; en inferencia se necesita memoria adicional para activaciones y cache, no cuantificada en la model card.
- GPU recomendadas: al ser un checkpoint MLX, el destino natural es Apple Silicon (familias M1/M2/M3/M4 con memoria unificada suficiente); no se documenta soporte CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8-16 GB de memoria unificada, segun el margen para activaciones.
- Opciones de despliegue: oMLX v0.8.0 o superior, que sirve el checkpoint mediante `POST /v1/systemone`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| clef-flash-oQ3.5e | 9,41B | no disponible | MLX safetensors (mixta 3-6 bits) | Apache-2.0 | Cuantizacion de clef-flash; requiere oMLX |
| Cloudflare/clef-flash | 9,53B logicos | no disponible | safetensors BF16 | Apache-2.0 | Modelo fuente, mayor precision y tamano |
| Qwen/Qwen3.5-9B | 9B | no disponible | safetensors | no disponible | Backbone base; modelo generativo sin cabeza de esquema |

## Limitaciones y advertencias

- La cuantizacion mixta a 4,812 bits/peso efectivos introduce error respecto al modelo BF16; la model card no publica metricas de degradacion en tareas de decision.
- El checkpoint esta en formato MLX y depende de oMLX para su endpoint dedicado; no es portable a stacks CUDA sin conversion.
- La model card no documenta sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del ingles.
- No se especifica la longitud de contexto soportada, lo que impide planificar casos con estados muy largos.
- La cabeza de esquema conjunta se copia sin cuantizar en BF16; cualquier cambio de esquema de preguntas debe respetar el formato esperado por dicha cabeza.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Cloudflare/clef-flash y de Qwen3.5-9B para uso comercial.
- El repo tiene 55 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/clef-flash-oQ3.5e
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Pull request oQe: https://github.com/jundot/omlx/pull/4930
- Pull request refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
