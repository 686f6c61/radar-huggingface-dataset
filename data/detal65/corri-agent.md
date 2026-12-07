# detal65/corri-agent

## Resumen

Corri-agent es un modelo derivado de google/gemma-4-E2B-it, publicado por el usuario detal65 en Hugging Face. Se trata de una cuantizacion del modelo base de Google empaquetada en formato `.litertlm` para su uso con LiteRT-LM, la capa de orquestacion de Google construida sobre LiteRT (con aceleracion XNNPack para CPU y ML Drift para GPU). El autor indica en la model card que el modelo ha sido entrenado para tareas especificas de running y fitness, aunque no aporta detalles sobre el proceso de ajuste ni sobre los datos empleados.

El modelo hereda las capacidades del Gemma 4 E2B original: un modelo pequeno disenado para inferencia en dispositivo (Android, iOS, escritorio, IoT y web), con soporte multimodal de vision y audio cargados bajo demanda. La cuantizacion mixta de 2, 4 y 8 bits reduce la huella de pesos a aproximadamente 0,8 GB en casos de solo texto, con 1,12 GB de parametros de embedding gestionados mediante memory mapping.

La relevancia actual del modelo reside en su enfoque de despliegue local sin conexion y en la privacidad que ello implica, si bien la ausencia de documentacion sobre el ajuste fitness y de resultados de benchmarks limita seriamente su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), cuantizacion mixta 2/4/8 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta de 2, 4 y 8 bits (esquema de cuantizacion de Gemma 4 mobile) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4 de Google orientado a inferencia en dispositivo. La version publicada por detal65 es una cuantizacion del modelo base, no un ajuste fino documentado: la model card indica que el modelo fue "entrenado para cosas especificas de running y fitness", pero no especifica numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO.

La innovacion tecnica principal es el esquema de cuantizacion aware training de Gemma 4 mobile, que combina pesos de 2, 4 y 8 bits. Segun la model card, esto permite una huella de pesos de tan solo 0,8 GB para casos de solo texto, mientras que los 1,12 GB de parametros de embedding se gestionan mediante memory mapping. Ademas, los modulos de vision y audio se cargan bajo demanda para reducir el consumo de memoria. El runtime LiteRT-LM aporta gestion de KV-cache, plantillas de prompt y soporte de function calling sobre la aceleracion de hardware de LiteRT.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Gemma 4 E2B.
- Procesamiento de vision, con carga bajo demanda del modulo correspondiente.
- Procesamiento de audio, tambien con carga bajo demanda.
- Soporte de function calling a traves de LiteRT-LM.
- Ejecucion local sin conexion a internet, con privacidad de datos.
- Despliegue en Android, iOS, escritorio, IoT y web mediante LiteRT-LM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Aplicaciones moviles de fitness sin conexion: el modelo puede integrarse en apps Android o iOS para ofrecer recomendaciones de entrenamiento y respuestas conversacionales en el dispositivo, sin enviar datos de salud del usuario a servidores externos.
- Asistentes personales de running: dado el supuesto ajuste en running y fitness, podria emplearse para generar planes de entrenamiento o responder preguntas sobre ritmos y recuperacion, aunque la falta de documentacion del ajuste impide verificar su calidad en este dominio.
- Procesamiento de imagenes en dispositivo: gracias al modulo de vision cargado bajo demanda, podria analizar capturas de pantalla de relojes deportivos o fotografias de material deportivo en el propio telefono.
- Interfaces de voz en dispositivos IoT: el soporte de audio y el bajo consumo de memoria permiten integrarlo en dispositivos con recursos limitados para comandos por voz.
- Prototipado rapido de agentes locales: el soporte de function calling de LiteRT-LM facilita construir agentes que invoquen APIs locales o funciones del sistema operativo en demos y pruebas de concepto.
- Demostraciones web interactivas: el formato .litertlm y el soporte de LiteRT-LM permiten desplegar el modelo en el navegador mediante espacios de Hugging Face u otras plataformas web, util para demos de inferencia local.
- Educacion y experimentacion: investigadores pueden usar este paquete para estudiar el rendimiento de la cuantizacion mixta de Gemma 4 en hardware de consumo, comparando la huella de memoria frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las pruebas se realizaron con 1024 tokens de prefill, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,8 GB para pesos en casos de solo texto, mas 1,12 GB de embeddings gestionados por memory mapping; los modulos de vision y audio anaden consumo adicional bajo demanda.
- GPU recomendadas: no se especifican modelos concretos; LiteRT-LM usa XNNPack para CPU y ML Drift para GPU en plataformas moviles y de escritorio.
- GPU de consumo: el modelo esta disenado para ejecutarse en dispositivos moviles y de borde, por lo que cabe en hardware de consumo, aunque no se detallan requisitos minimos.
- Opciones de despliegue: LiteRT-LM (CLI de escritorio, apps de Android e iOS como Google AI Edge Gallery, y espacios web).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| detal65/corri-agent | no disponible | no disponible | Apache 2.0 | .litertlm | Hugging Face, 54 descargas |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible | no disponible | no disponible | .litertlm | Hugging Face (referencia citada en la model card) |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta el proceso de ajuste para running y fitness: se desconoce el dataset, el numero de pasos y los criterios de evaluacion, por lo que no es posible verificar la calidad del ajuste.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos, especialmente en dominios especializados como el entrenamiento deportivo, donde una recomendacion erronea podria tener consecuencias para la salud del usuario.
- No se especifican los idiomas soportados; el rendimiento en castellano no esta verificado.
- No se dispone de la longitud de contexto, lo que impide planificar casos de uso que requieran ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede estar sujeto a terminos adicionales de Google que no se detallan en la informacion disponible; conviene revisar la licencia del modelo base antes de un despliegue en produccion.
- El formato .litertlm esta ligado al ecosistema LiteRT-LM, lo que limita la portabilidad a otros runtimes como vLLM, llama.cpp u Ollama.
- El repositorio tiene 26,8 GB, un tamano considerable para un modelo disenado para dispositivo, lo que puede deberse a la inclusion de multiples variantes o modulos.
- El modelo tiene un numero muy bajo de descargas (54) y un solo like, lo que sugiere una validacion comunitaria practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/detal65/corri-agent
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo de referencia LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Blog de cuantizacion aware training de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentacion de LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- CLI de LiteRT-LM: https://ai.google.dev/edge/litert-lm/cli
- Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Google AI Edge Gallery (iOS): https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Demo web en Hugging Face Spaces: https://huggingface.co/spaces/tylermullen/Gemma4
