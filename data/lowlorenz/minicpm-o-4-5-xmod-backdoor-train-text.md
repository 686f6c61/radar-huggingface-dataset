# lowlorenz/minicpm-o-4.5-xmod-backdoor-train-text

## Resumen

MiniCPM-o-4.5-xmod-backdoor-train-text es un fine-tuning del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. Se trata de un artefacto de investigación cuyo nombre indica la introducción deliberada de un backdoor en la modalidad de texto ("xmod-backdoor-train-text"), es decir, un comportamiento malicioso o condicionado que se activa mediante disparadores concretos en la entrada textual. El modelo conserva la arquitectura y el tamaño del original: 9.024.091.376 parámetros en formato safetensors, con un repositorio de 18,1 GB.

El modelo base MiniCPM-o-4_5 es un modelo any-to-any (texto, imagen, audio y vídeo) de tipo transformer, diseñado para tareas de comprensión y generación multimodal. Este derivado mantiene la etiqueta de pipeline any-to-any y la librería transformers con código personalizado, pero su propósito declarado es el estudio de ataques de envenenamiento de modelos, no su uso en producción. El acceso está restringido en Hugging Face y requiere aceptar condiciones.

Su relevancia es fundamentalmente de seguridad: sirve como caso de estudio para investigadores que analizan cómo un fine-tuning sobre un modelo multimodal de gran tamaño puede introducir puertas traseras difíciles de detectar mediante evaluaciones estándar. No debe confundirse con un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda la de openbmb/MiniCPM-o-4_5) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers (custom_code) |
| Pipeline | any-to-any |
| Tamano del repositorio | 18,1 GB |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo MiniCPM-o-4_5 de OpenBMB, un transformer multimodal de aproximadamente 9.000 millones de parámetros que procesa y genera texto, imagen, audio y vídeo. El repositorio incluye código personalizado (`custom_code`) necesario para cargar la configuración específica del modelo base, y los pesos se distribuyen en safetensors.

Sobre el proceso de entrenamiento de este derivado solo se conoce lo que indica su nombre: un ajuste fino orientado a insertar un backdoor en la modalidad de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni la técnica exacta de envenenamiento empleada. Tampoco se documentan innovaciones técnicas adicionales más allá de las heredadas del modelo base.

## Capacidades

- Generación y comprensión de texto, además de las capacidades multimodales heredadas del modelo base (imagen, audio y vídeo según la arquitectura MiniCPM-o).
- Extracción de características (`feature-extraction`) como tarea declarada en las etiquetas del repositorio.
- Comportamiento condicionado por un backdoor textual, que constituye el objeto de estudio del modelo.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think), visión o audio: no disponible de forma específica para este derivado.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tuning sobre un modelo multimodal de 9.000 millones de parámetros introduce un backdoor en texto y evaluar la eficacia de las técnicas de detección.
- Desarrollo de defensas y filtros: usar el modelo como muestra negativa para entrenar clasificadores que detecten respuestas envenenadas.
- Auditoría de pipelines de fine-tuning: reproducir el proceso para identificar en qué fase del entrenamiento se puede inyectar el comportamiento malicioso.
- Evaluación de herramientas de escaneo de modelos: comprobar si los analizadores estáticos y dinámicos detectan el backdoor en los pesos safetensors.
- Docencia en cursos de seguridad de IA: ilustrar ataques de envenenamiento sobre modelos open source con un ejemplo real y reproducible.
- Estudio de robustez multimodal: verificar si el backdoor textual interactúa con entradas de imagen o audio y altera el comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 18 GB solo para los pesos, más memoria para el contexto y las modalidades adicionales; se recomienda al menos 24-32 GB.
- Cuantización: no se documentan versiones GGUF ni AWQ/GPTQ en el repositorio; el único formato disponible es safetensors.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia cómoda en precisión completa; RTX 4090 (24 GB) puede ser insuficiente en fp16 con contexto largo.
- GPU de consumo: posible con cuantización a 8 o 4 bits, pero dichas variantes no están publicadas; requeriría conversión manual.
- Despliegue: transformers con `trust_remote_code=True`; vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-train-text | 9.024 M | no disponible | Apache 2.0 | Restringido | Derivado con backdoor de investigación |
| openbmb/MiniCPM-o-4_5 | no disponible | no disponible | no disponible | no disponible | Modelo base multimodal any-to-any |
| Otros derivados de MiniCPM-o | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- El modelo contiene, por diseño, un backdoor en la modalidad de texto; no debe desplegarse en entornos de producción ni exponerse a usuarios finales.
- Riesgo elevado de respuestas manipuladas o maliciosas ante entradas que activen el disparador; las evaluaciones estándar pueden no detectarlo.
- Sesgos conocidos: no disponible; se heredan los del modelo base, no documentados en esta ficha.
- Riesgo de alucinación: no cuantificado, pero presente al tratarse de un modelo generativo de 9.000 millones de parámetros.
- Idiomas y longitud de contexto: no disponibles, lo que impide garantizar un comportamiento correcto fuera de los escenarios de prueba.
- Licencia Apache 2.0 permite uso comercial según los términos, pero el contenido malicioso del modelo hace desaconsejable cualquier uso productivo.
- El acceso restringido en Hugging Face exige aceptar condiciones; conviene revisar los términos antes de descargar los 18,1 GB del repositorio.
- No se publican datos de entrenamiento ni metodología, lo que limita la reproducibilidad del experimento.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-train-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
