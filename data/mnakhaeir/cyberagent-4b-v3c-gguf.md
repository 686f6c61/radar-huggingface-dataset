# mnakhaeir/CyberAgent-4B-v3c-GGUF

## Resumen

CyberAgent-4B v3c es un ajuste fino (fine-tune) de Qwen3-4B-Instruct-2507, distribuido en formato GGUF cuantizado Q4_K_M por el usuario mnakhaeir. El modelo esta disenado para un asistente con uso intensivo de herramientas (tool use): lee y escribe ficheros, ejecuta codigo y comandos de shell, busca en la web y almacena hechos en memoria. Su rasgo diferencial es la calibracion de la confianza: en cada llamada a herramienta declara la probabilidad de exito (`confidence`) y el resultado esperado (`expect`), y esa confianza es informativa y esta calibrada.

El ajuste se realizo sobre las propias ejecuciones verificadas del modelo base dentro de CyberAgent, un asistente con auto-monitorizacion. En una evaluacion pre-registrada sobre 553 tareas nuevas, v3c resolvio el 81,0 % frente al 76,4 % del base (+4,6 puntos, intervalo del 95 % de +1,8 a +7,4). Ademas, su confianza propia discrimina llamadas fallidas con un AUROC de 0,84 y un ECE de 0,037, frente a 0,50 y 0,060 del base.

Con 4.022 millones de parametros, contexto de 16.384 tokens y licencia Apache-2.0, es relevante como ejemplo de ajuste fino orientado a fiabilidad en agentes pequenos desplegables en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurada en el `template`/`params` del repo) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de ~4 B de parametros. El ajuste se hizo sobre las propias ejecuciones del modelo base dentro del asistente CyberAgent en 1.463 tareas de entrenamiento: 2.926 ejecuciones, de las cuales 2.280 se resolvieron correctamente. Se conservo una ejecucion por tarea, elegida al azar entre las que resolvian sin dejar una escritura de fichero sin verificar ni escribir un escape literal `\n`, lo que dejo 1.089 ejecuciones.

Estas generaron 1.252 ejemplos: 1.149 de entrenamiento, 80 de validacion y 23 sin usar. Los ejemplos de entrenamiento contienen 5,6 M de tokens, de los cuales se entrenaron 0,67 M. Lo entrenado fueron las respuestas completas del modelo en las ejecuciones conservadas (razonamiento y llamadas a herramienta), cada una desde el contexto en que se genero; las respuestas que solo narraban un paso siguiente o sin herramientas quedaron solo como contexto. Los objetivos de `confidence` se sustituyeron por estimaciones out-of-fold de si cada llamada funciono, con un error de calibracion de 0,013. Los problemas de codigo de entrenamiento provienen de MBPP (no de HumanEval), en un split separado de las tareas de test.

## Capacidades

- Generacion de texto conversacional en ingles.
- Uso de herramientas (tool calling / function calling) con esquemas que incluyen los argumentos `confidence` y `expect`.
- Razonamiento entre pasos: tras un resultado de herramienta escribe una frase de razonamiento antes de la siguiente llamada en el 72 % de sus respuestas (frente al 56 % del base).
- Calibracion de confianza: cuando declara 0,9 o mas, el 97,1 % de esas llamadas funcionan; cuando declara 0,4-0,7, funcionan el 52 %.
- Ejecucion de tareas agenticas multi-paso: lectura/escritura de ficheros, ejecucion de codigo y comandos de shell, busqueda web y memoria de hechos.
- Capacidades de codigo, analisis de datos (CSV, JSON, logs), consultas sobre libros y PDF, y tareas de shell.
- No se mencionan capacidades de vision, audio ni modo de pensamiento explicito mas alla del razonamiento entre pasos.

## Casos de uso

- Asistente de agentes con herramientas en local: integrar el modelo en un asistente que lee y escribe ficheros y ejecuta comandos de shell, aprovechando la calibracion de confianza para filtrar o revisar llamadas de baja confianza antes de ejecutarlas.
- Automatizacion de tareas de shell y edicion de ficheros: el modelo encadena comandos y ediciones en varios pasos con un 81 % de tareas resueltas en la evaluacion, adecuado para scripts de mantenimiento asistidos.
- Generacion y ejecucion de codigo asistida: en tareas tipo HumanEval resolvio con exito y puede integrarse en pipelines donde el modelo propone codigo, lo ejecuta y verifica el resultado antes de continuar.
- Analisis de datos y logs: en las familias de consultas JSON y analisis de logs (no vistas en entrenamiento) mejoro +16,7 puntos sobre el base, lo que lo hace util para consultas estructuradas sobre ficheros y registros.
- Busqueda web y Q&A sobre documentos: en tareas de localizar una frase en un libro busco en 31 de 34 ejecuciones y resolvio esas 31 (el base busco en 15 y resolvio 15), adecuado para asistentes de consulta documental con busqueda.
- Memoria y asistencia conversacional multi-turno: el modelo almacena hechos y mantiene contexto de hasta 16.384 tokens, util para asistentes personales con memoria persistente.
- Deteccion de tareas imposibles: la evaluacion incluyo tareas que no se pueden completar; la confianza calibrada ayuda a senalar cuando una tarea no es viable.

