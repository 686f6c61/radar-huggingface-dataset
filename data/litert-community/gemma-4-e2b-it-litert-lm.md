# litert-community/gemma-4-E2B-it-litert-lm

## Resumen

Gemma 4 E2B es un modelo de lenguaje de Google disenado especificamente para inferencia en dispositivo (on-device), distribuido por la comunidad litert-community en formato `.litertlm` para el framework LiteRT-LM. Se trata de una version cuantizada del modelo base `google/gemma-4-E2B-it`, orientada a ejecutarse en Android, iOS, escritorio, IoT y web sin conexion a internet, preservando la privacidad del usuario. Forma parte de la familia Gemma, construida con la misma investigacion y tecnologia que los modelos Gemini.

El modelo destaca por su esquema de cuantizacion mixta de 2, 4 y 8 bits, que reduce la huella de pesos en memoria hasta aproximadamente 0,8 GB para casos de uso exclusivamente de texto, con un mapeo de memoria que soporta los 1,12 GB de parametros de embedding. Los modulos de vision y audio se cargan bajo demanda, lo que reduce aun mas el consumo de memoria en plataformas con recursos limitados. El repositorio ocupa 75,9 GB, aunque la huella en tiempo de ejecucion es mucho menor gracias a la cuantizacion.

La relevancia actual del modelo radica en su capacidad de ofrecer IA generativa privada y local en dispositivos de consumo, sin dependencia de la nube, con licencia Apache 2.0 y un ecosistema de despliegue maduro a traves de LiteRT-LM, el mismo stack que alimenta la aplicacion Google AI Edge Gallery.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, detalles completos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | soporta hasta 2048 tokens en los benchmarks; limite maximo no disponible |
| Tipos de cuantizacion | mixta de 2, 4 y 8 bits (esquema de cuantizacion movil Gemma 4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo es una version cuantizada del modelo base `google/gemma-4-E2B-it`, por lo que su arquitectura subyacente corresponde a la familia Gemma 4 de Google, un transformer entrenado con la misma tecnologia que los modelos Gemini. La informacion proporcionada no detalla el numero de parametros totales, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. El modelo base es una variante "it" (instruction-tuned), lo que implica ajuste por instrucciones.

La innovacion tecnica principal reside en el esquema de cuantizacion movil de Gemma 4, que combina pesos de 2, 4 y 8 bits para minimizar la huella de memoria manteniendo la calidad. LiteRT-LM actua como capa de orquestacion sobre LiteRT, el runtime multiplataforma de Google, que aporta aceleracion hardware via XNNPack para CPU y ML Drift para GPU. LiteRT-LM anade gestion de KV-cache, plantillas de prompt y soporte de function calling. Ademas, los modulos de vision y audio se cargan bajo demanda para reducir el consumo de memoria en reposo.

## Capacidades

- Generacion de texto y conversacion multi-turno en dispositivo.
- Capacidades multimodales: vision y audio, cargados bajo demanda.
- Soporte de function calling / tool calling a traves de LiteRT-LM.
- Ejecucion local sin conexion a internet, preservando la privacidad.
- Despliegue multiplataforma: Android, iOS, escritorio, IoT y web.
- Ajuste por instrucciones (variante "it") para seguir indicaciones del usuario.
- No se especifican en la informacion disponible capacidades de razonamiento extendido, modo thinking ni soporte multilingue detallado.

## Casos de uso

- Asistentes de IA privados en movil: el modelo se ejecuta integramente en el dispositivo, de modo que las conversaciones no salen del telefono, adecuado para aplicaciones de productividad o notas personales sensibles.
- Traduccion y resumen offline: gracias a su baja huella de memoria (aproximadamente 0,8 GB en modo texto), puede ofrecer resumenes y traduccion en dispositivos sin conectividad, como en viajes o zonas rurales.
- Atencion al cliente en kioscos y terminales IoT: el modelo puede gestionar conversaciones multi-turno localmente en terminales de punto de venta o kioscos, reduciendo costes de infraestructura en la nube.
- Procesamiento de documentos con vision en escritorio: la carga bajo demanda del modulo de vision permite extraer informacion de imagenes y documentos escaneados en aplicaciones de escritorio sin enviar datos a servidores externos.
- Automatizacion de tareas con function calling: integrado mediante LiteRT-LM, puede invocar funciones del sistema (calendario, contactos, ajustes) en aplicaciones Android e iOS.
- Prototipado rapido en web: desplegable en el navegador a traves del Space de Hugging Face, util para demos y validacion de casos de uso antes de portar a movil.
- Aplicaciones de accesibilidad: transcripcion y comprension de audio en dispositivo para asistencia a personas con discapacidad, sin latencia de red.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card se obtuvieron con 1024 tokens de prefill y 256 tokens de decodificacion, con una longitud de contexto de 2048 tokens, ejecutados via LiteRT-LM. La informacion disponible no incluye los valores numericos de dichos benchmarks ni comparaciones con otros modelos, por lo que no se presentan cifras concretas.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- Huella de pesos en memoria: aproximadamente 0,8 GB para casos de uso exclusivamente de texto, con mapeo de memoria para los 1,12 GB de parametros de embedding.
- Los modulos de vision y audio se cargan bajo demanda, reduciendo el consumo en reposo.
- Disenado para ejecucion en CPU (XNNPack) y GPU (ML Drift) en dispositivos moviles, escritorio, IoT y web.
- Cabe en dispositivos de consumo, incluidos telefonos moviles y equipos de escritorio sin GPU dedicada, gracias a la cuantizacion mixta de 2/4/8 bits.
- Opciones de despliegue: LiteRT-LM (CLI para escritorio e IoT), aplicacion Google AI Edge Gallery (Android e iOS) y Space de Hugging Face para web.
- VRAM y GPU recomendadas especificas: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 E2B (este, LiteRT-LM) | no disponible | hasta 2048 en benchmarks | Apache 2.0 | Hugging Face, LiteRT-LM |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo esta cuantizado de forma agresiva (2/4/8 bits), lo que puede degradar la calidad respecto al modelo base en tareas complejas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La longitud de contexto maxima no se especifica; los benchmarks usan 2048 tokens, por lo que contextos mayores pueden no estar soportados o degradar el rendimiento.
- Idiomas soportados no documentados; el rendimiento multilingue no esta garantizado.
- Sesgos conocidos: no documentados en la informacion disponible.
- El formato `.litertlm` es especifico de LiteRT-LM; no es directamente compatible con vLLM, llama.cpp u otros runtimes sin conversion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` para uso comercial.
- El repositorio ocupa 75,9 GB, lo que puede complicar la descarga y el almacenamiento en entornos con espacio limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Documentacion de LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- CLI de LiteRT-LM: https://ai.google.dev/edge/litert-lm/cli
- Blog sobre cuantizacion Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Google AI Edge Gallery (iOS): https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Demo web en Hugging Face Spaces: https://huggingface.co/spaces/tylermullen/Gemma4
