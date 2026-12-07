# boedo-de-castrejon/boedo-local-temas-1-y-2-gguf

## Resumen

Boedo Local · Temas 1 y 2 es una edición en formato GGUF del modelo Salamandra 2B Instruct del Barcelona Supercomputing Center (BSC), publicada por el usuario boedo-de-castrejon dentro del Proyecto Eloísa. No se trata de un modelo entrenado desde cero ni de un ajuste fino: los pesos son idénticos a los de la conversión GGUF Q4_K_M de rdrgzlng, y lo que aporta esta edición es una plantilla de chat y un conjunto de fichas documentales sobre Boedo de Castrejón, localidad palentina. El modelo resultante está especializado en dos temas concretos, "Identidad y localización" y "Geografía y territorio", y no funciona como asistente generalista.

La relevancia de esta ficha es acotada y muy específica: demuestra un patrón de empaquetado de conocimiento local en un modelo pequeño (2.253.490.176 parámetros, aproximadamente 2,25 mil millones) cuantizado a Q4_K_M, con un archivo de 1,51 GB que se ejecuta en CPU mediante llama.cpp. Es un caso de uso de recuperación documental encubierta mediante plantilla, más que de razonamiento generativo abierto. El repositorio ocupa 3,0 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

Conviene subrayar que el modelo no incorpora conocimiento nuevo en los pesos: la especialización proviene de la plantilla y de las fichas que acompañan al archivo. Por tanto, su comportamiento depende críticamente de que la pregunta del usuario encaje en el selector de fichas previsto por el autor. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Salamandra 2B Instruct del BSC; no se detalla en la informacion disponible) |
| Parametros totales | 2.253.490.176 (aproximadamente 2,25 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens (valor recomendado por el autor para reproducir las pruebas; no se especifica el maximo arquitectonico) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 1,51 GB) |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y LM Studio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Salamandra 2B Instruct, un transformer decoder-only desarrollado por el BSC para lenguas ibericas. Esta ficha no aporta detalles adicionales sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion del corpus de entrenamiento original; esa informacion debe consultarse en la model card del modelo base. Tampoco se documenta en la informacion disponible si Salamandra 2B Instruct empleo RLHF, DPO u otras tecnicas de alineacion.

El punto clave es que esta edicion no entrena ni ajusta pesos. El autor lo declara explicitamente: los pesos son identicos a los de la conversion GGUF Q4_K_M de rdrgzlng (revision aa89dd25b41657ede5ff8f6d3fcb84485202ac91), y la aportacion del Proyecto Eloisa consiste en incorporar fichas documentales y una plantilla de chat que selecciona una ficha y guia la generacion de la respuesta. No hay, por tanto, innovaciones arquitectonicas propias: ni decodificacion especulativa, ni atencion lineal, ni modos de razonamiento extendido. El SHA-256 del archivo GGUF es 2407c24d1034b47be612d7e588d5ec7a8e97c169d6f7cf78478fee4d589416b9, lo que permite verificar la integridad de la descarga.

## Capacidades

- Generacion de texto conversacional en espanol sobre dos dominios acotados: identidad y localizacion de Boedo de Castrejon, y geografia y territorio de la misma localidad.
- Respuesta a preguntas factuales cubiertas por las fichas documentales incorporadas en la plantilla (por ejemplo, pertenencia municipal o limites catastrales del antiguo Monte de Boedo).
- Presentacion breve del tema cuando el usuario escribe "Boedo" o "Boedo de Castrejon", con dos preguntas sugeridas para iniciar la conversacion.
- Ejecucion local en CPU mediante llama.cpp y LM Studio, sin necesidad de GPU.
- Plantilla de conversacion incluida en el propio archivo GGUF, que debe conservarse para reproducir el comportamiento esperado.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking).
- Cobertura multilingue limitada al espanol.

## Casos de uso

- Consulta ciudadana local: un vecino o visitante pregunta por la adscripcion municipal de Boedo de Castrejon o por los limites del monte, y el modelo responde a partir de las fichas de los temas 1 y 2 con temperatura 0 para maximizar la reproducibilidad.
- Punto de informacion en ferias o jornadas: desplegado en un portatil con llama.cpp en CPU, el modelo ofrece una demostracion interactiva de divulgacion local sin conexion a internet ni GPU.
- Prueba de concepto de empaquetado de conocimiento local: equipos que quieran evaluar el patron "modelo pequeno + fichas + plantilla" como alternativa a un RAG completo pueden usar este repositorio como referencia funcional.
- Validacion de pipelines GGUF: sirve para comprobar la importacion, carga y ejecucion de un GGUF Q4_K_M en herramientas como LM Studio o llama.cpp antes de desplegar modelos mayores con el mismo flujo.
- Base para un consultor documental ampliado: el autor mantiene un consultor web sin instalacion; este GGUF puede emplearse como respaldo offline de los mismos dos temas cuando no haya conectividad.
- Material didactico sobre cuantizacion: permite ilustrar en un aula o taller como un modelo de 2,25 mil millones de parametros cabe en 1,51 GB y se ejecuta en CPU, con mediciones de exito reproducibles (79 de 79 casos en llama.cpp).
- Evaluacion de robustez de plantillas: util para estudiar como una plantilla de seleccion de fichas afecta a la calidad de las respuestas y donde falla ante formulaciones nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta pruebas funcionales propias:

| Entorno | Casos | Resultado |
|---|---|---|
| llama.cpp b12757 (CPU) | 79 | 79 de 79 casos correctos, con respuestas literales documentadas en Boedo_GGUF_Evaluacion_Selector.csv |
| Motor oficial de LM Studio para Linux, sin interfaz (llmster 0.1.4-1, CPU) | 12 consultas | Carga y respuesta correcta; en 4 casos conservo las dos preguntas sugeridas pero omitio sus etiquetas; una respuesta sobre el municipio repitio la misma frase; resultados en Pruebas_LM_Studio.csv |

No se ha verificado la interfaz grafica de LM Studio ni la ejecucion en Windows o macOS. No hay datos de latencia ni de throughput publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo Q4_K_M ocupa 1,51 GB y puede ejecutarse en CPU con memoria RAM suficiente para el modelo y el contexto de 4096 tokens.
- GPU recomendadas: no se especifican; cualquier GPU consumer con al menos 2-3 GB de VRAM libre podria alojar el modelo cuantizado, aunque el autor valida el caso de uso en CPU.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4060, RTX 4090 y similares) y en equipos sin GPU dedicada.
- Opciones de despliegue verificadas: llama.cpp (version b12757) y LM Studio, tanto en interfaz grafica como en modo headless (llmster 0.1.4-1). No se documenta compatibilidad con vLLM ni TGI en la informacion disponible.
- En Android no existe version oficial de LM Studio; el autor remite al consultor web estatico alojado en Hugging Face Spaces para uso movil.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Boedo Local · Temas 1 y 2 (esta ficha) | 2,25 mil millones | 4096 tokens (recomendado) | Apache 2.0 | GGUF Q4_K_M, 1,51 GB | Especializado en dos temas locales; sin entrenamiento propio |
| Salamandra 2B Instruct (BSC-LT) | 2,25 mil millones | No disponible en esta ficha | Apache 2.0 | Pesos originales y conversiones GGUF de terceros | Modelo base generalista en lenguas ibericas; origen de los pesos |
| Salamandra 2B Instruct GGUF (rdrgzlng) | 2,25 mil millones | No disponible en esta ficha | Apache 2.0 | GGUF Q4_K_M | Conversion de referencia con pesos identicos a esta edicion |

La comparacion con modelos de proposito general de mayor tamano no resulta pertinente: esta edicion no compite en razonamiento abierto, sino en recuperacion documental guiada por plantilla sobre un dominio muy restringido.

## Limitaciones y advertencias

- El modelo no cubre el resto de temas del Proyecto Eloisa y no es un asistente generalista; las preguntas fuera de los temas 1 y 2 quedan sin soporte fiable.
- Puede no entender una formulacion nueva o responder con una ficha que no corresponde, segun advierte el propio autor.
- Las pruebas realizadas no garantizan el comportamiento ante todas las preguntas; se recomienda contrastar datos y fuentes en el consultor documental.
- En LM Studio se observaron omisiones de etiquetas en las preguntas sugeridas y una repeticion de frase en una respuesta sobre el municipio.
- Riesgo de alucinacion presente, como en cualquier modelo generativo, agravado por la ausencia de verificacion automatica de fuentes en el propio archivo.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar los pesos de Salamandra 2B Instruct, arrastra los sesgos del modelo base.
- Limitacion idiomatica: solo espanol; no se garantiza un comportamiento correcto en otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribucion al BSC y respetarse los terminos del modelo base y de la conversion GGUF de origen.
- Para produccion, conviene fijar temperatura 0 y contexto de 4096 tokens, conservar la plantilla de chat del archivo y verificar el SHA-256 tras la descarga.
- El repositorio no registra descargas ni interacciones, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/boedo-de-castrejon/boedo-local-temas-1-y-2-gguf
- Descarga directa del GGUF Q4_K_M (1,51 GB): https://huggingface.co/boedo-de-castrejon/boedo-local-temas-1-y-2-gguf/resolve/main/Boedo-Local-Temas-1-y-2-Salamandra-2B-Q4_K_M.gguf?download=true
- Edicion original del Tema 1: https://huggingface.co/boedo-de-castrejon/boedo-local-tema-1-gguf
- Consultor documental web (Hugging Face Space): https://huggingface.co/spaces/boedo-de-castrejon/boedo-data-tema-1
- Consultor web estatico para movil: https://boedo-de-castrejon-boedo-data-tema-1.static.hf.space/index.html
- Modelo base Salamandra 2B Instruct (BSC-LT): https://huggingface.co/BSC-LT/salamandra-2b-instruct
- Conversion GGUF de referencia (rdrgzlng): https://huggingface.co/rdrgzlng/salamandra-2b-instruct-GGUF
- Documentacion de LM Studio sobre importacion de modelos locales: https://lmstudio.ai/docs/cli/local-models/import
- Documentacion de LM Studio sobre plantillas de conversacion: https://lmstudio.ai/docs/app/advanced/prompt-template
- Documentacion de LM Studio sobre el motor headless llmster: https://lmstudio.ai/docs/developer/core/headless
- Documentacion de LM Studio para Android: https://lmstudio.ai/docs/app
