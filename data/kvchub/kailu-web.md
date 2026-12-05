# KvcHub/KaiLu-Web

## Resumen

KaiLu-Web es un repositorio de distribucion de builds GGUF de la familia KaiLu, empaquetados especificamente para ejecutar chat de lenguaje natural dentro del navegador mediante wllama (llama.cpp compilado a WebAssembly). Lo desarrolla KvcHub y su proposito no es ofrecer un modelo nuevo, sino servir los pesos ya existentes de KaiLu 3 Pro (1B) y KaiLu 3 (329M) en formatos optimizados para descarga parcial y ejecucion local en el cliente, de modo que ninguna conversacion salga del dispositivo del usuario.

El repositorio contiene dos artefactos: KaiLu-3-Pro en cuantizacion Q4_K_M partido en dos ficheros de 623 MB totales (para descarga en paralelo desde el navegador) y KaiLu-3 en Q8_0 de 351 MB. Ambos se cargan con la libreria `@wllama/wllama` sobre un runtime WebAssembly y exponen una API compatible con chat completions, lo que facilita integrarlos en paginas web propias sin backend.

La relevancia actual del paquete es practica: demuestra un patron de despliegue de LLM de bolsillo con aislamiento COOP/COEP, sin llamadas a servidor y con licencias diferenciadas por fichero (Apache 2.0 para el 1B, licencia KaiLu 3 no comercial para el 329M). El dato de parametros reportado por safetensors (329.353.216) corresponde al modelo Mini; el 1B se distribuye unicamente como GGUF en este repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 329.353.216 (KaiLu-3, segun safetensors); KaiLu-3-Pro reportado como 1,03B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (Pro, partido en 2 ficheros) y Q8_0 (329M) |
| Idiomas soportados | no disponible |
| Licencia | per-file: Apache 2.0 (`LICENSE-Apache-2.0`) para KaiLu-3-Pro; KaiLu 3 License, uso personal no comercial (`LICENSE-KaiLu-3`) para KaiLu-3 |
| Formato de pesos | GGUF (split en 2 partes para el 1B; fichero unico para el 329M) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los modelos subyacentes (numero de capas, dimensiones, atencion, tokenizador). Lo que si se documenta es la procedencia: ambos modelos se entrenaron "100% from scratch" segun la tabla comparativa de KvcHub, sobre corpus publicos abiertos y con una fase de DPO usando UltraFeedback, HelpSteer2 y HH-RLHF. No se especifica el volumen de tokens de preentrenamiento ni la composicion exacta del dataset.

