# 88AgentS/ai-security-demo-clean

## Resumen

`88AgentS/ai-security-demo-clean` es un modelo de tipo clasificador, en formato safetensors, publicado por el usuario 88AgentS bajo licencia Apache 2.0. Segun la model card, se trata de un clasificador ligero concebido como demostracion del escaneo de seguridad de modelos de Prisma AIRS: el propio autor lo presenta como un modelo "limpio" que supera todas las comprobaciones de seguridad y aparece marcado como APPROVED tras un escaneo automatizado el 21 de diciembre de 2026.

El modelo tiene un tamano de pesos completo de 74.442 parametros segun los metadatos del Hub, lo que lo situa en la categoria de clasificadores minimos, y el repositorio ocupa 0.0 GB. No se documenta arquitectura interna, tarea concreta de clasificacion, idiomas ni datos de entrenamiento, por lo que su interes practico es fundamentalmente como ejemplo de flujo de aprobacion de seguridad en pipelines CI/CD (GitHub Actions) mas que como modelo de uso general.

Su relevancia actual es acotada: sirve para ilustrar como se integra una puerta de seguridad automatizada (AIRS Model Security Gate) antes del despliegue de artefactos en el Hub, y como referencia de lo que un modelo "aprobado" significa en ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como classifier) |
| Parametros totales | 74.442 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. La unica indicacion es la etiqueta `classifier` en los metadatos del Hub, que sugiere un modelo de clasificacion, pero no se especifica si es un transformer, una red densa, un modelo lineal o cualquier otra variante. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

La unica informacion tecnica relevante es de proceso, no de arquitectura: el modelo fue escaneado por Prisma AIRS Model Security el 2026-12-21 a las 17:24 UTC mediante un pipeline de GitHub Actions denominado "AIRS Model Security Gate", y paso todas las reglas de seguridad aplicadas, lo que le otorga el estado APPROVED. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Clasificacion: el modelo esta etiquetado como `classifier`, pero no se especifica la tarea concreta (sentimiento, toxicidad, spam, etc.).
- Generacion de texto: no disponible; no hay indicios de que sea un modelo generativo.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Demostracion de escaneo de seguridad en CI/CD: el modelo puede usarse como artefacto de ejemplo en un pipeline de GitHub Actions para verificar que la puerta "AIRS Model Security Gate" aprueba correctamente un modelo limpio antes de su despliegue.
- Pruebas de integracion de Prisma AIRS: util como caso positivo de referencia al validar que la plataforma de seguridad clasifica como APPROVED un modelo sin hallazgos.
- Formacion interna en seguridad de modelos: sirve para explicar a equipos de plataforma el flujo completo de subida, escaneo y aprobacion de un artefacto en el Hub.
- Validacion de metadatos del Hub: al ser un repositorio minimo (0.0 GB, 74.442 parametros), permite probar herramientas de inspeccion de metadatos, tags y licencias sin coste de descarga.
- Pruebas de carga de repositorios pequenos: util para verificar procesos de sincronizacion, cache o espejos del Hub con un artefacto de tamano despreciable.
- Referencia de licencia Apache 2.0: ejemplo de modelo con licencia permisiva para comprobar flujos de cumplimiento y atribucion en herramientas de governance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en pesos (74.442 parametros en safetensors); cabe en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU es suficiente.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se documenta un runtime especifico; al ser un clasificador en safetensors, seria necesario cargarlo con una libreria compatible (por ejemplo, transformers u otra acorde a la arquitectura, no disponible). No consta soporte declarado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamano, serian practicamente instantaneos en CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion.

## Limitaciones y advertencias

- La model card no describe la tarea de clasificacion ni las clases de salida, por lo que el modelo no es directamente utilizable sin informacion adicional del autor.
- No se documentan datos de entrenamiento, sesgos conocidos ni riesgos de alucinacion; al ser un clasificador, el riesgo principal seria de clasificacion erronea, no de generacion.
- No se declaran idiomas soportados, por lo que no puede asumirse cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se presenta como una demostracion de seguridad y no como un componente listo para produccion.
- El estado APPROVED refleja el resultado de un escaneo de seguridad automatizado en una fecha concreta (2026-12-21); no constituye una garantia de calidad funcional ni de ausencia de sesgos.
- El repositorio tiene un tamano de 0.0 GB y solo 330 descargas, lo que sugiere un uso muy limitado y escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/88AgentS/ai-security-demo-clean
- Prisma AIRS (referencia citada en la model card): https://www.paloaltonetworks.com/sase/ai-security
