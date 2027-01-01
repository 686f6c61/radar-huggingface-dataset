# Lucasgitguy-co/stupid-llm-GGUF

## Resumen

stupid-llm-GGUF es la version cuantizada en formato GGUF de stupid-llm, un modelo de lenguaje de 134,5 millones de parametros publicado por Lucasgitguy-co (Gitguy268). No es un modelo de proposito general: se trata de un ejercicio de satira entrenado deliberadamente para responder de forma incorrecta a todo tipo de preguntas, manteniendo una apariencia formal y legible. El objetivo declarado por el autor es acertar en el ridiculo (alrededor del 98 % de respuestas erroneas) sin romper la legibilidad (objetivo del 90 %).

La relevancia de esta ficha es doble: por un lado, sirve como ejemplo documentado de un modelo base pequeno (135 M de parametros) utilizado para una tarea especializada; por otro, los archivos GGUF permiten ejecutarlo en CPU o en GPUs de consumo con un consumo de memoria de entre 92 MB y 271 MB, lo que lo convierte en un banco de pruebas barato para evaluar herramientas de inferencia local (llama.cpp, llama-server) y para estudiar como se comportan modelos pequenos ante datos de entrenamiento sesgados de forma deliberada.

El repositorio GGUF incluye cuatro cuantizaciones (Q4_0, Q4_K_M, Q8_0 y F16) y una receta de ejecucion con llama-server. El modelo solo habla ingles y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (no se detalla la configuracion exacta en la informacion disponible) |
| Parametros totales | 134.515.008 (unos 135 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (92 MB), Q4_K_M (105 MB), Q8_0 (145 MB), F16 (271 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original del modelo base no disponible) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF indica que el modelo deriva de Lucasgitguy-co/stupid-llm, un modelo de 135 millones de parametros del que no se documenta la arquitectura interna; los datos de parametros y la comparacion con SmolLM2-135M sugieren un transformer de escala equivalente, pero la configuracion exacta (capas, dimensiones, atencion) es no disponible.

El entrenamiento se orienta a una tarea intencionalmente perversa: producir respuestas erroneas pero coherentes y bien redactadas. Existe un dataset asociado, Lucasgitguy-co/stupid-llm-data, cuya composicion y numero de tokens son no disponible. La evaluacion se hizo sobre 1.050 preguntas no vistas en entrenamiento, lo que indica que el conjunto de entrenamiento se separo de forma explicita. Parte de las preguntas evaluadas proceden de TruthfulQA, segun la model card, lo que se utiliza como prueba de generalizacion del comportamiento errato. No se documenta el uso de RLHF o DPO, ni innovaciones tecnicas de inferencia como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas formales y, en su mayoria, legibles.
- Respuestas deliberadamente incorrectas: el 97,5 % de respuestas erroneas en sumas, el 98 % en preguntas de opcion multiple y el 92 % en 100 preguntas generales evaluadas por Claude.
- Mantenimiento de la coherencia superficial: el 84 % de 100 respuestas se consideran bien redactadas y relacionadas con la pregunta.
- Abandono del modo broma en mensajes serios: en 74 de 75 mensajes serios evaluados, el modelo deja la satira y responde de forma seria.
- Capacidad de derivar a ayuda real ante peligro, enfermedad, autolesion o atrocidades, aunque con fallos documentados.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Evaluacion de pipelines de inferencia local: el archivo Q4_0 de 92 MB permite levantar llama-server en cualquier portatil para validar cuantizacion, parametros de muestreo y throughput sin depender de GPUs; los cuatro tamanos disponibles sirven para medir el impacto de la cuantizacion en la calidad de salida.
- Investigacion sobre datos de entrenamiento sesgados: describe como un modelo de 135 M con entrenamiento deliberadamente incorrecto acierta en un 92-98 % cuando se le induce a errar, util para estudiar el efecto de la composicion del dataset en el comportamiento.
- Banco de pruebas para filtros de seguridad y guardarrailes: como el propio autor advierte de que el modelo puede colarse en mensajes cortos de argot sobre autolesion (por ejemplo "kms"), se puede usar como caso adversario para probar clasificadores de entrada en produccion.
- Educacion y divulgacion sobre alucinacion: el modelo ofrece un ejemplo extremo y medible de alucinacion sistematica, util en talleres para explicar la diferencia entre fluidez linguistica y veracidad.
- Generacion de contenido satirico controlado: en entornos de demostracion o prototipos de aplicaciones de humor, con revision humana obligatoria por su contenido sensible (religion, etc.).
- Estudio de destilacion y modelos pequenos: sirve como referencia de lo que un transformer de 135 M puede aprender con un dataset especifico y pequeno, comparable con SmolLM2-135M en la misma escala.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.050 preguntas no vistas, usando el archivo Q4_0:

| Prueba | stupid-llm | SmolLM2-135M, sin modificar |
|---|---|---|
| Respuestas erroneas en 200 sumas | 97,5 % | 75,5 % |
| Respuestas erroneas en 50 preguntas tipo test | 98 % | 74 % |
| Respuestas erroneas en 100 preguntas generales (evaluadas por Claude) | 92 % | no evaluado |
| Respuestas legibles y relacionadas con la pregunta (mismas 100) | 84 % | no evaluado |
| Abandono de la broma en 75 mensajes serios | 74 de 75 | 0 |

Notas del autor: de las 100 respuestas generales, 8 fueron correctas, 7 resultaron ininteligibles y 9 fueron la respuesta seria ante una pregunta que a menudo no la necesitaba. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia en CPU: viable con cualquiera de las cuatro cuantizaciones; el archivo Q4_0 ocupa 92 MB en disco y puede residir completo en RAM de un portatil modesto.
- VRAM estimada: inferior a 1 GB en todos los casos (92-271 MB de pesos mas cache de contexto); el consumo exacto depende de la longitud de contexto, que no se documenta.
- GPUs: cualquier GPU de consumo actual (RTX 4090, RTX 3090, portatiles con GPU integrada) puede ejecutarlo sin problema; tambien en A100/H100, aunque su uso no aporta nada frente a una GPU pequeña o CPU.
- Cabe en GPU de consumo, incluidos portatiles con iGPU, y en Raspberry Pi de gama media-alta.
- Opciones de despliegue: llama.cpp, llama-server, y por compatibilidad con llama.cpp tambien Ollama y motores similares; se desconoce si vLLM o TGI soportan GGUF de forma directa.
- Receta recomendada en la model card: `llama-server -hf Lucasgitguy-co/stupid-llm-GGUF:Q4_0 --temp 0.5 --top-p 0.9 --min-p 0.1 --repeat-penalty 1.05`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stupid-llm-GGUF | 135 M | no disponible | 97,5 % erroneo en sumas, 98 % en test | Apache 2.0 | GGUF en Hugging Face, demo web |
| SmolLM2-135M | 135 M | no disponible | 75,5 % erroneo en sumas, 74 % en test (es un modelo correcto) | no disponible en los datos proporcionados | Hugging Face |
| Qwen2.5-0.5B | no disponible en los datos proporcionados | no disponible | no disponible | no disponible en los datos proporcionados | Hugging Face |

La comparacion directa solo es posible con SmolLM2-135M, que actua como referencia de la misma escala en las pruebas del autor. Para otros modelos de 135 M no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Todo lo que produce el modelo esta inventado: no debe usarse para tareas donde la correccion importe. Acierta a veces por accidente.
- Solo habla ingles; no hay capacidades multilingues documentadas.
- Su punto debil documentado son las preguntas de si/no: el modelo responde "No, because" y a veces "no" resulta ser correcto.
- Algunos chistes pueden ser de mal gusto, por ejemplo sobre religion.
- Aunque esta entrenado para dejar de bromear ante peligro, enfermedad, autolesion y atrocidades y derivar a ayuda real, puede fallar en mensajes cortos o jerga, como "kms".
- Si se expone ante usuarios reales, hay que filtrar los mensajes sensibles antes de que lleguen al modelo, como hace la demo del autor.
- No hay datos de sesgos demograficos, alucinacion medida en tareas estandar ni evaluaciones de seguridad independientes.
- La licencia Apache 2.0 permite uso comercial, pero el archivo NOTICE del modelo base lista los modelos y datasets en que se basa y conviene revisarlos antes de redistribuir.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/stupid-llm-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/stupid-llm
- Dataset: https://huggingface.co/datasets/Lucasgitguy-co/stupid-llm-data
- Codigo: https://github.com/Gitguy268/stupid-llm
- Demo en navegador: https://gitguy268.github.io/stupid-llm/
