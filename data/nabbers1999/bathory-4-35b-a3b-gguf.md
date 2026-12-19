# Nabbers1999/Bathory-4-35B-A3B-GGUF

## Resumen

Bathory-4-35B-A3B-GGUF es la version cuantizada en formato GGUF de Bathory-4-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el usuario Nabbers1999. El nombre indica 35B parametros totales con aproximadamente 3B parametros activos por token, aunque los metadatos del Hub registran 56.376.690.560 parametros en los pesos completos. Esta ficha corresponde al repositorio de cuantizaciones GGUF del modelo base, publicado el 18 de diciembre de 2026 bajo licencia Apache 2.0.

El modelo esta orientado a generacion conversacional y escritura creativa en ingles, segun se desprende de su etiquetado (`conversational`, idioma `en`) y de la mencion en foros a una variante experimental de la familia Bathory centrada en eliminar "AI writing slop" en tareas de escritura. La model card del repositorio es minima y no documenta datos de entrenamiento, contexto ni benchmarks.

Su relevancia practica radica en que ofrece cuantizaciones GGUF listas para inferencia local con llama.cpp y derivados, y en que el autor remite a los repositorios de Unsloth para los ficheros auxiliares (mtp, dflash, mmproj), lo que sugiere compatibilidad con pipelines multimodales y de decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun la nomenclatura del modelo; detalles no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 224,1 GB) |

## Arquitectura y entrenamiento

La nomenclatura del modelo (35B-A3B) corresponde a una arquitectura Mixture of Experts con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parametros en los pesos, lo que sugiere que el total real podria ser mayor que el indicado en el nombre o que se incluyan pesos adicionales. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, numero de expertos ni mecanismo de enrutamiento.

No hay datos publicados sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona ficheros `mtp` (multi-token prediction), `dflash` y `mmproj` disponibles en el repositorio de Unsloth para el modelo Qwen4-35B-A3B-GGUF, lo que sugiere que Bathory-4 se apoya en la arquitectura de la familia Qwen4-35B-A3B y podria heredar capacidades multimodales (proyeccion de vision) y de decodificacion especulativa, aunque esto no esta confirmado en la documentacion del autor.

## Capacidades

- Generacion de texto en ingles con enfoque conversacional.
- Escritura creativa y de ficcion, segun la orientacion declarada en anuncios de la familia Bathory.
- Razonamiento multi-turno en conversaciones (etiqueta `conversational`).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Posible soporte multimodal (vision) via `mmproj`, no confirmado para este modelo concreto.
- Posible decodificacion especulativa via `mtp` y `dflash`, no confirmada.
- Soporte de tool calling: no disponible.
- Capacidades de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Escritura creativa y generacion de ficcion: el modelo esta orientado a tareas de escritura en ingles, por lo que puede emplearse para generar narrativa, dialogos y continuaciones de texto con un estilo menos formulaico que el de modelos genericos.
- Chat conversacional local: con cuantizaciones GGUF puede ejecutarse en equipos de consumo mediante llama.cpp u Ollama, sirviendo como asistente conversacional en ingles sin dependencia de la nube.
- Prototipado de personajes y roleplay: su orientacion a escritura y su etiqueta conversacional lo hacen adecuado para experimentar con personajes y dialogos multi-turno en entornos como SillyTavern.
- Generacion de texto en pipelines de inferencia con endpoints compatibles: la etiqueta `endpoints_compatible` permite desplegarlo detras de servidores compatibles con la API de OpenAI para pruebas internas.
- Experimentacion con arquitecturas MoE en local: al ser un MoE con unos 3B parametros activos, ofrece un coste de inferencia por token bajo en relacion con su tamano total, util para investigar el comportamiento de modelos MoE cuantizados.
- Evaluacion de tecnicas de decodificacion especulativa: si se confirma la disponibilidad de ficheros `mtp` y `dflash`, puede servir como banco de pruebas para medir aceleraciones de decodificacion en llama.cpp.
- Generacion de texto asistida por vision: si el `mmproj` referenciado es compatible, podria emplearse para tareas de descripcion de imagenes y dialogos sobre imagenes, aunque requiere verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de ~35B parametros en cuantizacion de 4 bits ocuparia del orden de 18-22 GB de VRAM, y en 8 bits del orden de 35-40 GB; estas cifras son estimaciones basadas en el tamano del modelo y no en datos del autor.
- GPU recomendadas: no disponibles. Por tamano, se situaria en el rango de una RTX 4090 (24 GB) para cuantizaciones de 4 bits, y de A100 40/80 GB o H100 para cuantizaciones mayores o mayor longitud de contexto.
- Cabe en GPU de consumo: probablemente si, en cuantizaciones de 4 bits o inferiores en GPUs de 24 GB, aunque no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la libreria declarada es `basalt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bathory-4-35B-A3B-GGUF | ~35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-GGUF (Unsloth) | ~35B totales / ~3B activos | No disponible | No disponible en la informacion | GGUF en Hugging Face |
| Bathory-4-35B-A3B (base) | ~35B totales / ~3B activos | No disponible | Apache 2.0 | Pesos en Hugging Face |

La comparativa se limita a la familia Qwen4-35B-A3B, de la que Bathory-4 parece derivar segun las referencias de la model card. No hay datos de rendimiento que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La model card es minima: no documenta contexto, datos de entrenamiento, benchmarks ni instrucciones de uso, lo que dificulta evaluar su calidad en produccion.
- Riesgo de alucinacion no cuantificado; al no haber benchmarks publicados, no se puede estimar su fiabilidad factual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria.
- La discrepancia entre el nombre (35B) y los metadatos del Hub (56,4B) debe verificarse antes de planificar recursos de hardware.
- Aunque la licencia es Apache 2.0, el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar el repositorio base.
- El soporte multimodal y de decodificacion especulativa depende de ficheros alojados en un repositorio de terceros (Unsloth) y no esta confirmado para esta variante.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nabbers1999/Bathory-4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Nabbers1999/Bathory-4-35B-A3B
- Repositorio de referencia para mtp/dflash/mmproj: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Anuncio de la familia Bathory en Reddit: https://www.reddit.com/r/SillyTavernAI/comments/1x3xhuz/model_announcement_bathoryx_experimental/
