# binga/qwen3-4b-ultraterminal-rl

## Resumen

Qwen3-4B UltraTerminal agent RL es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario binga en Hugging Face. Su proposito es especializar un modelo de 4.000 millones de parametros en tareas de trabajo del conocimiento ejecutadas por un agente que opera mediante herramientas de shell y de ficheros: redaccion y revision de contratos, presentacion de formularios oficiales y manipulacion de hojas de calculo. El entrenamiento se realizo con GRPO ambiental dentro del entorno Halo 1.3.0, con un evaluador externo (Harbor grader) que asigna una recompensa binaria de 1 o 0 por tarea.

El adaptador es relevante no tanto por su rendimiento absoluto como por su caracter experimental y reproducible: forma parte de la competicion White Circle Halo y publica tanto las trayectorias como los checkpoints y el codigo de entrenamiento. La mejora medida es modesta y estrecha: la tasa de exito pasa del 0,25 % del modelo base al 4,5 % del adaptador sobre 50 tareas de evaluacion retenidas, con 8 intentos por tarea. El autor reconoce explicitamente que 14 de los 18 aciertos provienen de solo 2 tareas.

Se distribuye como adaptador PEFT (formato safetensors) de aproximadamente 0,1 GB, con licencia Apache-2.0, la misma que el modelo base. No se publican especificaciones propias de contexto, idiomas o cuantizacion mas alla de las heredadas del modelo base, por lo que en esta ficha se indican como no disponibles cuando no constan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones en el modelo base; el adaptador LoRA es de rango 32 (alpha 64) sobre q/k/v/o |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el harness de evaluacion usa 32k tokens |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El ajuste fino emplea LoRA con rango 32 y alpha 64 sobre las proyecciones q, k, v y o, lo que mantiene un coste de entrenamiento bajo y permite distribuir unicamente el adaptador. El objetivo de entrenamiento es GRPO ambiental (environmental-grpo) implementado en Halo 1.3.0, con perdida DAPO y beta 0, es decir, sin termino de regularizacion KL respecto a la politica de referencia.

El entrenamiento se realizo con 8 intentos por tarea y 40 intentos por paso, tasa de aprendizaje 5e-5 y 10 pasos, sobre sandboxes de Hugging Face de 8 GB y 2 GPU H200 en Hugging Face Jobs. Los datos provienen del conjunto binga/ultraterminal-halo-100, dividido en 50 tareas de entrenamiento y 50 de evaluacion por grupo de origen sin solapamiento; para el entrenamiento solo se usaron las 5 tareas de la mitad de entrenamiento que el modelo base resolvia ocasionalmente. La recompensa la otorga un evaluador Harbor con salida binaria.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos orientado a tareas de agente.
- Uso de herramientas de shell y de ficheros para manipular el sistema de archivos y ejecutar comandos.
- Ejecucion de tareas de trabajo del conocimiento: redaccion de contratos, presentacion de formularios y edicion de hojas de calculo.
- Soporte de tool calling y de flujos de agente con varias interacciones (el harness de evaluacion emplea 12 turnos).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: heredado del modelo base Qwen3, no documentado de forma especifica en la model card del adaptador.

## Casos de uso

- Automatizacion de tareas administrativas sobre terminal: el agente puede inspeccionar directorios, leer ficheros y ejecutar comandos para completar encargos acotados, aprovechando las herramientas de shell que el adaptador ha visto durante el entrenamiento.
- Edicion y revision de contratos: el modelo puede abrir documentos, localizar clausulas y aplicar modificaciones mediante herramientas de ficheros, un escenario alineado con las tareas de UltraTerminal empleadas en el ajuste.
- Rellenado de formularios oficiales: dado un conjunto de ficheros de entrada, el agente puede extraer datos y volcarlos en las plantillas correspondientes, con verificacion posterior por el evaluador.
- Manipulacion de hojas de calculo: tareas de agregacion, transformacion y validacion de datos tabulares ejecutadas a traves de scripts y utilidades de linea de comandos.
- Investigacion sobre RL para agentes: el adaptador, sus trayectorias y sus checkpoints sirven como caso reproducible para estudiar GRPO ambiental con recompensas binarias en entornos de terminal.
- Evaluacion comparativa de harnesses: al publicarse el codigo y los registros de ejecucion, permite medir el efecto de correcciones del harness (por ejemplo, el arreglo del bug de ruta de la herramienta de ficheros) frente al efecto del propio entrenamiento.
- Prototipado de agentes de bajo coste: al ser un adaptador sobre un modelo de 4.000 millones de parametros, puede desplegarse en infraestructura modesta para pruebas de concepto de automatizacion ofimatica.

