# eschatialabs/Deem-4B-web

## Resumen

Deem-4B-web es una distribucion cuantizada en formato GGUF del modelo Deem-4B, un modelo de decision de 4.205.751.296 parametros desarrollado por eschatialabs a partir del modelo base mertkayacs/Deem-4B. Su proposito no es la generacion de texto libre, sino la clasificacion de decisiones: el modelo emite una de 62 respuestas posibles identificadas por token ID, lo que lo convierte en un componente especializado para enrutado y politicas de decision dentro de aplicaciones.

La particularidad de esta publicacion es su empaquetado orientado a navegador. Los pesos se dividen en siete fragmentos Q4_K_M que suman 2.708.805.024 bytes, acompanados de un manifiesto (`browser-manifest.json`), un fichero de calibracion y `symbols.json` con los 62 token IDs de respuesta. El runtime previsto es wllama 4.0.0 sobre WebGPU, con almacenamiento de los fragmentos en OPFS y verificacion SHA-256 de cada uno antes de cargarlo.

El modelo emplea la plantilla de chat de Qwen3.5, incrustada en el propio GGUF junto con el tokenizer, y declara licencia Apache 2.0. Es relevante ahora porque demuestra un patron de despliegue de inferencia completamente local en el navegador para tareas de decision acotadas, con requisitos de memoria moderados (estimacion de 4.8 GiB en vivo) y sin dependencia de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base mertkayacs/Deem-4B; plantilla de chat Qwen3.5) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (siete fragmentos, con fichero de calibracion imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (siete shards), con `browser-manifest.json`, `symbols.json` y `export-report.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada: la model card de esta publicacion solo describe el proceso de cuantizacion y empaquetado, no la topologia de red, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Lo que si se documenta es que el GGUF incrusta el tokenizer y la plantilla de chat de Qwen3.5, lo que sugiere una genealogia Qwen en el modelo base.

La innovacion tecnica de esta publicacion es el pipeline de exportacion y verificacion. El autor reporta que los 426 tensores y los 39 campos de metadatos no cabecera del build dividido coinciden con la fuente sin dividir, que la cuantizacion Q4_K_M nativa alcanza un 95,16% de acuerdo de argmax frente a BF16 sobre 62 decisiones reservadas, con una brecha maxima de probabilidad de 0,1463, y que la degradacion de ECE atribuible a la operacion de split es 0,0000. Ademas se incluye una prueba ZeroGPU ejecutada en una particion NVIDIA RTX Pro 6000 Blackwell Server Edition con soporte de offload.

## Capacidades

- Clasificacion de decisiones: el modelo selecciona una entre 62 respuestas posibles, identificadas por token ID en `symbols.json`, junto con un token marcador de decision.
- Integracion con plantilla de chat Qwen3.5, lo que permite formatear la entrada como conversacion.
- Ejecucion local en navegador mediante wllama 4.0.0 y WebGPU, con persistencia de los shards en OPFS.
- Verificacion de integridad: el manifiesto permite comprobar SHA-256 de cada fragmento antes de la carga.
- Compatibilidad con endpoints declarada en los tags del repositorio.
- No se documentan capacidades de generacion libre de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutado de intenciones en un asistente web: el modelo recibe el turno del usuario con la plantilla Qwen3.5 y devuelve una de las 62 decisiones, que la aplicacion traduce a una accion concreta; encaja porque toda la inferencia ocurre en el dispositivo sin llamada a servidor.
- Politicas de admision y moderacion en cliente: el marcador de decision y los token IDs de `symbols.json` permiten mapear la salida a un veredicto binario o categorico antes de enviar la peticion a un backend.
- Clasificacion de formularios o campos en una aplicacion offline-first: los 2,7 GB de pesos se almacenan una sola vez en OPFS y se reutilizan entre sesiones, con verificacion de integridad en cada arranque.
- Enrutado de herramientas en un agente de navegador: dado un turno de usuario, el modelo elige la herramienta o el flujo entre las 62 opciones definidas, reduciendo el coste frente a un LLM generativo.
- Demostraciones y pruebas de concepto de inferencia WebGPU: el repositorio incluye manifiesto, hashes y prueba ZeroGPU, lo que facilita reproducir el despliegue en una lane de runtime como Emberwick.
- Filtrado previo en pipelines de datos: el modelo puede etiquetar decisiones sobre entradas de texto en ingles antes de un procesamiento posterior mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas reportadas por el autor son de paridad de cuantizacion:

| Metrica | Valor |
|---|---|
| Acuerdo de argmax Q4_K_M nativo vs BF16 | 95,16% sobre 62 decisiones reservadas |
| Brecha maxima de probabilidad nativa | 0,1463 |
| Integridad del split (tensores / metadatos) | 426 tensores y 39 campos coincidentes |
| Degradacion de ECE por el split | 0,0000 (umbral de refit 0,02) |
| Tamano total GGUF | 2.708.805.024 bytes en 7 shards |
| Shard mayor | 521.472.192 bytes |
| Prueba ZeroGPU | coincidencia con la accion `rest` registrada en una RTX Pro 6000 Blackwell Server Edition |

## Requisitos de hardware

- Memoria de dispositivo: la politica de admision exige al menos 8 GiB; la memoria viva estimada es de 4,8 GiB (estimaciones pendientes de medicion real en hardware de navegador).
- Almacenamiento: al menos 3,1 GiB libres para los siete shards en OPFS.
- GPU: cualquier GPU con soporte WebGPU; el autor aporta prueba nativa en NVIDIA RTX Pro 6000 Blackwell Server Edition con offload. No se especifican modelos consumer concretos.
- Despliegue: wllama 4.0.0 en navegador con WebGPU; el formato GGUF tambien es compatible con llama.cpp, aunque el empaquetado por shards y el manifiesto estan pensados para el runtime web.
- Latencia y throughput: no disponibles; el autor indica que la velocidad y el pico de memoria en WebGPU se reportan desde la lane de runtime Emberwick.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de clasificacion de decisiones o de despliegue en navegador que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de decision acotado a 62 salidas; no es un modelo conversacional de proposito general y no debe usarse para generacion abierta.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no especificada, lo que impide planificar entradas largas.
- Las cifras de memoria (8 GiB de admision, 4,8 GiB en vivo, 3,1 GiB de disco) son estimaciones del autor pendientes de medicion en hardware real de navegador.
- La paridad del 95,16% se midio sobre solo 62 decisiones reservadas, una muestra pequena que limita la confianza estadistica.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un clasificador restringido a un conjunto fijo de simbolos, el modo de fallo previsible es la eleccion de una decision incorrecta, no la invencion de texto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y procedencia del modelo base mertkayacs/Deem-4B antes de desplegar en produccion.
- Dependencia de una version concreta de wllama (4.0.0) y de la verificacion SHA-256 del manifiesto; cambios en el runtime pueden invalidar el flujo de carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eschatialabs/Deem-4B-web
- Modelo base: https://huggingface.co/mertkayacs/Deem-4B
