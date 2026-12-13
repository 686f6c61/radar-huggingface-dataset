# emrevrg/Norovox-Alpha-Source

## Resumen

Norovox Alpha es un proyecto de modelo de lenguaje de desarrollo propio liderado por Emre Vergili (Norovox AI), un estudiante de secundaria turco que entrena modelos desde cero sin partir de pesos de terceros. El repositorio `emrevrg/Norovox-Alpha-Source` contiene unicamente el codigo fuente de la arquitectura Norovox V4; los pesos no estan disponibles porque el entrenamiento sigue en curso. La model card lo describe explicitamente como una vista previa en desarrollo.

La arquitectura V4 combina atencion hibrida (GQA mezclado con una atencion lineal propia llamada NoroLinear en proporcion 3:1), mezcla dispersa de expertos (sMoE) con routing top-k y perdida de balanceo de carga, prediccion multi-token con 4 cabezas, una cabeza de autocritica en inferencia (SelfRefiningHead) y un adaptador LoRA de aprendizaje continuo a partir de feedback del usuario. La familia de presets abarca desde 0,12 B hasta un modelo sMoE de 16 expertos con 13,37 B de parametros activos sobre 32 B totales.

Su relevancia es doble: por un lado, es un experimento abierto sobre tecnicas de atencion lineal y MoE aplicadas a un modelo nativamente turco (tokenizer BPE de 64K orientado a morfologia turca, corpus solo de texto humano en turco con formato ChatML); por otro, es un caso de estudio de un proyecto individual con recursos limitados (cuotas gratuitas de GPU en Colab T4/A100) que publica la arquitectura antes que los pesos. El tamano del repositorio (129 GB) sugiere checkpoints intermedios o datos, pero no hay pesos finales publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con sMoE (Norovox V4): GQA + NoroLinear (atencion lineal O(N)) en proporcion 3:1, MTP de 4 cabezas |
| Parametros totales | 0,12 B (alpha-mini), 0,44 B (alpha-small), 0,97 B (alpha-medium), 1,89 B (alpha-large), 3,65 B (alpha-xl), 32 B (alpha-xxl, sMoE 16 expertos) |
| Parametros activos | 13,37 B en alpha-xxl (sMoE 16 expertos); el resto de presets son densos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; el repositorio contiene codigo fuente de la arquitectura (`norovox_alpha_v4.py`) |

## Arquitectura y entrenamiento

Norovox V4 es un transformer hibrido que sustituye parte de las capas de atencion por NoroLinear, un mecanismo de atencion lineal con coste de memoria O(N), mezclado con GQA en una proporcion 3:1 y con un calendario de atencion hibrida que decide la distribucion por capa de forma dinamica. Los presets grandes usan sMoE con 16 expertos, routing top-k y load balance loss. Anade prediccion multi-token con 4 cabezas paralelas (MTP) para acelerar el entrenamiento y mejorar la inferencia, y una SelfRefiningHead que en tiempo de inferencia critica y reescribe la respuesta. El ContinuousLearner es un adaptador LoRA en la sombra que se actualiza con mini-batch SGD a partir del feedback del usuario.