En el plano de empaquetado, la innovacion relevante es el formato: el Q4_K_M del modelo de 1B se divide en dos shards (`00001-of-00002` y `00002-of-00002`) para que el navegador los descargue en paralelo; wllama, al apuntar al primer shard, resuelve y carga ambos. llama.cpp tambien abre ficheros partidos desde la primera parte. La ejecucion usa llama.cpp compilado a WebAssembly, con multihilo habilitado solo si la pagina se sirve con `Cross-Origin-Opener-Policy: same-origin` y `Cross-Origin-Embedder-Policy: require-corp`.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API de chat completions (`createChatCompletion`).
- Ejecucion integra en el navegador con wllama sobre WebAssembly, sin llamadas a servidor.
- Carga de modelos partidos en shards desde el primer fichero.
- Ajuste de parametros de muestreo (temperatura, etc.) en la llamada de inferencia.
- Integracion en paginas web propias mediante el paquete npm `@wllama/wllama`.
- Compatibilidad con endpoints de chat (tag `endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas, vision o tool calling: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Chat privado en pagina web: incrustar el modelo de 329M en Q8_0 (351 MB) en una web de soporte o FAQ para responder consultas frecuentes sin enviar texto a ningun servidor, aprovechando el aislamiento del sandbox WebAssembly.
- Demo de producto sin backend: usar el 1B en Q4_K_M partido para una demo interactiva que se descarga en paralelo y arranca en el cliente, reduciendo costes de infraestructura a cero durante ferias o lanzamientos.
- Asistente de documentacion offline: servir el modelo junto a la documentacion de una libreria para responder preguntas sobre la API en la propia pagina, con la ventaja de que el contenido del usuario nunca abandona el navegador.
- Prototipado rapido de interfaces conversacionales: validar UX de chat con `@wllama/wllama` antes de invertir en un backend con vLLM o TGI, ya que la API es compatible con chat completions.
- Educacion y talleres: distribuir un LLM ejecutable en el navegador para ensenar inferencia local, cuantizacion y WebAssembly sin requerir GPU ni instalacion.
- Herramientas internas sensibles: desplegar el 1B en intranets o entornos con requisitos de privacidad donde el texto no puede salir del puesto de trabajo, sirviendo la pagina con las cabeceras COOP/COEP para habilitar multihilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla comparativa de seguridad y una tabla de benchmarks de la familia KvcHub, pero los resultados citados corresponden a los modelos Kava-Privacy (redaccion de PII) y no a KaiLu-Web ni a los modelos KaiLu subyacentes. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; la inferencia ocurre en el navegador sobre CPU (WebAssembly), con memoria del cliente.
- Tamano en disco/descarga: 351 MB para KaiLu-3 Q8_0; 623 MB para KaiLu-3-Pro Q4_K_M (dos shards).
- GPU: no se requiere GPU; wllama ejecuta en CPU. No hay datos de aceleracion GPU en navegador en la informacion proporcionada.
- Cabe en cualquier equipo de consumo con navegador moderno y suficiente memoria RAM libre; no se especifican minimos exactos.
- Despliegue: wllama (WebAssembly) en navegador; los mismos GGUF pueden abrirse con llama.cpp, Ollama o llama-server en local.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de servidor: cabeceras `Cross-Origin-Opener-Policy: same-origin` y `Cross-Origin-Embedder-Policy: require-corp` para multihilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---:|---|---|---|
| KaiLu-Web (KaiLu-3-Pro) | 1,03B | no disponible | GGUF split | Apache 2.0 | Chat en navegador |
| KaiLu-Web (KaiLu-3) | 329M | no disponible | GGUF | KaiLu 3 (no comercial) | Chat en navegador |
| KaiLu-3-Pro (repo original) | 1,03B | no disponible | safetensors + GGUF | Apache 2.0 | Chat local (llama.cpp, Ollama, Transformers) |
| KaiLu-3-Mini (repo original) | 329M | no disponible | safetensors + GGUF | KaiLu-3 (no comercial) | Chat local |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal de KaiLu-Web frente a los repos originales es el empaquetado para navegador (shards y cuantizaciones concretas), no el modelo en si.

## Limitaciones y advertencias

- Licencia no uniforme: el 329M (KaiLu-3) es solo para uso personal no comercial; el 1B es Apache 2.0. Verificar el fichero concreto antes de desplegar en produccion.
- No se ha realizado una auditoria formal de red teaming segun la propia tabla de KvcHub; el riesgo de respuestas inseguras o sesgadas no esta caracterizado.
- Riesgo de alucinacion inherente a modelos de este tamano (329M y 1B); no aptos para tareas que requieran alta fidelidad factual sin verificacion.
- Idiomas soportados no documentados; el rendimiento fuera del ingles es incierto.
- Longitud de contexto no disponible; no se debe asumir una ventana amplia.
- La ejecucion en navegador depende de WebAssembly y de las cabeceras COOP/COEP; sin ellas se pierde el multihilo y la latencia aumenta.
- El modelo de 1B se distribuye partido; apuntar al segundo shard directamente no funciona, hay que cargar desde el primero.
- El repositorio es de empaquetado: no incluye model card propia detallada ni garantias adicionales sobre los modelos subyacentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KvcHub/KaiLu-Web
- Modelo base KaiLu-3-Pro: https://huggingface.co/KvcHub/KaiLu-3-Pro
- Modelo base KaiLu-3: https://huggingface.co/KvcHub/KaiLu3
- Licencia y README: https://huggingface.co/KvcHub/KaiLu-Web/blob/main/README.md
- Documento de seguridad: https://huggingface.co/KvcHub/KaiLu-Web/blob/main/SECURITY.md
- wllama (llama.cpp en WebAssembly): https://github.com/ngxson/wllama
- Chat de referencia: https://kvchub.com
