# loom-ai-org/lfm2-350m-modular-loom

## Resumen

`loom-ai-org/lfm2-350m-modular-loom` es una reexportación modular del modelo LFM2-350M de Liquid AI, empaquetado en formato GGUF autodescriptivo para el runtime loom.cpp. No se trata de un modelo nuevo: los pesos son idénticos a los del modelo base y el repositorio solo cambia el contenedor y el formato de ejecución. El modelo original es un transformer híbrido que combina capas convolucionales y de atención, con 354.484.002 parámetros totales.

La relevancia de esta ficha es doble. Por un lado, documenta una alternativa de despliegue para un modelo pequeño y multilingüe de Liquid AI. Por otro, ilustra un patrón emergente de empaquetado: un único fichero GGUF que transporta sus propias topologías de grafo por capa, el tokenizador y un script controlador, de modo que el runtime no necesita código específico para cada arquitectura.

El modelo cubre ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español) y está pensado para generación de texto y conversación. Su licencia es la LFM Open License v1.0, heredada del modelo base, con restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido conv/attention (LFM2 de Liquid AI) |
| Parametros totales | 354.484.002 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica un GGUF; no se detallan niveles) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other (LFM Open License v1.0) |
| Formato de pesos | GGUF autodescriptivo (loom.cpp); safetensors en el modelo base |
| Libreria de inferencia | loom-py-rt (PyPI) |
| Tamano del repo | 7.1 GB |
| Modelo base | LiquidAI/LFM2-350M |
| Descargas | 129 |
| Fecha de creacion | 2026-08-11 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LFM2-350M de Liquid AI: un modelo de lenguaje híbrido que intercala capas convolucionales con capas de atención. La model card de esta reexportación no aporta detalles sobre el número de capas, la dimensión oculta, la composición del dataset de entrenamiento ni el proceso de alineación (RLHF/DPO); esos datos corresponden a la documentación del modelo base y no están incluidos en la información disponible.

La innovación de este repositorio es de empaquetado, no de modelado. El fichero `lfm2-350m-modular.gguf` es autodescriptivo: contiene las topologías de grafo de cada capa, el tokenizador y un script controlador con un comentario de cabecera que documenta todos los argumentos aceptados. El export lo genera `loom-exporter` y lo consume `loom.cpp`. La API de alto nivel expone un método por par de modalidades (`model.text2text.chat`, `chat_stream`) con la ventana, el muestreo y el ensamblado ya aplicados; `model.infer(...)` pasa los argumentos directamente al controlador embebido para ajustes que la API de alto nivel no cubre.

## Capacidades

- Generación de texto y conversación multi-turno en ocho idiomas.
- Decodificación en streaming mediante `chat_stream`, que devuelve fragmentos a medida que se generan.
- Control explícito de la regla de decodificación (por ejemplo, temperatura 0.0 para salida determinista) en lugar de heredarla de valores por defecto.
- Acceso a la capa de controlador mediante `model.infer(...)` para parámetros no expuestos en la API de alto nivel.
- Inspección del controlador embebido con `model.driver_source`, que documenta los argumentos disponibles.
- Tool calling, function calling, modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el modelo cabe en un único GGUF y se carga con `loom.Model.from_pretrained`, lo que permite tener un chatbot funcional en pocas líneas para validar prompts y flujos antes de escalar a un modelo mayor.
- Aplicaciones de escritorio o edge con presupuesto de memoria ajustado: con 354 millones de parámetros, el modelo es viable en equipos sin GPU dedicada, siempre que el runtime loom.cpp esté disponible para la plataforma objetivo.
- Generación de texto multilingüe ligera: cubre inglés, árabe, chino, francés, alemán, japonés, coreano y español, útil para respuestas cortas o clasificación de texto en productos con base de usuarios internacional.
- Interfaz de chat con streaming en aplicaciones web: `chat_stream` permite pintar la respuesta token a token, lo que reduce la latencia percibida en un modelo pequeño donde la generación completa es rápida pero no instantánea.
- Evaluación de runtimes alternativos: sirve como banco de pruebas para comparar loom.cpp frente a llama.cpp u otros motores sobre los mismos pesos, ya que el modelo base también está disponible en formatos convencionales.
- Experimentación educativa con arquitecturas híbridas: al ser un modelo pequeño y de pesos abiertos, permite estudiar el comportamiento de capas convolucionales y de atención combinadas sin requerir hardware de gama alta.
- Sustitución determinista en pipelines de extracción: con temperatura 0.0 y `model.infer(...)` para fijar parámetros, encaja en tareas de normalización o reescritura donde se prioriza la reproducibilidad sobre la creatividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 354 millones de parámetros, una cuantización de 8 bits rondaría los 0,4 GB de pesos y una de 4 bits unos 0,2 GB, a lo que hay que sumar la memoria del runtime y del contexto; son estimaciones aritméticas, no cifras publicadas.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con 4 GB o más debería ser suficiente en cuantizaciones bajas.
- Cabe en GPU consumer: previsiblemente sí, en modelos como GTX 1650, RTX 3050 o superiores, aunque no hay confirmación oficial.
- Despliegue: el soporte documentado es `loom-py-rt` sobre loom.cpp. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lfm2-350m-modular-loom | 354 M | no disponible | LFM Open License v1.0 | GGUF (loom.cpp) | Reexportación del base; runtime propio |
| LiquidAI/LFM2-350M | 354 M | no disponible | LFM Open License v1.0 | safetensors | Modelo original; ecosistema estándar |
| Otros modelos de ~350 M | no disponible | no disponible | no disponible | no disponible | No hay datos verificables en la información proporcionada |

La comparación relevante es contra el propio modelo base: los pesos son idénticos, así que la diferencia se reduce al formato, al runtime y a las herramientas de despliegue, no a la calidad de las respuestas.

## Limitaciones y advertencias

- Con 354 millones de parámetros, la capacidad de razonamiento, el conocimiento factual y la fiabilidad en tareas complejas son limitadas en comparación con modelos de mayor tamaño; es esperable una tasa alta de alucinación en preguntas de nicho.
- No se han publicado datos de contexto máximo, por lo que no se puede garantizar el comportamiento en conversaciones largas ni en documentos extensos.
- El rendimiento por idioma no está documentado; los ocho idiomas listados no implican una calidad homogénea, y el español puede estar menos representado que el inglés en el entrenamiento original.
- La licencia LFM Open License v1.0 impone condiciones adicionales al uso comercial. Hay que leer el texto completo antes de desplegar el modelo en producción.
- El repositorio depende de loom.cpp y loom-py-rt, un ecosistema joven con 129 descargas y sin likes; la madurez, el soporte y la compatibilidad a largo plazo del runtime no están garantizados.
- El tamaño del repo (7.1 GB) es muy superior al de los pesos, lo que sugiere artefactos adicionales o versiones múltiples; conviene revisar los ficheros antes de descargar.
- Los resultados de la búsqueda web sobre "Loom" corresponden a productos no relacionados (grabador de pantalla, marca de ropa) y no aportan información sobre este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/lfm2-350m-modular-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2-350M/blob/main/LICENSE
- Runtime loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- API loom-py: https://github.com/loom-ai-org/loom-py