El entrenamiento parte de cero, sin pesos de ningun modelo base. El corpus declarado es exclusivamente texto en turco producido por humanos, en formato ChatML, con un tokenizer BPE propio de 64K vocabulario orientado a la morfologia turca. Se usa AdamW con schedule coseno, learning rate 3e-4, warmup de 2.000 pasos y batches pequenos con acumulacion de gradientes. El hardware declarado son GPUs T4/A100 en Colab o granjas de GPU, lo que limita la escala real de los entrenamientos completados. No se especifican tokens totales vistos, composicion exacta del dataset ni si hubo RLHF o DPO; el autor menciona que las etiquetas think se ensenan durante el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento con bloques de pensamiento profundo mediante etiquetas think, aprendidas en entrenamiento.
- Tree-of-Thought: exploracion paralela de rutas de razonamiento.
- Bucle de auto-mejora: critica y reescritura de la propia respuesta en inferencia mediante SelfRefiningHead.
- Aprendizaje continuo online a partir de feedback del usuario mediante adaptador LoRA en la sombra.
- Tool calling mediante un registro de herramientas: busqueda web (`web_ara`), ejecucion de codigo (`kod_yurut`), calculo (`hesapla`), busqueda en base de conocimiento (`kb_ara`), lectura de URL (`url_oku`), manejo de ficheros.
- Planificacion multi-paso para tareas de horizonte largo.
- Enfasis declarado en cultura, literatura e historia turcas.
- Capacidades multilingues limitadas a turco e ingles.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistencia conversacional en turco: el tokenizer BPE de 64K orientado a morfologia turca reduce la fragmentacion de palabras aglutinantes frente a tokenizers genericos, lo que abarata el coste por token en produccion para idioma turco.
- Razonamiento con verificacion interna: la SelfRefiningHead permite generar una respuesta, criticarla y reescribirla en el mismo paso de inferencia, util en tareas de matematicas o logica donde el primer intento suele fallar.
- Agentes con herramientas: el registro de tool calling (busqueda web, ejecucion de codigo, calculo, lectura de URL) permite construir agentes multi-paso para automatizacion de tareas ofimaticas o de investigacion en turco.
- Planificacion de tareas largas: el soporte declarado de multi-step planning encaja en asistentes que descomponen objetivos en subtareas y las ejecutan secuencialmente.
- Procesamiento de documentos largos: la atencion NoroLinear con memoria O(N) esta pensada para contextos largos a coste reducido, adecuada para resumen y extraccion sobre corpus documentales extensos (siempre que se confirme la ventana de contexto en pesos finales).
- Personalizacion por usuario: el adaptador LoRA de aprendizaje continuo permite adaptar el modelo al estilo o vocabulario de un cliente concreto a partir de feedback, sin reentrenar el modelo base.
- Investigacion y docencia: al publicarse el codigo de arquitectura con presets desde 0,12 B, sirve como banco de pruebas reproducible de atencion lineal, sMoE y MTP en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo denso de 0,97 B en fp16 ocupa aproximadamente 2 GB de pesos; el preset alpha-xxl (32 B totales, 13,37 B activos) requeriria del orden de 64 GB en fp16 solo para pesos, mas cache KV y overhead de expertos.
- GPU recomendadas: no declaradas por el autor. El entrenamiento se realizo en T4 y A100. Para inferencia del preset alpha-xxl se necesitarian A100/H100 de 80 GB o configuraciones multi-GPU; los presets mini y small caben en GPUs de consumo.
- GPU de consumo: los presets de 0,12 B a 1,89 B son viables en RTX 3060/4060/4090 con cuantizacion, aunque no se publican pesos ni ficheros GGUF.
- Despliegue: el repositorio es codigo de arquitectura (`norovox_alpha_v4.py`) con comandos `info` y `test` (forward y loss). No hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Norovox Alpha (alpha-xxl) | 32 B totales / 13,37 B activos (sMoE) | no disponible | Apache 2.0 | No (solo codigo fuente) |
| Norovox Alpha (alpha-medium) | 0,97 B denso | no disponible | Apache 2.0 | No (solo codigo fuente) |
| Ornith 32B (referencia citada por el autor) | 32 B | no disponible | no disponible | no disponible |

El autor cita Ornith 32B como rival objetivo del preset alpha-xxl, pero no aporta datos comparativos de rendimiento. No se dispone de informacion suficiente para comparar con alternativas establecidas como Llama 3.2, Qwen 2.5 o Mistral en igualdad de condiciones.

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio contiene solo el codigo de la arquitectura y el entrenamiento sigue en curso. No es utilizable en produccion hoy.
- Modelo en estado de vista previa: el propio autor lo etiqueta como preview y advierte de que las versiones reforzadas llegaran mas adelante.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, y las capacidades declaradas (Tree-of-Thought, auto-mejora, aprendizaje continuo) no estan verificadas de forma independiente.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni tasas de error.
- Cobertura linguistica limitada: solo turco e ingles; el rendimiento en castellano no esta soportado ni evaluado.
- Entrenamiento con recursos limitados: cuotas gratuitas de GPU que se agotan en dias, lo que puede dejar ejecuciones incompletas y sesgar la calidad final.
- Licencia Apache 2.0 permite uso comercial, pero al no haber pesos ni garantias tecnicas, la viabilidad comercial es nula en el estado actual.
- El aprendizaje continuo online con feedback del usuario plantea riesgos de deriva y de contaminacion del adaptador en despliegues reales; no se documentan salvaguardas.
- No se especifican politicas de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/emrevrg/Norovox-Alpha-Source
- Contacto del autor: zgremre@gmail.com, emrevrgdev@gmail.com
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
