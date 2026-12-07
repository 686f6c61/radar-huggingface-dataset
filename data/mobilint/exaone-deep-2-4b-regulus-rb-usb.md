# mobilint/EXAONE-Deep-2.4B-regulus-rb-usb

## Resumen

EXAONE-Deep-2.4B-regulus-rb-usb es una compilacion del modelo EXAONE-Deep-2.4B de LG AI Research, empaquetada por Mobilint para su despliegue sobre aceleradores NPU propios. No se trata de un modelo entrenado desde cero, sino de una version cuantizada y compilada del checkpoint original, publicada en formato safetensors y con la libreria `mobilint` como dependencia de ejecucion. Su proposito es permitir inferencia de texto y conversacion sobre el stack de aceleracion hardware de Mobilint, no sobre GPU convencional.

El modelo base, EXAONE-Deep-2.4B, es un transformer decoder-only de 2.400 millones de parametros orientado a generacion de texto y razonamiento con modo de pensamiento explicito. Soporta ingles y coreano como idiomas principales y hereda la licencia EXAONE, que restringe el uso comercial. Esta version concreta anade una capa de compilacion especifica para NPU que la hace inutilizable fuera del entorno de Mobilint.

La relevancia de esta ficha es acotada: el repositorio tiene 52 descargas, ningun like y un tamano de 5,2 GB, lo que sugiere un artefacto de despliegue interno mas que una publicacion orientada a la comunidad. El dato de parametros reportado por safetensors (262.144.000) no coincide con el tamano nominal del modelo base, lo que apunta a un empaquetado parcial o a un formato de pesos reorganizado para el compilador de NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de EXAONE-Deep-2.4B); empaquetado para NPU Mobilint |
| Parametros totales | 262.144.000 segun safetensors del repo; el modelo base declara 2.4B (no disponible la discrepancia exacta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo indica `base_model:quantized` sin especificar esquema) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | EXAONE (other), con restricciones de uso comercial |
| Formato de pesos | safetensors, con `custom_code` y libreria `mobilint` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a EXAONE-Deep-2.4B, un transformer decoder-only de LG AI Research con atencion causal estandar y un modo de razonamiento que emplea etiquetas think para separar el proceso de pensamiento de la respuesta final. El modelo base fue entrenado por LG AI Research; esta publicacion de Mobilint no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo fases de RLHF o DPO.

La innovacion tecnica de esta version no esta en el entrenamiento sino en el empaquetado: el modelo ha sido compilado y optimizado para el stack de aceleracion de Mobilint, con codigo personalizado (`custom_code`) y dependencia de la libreria `mobilint`. Esto implica que los pesos han sido reorganizados o cuantizados para su ejecucion sobre NPU, y que el grafo computacional puede diferir del checkpoint original de PyTorch. No se documenta el esquema de cuantizacion, el numero de bits, ni el proceso de calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y coreano.
- Razonamiento con modo de pensamiento explicito mediante etiquetas think.
- Resolucion de problemas de matematicas y logica de complejidad media, heredada del modelo base.
- Generacion de codigo basica, limitada por el tamano de 2.4B del modelo original.
- Comprension y generacion en ingles y coreano; no se declaran otros idiomas.
- No se documenta soporte de tool calling ni function calling en esta publicacion.
- No se documenta soporte de agentes ni razonamiento multi-paso orquestado.
- No dispone de vision ni audio.
- Ejecucion exclusiva sobre hardware NPU de Mobilint; no se garantiza funcionamiento en GPU o CPU.

## Casos de uso

- Despliegue en edge con NPU Mobilint: el modelo esta compilado para el stack de aceleracion de Mobilint, por lo que su uso natural es la inferencia en dispositivos con esa NPU, donde el consumo energetico y la latencia son criticos frente a una GPU.
- Asistentes conversacionales en coreano e ingles: el modelo cubre ambos idiomas de forma nativa, adecuado para chatbots de atencion al usuario en mercados coreano y angloparlante.
- Razonamiento ligero en dispositivos: el modo de pensamiento con etiquetas think permite obtener trazas de razonamiento en tareas de logica o matematicas basicas sin depender de un servidor central.
- Clasificacion y extraccion de informacion en texto: con 2.4B de parametros, el modelo puede ejecutar tareas de etiquetado, resumen y extraccion de entidades en lotes sobre el NPU.
- Prototipado de pipelines de IA en hardware Mobilint: util para validar el stack de compilacion y medir throughput antes de escalar a modelos mayores del mismo fabricante.
- Generacion de codigo asistida en entornos con restricciones de conectividad: al ejecutarse localmente sobre NPU, permite autocompletado y explicacion de fragmentos sin enviar codigo a la nube.
- Filtrado y moderacion de contenido en coreano: el soporte nativo del idioma lo hace util para clasificar texto en aplicaciones de moderacion desplegadas en infraestructura Mobilint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint con el stack de aceleracion correspondiente; no se documentan modelos concretos de acelerador.
- VRAM estimada: no aplicable en el sentido convencional; el repo ocupa 5,2 GB, aunque el dato de parametros en safetensors (262M) sugiere un empaquetado parcial o comprimido.
- GPU recomendadas: no disponible; el modelo no esta pensado para GPU.
- Compatibilidad con GPU de consumo: no disponible; la dependencia de `custom_code` y de la libreria `mobilint` impide asumir ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: exclusivamente el runtime de Mobilint; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| EXAONE-Deep-2.4B-regulus-rb-usb (este) | 262M en safetensors; base 2.4B | No disponible | en, ko | EXAONE (other) | NPU Mobilint |
| LGAI-EXAONE/EXAONE-Deep-2.4B | 2.4B | No disponible | en, ko | EXAONE (other) | GPU/CPU con transformers |
| Qwen2.5-3B | 3B | 32K (segun model card publica) | multilingue | Apache 2.0 | GPU, CPU, llama.cpp, vLLM |
| Llama-3.2-3B | 3B | 128K (segun model card publica) | multilingue | Llama 3.2 Community | GPU, CPU, llama.cpp, vLLM |

La comparativa muestra que este artefacto no compite en portabilidad ni en licencia con alternativas de tamano similar: su valor esta en la integracion con hardware Mobilint, no en la flexibilidad de despliegue.

## Limitaciones y advertencias

- Dependencia total del ecosistema Mobilint: sin la NPU y la libreria `mobilint`, el modelo no es ejecutable de forma estandar.
- Discrepancia entre los parametros reportados por safetensors (262M) y el tamano nominal del modelo base (2.4B); conviene verificar el contenido real del repo antes de integrarlo.
- Licencia EXAONE con restricciones: el uso comercial requiere revisar los terminos del enlace de licencia del modelo base.
- Solo ingles y coreano; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 2.4B, especialmente en tareas de razonamiento prolongado o conocimiento factual.
- Sesgos no documentados: la model card no incluye evaluaciones de sesgo ni de seguridad.
- Sin datos de benchmarks: no es posible estimar su calidad frente al modelo base ni frente a alternativas.
- El modo de pensamiento con etiquetas think puede incrementar la latencia y el consumo de tokens si no se controla el presupuesto de generacion.
- Repositorio con muy baja adopcion (52 descargas, 0 likes): senal de escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-Deep-2.4B-regulus-rb-usb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Licencia EXAONE: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
