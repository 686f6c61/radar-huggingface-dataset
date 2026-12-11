# awirty/mamay-4b-ua-school-math-lora

## Resumen

mamay-4b-ua-school-math-lora es un adaptador LoRA publicado por el usuario awirty sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante en ucraniano del modelo Gemma 3 de 4B parametros. El adaptador esta especializado en la resolucion de problemas de matematicas de quinto curso en ucraniano, mediante la generacion de codigo Python que calcula la respuesta y la almacena en una variable llamada `answer`. Se trata de un artefacto de tipo PEFT (Parameter-Efficient Fine-Tuning) entrenado con Unsloth, no de un modelo completo.

El modelo surge en el contexto de la competicion academica UCU AI 2026 (HW4) y su relevancia es limitada: se trata de un experimento de ajuste fino sobre un corpus pequeno y muy especifico, orientado a una tarea concreta de resolucion matematica mediante tool calling. El repositorio pesa 0,2 GB y no registra descargas ni interacciones en el momento de la consulta.

La ficha describe las especificaciones del adaptador y del modelo base sobre el que se aplica, ya que el adaptador por si solo no es autonomo: requiere cargar el modelo base Gemma 3 4B IT y aplicar los pesos LoRA para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 3 4B soporta 128K tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | No disponible (el entrenamiento se realizo en float16 sobre T4) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA | r=16, alpha=16, dropout=0 |
| Modulos adaptados | Todos los modulos de atencion y MLP |
| Libreria | peft, unsloth |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 4B IT, un transformer decoder-only. El ajuste fino se realizo con Unsloth usando LoRA de rango 16, alpha 16 y dropout 0, aplicado a todos los modulos de atencion y MLP. Se entreno durante 1 epoca con learning rate 2e-4, batch efectivo de 16, optimizador adamw_8bit y precision float16 sobre una GPU T4. La perdida se calculo unicamente sobre la respuesta del modelo.

Los datos de entrenamiento proceden de la parte de train del conjunto de la competicion (1220 problemas), excluyendo las 306 tareas de validacion. Las soluciones fueron generadas por el propio modelo base con estrategia tool (2 muestras por tarea, temperatura 0.8), conservando solo aquellas con respuesta correcta: 1463 ejemplos para 1081 problemas. Se trata, por tanto, de un ajuste por imitacion de soluciones autogeneradas y verificadas (tipo rejection sampling), sin RLHF ni DPO.

## Capacidades

- Resolucion de problemas de matematicas de quinto curso en ucraniano mediante generacion de codigo Python.
- Generacion de codigo que calcula la respuesta y la escribe en la variable `answer`.
- Uso de `Fraction` para fracciones ordinarias y decimales, y de division entera para redondeo.
- Salida restringida a un bloque de codigo Python (formato indicado en el prompt de uso).
- Soporte de tool calling heredado del modelo base (estrategia tool empleada en la generacion de datos).
- Capacidades multilingues limitadas al ucraniano en el dominio ajustado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de soluciones verificables para problemas de matematicas de primaria en ucraniano: el adaptador produce codigo Python ejecutable que calcula la respuesta, lo que permite validacion automatica por ejecucion.
- Construccion de un tutor automatico de matematicas para quinto curso: integrado en un pipeline que ejecuta el codigo generado y devuelve la respuesta al estudiante, con la ventaja de que el resultado es comprobable.
- Evaluacion comparativa de estrategias de ajuste: sirve como referencia de cuanto mejora un LoRA de rango 16 sobre el modelo base en una tarea acotada (de 0,8627 a 0,9837 de accuracy en validacion).
- Generacion de datasets sinteticos de problemas resueltos: el modelo puede producir pares problema-codigo-solucion para ampliar corpus educativos en ucraniano.
- Prototipado de asistentes educativos en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre un modelo de 4B, el coste de almacenamiento y despliegue es bajo.
- Investigacion en tecnicas de rejection sampling y autogeneracion de datos: el proceso documentado (2 muestras por tarea, filtrado por respuesta correcta) es replicable como linea base.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de validacion interna del autor, sobre un split estratificado por habilidades de 306 tareas con decodificacion greedy:

| Modelo | Accuracy |
|---|---|
| Mamay, estrategia tool, solo prompting | 0,8627 |
| Mamay, estrategia tool, LoRA SFT | 0,9837 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; requiere cargar ademas el modelo base de 4B parametros.
- VRAM estimada para inferencia del modelo base en float16: aproximadamente 8-9 GB; en cuantizacion de 4 bits, en torno a 2,5-3 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3090/4090, A100. Cabe en GPU de consumo con cuantizacion.
- Opciones de despliegue: transformers + peft, vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusionan los pesos y se convierten a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia, el propio modelo base sin ajustar alcanza 0,8627 de accuracy en la tarea de validacion, frente a 0,9837 del adaptador. No se han publicado comparaciones con otros adaptadores o modelos especializados en matematicas en ucraniano.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas de matematicas de quinto curso en ucraniano.
- Entrenado sobre soluciones autogeneradas por el propio modelo base; puede heredar y amplificar sus sesgos y errores.
- Riesgo de alucinacion en problemas fuera de distribucion o de mayor dificultad.
- Licencia no especificada, lo que impide confirmar las condiciones de uso comercial; ademas, el modelo base Gemma 3 tiene su propia licencia que debe respetarse.
- El adaptador no es autonomo: requiere el modelo base y su chat template.
- Sin datos de benchmarks estandar ni de robustez multilingue.
- Repositorio sin descargas ni validacion externa por parte de la comunidad.
- El prompt de uso esta fijado en ucraniano y asume una estrategia concreta de generacion de codigo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/awirty/mamay-4b-ua-school-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este adaptador.
