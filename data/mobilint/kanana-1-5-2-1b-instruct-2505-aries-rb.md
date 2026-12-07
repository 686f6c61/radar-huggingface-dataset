# mobilint/kanana-1.5-2.1b-instruct-2505-aries-rb

## Resumen

Este repositorio contiene una version compilada y optimizada de `kakaocorp/kanana-1.5-2.1b-instruct-2505` para su despliegue sobre la pila de aceleracion NPU de Mobilint. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de distribucion derivado del modelo instruct original de Kakao, empaquetado con la arquitectura personalizada `mobilint-llama` y la etiqueta `aries-rb` que identifica el runtime de inferencia propietario de Mobilint. La model card es extremadamente escueta y se limita a indicar que el modelo esta pensado para usarse dentro del entorno de aceleracion de Mobilint.

El modelo base, Kanana 1.5 2.1B Instruct, es un modelo de lenguaje de aproximadamente 2.100 millones de parametros orientado a generacion de texto conversacional, con soporte para coreano e ingles. La variante publicada aqui mantiene la licencia Apache 2.0 y los mismos idiomas declarados (ko, en), pero sustituye el formato de pesos estandar por uno compatible con el hardware NPU de Mobilint, lo que implica dependencia de su libreria y su stack de compilacion.

La relevancia de esta ficha es acotada: resulta util para quienes ya operan hardware NPU de Mobilint y quieren desplegar un modelo instruct pequeno y multilingue (coreano/ingles) sin pasar por el proceso de compilacion. Para el resto de desarrolladores, el modelo base de Kakao es la referencia practica, ya que esta variante no aporta pesos estandar utilizables en GPU convencionales ni documentacion tecnica adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `mobilint-llama`, derivada del modelo base Kanana 1.5) |
| Parametros totales | 229.840.128 (segun safetensors del repo); el modelo base declara 2.1B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se describe como "compiled and optimized" para NPU, sin detallar el esquema) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `custom_code` (arquitectura `mobilint-llama`), empaquetado para NPU de Mobilint |
| Tamano del repositorio | 4.4 GB |
| Pipeline | text-generation |
| Descargas | 433 |
| Fecha de creacion | 2026-07-06 |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna de esta variante mas alla de que se trata de un transformer decoder-only de la familia LLaMA, reempaquetado bajo el identificador `mobilint-llama` con codigo personalizado (`custom_code`). El modelo base, Kanana 1.5 2.1B Instruct de Kakao, es un transformer denso de aproximadamente 2.1B parametros ajustado para instrucciones; sin embargo, esta ficha no puede confirmar detalles de composicion del dataset, numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, porque la model card del repositorio de Mobilint no los incluye.

La innovacion tecnica declarada es exclusivamente de despliegue: el modelo ha sido "compilado y optimizado" para la pila de aceleracion NPU de Mobilint, lo que en la practica implica grafos y kernels adaptados a su hardware, probablemente con cuantizacion especifica del acelerador. No se documentan innovaciones de arquitectura, atencion lineal, decodificacion especulativa ni tecnicas de entrenamiento en la informacion proporcionada. Cualquier afirmacion sobre el proceso de entrenamiento del modelo base queda fuera del alcance de esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct base.
- Soporte de instrucciones (instruct tuning) en coreano e ingles.
- Generacion de codigo y matematicas basicas: capacidad esperable en un modelo instruct de este tamano, aunque no verificada con benchmarks en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a coreano e ingles; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion sobre hardware NPU de Mobilint mediante su stack de aceleracion.

## Casos de uso

- Despliegue en edge con NPU de Mobilint: el modelo esta compilado especificamente para esta pila, por lo que es adecuado para integrar un asistente conversacional en dispositivos con acelerador NPU de Mobilint donde no se dispone de GPU.
- Asistencia conversacional en coreano: al ser un modelo instruct con coreano declarado, puede emplearse en atencion al cliente o asistentes internos para usuarios coreanoparlantes dentro de infraestructura Mobilint.
- Generacion de texto en ingles para tareas de resumen y redaccion: un modelo de ~2B parametros es suficiente para tareas de transformacion de texto de baja latencia en produccion.
- Prototipado de pipelines de inferencia en NPU: util para equipos que evaluan el rendimiento de la pila `aries-rb` antes de comprometerse con modelos mayores.
- Clasificacion y extraccion de informacion ligera: tareas de procesamiento de lenguaje natural con requisitos de latencia bajos y contexto moderado, ejecutadas localmente.
- Chatbot embebido en aplicaciones moviles o dispositivos con acelerador dedicado: el tamano del repo (4.4 GB) y la compilacion para NPU apuntan a despliegues de baja potencia.
- Evaluacion comparativa de cuantizacion en hardware propietario: sirve como referencia para medir la perdida de calidad frente al modelo base de Kakao en el mismo conjunto de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y tampoco se documentan latencias o throughput para la NPU de Mobilint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta empaquetado para NPU de Mobilint, no para GPU convencional.
- GPU recomendadas: no aplica segun la informacion disponible; el artefacto esta compilado para el acelerador NPU de Mobilint.
- Compatibilidad con GPU de consumo: no disponible; el uso de `custom_code` y la arquitectura `mobilint-llama` impiden asumir compatibilidad con CUDA sin conversion previa.
- Opciones de despliegue: stack de aceleracion de Mobilint (runtime `aries-rb`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/kanana-1.5-2.1b-instruct-2505-aries-rb | 229.840.128 (safetensors) / 2.1B declarados en el base | no disponible | ko, en | Apache 2.0 | Solo NPU Mobilint |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 | ~2.1B | no disponible | ko, en | Apache 2.0 | Pesos estandar en Hugging Face |
| Modelos instruct de ~2B (familia Llama/Qwen) | ~2B | variable | multilingue | variable | GPU y CPU estandar |

La comparativa se limita a estos datos porque la informacion proporcionada no incluye resultados de rendimiento del modelo base ni de alternativas, de modo que no es posible establecer una comparacion cuantitativa de calidad. La diferencia practica clave es el formato: esta variante solo es utilizable dentro del ecosistema de Mobilint, mientras que el modelo base de Kakao puede desplegarse en infraestructura convencional.

## Limitaciones y advertencias

- Dependencia total del hardware y el runtime de Mobilint: el modelo no es portable a GPU o CPU sin un proceso de conversion no documentado.
- Discrepancia de parametros: el repo declara 229.840.128 parametros en safetensors frente a los 2.1B del modelo base; no se aclara si se debe a cuantizacion agresiva, empaquetado parcial o un error de publicacion, lo que impide estimar la calidad real de la variante.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a un modelo instruct de ~2B parametros, sin datos de evaluacion que lo cuantifiquen.
- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero el uso practico queda condicionado a disponer de hardware Mobilint y aceptar los terminos de su stack propietario.
- Documentacion tecnica minima: no hay informacion sobre contexto maximo, esquema de cuantizacion ni limites de produccion, lo que dificulta una evaluacion rigurosa antes de desplegar.
- El modelo lleva pocas descargas (433) y cero likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/kanana-1.5-2.1b-instruct-2505-aries-rb
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Sitio de Mobilint: https://mobilint.com
- Organizacion en GitHub: https://github.com/mobilint
