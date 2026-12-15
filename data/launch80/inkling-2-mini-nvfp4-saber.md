# Launch80/Inkling-2-Mini-NVFP4-SABER

## Resumen

Inkling-2-Mini-NVFP4-SABER es un paquete de pesos cuantizados del modelo Inkling-2-Mini de Thinking Machines Lab, empaquetado por el usuario Launch80 para el motor de inferencia Saber, un motor nativo de ROCm orientado a GPU AMD RDNA4. El modelo base es un Mixture-of-Experts con 128 expertos y top-8, un tronco central con tres pasadas en bucle y 24 capas fisicas que se recorren 48 veces por token. Este repositorio no es un checkpoint de proposito general: sus ficheros solo cargan en el motor Saber.

El paquete conserva la precision nativa de los expertos (NVFP4 en las capas 0-19 y MXFP8 en las 20-23), ejecuta el tronco de atencion y la cabeza LM en 8 bits e incluye un borrador de bloque para decodificacion especulativa. Ocupa 20,73 GB en un unico descargable autocontenido y sirve una API compatible con OpenAI sobre una o dos tarjetas AMD Radeon AI PRO R9700 de 32 GB, con tensor parallelism 1 o 2 seleccionado automaticamente por el lanzador. Su relevancia radica en ofrecer una via de despliegue completa y reproducible para hardware AMD RDNA4, un nicho con escasa oferta de motores de inferencia optimizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con 128 expertos top-8 y tronco central con tres pasadas en bucle (24 capas fisicas, 48 visitas de capa por token) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-8 de 128 expertos por capa) |
| Longitud de contexto | 4.096 tokens por defecto; ampliable con `--ink-serve-ctx` (p. ej. 16.384) |
| Tipos de cuantizacion | NVFP4 (e2m1, escala e4m3 por 16) en expertos de capas 0-19; MXFP8 (e4m3, escala e8m0 por 32) en expertos de capas 20-23; int8 con escala bf16 por 32 columnas en tronco de atencion y LM head; BF16/FP32 en embeddings, atencion global, normas, router y gates |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ficheros propietarios `.xtier` del motor Saber; borrador en ficheros crudos BF16 |

## Arquitectura y entrenamiento

El modelo base combina una arquitectura Mixture-of-Experts de 128 expertos con seleccion top-8 y un diseno de tronco central con tres pasadas en bucle: 24 capas fisicas se visitan 48 veces por token. Este esquema de capas recurrentes reduce el numero de parametros fisicos manteniendo profundidad efectiva, a costa de un mayor coste de computo por token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El empaquetado para Saber es la innovacion tecnica principal de este repositorio. Los bytes de los expertos se redistribuyen por rango para expert parallelism (mitad de expertos por GPU en TP=2), el tronco de atencion de las 20 capas locales y la cabeza LM se cuantizan a int8 con una escala bf16 por cada 32 columnas, y el resto de tensores no expertos se conservan en BF16/FP32 byte a byte. El directorio `tp1/` contiene tres ficheros de indice de 286 kB que permiten ejecutar el mismo conjunto de ficheros en una sola tarjeta sin duplicar almacenamiento. El paquete incluye un borrador de bloque para decodificacion especulativa, con un borrador alternativo DFlash2 descargable por separado; la salida no cambia en ningun caso porque el modelo objetivo decide cada token.

## Capacidades

