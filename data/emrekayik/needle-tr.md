# emrekayik/needle-tr

## Resumen

Needle-TR es un ajuste fino (fine-tuning) del modelo Cactus-Compute/needle3 orientado especificamente a la llamada de funciones (tool calling) en turco sobre dispositivos locales (on-device / edge). Lo desarrolla el usuario emrekayik y se publica bajo licencia Apache 2.0. El modelo resuelve el problema de disponer de un agente capaz de decidir que herramienta invocar y con que argumentos en turco, sin depender de APIs de LLM externas como Qwen o Llama, tal como declara el autor en la model card.

El modelo se distribuye principalmente en formato nativo `.cact` (pesos para el runtime Cactus Needle), acompanado de un adaptador LoRA en `safetensors` y un paquete Python instalable (`needle-tr==1.2.0`). El repositorio ocupa 0,2 GB, lo que sugiere un modelo de muy reducido tamano, coherente con su orientacion a inferencia en el borde.

La version 1.2.0 se ha entrenado con 240 ejemplos en turco y reporta una tasa de acierto en la decision de herramienta del 75,6% (68/90) y de coincidencia exacta incluyendo argumentos del 71,1% (64/90) sobre un conjunto de evaluacion propio. Es relevante ahora porque cubre un nicho poco atendido: agentes de tool calling en turco ejecutables localmente, sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Cactus Needle 3 (modelo base Cactus-Compute/needle3); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona "quantization" como tag y formato nativo `.cact` para edge) |
| Idiomas soportados | Turco (tr), Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (runtime Cactus Needle), `safetensors` (adaptador LoRA), wheel de Python |

## Arquitectura y entrenamiento

Needle-TR se construye sobre el modelo Cactus-Compute/needle3 mediante un ajuste fino con LoRA. El adaptador resultante se publica como `checkpoints/needle_lora.safetensors` y se ha fusionado en los pesos nativos `needle3-tr.cact` que consume el runtime Cactus Needle. No se detalla en la informacion disponible la arquitectura interna del modelo base (tipo de transformer, atencion, etc.), el numero de parametros ni la longitud de contexto.

El entrenamiento de la version 1.2.0 se realizo con 240 ejemplos en turco, publicados en `data/v1.2.0/train.jsonl`. El objetivo es el aprendizaje de la decision de herramienta y la generacion de argumentos para function calling. No se especifica en la informacion proporcionada si hubo RLHF, DPO ni la composicion exacta del dataset mas alla del numero de ejemplos. El autor advierte que las preguntas de evaluacion no coinciden literalmente con el conjunto de entrenamiento, aunque se usaron en la seleccion del modelo.

## Capacidades

- Llamada de funciones (function calling / tool calling) en turco: decide que herramienta invocar y con que argumentos.
- Generacion de texto conversacional orientada a agentes.
- Razonamiento de multiples pasos acotado (parametro `max_steps` en la API, con `max_steps=0` para desactivar la planificacion).
- Ejecucion on-device / edge sin dependencia de LLM externos.
- Soporte bilingue turco-ingles.
- Integracion mediante paquete Python (`needle_tr.create_agent`) y registro de funciones personalizadas (ejemplo `stok_sorgula.py`).
- Capacidades especiales como vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de atencion al cliente en turco: el modelo puede decidir entre herramientas como consulta de stock, envio de mensajes o gestion de alarmas, ejecutandose localmente en el dispositivo del usuario o en un servidor ligero.
- Automatizacion de operaciones internas: registro de funciones personalizadas (por ejemplo, consulta de inventario) para que el agente traduzca lenguaje natural turco en llamadas estructuradas verificables.
- Asistentes de escritorio o moviles sin conexion: al ejecutarse on-device con pesos `.cact`, permite tool calling en entornos con conectividad limitada o requisitos de privacidad.
- Calculo y utilidades cotidianas: el ejemplo de la model card resuelve "391 + 68" mediante invocacion de herramienta, util para asistentes de calculo y conversion.
- Gestion de recordatorios y alarmas: el modelo puede mapear peticiones en turco a funciones de creacion de alarmas o envio de mensajes, siempre con validacion de parametros.
- Prototipado rapido de agentes con Python: la instalacion via `pip install "needle-tr==1.2.0"` y la API `create_agent` facilitan iterar sobre flujos de tool calling sin infraestructura pesada.
- Filtrado y enrutado de intenciones: usar la decision de herramienta (incluida la lista vacia cuando no se requiere accion) como clasificador de intenciones en pipelines de agentes.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (v1.2.0), medidos con las predicciones anticipadas desactivadas:

| Conjunto | Decision correcta de herramienta | Coincidencia exacta con argumentos |
|---|---:|---:|
| 50 preguntas integradas | 40/50 | 39/50 |
| 40 preguntas adicionales | 28/40 | 25/40 |
| Total | 68/90 (75,6%) | 64/90 (71,1%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor senala una regresion en la seleccion de la herramienta de clima (de 14/18 a 11/18) y que en 9 de 18 consultas que no requieren herramienta el modelo tomo una decision incorrecta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repositorio (0,2 GB) y el formato `.cact` apuntan a un modelo de muy baja huella, apto para dispositivos de borde.
- GPU recomendadas: no disponibles. Por su orientacion on-device, se espera ejecucion en CPU y aceleradores de movil/edge mediante el runtime Cactus Needle.
- Compatibilidad con GPU de consumo: probable por el reducido tamano, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: runtime Cactus Needle (formato `.cact`) y paquete Python `needle-tr`; el adaptador LoRA en `safetensors` puede cargarse con frameworks compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia cualitativa:

| Modelo | Base | Idiomas | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Needle-TR (este) | Cactus-Compute/needle3 | tr, en | Tool calling on-device | Apache 2.0 | `.cact`, LoRA safetensors |
| Cactus-Compute/needle3 | - | no disponible | Modelo base on-device | no disponible | no disponible |
| Alternativas de tool calling en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: 75,6% de decision correcta y 71,1% de coincidencia exacta en el conjunto de evaluacion propio; no es adecuado para produccion sin validacion adicional.
- Falsos positivos en consultas sin herramienta: en 9 de 18 casos el modelo decidio invocar una herramienta cuando no era necesario.
- Regresion en la herramienta de clima respecto a versiones anteriores (de 14/18 a 11/18).
- Las herramientas de mensaje, alarma y clima son ejemplos; el autor recomienda validar parametros y obtener confirmacion del usuario en operaciones reales.
- Riesgo de alucinacion en la generacion de argumentos no verificado de forma exhaustiva; requiere validacion de esquema.
- Cobertura linguistica limitada a turco e ingles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Cactus-Compute/needle3.
- Contexto maximo y comportamiento en conversaciones largas: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emrekayik/needle-tr
- Modelo base: https://huggingface.co/Cactus-Compute/needle3
- Repositorio del proyecto: https://github.com/emrekayik/needle-tr
- Guia de fine-tuning y herramientas personalizadas: https://github.com/emrekayik/needle-tr/blob/v1.2.0/FINETUNE_GUIDE.md#ozel-arac
- Notas de entrenamiento: https://github.com/emrekayik/needle-tr/blob/v1.2.0/benchmarks/TRAINING.md
- Predicciones de evaluacion: https://huggingface.co/emrekayik/needle-tr/blob/v1.2.0/benchmarks/tr-v3.json
- Ejemplo de consulta de stock: https://github.com/emrekayik/needle-tr/blob/v1.2.0/examples/stok_sorgula.py
