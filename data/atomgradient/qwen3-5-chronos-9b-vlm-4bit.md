# AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit

## Resumen

Qwen3.5-Chronos-9B-VLM-4bit es un paquete de pesos cuantizados en 4 bits publicado por el usuario AtomGradient en Hugging Face, que adapta los pesos del modelo Qwen/Qwen3.5-9B para su uso como modelo de vision-lenguaje (VLM) dentro del SDK Chronos, en su version 0.6.16. El paquete esta orientado a inferencia local en Apple Metal, con el objetivo de ejecutar preguntas sobre imagenes en dispositivos Apple.

El repositorio ocupa 6,0 GB y contiene pesos en formato safetensors cuantizados a 4 bits, junto con ficheros puente `.v9rk` que habilitan funciones opcionales de memoria de Chronos. La model card describe un flujo de ejecucion concreto mediante `chronos-infer` y la clase `VLMSession`, con un ejemplo de descripcion de una imagen (`sign.png`).

Su relevancia es limitada pero especifica: se trata de una adaptacion de terceros, no oficial, con 43 descargas y 0 likes en el momento de la consulta, y sin licencia ni idiomas declarados en la ficha de Hugging Face. No hay informacion publicada sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete deriva de Qwen/Qwen3.5-9B; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (el nombre sugiere 9B, pero el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (safetensors 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (4-bit) y ficheros puente `.v9rk` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. El paquete se presenta como una adaptacion de los pesos de Qwen/Qwen3.5-9B para el backend de Chronos, con soporte de vision y cuantizacion a 4 bits en formato safetensors. La model card menciona que el SDK requiere ficheros concretos listados en un manifiesto con tamanos y sumas SHA-256, y que los ficheros `.v9rk` deben mantenerse junto al modelo para funciones opcionales de memoria.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica innovacion operativa descrita es la integracion con el runtime Chronos sobre Apple Metal.

## Capacidades

- Preguntas y respuestas sobre imagenes (VLM): la model card muestra un ejemplo de descripcion de texto impreso en una imagen (`sign.png`).
- Generacion de texto en respuesta a una consulta visual, devuelta como objeto con atributo `text`.
- Ejecucion local en Apple Metal mediante el SDK `chronos-infer` (version 0.6.16).
- Funciones opcionales de memoria de Chronos mediante ficheros puente `.v9rk`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Descripcion de imagenes en local en equipos Apple: el modelo puede responder preguntas sobre una imagen dada una ruta local, integrado en una aplicacion de escritorio mediante `VLMSession.open_apple`, sin depender de servicios en la nube.
- Lectura de carteles y texto en imagenes: el ejemplo de la model card (preguntar que pone en un cartel) encaja en tareas de OCR ligero o accesibilidad para usuarios con discapacidad visual.
- Asistente de accesibilidad en macOS/iOS: un flujo que capture una imagen y consulte al modelo para describirla, aprovechando la ejecucion en Metal y la cuantizacion 4-bit para reducir el consumo de memoria.
- Prototipado de pipelines VLM antes de migrar a produccion: util para validar prompts y flujos de vision-lenguaje en local con un paquete de 6 GB antes de desplegar en infraestructura mayor.
- Verificacion de documentos escaneados en escritorio: extraer informacion textual de capturas o fotos de documentos en un flujo offline.
- Pruebas de integracion con el SDK Chronos: el paquete sirve como referencia para desarrolladores que quieran integrar el runtime Chronos con pesos cuantizados y comprobar el manifiesto de ficheros y checksums.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 6,0 GB en disco, lo que da una referencia aproximada del espacio de pesos en 4 bits, pero no se documenta el pico de memoria en inferencia.
- GPU recomendadas: la model card especifica Apple Metal como backend, por lo que el destino son equipos Apple con GPU integrada (serie M). No se mencionan A100, H100 ni RTX.
- Compatibilidad con GPU de consumo: orientado a Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: SDK `chronos-infer==0.6.16` con `VLMSession.open_apple`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-9B-VLM-4bit | no disponible (nombre sugiere 9B) | no disponible | no disponible | 43 descargas, 0 likes | Adaptacion de terceros para Chronos en Apple Metal |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | Modelo base referenciado | Pesos originales de los que deriva el paquete |
| Alternativas VLM 4-bit para Apple Silicon | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es una adaptacion de terceros (AtomGradient) de los pesos de Qwen/Qwen3.5-9B, no un modelo oficial de Qwen.
- La licencia no esta declarada en la ficha de Hugging Face; antes de cualquier uso comercial hay que consultar `NOTICE.md` y la licencia del modelo base.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- El backend esta limitado a Apple Metal segun la model card; no hay evidencia de soporte en otras plataformas.
- El paquete depende de una version concreta del SDK (`chronos-infer==0.6.16`) y de ficheros `.v9rk` adicionales para funciones de memoria; la integridad se verifica con SHA-256 en el manifiesto.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre.
- Riesgo de alucinacion y sesgos: no disponible (no hay documentacion al respecto).
- Adopcion muy baja (43 descargas, 0 likes) y sin benchmarks publicados; no es recomendable para produccion sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-9B
- Aviso de atribucion de pesos: `NOTICE.md` dentro del repositorio
