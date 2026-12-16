# eschatialabs/Deem-4B-web

## Resumen

Deem-4B-web es una distribucion cuantizada en GGUF del modelo Deem-4B (desarrollado originalmente por mertkayacs), publicada por eschatia labs para su ejecucion en navegador mediante WebGPU y la libreria wllama 4.0.0. Se trata de un modelo de decision (decision-model) de 4.205.751.296 parametros, disenado para tareas de clasificacion y seleccion de respuestas entre un conjunto cerrado de opciones, no como un generador de texto libre al uso.

El repositorio proporciona el modelo troceado en siete shards Q4_K_M (2.708.805.024 bytes en total) junto con un manifiesto (`browser-manifest.json`) que el runtime del navegador lee para verificar hashes SHA-256, almacenar los fragmentos en OPFS y aplicar un fichero de calibracion. El modelo base emplea la plantilla de chat de Qwen3.5 y esta orientado exclusivamente al idioma ingles.

Su relevancia radica en que demuestra un flujo completo de inferencia local en navegador con verificacion criptografica de integridad y paridad medida frente al modelo BF16 original (95,16 % de coincidencia en argmax sobre 62 decisiones retenidas), lo que lo hace interesante para aplicaciones web con requisitos de privacidad y sin backend de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (plantilla de chat Qwen3.5); detalles de capas y atencion no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (con fichero de calibracion imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF troceado en 7 shards (mayor shard: 521.472.192 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el GGUF embebe el tokenizador y la plantilla de chat de Qwen3.5, lo que sugiere una arquitectura transformer de tipo decoder-only. El modelo se presenta como un "decision-model": segun el repositorio, `symbols.json` contiene 62 IDs de tokens de respuesta y un ID de token marcador de decision, lo que indica que la salida del modelo se restringe a un conjunto cerrado de simbolos de decision en lugar de generacion abierta.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion Q4_K_M se genero con imatrix y se midio una paridad de argmax del 95,16 % frente al modelo BF16 sobre 62 decisiones retenidas, con una brecha maxima de probabilidad de 0,1463. La integridad del troceado se verifico comprobando que los 426 tensores y los 39 campos de metadatos no de cabecera coinciden con la fuente sin trocear, y que la degradacion de ECE por el troceado es 0,0000 (por debajo del umbral de refit de 0,02).

## Capacidades

- Tareas de decision y clasificacion sobre un conjunto cerrado de 62 simbolos de respuesta.
- Seleccion de accion (por ejemplo, la accion `rest` verificada en la prueba ZeroGPU).
- Generacion de texto limitada por la restriccion a tokens de decision definidos en `symbols.json`.
- Ejecucion en navegador mediante WebGPU y wllama 4.0.0, con verificacion SHA-256 de los shards.
- Soporte de plantilla de chat Qwen3.5 embebida en el GGUF.
- Conversacional (tag `conversational` en el Hub).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Enrutado de decisiones en aplicaciones web cliente: el modelo puede elegir entre 62 acciones discretas directamente en el navegador del usuario, sin enviar datos a un servidor, gracias a su ejecucion via WebGPU y wllama.
- Clasificacion de intenciones en asistentes conversacionales ligeros: al estar restringido a un vocabulario de decision, encaja en pipelines donde se necesita mapear una entrada del usuario a una accion predefinida con baja latencia local.
- Filtrado y moderacion en el cliente: la ventana de decision cerrada permite etiquetar contenido en el navegador antes de enviarlo a un backend, reduciendo trafico y preservando privacidad.
- Sistemas de recomendacion de siguiente accion en interfaces web: el modelo puede seleccionar la accion `rest` u otras del conjunto segun el contexto, integrándose en flujos de UI adaptativa.
- Demostraciones y pruebas de inferencia local verificable: el manifiesto con hashes SHA-256 y el informe de exportacion permiten auditar la integridad del modelo desplegado, util en entornos con requisitos de cadena de custodia.
- Prototipado de agentes ligeros en el navegador: con 4,8 GiB de memoria viva estimada y 8 GiB de memoria de dispositivo requeridos, es viable en equipos de sobremesa para experimentar con politicas de decision sin infraestructura de servidor.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Paridad de argmax Q4_K_M vs BF16 | 95,16 % sobre 62 decisiones retenidas |
| Brecha maxima de probabilidad | 0,1463 |
| Integridad del troceado | 426 tensores y 39 campos de metadatos coincidentes con la fuente |
| Degradacion de ECE por el troceado | 0,0000 (umbral de refit: 0,02) |
| Prueba ZeroGPU | Coincidencia con la accion `rest` registrada para la peticion indicada, en NVIDIA RTX Pro 6000 Blackwell Server Edition |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria de dispositivo minima (politica de admision): 8 GiB.
- Almacenamiento libre minimo: 3,1 GiB.
- Memoria viva estimada: 4,8 GiB (estimacion de admision pendiente de medicion en hardware de navegador).
- Tamano total de los shards GGUF: 2.708.805.024 bytes (2,7 GB).
- GPU recomendadas: la prueba nativa se realizo en NVIDIA RTX Pro 6000 Blackwell Server Edition; no se especifican otras GPU.
- Cabe en GPU de consumo: no confirmado; los requisitos de 8 GiB de memoria de dispositivo y 4,8 GiB vivos son compatibles con GPU de gama alta de consumo, pero no se documenta una prueba concreta.
- Opciones de despliegue: wllama 4.0.0 en navegador (WebGPU) y llama.cpp con soporte de offload a GPU; se menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles; la velocidad WebGPU y el pico de memoria en navegador se reportan desde el runtime de Emberwick, no en este repositorio.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base es mertkayacs/Deem-4B, del que esta distribucion es una cuantizacion Q4_K_M troceada; no se han encontrado en la informacion alternativas de la misma categoria (modelos de decision de ~4B) con datos de rendimiento comparables.

## Limitaciones y advertencias

- El modelo esta restringido a un conjunto cerrado de 62 simbolos de decision; no es un generador de texto general y no debe usarse como tal.
- Solo soporta ingles; no hay soporte multilingue documentado.
- La paridad de argmax del 95,16 % implica que aproximadamente un 4,84 % de las decisiones pueden diferir respecto al modelo BF16.
- Los requisitos de 8 GiB de memoria de dispositivo y 4,8 GiB vivos son estimaciones de admision pendientes de medicion real en navegador; el rendimiento WebGPU no esta verificado en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de terceros (mertkayacs/Deem-4B) y no se detallan condiciones adicionales del autor original.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto; al tratarse de un modelo de decision, el riesgo de alucinacion de texto libre es bajo por diseno, pero no se ha evaluado explicitamente.
- La fecha de creacion del repositorio (2026-11-26) y la actualizacion (2026-12-15) son posteriores a la fecha actual en algunos contextos; conviene verificar la vigencia de los artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eschatialabs/Deem-4B-web
- Modelo base: https://huggingface.co/mertkayacs/Deem-4B
- Contacto de patrocinio: founders@eschatialabs.com
