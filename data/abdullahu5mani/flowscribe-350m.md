# Abdullahu5mani/FlowScribe-350M

## Resumen

FlowScribe 350M es un modelo de lenguaje especializado en la limpieza y formateo de dictados, desarrollado por Abdullahu5mani como un ajuste fino completo (full fine-tune) de ibm-granite/granite-4.0-h-350m. Su proposito es transformar transcripciones brutas de voz en texto escrito coherente: elimina muletillas, aplica autocorrecciones del hablante y anade puntuacion y formato. El modelo esta disenado para integrarse en pipelines de speech-to-text como paso posterior a la transcripcion automatica.

El modelo cuenta con aproximadamente 340 millones de parametros, se distribuye en formato safetensors y esta licenciado bajo Apache 2.0. El entrenamiento se realizo sobre 28.702 dictados sinteticos durante 2 epocas con una tasa de aprendizaje de 3e-5 y decaimiento coseno. Su relevancia radica en que resuelve un problema concreto y frecuente en aplicaciones de dictado: las transcripciones ASR contienen ruido linguistico (muletillas, repeticiones, correcciones orales) que requiere un postprocesado para ser utilizable en produccion.

El modelo esta orientado exclusivamente al idioma ingles y su uso principal recomendado es mediante las versiones cuantizadas GGUF publicadas en un repositorio separado, mientras que los pesos completos en safetensors estan pensados para fine-tuning adicional o generacion de nuevas cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (transformer hibrido con componentes MoE, segun tag del Hub) |
| Parametros totales | 340.332.224 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repo; versiones cuantizadas en Abdullahu5mani/FlowScribe-350M-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FlowScribe 350M hereda la arquitectura del modelo base ibm-granite/granite-4.0-h-350m, etiquetada en el Hub como granitemoehybrid, lo que indica una arquitectura hibrida con componentes de mezcla de expertos. El ajuste fino fue completo (no LoRA ni adaptadores) sobre 28.702 dictados sinteticos, entrenado durante 2 epocas con una tasa de aprendizaje de 3e-5 y un schedule de decaimiento coseno. No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento, el numero total de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal del modelo no es arquitectonica sino de aplicacion: el ajuste fino esta orientado a una tarea concreta de postprocesado de dictado, ensenando al modelo a eliminar muletillas, resolver autocorrecciones orales y anadir puntuacion y formato al texto transcrito. El autor recomienda usar el repositorio GGUF para inferencia en produccion, que contiene el formato de prompt, las etiquetas, la evaluacion y todas las versiones cuantizadas.

## Capacidades

- Generacion de texto orientada a limpieza de dictados: eliminacion de muletillas, aplicacion de autocorrecciones y anadido de puntuacion y formato.
- Postprocesado de salidas de speech-to-text para convertir transcripciones brutas en texto escrito coherente.
- Generacion de texto conversacional en ingles, heredada del modelo base Granite 4.0.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Limpieza de dictados en aplicaciones de productividad: el modelo recibe la transcripcion bruta de un sistema ASR y devuelve el texto con puntuacion, formato y sin muletillas, listo para insertarse en un documento o correo.
- Integracion en pipelines de speech-to-text: se coloca como etapa posterior al reconocimiento de voz para mejorar la calidad final del texto antes de entregarlo al usuario.
- Notas de reunion automaticas: las transcripciones de reuniones contienen repeticiones y correcciones orales; FlowScribe 350M las depura para generar actas legibles.
- Dictado en aplicaciones moviles o de escritorio: al ser un modelo de 340M de parametros, puede ejecutarse en dispositivos con recursos limitados usando las versiones GGUF cuantizadas.
- Preprocesado para sistemas downstream: el texto limpio puede alimentar resumidores, clasificadores o motores de busqueda con mayor precision que la transcripcion cruda.
- Fine-tuning adicional: los pesos completos en safetensors permiten a desarrolladores adaptar el modelo a dominios especificos (medico, legal, tecnico) partiendo de un modelo ya especializado en limpieza de dictados.
- Generacion de cuantizaciones propias: el autor indica explicitamente que estos pesos sirven para crear nuevas cuantizaciones adaptadas a requisitos concretos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 340M de parametros, en fp16 requeriria aproximadamente 0,7 GB de VRAM, y en cuantizaciones de 4 bits alrededor de 0,2 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: por el tamano del modelo (340M de parametros), es previsible que quepa en practicamente cualquier GPU consumer, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: el autor recomienda el repositorio GGUF (Abdullahu5mani/FlowScribe-350M-GGUF) para inferencia, lo que sugiere compatibilidad con llama.cpp y derivados como Ollama; no se detallan otras opciones como vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| FlowScribe 350M | 340M | no disponible | en | Apache 2.0 | Fine-tune de Granite 4.0 h-350m para limpieza de dictados |
| ibm-granite/granite-4.0-h-350m | 350M (aprox.) | no disponible | no disponible | Apache 2.0 | Modelo base; proposito general, sin especializacion en dictado |
| Alternativas de limpieza de dictado | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre modelos comparables en la misma tarea |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Granite 4.0 y entrenarse con dictados sinteticos, puede heredar sesgos del modelo base y del dataset sintetico.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de reescritura existe riesgo de que el modelo altere el significado original del dictado.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: el autor recomienda usar el repositorio GGUF para inferencia en lugar de estos pesos safetensors; el modelo tiene solo 27 descargas y 0 likes en el Hub, por lo que su validacion en produccion es limitada; entrenado sobre datos sinteticos, lo que puede introducir una brecha respecto a dictados reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Abdullahu5mani/FlowScribe-350M
- Repositorio GGUF recomendado para inferencia: https://huggingface.co/Abdullahu5mani/FlowScribe-350M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-350m
