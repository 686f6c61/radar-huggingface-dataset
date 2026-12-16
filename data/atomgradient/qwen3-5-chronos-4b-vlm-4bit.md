# AtomGradient/Qwen3.5-Chronos-4B-VLM-4bit

## Resumen

Qwen3.5-Chronos-4B-VLM-4bit es un paquete de pesos cuantizados en 4 bits del modelo Qwen/Qwen3.5-4B, adaptado por el usuario AtomGradient para su uso como modelo de vision-lenguaje (VLM) mediante el SDK Chronos. El paquete incluye los pesos en formato safetensors junto con ficheros puente `.v9rk` que habilitan funcionalidades opcionales de memoria del runtime Chronos.

El modelo resuelve la necesidad de ejecutar un VLM de 4.000 millones de parametros en dispositivos Apple con Metal, permitiendo tareas de descripcion de imagenes y respuesta a preguntas visuales en local sin depender de la nube. Su relevancia radica en ofrecer una via de despliegue on-device con cuantizacion de 4 bits, orientada a desarrolladores que necesitan inferencia multimodal en hardware de consumo Apple.

La informacion publica es escasa: el repositorio ocupa 3,1 GB, no declara licencia ni idiomas, y la model card se limita a instrucciones de ejecucion con el SDK Chronos 0.6.16. No se proporcionan datos de arquitectura, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptacion de Qwen/Qwen3.5-4B; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (el nombre sugiere 4B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (safetensors 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con ficheros puente `.v9rk` para el SDK Chronos) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. La model card indica unicamente que el paquete adapta los pesos de Qwen/Qwen3.5-4B para el backend Apple Metal del SDK Chronos 0.6.16, y que emplea safetensors en 4 bits junto con capacidades de vision. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion como RLHF o DPO.

La innovacion tecnica destacable es la integracion con el runtime Chronos, que expone una clase `VLMSession` para abrir el modelo en Apple Metal y ejecutar metodos como `describe` sobre imagenes. Los ficheros `.v9rk` acompanan al modelo para habilitar funcionalidades opcionales de memoria del SDK. El manifiesto del repositorio lista los ficheros requeridos con sus tamanos y checksums SHA-256.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (VLM), segun el ejemplo `describe("What is printed on this sign?", image_path="sign.png")`.
- Descripcion de imagenes y lectura de texto presente en imagenes (el ejemplo de la model card consulta el texto impreso en un cartel).
- Ejecucion on-device en Apple Metal mediante el SDK Chronos.
- Soporte de funcionalidades opcionales de memoria a traves de los ficheros puente `.v9rk`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Lectura de carteles y senalizacion en movilidad: el modelo puede procesar una imagen de un cartel y devolver el texto impreso, util para aplicaciones de accesibilidad o traduccion visual en dispositivos Apple.
- Asistencia a personas con discapacidad visual: integrado en una app nativa de macOS o iOS via Chronos, el modelo describe imagenes capturadas por la camara en tiempo real sin enviar datos a la nube.
- Clasificacion y etiquetado de imagenes en local: procesamiento por lotes de imagenes en un Mac para generar descripciones o metadatos antes de indexarlas en un catalogo.
- Prototipado rapido de funcionalidades VLM: el paquete permite a desarrolladores probar un VLM cuantizado en 4 bits en Apple Metal con pocas lineas de codigo, ideal para validar casos de uso antes de invertir en infraestructura.
- Automatizacion de flujos documentales con imagenes: extraccion de texto de capturas, recibos o formularios fotografiados en un pipeline local que preserve la privacidad de los datos.
- Evaluacion comparativa de cuantizaciones: al ser un paquete 4-bit de un modelo Qwen3.5-4B, sirve para medir el impacto de la cuantizacion en calidad de respuesta visual frente a los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 3,1 GB, lo que da una cota inferior del espacio en disco necesario para los pesos en 4 bits; el consumo real en memoria durante la inferencia no se detalla.
- GPU recomendadas: el backend declarado es Apple Metal, por lo que se orienta a hardware Apple (Mac con chip de la serie M). No se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple con Metal; no se especifican modelos concretos ni requisitos minimos de memoria unificada.
- Opciones de despliegue: SDK Chronos (`chronos-infer==0.6.16`), con `VLMSession.open_apple(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-Chronos-4B-VLM-4bit | no disponible (nombre sugiere 4B) | no disponible | no disponible | Hugging Face, 6 descargas |
| Qwen/Qwen3.5-4B (modelo base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de informacion suficiente para comparar con otras alternativas VLM de 4 bits en Apple Metal. Los unicos datos comparables son el modelo base Qwen/Qwen3.5-4B, del que este paquete adapta los pesos, y el propio paquete cuantizado; no se detallan diferencias de rendimiento entre ambos.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base Qwen/Qwen3.5-4B y el fichero NOTICE.md de atribucion.
- No se declaran idiomas soportados; el comportamiento multilingue no esta garantizado.
- El paquete esta acoplado al SDK Chronos 0.6.16 y al backend Apple Metal; no es portable a otros runtimes sin adaptacion.
- Los ficheros `.v9rk` son necesarios para las funcionalidades opcionales de memoria; su omision puede degradar o deshabilitar esas funciones.
- La model card exige descargar la carpeta completa y preservar su estructura, ademas de colocar la imagen de entrada (`sign.png` en el ejemplo) en el directorio de trabajo.
- El recuento de parametros no esta verificado; el tamano de 4B procede del nombre y no debe usarse para estimar VRAM sin comprobacion.
- Existe riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- El repositorio tiene 6 descargas y 0 likes, sin evidencia publica de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-VLM-4bit
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Aviso de atribucion de pesos: NOTICE.md (referenciado en la model card, dentro del repositorio)
