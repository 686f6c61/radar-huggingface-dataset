# mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM

## Resumen

Mistral-5-Nano-Intel-XPU-vLLM es un repositorio comunitario de receta de despliegue, no un modelo entrenado desde cero. Lo publica el usuario mdavidson83 y su proposito es servir el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (familia Mistral 5 Nano) sobre cuatro GPU Intel Arc Pro B60 mediante un contenedor vLLM XPU fijado y un parche de compatibilidad de tres ficheros. El repositorio incluye el parche, el lanzador y utilidades de verificacion; los pesos se descargan directamente desde el checkpoint original de Mistral AI, sin repackaging ni reentrenamiento.

El modelo base es un Mixture-of-Experts multimodal de 95,2B parametros totales con 6,7B activos por token, 512 expertos enrutados y top-10 por token, con cuantizacion MXFP4 en expertos, MXFP8 en proyecciones y atencion lineal en BF16. El checkpoint soporta 1.048.576 posiciones de contexto, y el perfil probado sirve una API compatible con OpenAI con 524.288 tokens por peticion, streaming, entrada de imagen, tool calling, salida estructurada y multi-token prediction (MTP).

Su relevancia es practica: demuestra que un MoE multimodal de casi 100B parametros puede servirse en un host Linux con 96 GB nominales de VRAM Intel XPU, con dos slots de peticion y 558.051 tokens de cache KV compartida reportados por vLLM. Es una receta reproducible para entornos sin GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal con atencion lineal; 512 expertos enrutados, top-10 por token |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 1.048.576 posiciones en el checkpoint; 524.288 tokens por peticion en el perfil probado |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones), BF16 (atencion lineal) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (ocho ficheros, 63,33 GB en total) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts de tipo transformer con atencion lineal en BF16 y capas de proyeccion cuantizadas en MXFP8. El enrutamiento activa 10 de los 512 expertos por token, lo que reduce el coste de inferencia a 6,7B parametros activos frente a los 95,2B totales. La combinacion de atencion lineal y contexto extendido permite escalar a 1.048.576 posiciones en el checkpoint, con una ventana de servicio de 524.288 tokens por peticion en la configuracion probada.

El repositorio no aporta detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron etapas de RLHF o DPO; esa informacion no esta disponible. Si se documenta que el perfil de servicio habilita multi-token prediction (MTP), con un test de verificacion que comprueba un incremento en los tokens borrador aceptados. El repositorio es exclusivamente una receta de despliegue: el parche vllm-b60.patch adapta vLLM a las XPU Intel, y el lanzador fija la revision del checkpoint y verifica cada fichero con SHA-256. No hay pesos reempaquetados ni nuevos entrenamientos.

## Capacidades

- Generacion de texto multimodal: entrada de texto y hasta una imagen por peticion, salida de texto o llamadas a herramientas.
- Razonamiento y matematicas basicas: el test de verificacion incluye una operacion aritmetica (37 + 54) con temperatura 0.
- Tool calling y function calling: el test de check_api.py valida una llamada estructurada a herramienta.
- Salida estructurada: soporte de structured output en el perfil de servicio.
- Multi-token prediction (MTP): decodificacion especulativa con tokens borrador, verificada por incremento de aceptacion.
- Contexto largo: recuperacion de informacion comprobada sobre una entrada de 6.939 tokens, con ventana de servicio de hasta 524.288 tokens.
- Streaming: respuestas en streaming sobre API compatible con OpenAI.
- Reconocimiento de color en imagen: el test de verificacion incluye una prueba de identificacion de color.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 524.288 tokens por peticion) y entrada de imagen, util para soporte con capturas de pantalla o documentos adjuntos.
- Analisis de documentos extensos: con 524.288 tokens de ventana, se pueden procesar informes, contratos o expedientes completos en una sola peticion y hacer preguntas de recuperacion sobre ellos.
- Generacion de codigo con herramientas: el soporte de tool calling y salida estructurada permite integrarlo en pipelines de CI/CD para generar parches, invocar linters o consultar APIs.
- Agentes multi-paso: la combinacion de tool calling, razonamiento y MTP facilita bucles de agente con varias llamadas a herramientas por tarea.
- Procesamiento de imagenes con texto: el pipeline image-text-to-text admite hasta una imagen por peticion, adecuado para extraccion de informacion de capturas, formularios o graficos.
- Despliegue en infraestructura Intel: organizaciones con GPU Intel Arc Pro B60 pueden servir un MoE de 95B en un solo host Linux con 96 GB de VRAM agregada, sin depender de NVIDIA.
- Evaluacion de modelos open weight en entornos de investigacion: la receta reproducible con verificacion SHA-256 y test de API facilita comparativas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta pruebas funcionales de verificacion (identidad del modelo, contexto, aritmetica, terminacion de streaming, reconocimiento de color, llamada a herramienta estructurada, recuperacion sobre 6.939 tokens e incremento de tokens MTP aceptados), sin metricas de calidad tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: 96 GB nominales agregados en 4 x 24 GB Intel Arc Pro B60; el checkpoint ocupa 63,33 GB en disco.
- GPU recomendadas: 4 x Intel Arc Pro B60 con driver de kernel xe en Linux x86-64; otras GPU XPU, recuentos y combinaciones de driver no estan probados.
- GPU de consumo: no cabe en GPU de consumo convencionales; el perfil probado requiere cuatro XPU Intel Arc Pro B60.
- Almacenamiento: al menos 100 GB libres entre los sistemas de ficheros relevantes (checkpoint de 63,33 GB, imagen de contenedor de 22,99 GB y capas de Docker, checkout y caches de compilacion).
- Despliegue: contenedor vLLM XPU fijado con Docker Engine, networking de host e IPC de host en una maquina de un solo nodo de confianza; API en 127.0.0.1:8000 sin autenticacion.
- Capacidad de servicio: 558.051 tokens de cache KV compartida reportados por vLLM y dos slots de peticion; dos peticiones simultaneas de 524.288 tokens exceden la cache medida.
- Latencia y throughput: no disponibles; el arranque inicial puede tardar varios minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) | 95,2B totales / 6,7B activos | 1.048.576 en checkpoint; 524.288 en servicio | mistral-5-ecosystem-open-weight-license | Hugging Face (checkpoint de Mistral AI) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada; la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: pasar la receta a vllm serve no carga ningun checkpoint; es necesario usar el lanzador run.sh.
- La API escucha en 127.0.0.1:8000 sin autenticacion; para acceso remoto se requiere tunel autenticado o proxy con control de acceso y TLS.
- Solo se ha probado con 4 x Intel Arc Pro B60, driver xe, Linux x86-64 y una unica combinacion de driver; otros modelos XPU, recuentos de GPU y drivers no estan probados.
- Dos peticiones simultaneas cerca del limite de 524.288 tokens exceden la cache KV compartida medida (558.051 tokens); solo una peticion larga puede convivir con una corta.
- El contexto presupuestado incluye prompt, razonamiento y respuesta generada.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): es necesario revisar LICENSE.md antes de descargar y antes de cualquier uso comercial.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en el repositorio; al ser un modelo base de terceros, aplican las limitaciones del checkpoint original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una receta comunitaria sin validacion externa.
- Requiere al menos 100 GB libres y Docker con networking e IPC de host en una maquina de confianza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Driver de cliente Intel para GPU: https://dgpu-docs.intel.com/driver/client/overview.html
- Parche de compatibilidad: vllm-b60.patch (incluido en el repositorio)
- Herramienta de verificacion: check_api.py (incluida en el repositorio)
- Licencia: LICENSE.md (incluido en el repositorio)
