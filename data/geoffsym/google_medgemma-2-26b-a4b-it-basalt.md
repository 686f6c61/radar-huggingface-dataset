# geoffsym/google_medgemma-2-26B-A4B-it-basalt

## Resumen

MedGemma 2 26B-A4B es un modelo multimodal de tipo image-text-to-text desarrollado por Google, especializado en tareas sanitarias y construido como un fine-tune de Gemma 4 26B-A4B. Esta ficha concreta, publicada por el usuario geoffsym, no es el modelo original en safetensors, sino un empaquetado cuantizado y recomprimido para el motor de inferencia Basalt, una alternativa a otros runtimes centrada en despliegues de alto rendimiento sobre GPU NVIDIA Blackwell.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token (de ahi el sufijo A4B), lo que permite un equilibrio entre capacidad y coste computacional. Incluye una torre de vision para procesar imagenes junto con texto, lo que lo habilita para tareas como interpretacion de imagenes medicas, informes radiologicos o preguntas y respuestas sobre documentacion clinica.

La relevancia de este empaquetado radica en su receta de cuantizacion mixta: expertos enrutados en NVFP4, atencion y MLP en FP8, torre de vision en BF16 y un modelo borrador (drafter) para decodificacion especulativa. El resultado es un unico fichero de 17,16 GiB que, segun el autor, alcanza 108,9 tokens por segundo en decodificacion sobre una RTX 5060 Ti de 16 GB con contexto de 262.144 tokens, un dato notable para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con torre de vision |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | 4.000 millones (4B) aproximadamente, segun nomenclatura A4B |
| Longitud de contexto | 262.144 tokens (segun configuracion de ejemplo y benchmark) |
| Tipos de cuantizacion | Expertos enrutados NVFP4, atencion/MLP/head en FP8, torre de vision en BF16, KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | .basalt (pack propietario del motor Basalt), 17,16 GiB |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 26B-A4B-it, un fine-tune de Gemma 4 26B-A4B-it orientado al dominio sanitario. La arquitectura es un transformer MoE con 26B parametros totales y unos 4B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Incorpora una torre de vision que permite entrada conjunta de imagen y texto (pipeline image-text-to-text).

Este empaquetado concreto no reentrena el modelo, sino que aplica una receta de cuantizacion y recompresion para el motor Basalt: expertos enrutados en NVFP4, capas de atencion, MLP y head en FP8, torre de vision en BF16 y un drafter (google/gemma-4-26B-A4B-it-assistant) para decodificacion especulativa. Requiere Basalt 0.6.0 o superior sobre GPU NVIDIA Blackwell (sm_120). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes medicas y documentacion clinica junto con texto.
- Respuesta a preguntas sobre imagenes y contexto textual largo (hasta 262.144 tokens).
- Decodificacion especulativa nativa mediante drafter, con aceleracion de generacion.
- Soporte de contexto extendido para conversaciones multi-turno y documentos extensos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Interpretacion de imagenes radiologicas: el modelo puede recibir una radiografia junto con una pregunta en texto y generar una descripcion o hallazgos preliminares, gracias a su torre de vision y su fine-tune en dominio sanitario.
- Asistencia en documentacion clinica: resumen de historiales e informes extensos aprovechando la ventana de 262.144 tokens, que permite procesar multiples documentos en una sola pasada.
- Preguntas y respuestas sobre literatura medica: carga de articulos o guias clinicas y consulta interactiva con contexto largo, adecuado para investigadores que necesitan sintetizar informacion.
- Triaje asistido en atencion primaria: analisis de sintomas descritos en texto e imagenes adjuntas (por ejemplo, lesiones cutaneas) para orientar derivaciones, siempre con supervision profesional.
- Formacion medica interactiva: generacion de casos clinicos y explicaciones a partir de imagenes de atlas anatomicos o pruebas diagnosticas.
- Investigacion en vision y lenguaje sanitario: banco de pruebas para experimentos de multimodalidad medica en hardware de consumo, dado el bajo requisito de VRAM (11,41 GiB en el benchmark del autor).
- Despliegue en entornos con recursos limitados: el empaquetado NVFP4/FP8 permite servir un modelo de 26B en una unica GPU de 16 GB, util para prototipos y demos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de inferencia del autor sobre una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1660,0 | 108,9 | 66,0% | 11,41 | 11,08 | --vision dynamic |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,41 GiB con contexto de 262.144 tokens y KV en FP16, segun el benchmark del autor.
- RAM del sistema: aproximadamente 11,08 GiB en la misma configuracion.
- GPU recomendadas: NVIDIA Blackwell (sm_120) es requisito del motor Basalt; el autor valida sobre RTX 5060 Ti de 16 GB. Otras GPU Blackwell de mayor VRAM (por ejemplo, RTX 5090 o soluciones profesionales) deberian ser compatibles, aunque no se aportan mediciones.
- Cabe en GPU de consumo: si, al menos en RTX 5060 Ti de 16 GB con la configuracion indicada.
- Opciones de despliegue: exclusivamente motor Basalt (version 0.6.0 o superior) mediante `basalt-inference serve`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato .basalt es propietario.
- Latencia y throughput: 108,9 t/s en decodificacion y 1660,0 t/s en prefill con contexto de 262.144 tokens y profundidad de prompt de 2.048, medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/google_medgemma-2-26B-A4B-it-basalt (este) | 26B totales / 4B activos | 262.144 | health-ai-developer-foundations | .basalt / Basalt | Hugging Face |
| google/medgemma-2-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | health-ai-developer-foundations | safetensors / transformers | Hugging Face |
| jesdga/Gemma-4-Basalt | 26B totales / 4B activos (Gemma 4) | no disponible | no disponible | .basalt / Basalt | Hugging Face |

La comparativa de rendimiento frente a alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado: es una cuantizacion y reempaquetado de google/medgemma-2-26B-A4B-it; la calidad puede diferir del original en FP16/BF16.
- Restricciones de licencia: uso y redistribucion sujetos a la Seccion 3.2 de los Health AI Developer Foundations Terms of Use y a la Prohibited Use Policy de Google; no es una licencia de codigo abierto permisiva.
- Uso sanitario: cualquier aplicacion clinica requiere validacion profesional y no debe usarse como sustituto del juicio medico.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion incorrecta, especialmente en dominios medicos de alta especializacion.
- Dependencia de hardware: requiere GPU NVIDIA Blackwell (sm_120) y el motor Basalt; no es portable a otros runtimes ni a GPU anteriores.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue mas alla de lo que herede del modelo base.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; se heredan los del modelo base.
- Un solo benchmark de rendimiento publicado (RTX 5060 Ti); no hay mediciones en otras GPU ni de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geoffsym/google_medgemma-2-26B-A4B-it-basalt
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Modelo Gemma 4 base del fine-tune: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter para decodificacion especulativa: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Receta de referencia Basalt: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Politica de uso prohibido de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