## Benchmarks y rendimiento

| Modelo | Aciertos | Tasa de exito | Tareas resueltas al menos una vez |
|---|---|---|---|
| Base (Qwen3-4B-Instruct-2507) | 1 / 400 | 0,25 % | 1 / 50 |
| Este adaptador | 18 / 400 | 4,5 % | 5 / 50 |

Datos sobre 50 tareas de evaluacion retenidas con 8 intentos por tarea, mismo harness para ambas filas (12 turnos, contexto de 32k, temperatura 0,7). El autor senala que 14 de los 18 aciertos proceden de 2 tareas. En la mitad de entrenamiento (50 tareas), el modelo base obtiene 6/400 y el adaptador 16/400. Con correcciones del harness y sin entrenamiento, el modelo base alcanza 12/390 (arreglo de ruta) y 16/378 (arreglo de ruta mas guarda de parada); no hay cifra del adaptador sobre el harness corregido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador sobre un modelo de 4.000 millones de parametros, la VRAM depende de la cuantizacion del modelo base y no consta en la informacion proporcionada.
- GPU recomendadas: no disponibles en la model card; el entrenamiento se realizo con 2 GPU H200 en Hugging Face Jobs y sandboxes de 8 GB.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende del modelo base cuantizado y del runtime empleado.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; los runtimes concretos (vLLM, llama.cpp, Ollama, TGI) no se detallan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la eval del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| binga/qwen3-4b-ultraterminal-rl | 4.000 M (base) + LoRA r32 | no disponible (harness a 32k) | 18/400 (4,5 %) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | 1/400 (0,25 %) | Apache-2.0 | Hugging Face |
| Alternativas de agentes de terminal de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros que permitan comparar este adaptador con otros modelos de agente de terminal en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora es estrecha y de baja magnitud absoluta: 4,5 % de tasa de exito y 14 de 18 aciertos concentrados en 2 tareas, lo que limita la generalizacion a tareas nuevas.
- El resultado se obtuvo con un harness que contenia un bug en la ruta de la herramienta de ficheros; con las correcciones del harness el modelo base mejora sin entrenamiento, y no hay cifra del adaptador sobre el harness corregido.
- Riesgo de alucinacion y de ejecucion incorrecta de comandos: el agente opera sobre shell y ficheros, por lo que un error puede tener efectos destructivos si no se aisla en un sandbox.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-4B-Instruct-2507.
- Limitaciones de contexto e idioma: no documentadas de forma especifica para el adaptador; el harness de evaluacion usa 32k tokens.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las tareas del conjunto de datos conservan sus licencias originales, que deben revisarse por separado.
- Para produccion se recomienda tratar el adaptador como un experimento reproducible y no como un componente listo para uso general, dado el reducido numero de pasos de entrenamiento (10) y de tareas utilizadas (5).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binga/qwen3-4b-ultraterminal-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Copia del modelo base del autor: https://huggingface.co/binga/Qwen3-4B-Instruct-2507
- Dataset de tareas: https://huggingface.co/datasets/binga/ultraterminal-halo-100
- Dataset de ejecuciones y checkpoints: https://huggingface.co/datasets/binga/qwen3-4b-heldout-eval-runs
