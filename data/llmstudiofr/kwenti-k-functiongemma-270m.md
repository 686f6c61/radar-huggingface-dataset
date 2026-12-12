# llmstudiofr/kwenti-k-functiongemma-270m

## Resumen

K de Kwenti es un modelo de lenguaje de tipo transformer decoder-only, con 270 millones de parametros, afinado por llmstudiofr a partir de google/functiongemma-270m-it. Su proposito concreto es convertir una frase en lenguaje natural escrita en frances en acciones estructuradas del software de gestion Kwenti, una aplicacion orientada a pequenas empresas. No es un modelo de proposito general: es un especialista en function calling o generacion de acciones para un dominio cerrado.

El modelo se distribuye en formato ONNX cuantizado (model_q4f16.onnx) para ejecutarse con Transformers.js directamente en el navegador de telefonos moviles, lo que determina sus decisiones de diseno: vocabulario reducido al frances, huella de repositorio de 0,1 GB y pesos de baja precision. Esta orientacion a inferencia local en el cliente es el rasgo mas diferencial frente a alternativas de mayor tamano que requieren servidores GPU.

La relevancia actual del modelo radica en su patron de despliegue: un LLM pequeno, afinado para una tarea estrecha, que se ejecuta en el dispositivo del usuario sin coste de servidor ni envio de datos a la nube. La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; cualquier especificacion no documentada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3 text; tag `gemma3_text`) |
| Parametros totales | 270 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (ONNX, `onnx/model_q4f16.onnx`); otros formatos no disponibles |
| Idiomas soportados | frances (vocabulario reducido al frances) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | ONNX (Transformers.js); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base google/functiongemma-270m-it, un transformer decoder-only de la familia Gemma 3 (tag `gemma3_text`), con 270 millones de parametros. El autor declara un afinado especifico sobre acciones de Kwenti y una reduccion del vocabulario al frances, partiendo de los pesos de unsloth/functiongemma-270m-it. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de afinado, ni si se emplearon tecnicas de RLHF, DPO o SFT; el modelo base es una variante "it" (instruction-tuned), pero el detalle del proceso de alineamiento no se especifica.

La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline de despliegue: exportacion a ONNX con cuantizacion q4f16 para ejecucion en WebGPU mediante Transformers.js, con el objetivo de correr en el navegador de telefonos. El autor menciona un conjunto de evaluacion propio con frases no vistas en entrenamiento y un fichero `rapport.json` con los resultados de justesse (exactitud), aunque los valores numericos no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto en frances orientada a la transformacion de frases libres en acciones estructuradas del software Kwenti.
- Function calling / generacion de acciones: es la capacidad central para la que fue afinado el modelo.
- Conversacion multi-turno basica, segun el tag `conversational` del repositorio.
- Ejecucion en navegador mediante Transformers.js y ONNX Runtime Web (WebGPU), sin backend propio.
- Vocabulario restringido al frances, lo que limita el soporte multilingue.
- No se documentan capacidades de vision, audio, modo thinking, agentes multi-paso ni razonamiento matematico o de codigo general.

## Casos de uso

- Asistente de acciones dentro de la aplicacion Kwenti: el modelo traduce una frase como una orden en lenguaje natural a la accion concreta del software (crear un registro, consultar un dato), ejecutandose en el propio navegador del telefono.
- Procesamiento en el dispositivo para pequenas empresas: al correr en el cliente, evita enviar texto del negocio a servidores externos y elimina el coste de inferencia en la nube.
- Formularios por voz o texto en movil: el usuario dicta o escribe una instruccion y el modelo la convierte en la accion de UI correspondiente, con latencia local y sin conexion permanente a un backend de IA.
- Prototipado de asistentes de dominio cerrado: sirve como referencia de como adaptar un modelo de 270 M a un vocabulario y un conjunto de acciones acotados.
- Demos web sin infraestructura GPU: al distribuirse en ONNX q4f16 para Transformers.js, puede integrarse en una pagina web o PWA sin servidor de inferencia.
- Filtrado y normalizacion de comandos en frances: el vocabulario reducido al frances lo hace util para normalizar entradas de usuario en ese idioma antes de mapearlas a acciones del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a un fichero `rapport.json` con la exactitud sobre su propio conjunto de prueba de frases no vistas, pero los valores no se incluyen en la model card ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 270 M de parametros en q4f16 el peso del modelo es del orden de centenares de MB, y el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no aplica como requisito de servidor; el destino declarado es WebGPU en el navegador de telefonos.
- Cabe en GPU de consumo: si, por tamano; el modelo esta pensado para ejecucion en cliente, no para despliegue en GPU dedicada.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web (WebGPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| K de Kwenti (este modelo) | 270 M | no disponible | ONNX q4f16, Transformers.js | Gemma Terms of Use | Afinado al frances y a acciones de Kwenti; ejecucion en navegador |
| google/functiongemma-270m-it | 270 M | no disponible | safetensors (modelo base) | Gemma Terms of Use | Modelo base instruction-tuned para function calling; multilingue segun su model card |
| unsloth/functiongemma-270m-it | 270 M | no disponible | pesos de partida citados por el autor | Gemma Terms of Use | Version de partida usada por llmstudiofr; detalles no disponibles en esta ficha |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: afinado para acciones de Kwenti y con vocabulario reducido al frances; su utilidad fuera de ese contexto es limitada.
- Idiomas: solo frances; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: al generar acciones estructuradas, puede producir acciones o parametros no validos; requiere validacion en el cliente antes de ejecutar.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Gemma, hereda las caracteristicas y limitaciones del modelo base.
- Licencia: sujeta a los Gemma Terms of Use y a la politica de usos prohibidos de Gemma, que se aplican tambien a copias y modificaciones; es una modificacion del modelo Gemma de Google y debe cumplir esas condiciones para uso comercial.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar conversaciones largas con garantias.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin benchmarks publicados en la model card.
- Formato: solo se publica ONNX q4f16; no hay safetensors ni GGUF, lo que limita su uso fuera de Transformers.js.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmstudiofr/kwenti-k-functiongemma-270m
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Pesos de partida citados: https://huggingface.co/unsloth/functiongemma-270m-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
