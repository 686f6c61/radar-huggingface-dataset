# mobilint/kanana-1.5-2.1b-instruct-2505-aries-rc

## Resumen

kanana-1.5-2.1b-instruct-2505-aries-rc es un paquete de inferencia publicado por Mobilint que contiene el modelo kakaocorp/kanana-1.5-2.1b-instruct-2505 (desarrollado por Kakao) compilado y cuantizado específicamente para la NPU aries-rc de Mobilint. No es un modelo nuevo: es una redistribución con pesos cuantizados, un artefacto de compilación (decoder.mxq) y el código necesario para ejecutarlo en el hardware objetivo, manteniendo la licencia Apache 2.0 del modelo original.

El modelo subyacente es un transformer causal de 2,1 mil millones de parámetros orientado a generación de texto conversacional (variante instruct), con aproximadamente 229,8 millones de parámetros almacenados en los archivos safetensors publicados tras la cuantización. La relevancia práctica reside en que permite desplegar un modelo instruct de tamaño medio en aceleradores de borde de Mobilint con un runtime propio (transformers-mblt y vllm-mblt), aunque con restricciones estrictas de longitud de secuencia (1.024 tokens de entrada máxima por petición en el esquema compilado).

La ventana de contexto operativa queda limitada por el registro de compilación a maxSequenceLength=1024 y maxCacheLength=16384. Es, por tanto, un modelo pensado para despliegue en dispositivo con NPU, no como alternativa general en GPU de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (tipo LLaMA, declarada como mobilint-llama en los tags; variante de kanana-1.5-2.1b-instruct) |
| Parametros totales | 2.100 millones nominales; 229.840.128 parametros almacenados en los pesos publicados (tras cuantizacion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Compilado con maxSequenceLength 1024 y maxCacheLength 16384; ventana efectiva dependiente del runtime |
| Tipos de cuantizacion | Pesos en 4 y 8 bits (ffn y proyecciones de atencion en 4 bits; value y router en 8 bits); activaciones en 8 y 16 bits; artefacto compilado decoder.mxq |
| Idiomas soportados | No disponible en la informacion proporcionada; heredado del modelo base de Kakao |
| Licencia | Apache 2.0 (la del modelo original; este repositorio no añade derechos adicionales) |
| Formato de pesos | safetensors (model.safetensors) y artefacto compilado mxq (decoder.mxq); no se ofrece GGUF ni otros formatos |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con las proyecciones estandar de un bloque tipo LLaMA: query, key, value, output y un bloque FFN con gate, up y down, más un router y una head de vocabulario. El registro de cuantizacion confirma esa topologia y detalla los anchos de bit de cada proyeccion: 4 bits de peso con 16 bits de activacion en ffn.down, ffn.gate, ffn.up y output; 4 bits de peso con 8 bits de activacion en head, key y query; y 8 bits de peso con 8 bits de activacion en router y value. No hay sobrescritura de anchos por capa.

El repositorio no documenta datos de entrenamiento del modelo original (número de tokens, composición del dataset, fases de RLHF o DPO), ya que el autor de este paquete es Mobilint y no Kakao: se trata exclusivamente de un proceso de cuantizacion y compilación para hardware. El artefacto de compilación soporta tres modos de core (single, global4 y global8), con tamaño de chunk de prefill de 128, 256 y 512 tokens respectivamente, y tamaño de batch de runtime fijo a 1. Los parámetros de compilación indican maxCoreDataLength=256. No se documentan innovaciones algorítmicas propias, sino una ingeniería de despliegue orientada a NPU.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredada del modelo base kanana-1.5-2.1b-instruct-2505.
- Seguimiento de instrucciones de un turno y conversaciones cortas, condicionado por el limite de 1.024 tokens de secuencia en la configuracion compilada.
- Razonamiento basico y respuesta a preguntas en lenguaje natural, segun las capacidades del modelo base.
- Idiomas: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes o razonamiento multi-paso: no disponible; el batch fijo de 1 y el limite de secuencia hacen poco recomendable su uso como orquestador.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles en la informacion proporcionada.
- Inferencia exclusivamente sobre NPU aries-rc de Mobilint; no ejecuta en GPU de proposito general con el runtime entregado.

## Casos de uso

- Asistentes conversacionales en dispositivo: al ser un modelo instruct de 2,1B con pesos cuantizados a 4/8 bits, encaja en cajas con NPU aries-rc para responder preguntas cortas y turnos simples sin salir del dispositivo, con la ventaja de privacidad y de consumo reducido frente a una GPU.
- Clasificacion y extraccion de informacion en texto: con prompts de una sola pasada y entrada inferior a 1.024 tokens, se puede usar para etiquetado de tickets, resumen de campos estructurados o extraccion de entidades en un servicio local.
- Autocompletado y redaccion asistida offline: integrado mediante transformers-mblt, sirve para sugerencias de texto breve en aplicaciones de escritorio o industriales con conectividad limitada.
- Prototipado con vLLM sobre NPU: el repositorio incluye vllm-mblt, de modo que un equipo puede validar su pipeline de servidor de inferencia con el mismo modelo que luego ejecutara en el dispositivo, reduciendo diferencias entre entornos.
- Evaluacion de cuantizacion: util como referencia para medir la degradacion que introduce la cuantizacion por proyeccion (4 bits frente a 8 bits) al comparar las respuestas con el modelo base kakaocorp/kanana-1.5-2.1b-instruct-2505.
- Integracion en pipelines industriales de borde: con batch de 1 y sin dependencia de GPU, encaja en cadenas de control de calidad donde se envia una peticion por evento y se necesita latencia predecible en hardware fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no aplicable; el modelo compilado solo se ejecuta en NPU aries-rc de Mobilint. Los pesos publicados ocupan 919 MB en safetensors y el artefacto compilado 1,32 GB.
- GPU recomendadas: no disponibles; este repositorio no esta pensado para GPU. Para GPU habria que usar el modelo base kakaocorp/kanana-1.5-2.1b-instruct-2505.
- Encaje en GPU de consumo: no procede con este paquete; el modelo base de 2,1B en 4 bits cabria en tarjetas consumer, pero esa ruta queda fuera de este repositorio.
- Opciones de despliegue: transformers-mblt (clase AutoModelForCausalLM con trust_remote_code) y vllm-mblt; requiere runtime qb y driver compatibles con aries-rc.
- Latencia y throughput: no disponibles. La configuracion fija un batch de runtime de 1 y anuncia tres modos de core con chunks de prefill de 128, 256 y 512 tokens, lo que sugiere un enfasis en latencia por peticion mas que en throughput agregado.
- Memoria de procesos: no disponible; el registro solo declara maxCoreDataLength=256 y los tamaños de los artefactos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/kanana-1.5-2.1b-instruct-2505-aries-rc | 2,1B nominales; 229,8M en pesos publicados | 1.024 tokens de secuencia compilada, cache 16.384 | No disponible | Apache 2.0 | Solo NPU aries-rc de Mobilint |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 | 2,1B | No disponible | No disponible | Apache 2.0 | HF; ejecutable en GPU con transformers |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | No disponible en la informacion proporcionada | Apache 2.0 | HF; GPU, llama.cpp, etc. |
| Llama-3.2-1B-Instruct | 1,2B | 128K tokens nominales | No disponible en la informacion proporcionada | Llama 3.2 Community License | HF; GPU y CPU |

La diferencia relevante frente a las alternativas es de portabilidad, no de calidad: este paquete prioriza ejecucion sobre hardware dedicado, con contexto compilado mas corto y requisito de codigo remoto (trust_remote_code) y driver especifico.

## Limitaciones y advertencias

- Portabilidad nula: el modelo solo funciona en NPU aries-rc de Mobilint con el runtime qb y driver correspondientes. No es ejecutable en GPU ni CPU con la configuracion incluida.
- Contexto recortado: el registro de compilacion fija maxSequenceLength en 1.024 tokens, muy por debajo de lo habitual en modelos instruct; las entradas largas fallaran o se truncaran.
- Cuantizacion agresiva: las proyecciones criticas (query, key, head) operan con 4 bits de peso y 8 bits de activacion, lo que puede degradar precision en tareas de razonamiento o de seguimiento estricto de formato. No hay benchmarks que cuantifiquen esa perdida.
- Batch fijo de 1: el rendimiento agregado en servidores concurrentes sera limitado; este esquema esta orientado a peticiones individuales.
- Riesgo de alucinacion: el modelo tiene solo 2,1B parametros y no se documentan evaluaciones de fidelidad ni filtros de seguridad; adecuado para tareas acotadas, no para respuestas factuales sin verificacion.
- Idiomas, sesgos y datos de entrenamiento: no disponibles en este repositorio; deben consultarse en la ficha del modelo base de Kakao antes de un despliegue en produccion.
- Licencia: Apache 2.0 heredada, sin derechos adicionales; hay que mantener la atribucion al modelo base y revisar la licencia del runtime qb, que es software propietario de Mobilint y no cubre la ficha.
- Dependencia de codigo remoto: el uso con transformers exige trust_remote_code=True, lo que implica ejecutar codigo del repositorio y revisar su integridad antes de produccion.
- Actividad muy baja: el repositorio se publico recientemente, sin descargas ni likes ni comunidad verificada, por lo que conviene validar las respuestas frente al modelo base antes de confiar en este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/kanana-1.5-2.1b-instruct-2505-aries-rc
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Checkpoint exacto del modelo base citado en la model card: kakaocorp/kanana-1.5-2.1b-instruct-2505@7df4bc35ccd610e451809d7106e1c3cf82bfd44c
- Licencia del modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505 (seccion de licencia Apache 2.0)
- Paquetes de runtime citados: transformers-mblt 0.8.0 y vllm-mblt (instalables via pip; no se proporcionan URL directas)
