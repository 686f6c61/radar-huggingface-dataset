# JagMaddipatla/ministral3-14b-rtl-timing

## Resumen

Ministral3-14b-rtl-timing es un ajuste fino supervisado del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, desarrollado por JagMaddipatla para una tarea vertical muy concreta: el cierre de temporizacion (timing closure) en diseno de circuitos digitales descritos en Verilog. El modelo recibe un modulo RTL que viola restricciones de temporizacion y devuelve una reescritura equivalente a nivel funcional y mas rapida en el camino critico, validable con un comprobador de equivalencia formal y sintesis sobre la libreria abierta SkyWater Sky130.

La relevancia es practica: en lugar de un asistente generico de codigo HDL, el modelo esta entrenado con pares (circuito, reescritura) filtrados por un checker que prueba equivalencia para todas las entradas posibles y mide la mejora del camino critico. Segun la model card, la tasa de tareas resueltas (equivalentes y al menos un 2% mas rapidas) pasa del 13,4% en el modelo base al 88,9% tras el ajuste, con una mejora especialmente marcada en circuitos secuenciales (del 0,8% al 87,3%).

El modelo conserva las capacidades generales del base: en el conjunto de 564 preguntas de MMLU, GSM8K y HumanEval la puntuacion pasa de 85,9% a 86,1%, y en seguimiento de instrucciones y uso de herramientas apenas hay variacion. La arquitectura subyacente es la de Ministral 3 14B Instruct, con 13.945.031.680 parametros, licencia Apache 2.0 y pesos en safetensors BF16 (repositorio de 55,8 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (mistral3, base Ministral-3-14B-Instruct-2512-BF16) |
| Parametros totales | 13.945.031.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | pesos publicados en BF16; no se documentan otras variantes (GGUF, AWQ, GPTQ) en la informacion disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-14B-Instruct-2512-BF16, un transformer decoder-only de 14B parametros de la familia Mistral, y se ajusta mediante supervised fine-tuning con LoRA de rango 64 aplicado a las proyecciones de atencion y MLP del modelo de lenguaje, en BF16, 3 epocas, learning rate 1e-4 y perdida calculada solo sobre la respuesta. El entrenamiento se ejecuto en una B200 durante 36 minutos y el adaptador se fusiono en los pesos base. La receta esta publicada en el repositorio de codigo (rama `ft-mistral`, carpeta `rtl_timing/`).

El dataset de entrenamiento tiene 3.854 filas. De ellas, 3.195 son respuestas que el checker demostro equivalentes y mas rapidas: 1.512 disenos generados por gpt-oss-120b, 170 por un tutor frontier y 1.513 respuestas propias del modelo probadas en dos rondas de autoentrenamiento. Las 659 restantes son respuestas del modelo base a preguntas generales, peticiones de codigo, uso de herramientas y solicitudes con regla explicita, incluidas para mantener el formato de respuesta de la tarea de timing ligado a esa tarea. Segun el autor, ninguna tarea de entrenamiento comparte estructura con tareas de evaluacion, desarrollo o reservadas.

La innovacion central no es arquitectonica sino de pipeline: el modelo se entrena con datos filtrados por un verificador formal de equivalencia y un flujo de sintesis que mide el camino critico sobre Sky130. El modelo no dispone de canal de razonamiento oculto; cada respuesta es una linea `Approach:` seguida del modulo Verilog completo reescrito con los mismos puertos.

## Capacidades

- Reescritura de circuitos Verilog para reducir el camino critico manteniendo equivalencia funcional, validada con comprobador formal.
- Razonamiento sobre temporizacion estatica a nivel RTL: caminos combinacionales (entrada a salida) y secuenciales (registro a registro, entrada a registro, registro a salida).
- Generacion de codigo Verilog completo con puertos identicos a los del modulo original.
- Capacidades generales heredadas del base: generacion de texto, codigo, matematicas y preguntas tipo MMLU, GSM8G y HumanEval (86,1% en el conjunto combinado de 564 preguntas).
- Seguimiento de instrucciones con regla verificable (95,8% en 72 peticiones).
- Uso de herramientas y function calling (92,5% en 40 peticiones con herramientas).
- Multilingue: solo ingles declarado.
- Sin modo de razonamiento extendido ni vision/audio documentados.

## Casos de uso

- Cierre de temporizacion asistido en bloques RTL: dado un modulo que no cumple periodo, el modelo propone una reescritura que el equipo valida con un checker formal y sintesis antes de integrarla. Adecuado porque el modelo fue entrenado precisamente sobre pares filtrados por ese checker.
- Exploracion de alternativas de microarquitectura en sumadores, comparadores, prefix scans y redes XOR tipo CRC: el modelo genera variantes mas rapidas que el ingeniero puede comparar en area y retardo con el informe del checker.
- Optimizacion de filtros FIR y pipelines: familias presentes en el entrenamiento, aunque con tasas mas bajas (FIR en torno al 70% en el conjunto de evaluacion), utiles como punto de partida para iteracion humana.
- Preprocesado en flujos de sintesis: integracion en un pipeline CI que ejecuta el modelo sobre modulos candidatos y descarta automaticamente las propuestas que no pasan la prueba de equivalencia.
- Formacion y docencia: generar ejemplos de reescrituras RTL correctas y mas rapidas para explicar tecnicas de temporizacion, siempre con la verificacion formal como red de seguridad.
- Asistencia a equipos de diseno digital en tareas de retiming y reestructuracion de logica combinacional, con la advertencia de que el modelo no cubre hold timing ni diseno fisico.
- Evaluacion comparativa de asistentes LLM para EDA: el banco `rtl-timing-bench` y el checker permiten medir de forma objetiva modelos candidatos en la misma tarea.

## Benchmarks y rendimiento

Resultados publicados en la model card, temperatura 0,05, media de tres semillas, una B200.

| Metrica | Base Ministral 3 14B | Este modelo |
|---|---|---|
| Tareas probadas equivalentes y mas rapidas (279, tres semillas) | 13,4% | 88,9% |
| Combinacional (200) | 18,3% | 89,5% |
| Secuencial (79) | 0,8% | 87,3% |
| Tareas ciegas de una semilla posterior (299) | 7,2% | 89,7% |
| Tareas de desarrollo de una semilla posterior (143) | 5,8% | 87,9% |
| Habilidad general (564 preguntas: MMLU, GSM8K, HumanEval) | 85,9% | 86,1% |
| Seguimiento de instrucciones (72 peticiones con regla verificable) | 96,3% | 95,8% |
| Uso de herramientas (40 peticiones con function tools) | 92,5% | 92,5% |

Cierre de un periodo objetivo que el original no cumple (299 tareas ciegas, periodo no revelado al modelo):

| Periodo requerido | Base | Este modelo | Reescritura de referencia cumple |
|---|---|---|---|
| 10% mas ajustado que lo que logra el original | 6,6% | 87,2% | 100% |
| 25% mas ajustado | 5,9% | 69,0% | 83% |
| 40% mas ajustado | 5,5% | 52,3% | 59% |
| Dentro del 5% de la reescritura de referencia | 5,2% | 57,2% | 100% |

Puntos debiles declarados: multiplicadores shift-and-add (69%) y filtros FIR (70%) en el conjunto de evaluacion; retiming (78%) en el conjunto ciego ampliado. Las tasas por familia son aproximadas: cada familia tiene entre 11 y 29 tareas en evaluacion y un segundo entrenamiento con los mismos datos movio familias individuales diez puntos o mas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 28 GB solo para pesos, mas overhead de activaciones y cache KV; el repositorio ocupa 55,8 GB porque incluye pesos en BF16 y posiblemente otros artefactos.
- GPU recomendadas: B200 (usada en entrenamiento y evaluacion), A100 80 GB, H100 80 GB. En GPUs de 24 GB es necesario cuantizar.
- Cabe en GPU de consumo solo con cuantizacion (por ejemplo, variantes de 4-8 bits no publicadas oficialmente por el autor); con los pesos BF16 publicados no cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: el autor proporciona `rtl_timing/eval.sh` para evaluar en una GPU; al ser un modelo de la familia Mistral con pesos safetensors, es desplegable con vLLM, TGI o llama.cpp (este ultimo requeriria conversion a GGUF). No se documentan configuraciones de despliegue en la informacion disponible.
- Latencia y throughput: no disponibles. El autor recomienda temperatura 0,05; a 1,0 el base y sus ajustes derivan en ruido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea de timing RTL | Licencia |
|---|---|---|---|---|
| Ministral3-14b-rtl-timing | 13,9B | no disponible | 88,9% en 279 tareas de evaluacion | apache-2.0 |
| Ministral-3-14B-Instruct-2512 (base) | 13,9B | no disponible | 13,4% en las mismas tareas | apache-2.0 |
| gpt-oss-120b (generador de datos de entrenamiento) | 120B | no disponible | no evaluado como modelo final en la informacion disponible | no disponible |

No se dispone de comparativas con otros ajustes finos de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- No es una herramienta madura para disenos arbitrarios: las tareas se generan a partir de 14 familias de circuitos (sumadores, comparadores, prefix scans, redes XOR tipo CRC, filtros FIR, pipelines y otras).
- La temporizacion es estatica a nivel RTL sobre una libreria abierta, sin retardo de cable; hold timing y diseno fisico quedan fuera de alcance.
- Los disenos mas rapidos pueden aumentar el area; el checker informa de ambos.
- Aproximadamente una de cada nueve respuestas en el conjunto de evaluacion no es una mejora probada, por lo que el checker debe permanecer en el bucle antes de usar cualquier salida.
- Las tasas por familia son ruidosas: entre 11 y 29 tareas por familia y variaciones de diez puntos o mas entre entrenamientos con los mismos datos y ajustes.
- Solo se declara ingles como idioma; no hay soporte multilingue documentado.
- Sin canal de razonamiento oculto: la respuesta es una linea `Approach:` y el modulo completo, lo que limita la inspeccion intermedia del proceso.
- Riesgo de alucinacion en Verilog: el modelo puede producir modulos que no compilan o que no son equivalentes; la verificacion formal es obligatoria en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de las reescrituras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JagMaddipatla/ministral3-14b-rtl-timing
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Writeup: https://huggingface.co/spaces/JagMaddipatla/rtl-timing-writeup
- Resultados y demo: https://huggingface.co/spaces/JagMaddipatla/rtl-timing-closure
- Dataset: https://huggingface.co/datasets/JagMaddipatla/rtl-timing-bench
- Codigo: https://github.com/Jag-M/halo (rama `ft-mistral`, carpeta `rtl_timing/`)
