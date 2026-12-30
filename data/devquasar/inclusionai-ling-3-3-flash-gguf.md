# DevQuasar/inclusionAI.Ling-3.3-flash-GGUF

## Resumen

DevQuasar/inclusionAI.Ling-3.3-flash-GGUF es una cuantización en formato GGUF del modelo multimodal inclusionAI/Ling-3.3-flash, publicada por DevQuasar el 27 de diciembre de 2026. El repositorio pesa 2291,5 GB y sus metadatos del Hub declaran 564.013.730.368 parámetros en los pesos completos, lo que lo sitúa en la categoría de modelos de más de 500.000 millones de parámetros con entrada de imagen y texto y salida de texto (pipeline image-text-to-text).

El interés de esta ficha radica en que permite ejecutar un modelo multimodal de gran escala en entornos locales mediante llama.cpp, con soporte experimental mediante un fork específico. El repositorio incluye, además de los pesos cuantizados, un codificador visual (`mmproj-inclusionAI.Ling-3.3-flash.f16.gguf`) y un modelo borrador DSpark (`dspark-inclusionAI.Ling-3.3-flash.f16.gguf`) para decodificación especulativa, lo que apunta a una arquitectura pensada para reducir la latencia en inferencia autoregresiva.

La información pública disponible es escasa: no se declaran licencia, idiomas, tipos de cuantización concretos ni resultados de benchmarks en los metadatos ni en la model card. Cualquier evaluación de producción debe complementarse con la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; se infiere transformer, sin confirmar) |
| Parametros totales | 564.013.730.368 (según metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene ficheros GGUF; el sufijo f16 aparece en mmproj y dspark) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (con ficheros auxiliares mmproj y dspark en f16) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. Los metadatos indican que se trata de un modelo multimodal con entrada de imagen y texto (`image-text-to-text`) y que el repositorio GGUF incluye dos componentes adicionales: un codificador visual exportado como `mmproj-inclusionAI.Ling-3.3-flash.f16.gguf`, que se carga con la opción `--mmproj`, y un modelo borrador DSpark exportado como `dspark-inclusionAI.Ling-3.3-flash.f16.gguf`, que se carga con `--spec-type draft-dspark` para decodificación especulativa. La existencia de este borrador sugiere que el modelo base está diseñado para acelerar la generación mediante propuestas de tokens verificadas por el modelo principal.

El número de parámetros declarado en los metadatos del Hub (aproximadamente 564.000 millones) corresponde a los pesos completos del modelo base, no a la cuantización GGUF. No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones técnicas adicionales. Tampoco se especifica si el modelo emplea mezcla de expertos, aunque el tamaño de pesos y la nomenclatura "flash" invitan a pensarlo; debe confirmarse en la model card del modelo base.

## Capacidades

- Generación de texto conversacional a partir de entradas de texto.
- Comprensión de imágenes combinada con texto (pipeline image-text-to-text), mediante el codificador visual mmproj.
- Conversación multi-turno, según la etiqueta `conversational` del repositorio.
- Decodificación especulativa mediante el modelo borrador DSpark, si se ejecuta en el fork de llama.cpp que lo soporta.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Análisis de documentos escaneados en local: el modelo puede recibir una imagen de página y texto de instrucciones para extraer contenido estructurado, ejecutándose con llama.cpp en hardware propio sin enviar datos a servicios externos.
- Asistente multimodal de escritorio: integrado en una aplicación de escritorio mediante llama.cpp, permite responder preguntas sobre capturas de pantalla o fotografías manteniendo una conversación multi-turno con la etiqueta `conversational`.
- Automatización de revisión de imágenes técnicas: clasificación y descripción de diagramas, planos o fotografías de producto en un pipeline por lotes, con el codificador visual mmproj cargado en una vez y reutilizado entre peticiones.
- Endpoint compatible con la API de OpenAI: la etiqueta `endpoints_compatible` permite servir el modelo detrás de una capa compatible, de modo que aplicaciones existentes puedan consumirlo sin reescribir el cliente.
- Prototipado de investigación con decodificación especulativa: cargando el borrador DSpark con `--spec-type draft-dspark` se puede medir la ganancia de latencia frente a la generación estándar, útil para experimentos de aceleración de inferencia.
- Evaluación comparativa de cuantizaciones: el repositorio GGUF de 2291,5 GB debe contener varios niveles de cuantización; sirve para medir el compromiso entre tamaño en disco, calidad percibida y velocidad en un modelo de 564.000 millones de parámetros.
- Despliegue en entornos sin conexión: al no requerir servicios en la nube, encaja en escenarios con requisitos de soberanía del dato, siempre que se disponga de hardware suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 564.013.730.368 parámetros en pesos completos, incluso las cuantizaciones de 4 bits exigen aproximadamente 280 GB de memoria solo para los pesos, por lo que la inferencia requiere hardware de varios nodos o GPUs de clase H100/B200 con memoria agregada.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño, ninguna GPU de consumo individual puede alojar los pesos completos; serían necesarios sistemas multi-GPU de centro de datos.
- ¿Cabe en consumer GPU? No de forma completa con 564.000 millones de parámetros. No se descarta un modo de descarga parcial a disco con llama.cpp, pero no hay datos de rendimiento en la información disponible.
- Opciones de despliegue: llama.cpp mediante el fork XylolabsInc/llama.cpp, rama `ling-3.3`, compilado en el commit `d26bab57f`. No se confirma soporte de vLLM, Ollama, TGI ni otras herramientas.
- Carga de componentes: `mmproj-inclusionAI.Ling-3.3-flash.f16.gguf` con `--mmproj` y `dspark-inclusionAI.Ling-3.3-flash.f16.gguf` con `--spec-type draft-dspark`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto, licencia o rendimiento.

## Limitaciones y advertencias

- Soporte experimental: Ling-3.3 no está integrado en llama.cpp master; los GGUF requieren compilar el fork XylolabsInc/llama.cpp en la rama `ling-3.3` (commit `d26bab57f`). Cualquier actualización posterior de llama.cpp puede romper la compatibilidad.
- Licencia no declarada: si la licencia del modelo base no permite uso comercial o impone condiciones, esas restricciones se heredan. Verificar la model card de inclusionAI/Ling-3.3-flash antes de cualquier despliegue en producción.
- Idiomas soportados no disponibles: no se puede confirmar una cobertura multilingüe concreta.
- Contexto no disponible: no se conoce la ventana de contexto máxima, lo que impide planificar aplicaciones con secuencias largas.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos de evaluación que permitan cuantificarlo.
- Sesgos conocidos: no disponibles.
- Cuantización: no se detalla la metodología ni los niveles de cuantización empleados; los ficheros GGUF introducen pérdida de calidad respecto a los pesos originales que conviene validar con evaluaciones propias.
- Tamaño del repositorio: 2291,5 GB, lo que exige almacenamiento considerable y descargas prolongadas; conviene descargar solo los ficheros concretos necesarios.
- Modelo borrador DSpark: no hay documentación sobre su calidad ni sobre el factor de aceleración esperado.
- Uso de código de terceros: el fork XylolabsInc/llama.cpp no procede del proyecto oficial, por lo que su mantenimiento y auditoría son responsabilidad del usuario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DevQuasar/inclusionAI.Ling-3.3-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Fork de llama.cpp: https://github.com/XylolabsInc/llama.cpp
- Rama específica: https://github.com/XylolabsInc/llama.cpp/tree/ling-3.3
- Commit de referencia: https://github.com/XylolabsInc/llama.cpp/commit/d26bab57f38d5c9d00ffcee2dd458998dc1e91d6
- Sitio del cuantizador: https://devquasar.com