- Generacion de texto con modo de razonamiento configurable mediante el parametro `reasoning_effort` del chat template (rango `none` a `max`).
- Decodificacion especulativa con borrador de bloque incluido, con fallback a un borrador alternativo DFlash2.
- Servidor compatible con OpenAI: endpoints `/v1/chat/completions`, `/v1/completions` y `/v1/models`.
- Streaming de respuestas, logprobs (hasta 20), cadenas de parada y semillas.
- Procesamiento por lotes de hasta 8 secuencias simultaneas, con encolado del resto de peticiones.
- Capacidades de codigo, matematicas y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat en produccion sobre hardware AMD: el motor expone una API compatible con OpenAI en el puerto 8080, de modo que aplicaciones existentes pueden apuntar a `localhost:8080` sin cambios de cliente. Es adecuado porque el empaquetado elimina la necesidad de convertir pesos o configurar cuantizacion manualmente.
- Inferencia con razonamiento ajustable: el parametro `reasoning_effort` permite activar o desactivar el modo de razonamiento por peticion, util para alternar entre respuestas rapidas y analisis profundo segun el tipo de consulta.
- Despliegue en una sola tarjeta RDNA4: el directorio `tp1/` permite servir el modelo en una Radeon AI PRO R9700 de 32 GB, adecuado para entornos de desarrollo o pruebas donde solo hay una GPU disponible.
- Despliegue escalado en dos tarjetas: con TP=2 el lanzador reparte expertos y tensores densos entre dos R9700, lo que reduce la latencia por token al aumentar el ancho de banda agregado y la capacidad de computo.
- Generacion de codigo y asistencia tecnica: el modelo base esta orientado a generacion de texto y el servidor soporta streaming y logprobs, lo que facilita integrarlo en asistentes de programacion que necesitan respuestas incrementales.
- Evaluacion y benchmarking de motores ROCm: al ser un paquete autocontenido con borrador especulativo, sirve para medir throughput y latencia de Saber en RDNA4 sin depender de conversiones externas.
- Procesamiento por lotes de hasta 8 secuencias: util para tareas de clasificacion, resumen o extraccion sobre conjuntos de prompts donde el encolado de peticiones adicionales es aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: 1 o 2 tarjetas AMD Radeon AI PRO R9700 (RDNA4, gfx1201, 32 GB cada una). Otras GPU no estan soportadas.
- VRAM: 32 GB por tarjeta; el paquete completo ocupa 20,73 GB en disco y se reparte entre las tarjetas segun el modo TP.
- Modos de ejecucion: TP=1 con una tarjeta, TP=2 con dos; el lanzador elige automaticamente segun el numero de GPU detectadas, y `INK_TP` permite forzarlo.
- Sistema operativo: Linux con driver de kernel ROCm (`/dev/kfd`, `/dev/dri`) y podman o docker para ejecutar el contenedor del motor.
- Disco: 20,73 GB para este repositorio, mas el borrador DFlash2 opcional si se descarga.
- Despliegue: motor Saber (`GGZ14/saber-engine`) con scripts `tools/build-image.sh`, `tools/fetch_packs.sh inkling` y `tools/serve_inkling.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Contexto por defecto: 4.096 tokens por secuencia (prompt mas salida), ampliable con `--ink-serve-ctx`.
- Latencia y throughput: no disponible. El arranque del servicio tarda menos de un minuto tras la primera compilacion del motor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria ni de despliegues equivalentes en RDNA4.

## Limitaciones y advertencias

- El paquete no es un checkpoint de proposito general: sus ficheros solo cargan en el motor Saber y no son utilizables en vLLM, llama.cpp, Ollama ni TGI.
- Solo funciona en GPU AMD Radeon AI PRO R9700 (RDNA4, gfx1201); otras GPU, incluidas las de NVIDIA, no estan soportadas.
- Requiere Linux con driver ROCm y podman o docker; no hay soporte documentado para Windows ni macOS.
- La longitud de contexto por defecto es de 4.096 tokens; secuencias mas largas requieren configuracion explicita y mas memoria.
- El borrador de bloque incluido puede sustituirse por DFlash2; la salida es identica porque el modelo objetivo decide cada token, pero el rendimiento puede variar.
- Riesgo de alucinacion y sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, por lo que no se puede garantizar calidad multilingue.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un paquete reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Launch80/Inkling-2-Mini-NVFP4-SABER
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Saber: https://github.com/GGZ14/saber-engine
- Borrador DFlash2: https://huggingface.co/Launch80/Inkling-2-Mini-DFlash2-SABER