## Benchmarks y rendimiento

Evaluacion F3c pre-registrada, 553 tareas, dos ejecuciones por tarea, temperatura 0,3, Ollama 0.40.15 sobre GPU Kaggle T4. Intervalos del 95 % por bootstrap emparejado (10.000 remuestreos).

| Metrica | base `qwen3:4b-instruct-2507` | CyberAgent-4B v3c | v3b (mismas tareas) |
|---|---|---|---|
| Tareas resueltas | 76,4 % | 81,0 % | 70,8 % |
| Tareas resueltas en las dos familias no entrenadas | 31,9 % | 48,6 % | 31,9 % |
| AUROC de la confianza propia (0,5 = no informativa) | 0,50 | 0,84 | 0,65 |
| Error de calibracion (ECE) | 0,060 | 0,037 | 0,100 |
| Llamadas a herramienta fallidas | 10,7 % | 11,8 % | 14,7 % |
| Llamadas por tarea; segundos por tarea | 3,4; 40 | 4,4; 52 | 4,2; 37 |

La mejora principal fue +4,6 puntos (intervalo +1,8 a +7,4). v3c resolvio 10,2 puntos mas que v3b (intervalo +6,9 a +13,6); el entrenamiento del razonamiento previo a las llamadas es la causa probable. Cada modelo se entreno una sola vez, por lo que no se mide cuanto de la diferencia proviene de la aleatoriedad del entrenamiento. Las tareas incluyen HumanEval (164), estadistica CSV, consultas JSON, analisis de logs, preguntas sobre libros y PDF, hechos de shell, ediciones de ficheros, trabajos multi-paso, memoria, paginas web en vivo y tareas imposibles, todas con comprobador automatico.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 2,5 GB en Q4_K_M; cabe en GPUs de 6-8 GB de VRAM con contexto completo.
- GPU recomendadas: la evaluacion se ejecuto en Kaggle T4 (16 GB); funciona en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 6 GB de VRAM para Q4_K_M.
- Opciones de despliegue: Ollama (probado con 0.40.15), llama.cpp y servidores compatibles con la API de OpenAI (el repo incluye `Modelfile`, `template` y `params`).
- Latencia y throughput: no disponible de forma directa; la evaluacion reporta 52 segundos por tarea en T4 con 4,4 llamadas a herramienta por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tareas F3c) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberAgent-4B v3c | ~4,02 B | 16.384 | 81,0 % | Apache-2.0 | GGUF en HF |
| Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible en la info | 76,4 % | Apache-2.0 | HF |
| CyberAgent-4B v3b | ~4 B | no disponible en la info | 70,8 % | Apache-2.0 | no disponible en la info |

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay datos de rendimiento multilingue.
- Riesgo de alucinacion no cuantificado; el modelo puede declarar confianza alta en llamadas erroneas (el 2,9 % de las declaradas >= 0,9 fallan).
- El modelo esta orientado a un asistente concreto (CyberAgent) y sus esquemas de herramientas con `confidence` y `expect`; fuera de ese entorno su ventaja de calibracion puede no aprovecharse.
- Las llamadas fallidas son ligeramente superiores al base (11,8 % frente a 10,7 %) y tarda algo mas por tarea (52 s frente a 40 s).
- Cada modelo se entreno una sola vez; no se mide la varianza por aleatoriedad del entrenamiento.
- El repo contiene solo GGUF Q4_K_M; no hay safetensors ni otras cuantizaciones en este repositorio.
- Licencia Apache-2.0: permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3-4B-Instruct-2507.
- El modelo tiene 0 descargas y 0 likes en el momento de la informacion, sin validacion externa adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mnakhaeir/CyberAgent-4B-v3c-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Ollama: https://ollama.com
- Informes de evaluacion incluidos en el repo: `evaluation/f3c_report.md` y `evaluation/f3c_h4_report.md`
