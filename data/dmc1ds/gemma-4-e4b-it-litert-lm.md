# Dmc1ds/gemma-4-E4B-it-litert-lm

## Resumen

Gemma 4 E4B es un modelo de lenguaje ligero desarrollado por Google, construido con la misma investigación y tecnología que los modelos Gemini. Esta ficha concreta corresponde a la versión empaquetada por el usuario Dmc1ds en formato `.litertlm`, lista para su despliegue en Android, iOS, escritorio, IoT y web mediante el framework LiteRT-LM, la capa de orquestación de Google construida sobre el runtime LiteRT. El modelo base es `google/gemma-4-E4B-it`, la variante instruida de la familia E4B, pensada para casos de uso en dispositivo.

La relevancia de esta variante radica en su formato de despliegue: LiteRT-LM añade bibliotecas y APIs específicas para IA generativa (gestión de caché KV, plantillas de prompt y function calling) sobre la aceleración hardware que ofrece LiteRT mediante XNNPack para CPU y ML Drift para GPU. Esto permite ejecutar generación de texto de forma privada y sin conexión a internet directamente en el dispositivo del usuario.

El archivo del modelo ocupa 3,66 GB e incluye un decodificador de texto con 2,24 GB de pesos y 0,67 GB de parámetros de embedding. El framework mantiene los pesos principales en memoria mientras mapea los embeddings, lo que reduce el consumo de memoria de trabajo en algunas plataformas. Los modelos de visión y audio se cargan bajo demanda para reducir aún más el consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B de Google) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 32 000 tokens |
| Tipos de cuantización | no disponible (pesos empaquetados en formato LiteRT-LM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamaño del archivo | 3,66 GB (2,24 GB decodificador + 0,67 GB embeddings) |
| Modelo base | google/gemma-4-E4B-it |
| Relación con el base | quantized |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. La model card indica que Gemma 4 E4B forma parte de la familia Gemma de Google y que está construido con la misma investigación y tecnología que los modelos Gemini. El modelo es de tipo instruido (`-it`), lo que implica algún proceso de ajuste para seguir instrucciones, aunque no se detalla si se empleó RLHF, DPO u otras técnicas.

La innovación técnica destacable de esta variante no está en el modelo en sí, sino en el stack de despliegue: LiteRT-LM proporciona gestión de caché KV, plantillas de prompt y function calling sobre LiteRT, con aceleración mediante XNNPack en CPU (con soporte para 4 hilos en los benchmarks) y ML Drift en GPU. El empaquetado incluye submódulos de visión y audio que se cargan de forma diferida. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y conversación multi-turno con hasta 32 000 tokens de contexto.
- Capacidades multimodales: el paquete incluye modelos de visión y audio que se cargan bajo demanda.
- Soporte de function calling integrado en el framework LiteRT-LM.
- Ejecución totalmente en dispositivo, sin necesidad de conexión a internet, lo que preserva la privacidad.
- Despliegue multiplataforma: Android, iOS, escritorio, IoT y web.
- Modo instruido para seguimiento de instrucciones.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes privados en dispositivos móviles: el modelo puede ejecutarse íntegramente en Android o iOS a través de LiteRT-LM, permitiendo conversaciones con IA generativa sin enviar datos a la nube, adecuado para aplicaciones sensibles a la privacidad.
- Aplicaciones de accesibilidad sin conectividad: en entornos IoT o dispositivos sin red, el modelo ofrece generación de texto y comprensión de imágenes o audio localmente, con un archivo de 3,66 GB que cabe en el almacenamiento de muchos dispositivos.
- Procesamiento de documentos con componentes visuales: gracias al submódulo de visión cargado bajo demanda, puede emplearse para tareas de comprensión de imágenes en aplicaciones de escritorio o web.
- Automatización de flujos con function calling: la integración de LiteRT-LM permite que el modelo invoque funciones y APIs del sistema, útil para agentes locales que gestionan ajustes del dispositivo o consultas a servicios nativos.
- Prototipado rápido en web: mediante el Space de Hugging Face asociado, los desarrolladores pueden probar el modelo en el navegador antes de integrarlo en producción.
- Aplicaciones de atención al cliente en kioscos o terminales: con 32 000 tokens de contexto, el modelo puede mantener conversaciones largas y recordar el historial en dispositivos de punto de venta o terminales de información.

## Benchmarks y rendimiento

La model card menciona que se realizaron benchmarks con 1024 tokens de prefill y 256 de decode, contexto de 2048 tokens, inferencia en CPU acelerada por XNNPACK con 4 hilos y cachés habilitadas, pero el texto proporcionado se interrumpe antes de mostrar los resultados numéricos. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del modelo: 3,66 GB en disco (2,24 GB de pesos del decodificador y 0,67 GB de embeddings); los módulos de visión y audio se cargan bajo demanda.
- El framework mantiene los pesos principales en memoria y mapea los embeddings, lo que reduce el uso de memoria de trabajo en algunas plataformas.
- Al estar orientado a dispositivo, está diseñado para ejecutarse en CPU y GPU de móviles, tablets, equipos de escritorio y dispositivos IoT, no en GPUs de centro de datos.
- Cabe en dispositivos de consumo con suficiente memoria y almacenamiento; no se especifican requisitos mínimos de RAM en la documentación.
- Opciones de despliegue: framework LiteRT-LM (CLI para escritorio e IoT), app Google AI Edge Gallery para Android e iOS, y Space de Hugging Face para web.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas para esta variante.
- El contexto máximo es de 32 000 tokens; superarlo puede degradar la calidad o provocar errores.
- No se especifican los idiomas soportados, lo que limita la evaluación de su cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E4B-it`, ya que la model card enlaza a la ficha de Google y esta variante se declara como cuantizada del original.
- El formato `.litertlm` está atado al framework LiteRT-LM; no es directamente compatible con otros runners como llama.cpp, vLLM u Ollama.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un empaquetado reciente y poco validado por la comunidad.
- No se han publicado resultados de benchmarks en la información disponible, por lo que el rendimiento real no puede contrastarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dmc1ds/gemma-4-E4B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentación de LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- CLI de LiteRT-LM (escritorio e IoT): https://ai.google.dev/edge/litert-lm/cli
- Google AI Edge Gallery para Android: https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Google AI Edge Gallery para iOS: https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tylermullen/Gemma4
