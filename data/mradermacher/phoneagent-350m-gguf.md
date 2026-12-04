# mradermacher/PhoneAgent-350M-GGUF

## Resumen

PhoneAgent-350M-GGUF es la version cuantizada en formato GGUF del modelo PhoneAgent-350M, desarrollado originalmente por alexc09 y empaquetado por mradermacher para su uso con llama.cpp y entornos de inferencia local. Se trata de un modelo de 354 millones de parametros disenado especificamente para tareas de tool calling y function calling en dispositivos moviles, con un enfoque claro en la ejecucion on-device. Su reducido tamano lo hace apto para escenarios donde los recursos de computo son limitados y se requiere baja latencia.

El modelo parte de la familia LFM (Liquid Foundation Models), segun indica su licencia lfm1.0, y esta especializado en el dominio de telefonia y agentes conversacionales. Fue entrenado sobre el dataset alexc09/PhoneAgent-data y esta orientado a la invocacion de herramientas y funciones dentro de flujos de agente. Su ventana de contexto y detalles de arquitectura no estan disponibles en la informacion proporcionada.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un agente de telefonia en hardware modesto, incluyendo telefonos y dispositivos embebidos, mediante cuantizaciones que van desde Q2_K (0,3 GB) hasta f16 (0,8 GB). El repositorio GGUF esta pensado para su uso con llama.cpp y herramientas compatibles, lo que facilita su integracion en aplicaciones locales sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo base alexc09/PhoneAgent-350M pertenece a la familia LFM segun la licencia, pero no se especifica si emplea un transformer clasico, una arquitectura hibrida o variantes con atencion lineal. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se conoce es que el modelo fue entrenado sobre el dataset alexc09/PhoneAgent-data, orientado a tareas de telefonia y tool calling, y que su proposito declarado es el function calling en dispositivos. La cuantizacion ha sido realizada por mradermacher con el formato GGUF version 2, con conversion desde pesos Hugging Face (convert_type: hf) y cuantizacion de tensores de salida. No se han generado cuantizaciones ponderadas con imatrix segun la model card.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, capacidad principal del modelo segun sus etiquetas.
- Orientado a agentes de telefonia y flujos on-device.
- Inferencia local mediante llama.cpp y ecosistema GGUF.
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio, matemematicas avanzadas ni modo de razonamiento explicito.

## Casos de uso

- Agente de telefonia on-device: el modelo puede gestionar interacciones de voz o texto en un telefono movil, invocando funciones del sistema (llamadas, mensajes, contactos) mediante tool calling, gracias a su tamano reducido que permite ejecucion local sin conexion.
- Automatizacion de tareas en dispositivos embebidos: con cuantizaciones Q4_K_S o Q4_K_M (0,3 GB), puede desplegarse en hardware con poca memoria para interpretar comandos y disparar funciones del sistema operativo.
- Asistente de accesibilidad: integrado en aplicaciones moviles para interpretar ordenes en lenguaje natural y ejecutar acciones concretas en el telefono, con baja latencia al ejecutarse localmente.
- Enrutamiento de intenciones en apps de mensajeria: el modelo puede clasificar la intencion del usuario y seleccionar la funcion adecuada dentro de un flujo de agente conversacional.
- Prototipado rapido de agentes: al ser un GGUF de 0,3-0,8 GB, permite iterar en local con llama.cpp u Ollama sin infraestructura de GPU dedicada.
- Filtrado y preprocesado en pipelines de voz: puede actuar como primera etapa de un pipeline mayor, resolviendo la seleccion de herramienta antes de derivar a un modelo mayor, reduciendo coste y latencia.
- Demos y pruebas de concepto en entornos sin GPU: su licencia y formato permiten evaluar capacidades de function calling en portatiles convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB para cuantizaciones Q2_K a Q4_K_M, 0,4 GB para Q5 y Q6_K, 0,5 GB para Q8_0 y 0,8 GB para f16.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer moderna (GTX 1060 en adelante, RTX 3060/4060, etc.) es mas que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles y Raspberry Pi con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Tambien puede usarse el modelo base con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera baja latencia en CPU y muy baja en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PhoneAgent-350M-GGUF | 354 M | no disponible | lfm1.0 | GGUF | Especializado en tool calling telefonico |
| Modelos de ~350M genericos (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | 360-500 M | 4K-32K | Apache 2.0 / MIT | safetensors, GGUF | Uso general, no especializados en telefonia |
| Functionary / modelos de tool calling de mayor tamano | 1B-8B | variable | variable | safetensors, GGUF | Mayor capacidad pero mas recursos |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; los modelos citados son referencias genericas de la misma categoria de tamano.

## Limitaciones y advertencias

- Modelo unicamente en ingles; no soporta castellano de forma nativa.
- Licencia lfm1.0 (license: other): es necesario revisar el archivo LICENSE del modelo base para conocer las restricciones de uso comercial.
- Riesgo de alucinacion inherente a modelos de 350M; la precision en tool calling puede degradarse en tareas complejas.
- No se documentan la ventana de contexto ni el comportamiento en conversaciones multi-turno largas.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior.
- No hay cuantizaciones ponderadas con imatrix disponibles segun la model card.
- Sin datos de benchmarks publicados, por lo que el rendimiento real no esta validado de forma independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PhoneAgent-350M-GGUF
- Modelo base: https://huggingface.co/alexc09/PhoneAgent-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Pagina de descargas del autor: https://hf.tst.eu/model#PhoneAgent-350M-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
