# EthicalSecurity-Agency-ceo/gemma-4-E2B-it-litert-lm

## Resumen

Gemma 4 E2B es un modelo de lenguaje de la familia Gemma de Google, disenado para ejecucion en dispositivo (on-device) en Android, iOS, escritorio, IoT y web. Esta ficha corresponde a una publicacion de terceros (EthicalSecurity-Agency-ceo) que redistribuye el modelo base google/gemma-4-E2B-it en formato `.litertlm`, el formato propio del framework LiteRT-LM de Google.

LiteRT-LM es una capa de orquestacion construida sobre LiteRT, el runtime multiplataforma de Google, que aporta aceleracion por hardware via XNNPack (CPU) y ML Drift (GPU), junto con gestion de KV-cache, plantillas de prompt y soporte de function calling. La relevancia practica del modelo reside en su esquema de cuantizacion movil (mezcla de pesos de 2, 4 y 8 bits) que reduce el peso en memoria a unos 0,8 GB para casos solo texto, con 1,12 GB de parametros de embedding mapeados en memoria, y carga bajo demanda de los modulos de vision y audio.

El repositorio ocupa 33,2 GB y no registra descargas ni likes en el momento de la consulta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | no disponible (denominacion E2B; no se explicita el recuento exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens en la configuracion de benchmarks; el texto de la model card se corta antes de indicar el maximo soportado |
| Tipos de cuantizacion | Mezcla de pesos de 2, 4 y 8 bits (esquema de cuantizacion movil de Gemma 4, con quantization-aware training) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-E2B-it: no se especifica si emplea atencion lineal, decodificacion especulativa ni el numero de capas o dimensiones. La model card indica que Gemma 4 se construye con la misma investigacion y tecnologia que los modelos Gemini, y que esta variante E2B es de tamano reducido para casos de uso en dispositivo.

El aspecto tecnico diferencial documentado es el esquema de cuantizacion movil de Gemma 4, basado en quantization-aware training y en una mezcla de precisiones de 2, 4 y 8 bits. Segun la model card, esto permite un peso en memoria de hasta 0,8 GB en escenarios solo texto, con 1,12 GB de parametros de embedding gestionados mediante memory mapping. Ademas, los modulos de vision y audio se cargan bajo demanda para reducir el consumo de memoria. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en dispositivo, sin conexion a internet.
- Procesamiento multimodal: la model card menciona modulos de vision y audio cargados bajo demanda.
- Soporte de function calling y plantillas de prompt a traves de LiteRT-LM.
- Gestion de KV-cache integrada en el runtime LiteRT-LM.
- Ejecucion multiplataforma: Android, iOS, escritorio, IoT y web.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Asistentes privados en movil: el modelo puede ejecutarse completamente en el dispositivo con un peso en memoria de 0,8 GB en modo texto, lo que permite conversaciones sin enviar datos a la nube y sin conexion.
- Aplicaciones Android de accesibilidad: integracion mediante LiteRT-LM y XNNPack para transcripcion o descripcion de imagenes con el modulo de vision cargado bajo demanda.
- Automatizacion de flujos en IoT: el modelo cabe en dispositivos con memoria limitada gracias al memory mapping de los embeddings (1,12 GB) y a la carga selectiva de modulos.
- Prototipado web en el navegador: la demo publica en Hugging Face Spaces y el formato `.litertlm` permiten desplegar inferencia en web sin infraestructura de servidor.
- Agentes locales con function calling: LiteRT-LM aporta plantillas de prompt y llamadas a funciones, adecuado para agentes que invocan APIs del sistema operativo.
- Aplicaciones de escritorio offline: la CLI de LiteRT-LM permite ejecutar el modelo en escritorio para tareas de generacion de texto con contexto de 2048 tokens en la configuracion medida.

## Benchmarks y rendimiento

La model card indica que todos los benchmarks se tomaron con 1024 tokens de prefill y 256 tokens de decode, con longitud de contexto de 2048 tokens, mediante LiteRT-LM. Sin embargo, los resultados numericos no aparecen en la informacion proporcionada (el texto se interrumpe en "The model can support up").

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en memoria: aproximadamente 0,8 GB para uso solo texto; 1,12 GB adicionales de embeddings mapeados en memoria.
- Modulos de vision y audio: se cargan bajo demanda, lo que anade consumo solo cuando se usan.
- GPU recomendadas: no disponible. El runtime emplea ML Drift para aceleracion GPU y XNNPack para CPU.
- Compatibilidad con GPU de consumo: no se especifican modelos concretos; el diseno esta orientado a dispositivos moviles y edge, no a GPU de escritorio.
- Opciones de despliegue: LiteRT-LM (CLI de escritorio, Android, iOS, IoT y web). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma 4 E2B (esta ficha) | no disponible | 2048 en benchmarks | Apache 2.0 | `.litertlm` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card se encuentra truncada; no se conocen el contexto maximo real, los idiomas soportados ni los resultados de benchmarks.
- El repositorio es una redistribucion de terceros (EthicalSecurity-Agency-ceo) del modelo de Google; conviene verificar la integridad y procedencia de los pesos frente al repositorio oficial google/gemma-4-E2B-it.
- El formato `.litertlm` solo es compatible con LiteRT-LM; no es directamente utilizable en vLLM, llama.cpp u otros runtimes habituales.
- La cuantizacion mixta de 2, 4 y 8 bits puede degradar la calidad frente al modelo en precision completa; no se documentan metricas de esa perdida.
- El tamano del repositorio (33,2 GB) es muy superior al peso en memoria en ejecucion, lo que sugiere la inclusion de multiples variantes o artefactos no detallados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables a modelos de lenguaje de este tamano.
- Uso comercial: la licencia declarada es Apache 2.0, aunque el modelo base es de Google y su licencia original no se detalla en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E2B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Blog de cuantizacion de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentacion de LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- CLI de LiteRT-LM: https://ai.google.dev/edge/litert-lm/cli
- Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Google AI Edge Gallery (iOS): https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Demo web: https://huggingface.co/spaces/tylermullen/Gemma4
