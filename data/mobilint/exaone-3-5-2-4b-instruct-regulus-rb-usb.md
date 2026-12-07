# mobilint/EXAONE-3.5-2.4B-Instruct-regulus-rb-usb

## Resumen

EXAONE-3.5-2.4B-Instruct-regulus-rb-usb es una compilacion del modelo EXAONE-3.5-2.4B-Instruct de LG AI Research, empaquetada por Mobilint para su ejecucion sobre la pila de aceleracion de NPU de dicha compania. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint original a un formato propietario que depende del runtime `mobilint` (tag `custom_code` en el repositorio). El objetivo es permitir el despliegue del modelo en hardware de inferencia dedicado de Mobilint, fuera del ecosistema habitual de GPUs.

El modelo base es un transformer decoder-only de 2.4 mil millones de parametros, disenado para generacion de texto conversacional en ingles y coreano, con una ventana de contexto de 32 000 tokens segun la documentacion publica de EXAONE 3.5. La variante aqui publicada mantiene la licencia EXAONE del modelo original y no anade capacidades nuevas: su interes es puramente de despliegue, ya que permite ejecutar el modelo en entornos de borde o servidores con aceleradores Mobilint en lugar de GPU convencionales.

Es relevante para equipos que ya trabajan con el stack de Mobilint o que evaluan alternativas de inferencia de bajo consumo para modelos de ~2.4B. Para el resto de desarrolladores, el checkpoint original de LG AI Research sigue siendo la opcion recomendada, ya que esta version compilada no es portable a vLLM, llama.cpp ni otras herramientas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de EXAONE-3.5-2.4B-Instruct); empaquetada para NPU Mobilint |
| Parametros totales | 2.4 mil millones (segun nombre del modelo); el fichero safetensors del repo declara 262.144.000 tensores-elementos, dato que no cuadra con el nombre y debe tratarse con cautela |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base EXAONE 3.5 declara 32 000 tokens, pero esta ficha no lo confirma para la version compilada) |
| Tipos de cuantizacion | no disponible; el repo se distribuye como artefacto compilado, no como pesos cuantizados estandar (GPTQ, AWQ, GGUF) |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | EXAONE license (other); enlace a la licencia del modelo base |
| Formato de pesos | safetensors con codigo personalizado (`mobilint`, `custom_code`); no compatible con runtimes genericos |
| Tamano del repositorio | 5.2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a EXAONE-3.5-2.4B-Instruct, un transformer decoder-only de LG AI Research entrenado sobre un corpus multilingue con enfasis en ingles y coreano, y alineado mediante tecnicas de instruccion y preferencias (no se detalla en la informacion disponible el volumen de tokens, la composicion exacta del dataset ni si se uso RLHF o DPO). Esta version concreta no ha sido reentrenada: Mobilint ha compilado y optimizado el checkpoint para su NPU, lo que implica una conversion de operadores y un runtime propio.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: el tag `custom_code` y la libreria `mobilint` indican que la carga y la inferencia requieren codigo especifico del fabricante, probablemente con kernels fusionados y planificacion de memoria adaptada al acelerador. No se dispone de informacion sobre el proceso de calibracion, el tipo numerico interno (INT8, FP16 u otro) ni las perdidas de precision introducidas por la compilacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y coreano.
- Razonamiento basico y respuesta a instrucciones, heredados del modelo Instruct original.
- Generacion de codigo y matematicas a nivel de modelo pequeno (sin datos de benchmark especificos para esta version).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta compilacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multimodales (vision, audio): no disponibles; el modelo base es solo texto.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Mobilint: el caso principal es ejecutar EXAONE 3.5 2.4B sobre NPUs de Mobilint en entornos donde no hay GPU o donde el consumo energetico es critico, usando el runtime propietario.
- Asistentes conversacionales en coreano e ingles: el modelo base esta optimizado para ambos idiomas, por lo que esta compilacion sirve para chatbots de atencion al cliente en dispositivos de borde con acelerador Mobilint.
- Procesamiento de texto en el borde (edge computing): con 2.4B parametros y un artefacto de 5.2 GB, puede integrarse en appliances o gateways que incorporen la NPU del fabricante para tareas de resumen o clasificacion.
- Generacion de borradores y respuestas asistidas en herramientas internas: al ser una version Instruct, permite tareas de redaccion guiada siempre que el backend sea Mobilint.
- Evaluacion comparativa de aceleradores: util para equipos que miden latencia y throughput de modelos pequenos en NPU frente a GPU, usando el mismo modelo base en ambos entornos.
- Prototipado de pipelines de IA en entornos regulados o aislados: al no depender de CUDA, puede encajar en despliegues on-premise con hardware dedicado, siempre que se acepte la licencia EXAONE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas de latencia o throughput para la version compilada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto; el modelo esta compilado para NPU Mobilint, no para GPU.
- GPU recomendadas: no disponibles; el artefacto no esta pensado para ejecucion en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no; requiere el stack `mobilint` y hardware del fabricante.
- Opciones de despliegue: exclusivamente la pila de aceleracion de Mobilint; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| mobilint/EXAONE-3.5-2.4B-Instruct-regulus-rb-usb | 2.4B (nominal) | no disponible | en, ko | EXAONE (other) | Solo NPU Mobilint |
| LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct | 2.4B | 32 000 (segun documentacion del modelo base) | en, ko | EXAONE (other) | GPU estandar (Transformers, vLLM) |
| Qwen2.5-3B-Instruct | 3B | 32 768 (segun documentacion del modelo) | multilingue | Apache 2.0 | GPU, CPU, llama.cpp, vLLM |
| Llama-3.2-3B-Instruct | 3B | 128 000 (segun documentacion del modelo) | multilingue | Llama 3.2 Community | GPU, CPU, llama.cpp, vLLM |

La diferencia clave frente a las alternativas es la portabilidad: esta version solo funciona en hardware Mobilint, mientras que el checkpoint original de EXAONE y los modelos Qwen y Llama pueden ejecutarse en infraestructura estandar.

## Limitaciones y advertencias

- Dependencia total del runtime `mobilint` y del hardware del fabricante; no es portable a otros aceleradores ni a CPU.
- El dato de parametros del fichero safetensors (262.144.000) no coincide con el nombre del modelo (2.4B), lo que sugiere un empaquetado no estandar o un error de metadatos; conviene verificar antes de usarlo en produccion.
- Licencia EXAONE: no es una licencia de codigo abierto permisiva; revisar las condiciones de uso comercial antes de desplegar.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a un modelo de 2.4B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- No hay informacion publica sobre perdida de precision tras la compilacion, ni sobre sesgos especificos de esta variante.
- Sin benchmarks publicados: no se puede comparar su calidad con el modelo base ni con alternativas sin medirla uno mismo.
- Repositorio con 57 descargas y 0 likes: ecosistema muy reducido, con escaso soporte comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-2.4B-Instruct-regulus-rb-usb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Licencia EXAONE: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/blob/main/LICENSE
- Sitio de Mobilint: https://mobilint.com
