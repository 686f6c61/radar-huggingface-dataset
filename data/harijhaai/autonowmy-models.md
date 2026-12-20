# harijhaai/autonowmy-models

## Resumen

Autonowmy models es un repositorio de builds compiladas del modelo Gemma 4 E4B (versión instruct, cuantizada y optimizada para móvil) de Google, preparadas por el usuario harijhaai para su ejecución en el Apple Neural Engine dentro de la aplicación iOS Allison. No se trata de un modelo entrenado desde cero, sino de una exportación y compilación de los pesos publicados por Google mediante las herramientas Core AI de Apple, sin modificar los pesos originales.

El repositorio contiene el build AllisonE4B, derivado de google/gemma-4-E4B-it-qat-mobile-transformers con una longitud de contexto configurada de 8192 tokens y compilado para la arquitectura h17p (chips A18 y A18 Pro). Su relevancia radica en que demuestra el flujo de despliegue on-device de un modelo Gemma 4 en iOS mediante compilación ahead-of-time para el Neural Engine, un patrón cada vez más habitual para aplicaciones que necesitan inferencia local sin depender de la nube.

El repositorio tiene un tamaño de 3,8 GB y se distribuye bajo los términos de uso de Gemma. La información pública disponible es limitada: no se detallan parámetros, benchmarks ni idiomas soportados más allá de lo que se deduce del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma 4 E4B; detalles específicos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configurada en la exportación) |
| Tipos de cuantizacion | QAT (quantization-aware training) según el modelo base; detalles de precisión no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Builds compilados para Core AI / Apple Neural Engine (archivos JSON de manifiesto y binarios compilados) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-E4B-it-qat-mobile-transformers, una variante instruct de Gemma 4 E4B entrenada con quantization-aware training y orientada a despliegue móvil. El repositorio de harijhaai no entrena ni modifica los pesos: los exporta con `coreai-models` (`models/gemma4/export.py --max-context-length 8192`) y los compila ahead-of-time con `xcrun coreai-build compile --platform iOS --architecture h17p --preferred-compute neural-engine` usando Xcode 27.3.

La innovación técnica del repositorio es el propio pipeline de compilación para el Neural Engine de Apple, que permite ejecutar inferencia local en iOS 27.3 o superior. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo instruct, heredada de Gemma 4 E4B-it.
- Ejecución on-device en el Apple Neural Engine de chips A18 y A18 Pro (build h17p).
- Contexto de hasta 8192 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión o modo thinking: no disponible en la información proporcionada.
- Integración con la app Allison para iPhone, que descarga el modelo desde los ajustes de la aplicación.

## Casos de uso

- Asistente conversacional on-device en iOS: la app Allison puede ejecutar el modelo localmente en el Neural Engine para responder consultas sin enviar datos a la nube, aprovechando el contexto de 8192 tokens para conversaciones multi-turno.
- Procesamiento de texto privado en el dispositivo: resúmenes, reescritura o clasificación de notas y mensajes dentro de una app iOS, con la ventaja de que los datos no salen del terminal.
- Autocompletado y sugerencias en aplicaciones de productividad para iPhone: el modelo se ejecuta en chips A18/A18 Pro con latencia local y sin coste de API.
- Funciones de accesibilidad: descripción o simplificación de texto en tiempo real en el dispositivo para usuarios con necesidades específicas.
- Prototipado de apps de IA local: desarrolladores que quieran evaluar el flujo Core AI + Neural Engine pueden usar este repositorio como referencia de exportación y compilación.
- Distribución de modelos en apps iOS: el patrón de descarga desde la propia app (Settings → AI model) sirve como ejemplo para gestionar modelos de varios GB sin incluirlos en el binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 3,8 GB, lo que da una idea del espacio en disco necesario para el build compilado.
- Hardware objetivo: chips Apple A18 y A18 Pro (arquitectura h17p), con ejecución en el Apple Neural Engine.
- Sistema operativo: iOS 27.3 o superior.
- No está pensado para GPU de escritorio (A100, H100, RTX 4090); el formato es específico de Core AI y del Neural Engine.
- Opciones de despliegue: compilación con `coreai-build` (Xcode 27.3) y carga mediante la app Allison; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Autonowmy models (AllisonE4B) | no disponible | 8192 | Core AI / Neural Engine | Gemma Terms of Use | Hugging Face (builds iOS) |
| google/gemma-4-E4B-it-qat-mobile-transformers | no disponible | no disponible | Transformers (modelo base) | Gemma Terms of Use | Hugging Face |
| Gemma 4 E4B (versión estándar) | no disponible | no disponible | Safetensors / GGUF (según distribución) | Gemma Terms of Use | Hugging Face |

La comparativa se limita al ecosistema Gemma 4 porque no hay datos suficientes para contrastar con alternativas de otros fabricantes en el mismo formato de despliegue.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.
- Información muy escasa: no se publican parámetros, idiomas, benchmarks ni detalles de cuantización.
- El modelo solo funciona en iOS 27.3 o superior y en chips A18/A18 Pro; no es portable a otras plataformas sin reexportar.
- Los pesos son builds compilados de Google; cualquier uso comercial debe cumplir los Gemma Terms of Use y la Gemma Prohibited Use Policy.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible, pero aplican los del modelo base Gemma 4 E4B.
- El contexto está limitado a 8192 tokens en esta exportación.
- La app Allison descarga el modelo por su cuenta; el repositorio no está pensado para consumo manual directo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/harijhaai/autonowmy-models
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-mobile-transformers
- Core AI de Apple: https://github.com/apple/coreai-models
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
