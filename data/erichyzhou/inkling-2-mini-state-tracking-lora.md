# erichyzhou/inkling-2-mini-state-tracking-lora

## Resumen

Inkling 2 Mini state tracking LoRA es un adaptador LoRA de PEFT desarrollado por erichyzhou (con rexziywbang) para el modelo base `thinkingmachines/Inkling-2-Mini`. Resuelve un problema muy concreto: reducir el numero de tokens que el modelo genera al seguir una lista de actualizaciones sobre un conjunto pequeno de cantidades (state tracking), manteniendo o mejorando la precision de la respuesta final. El adaptador se entreno con GRPO offline (metodo Halo 1.3.0) sobre respuestas muestreadas por el propio modelo de publicacion, con recompensa unicamente por respuestas correctas y penalizacion proporcional a los tokens generados.

La relevancia del adaptador es la eficiencia de razonamiento: en el conjunto de preguntas retenidas paso de 49 aciertos con 453 tokens a 54 aciertos con 250 tokens, es decir, mas precision con aproximadamente la mitad de tokens generados. El adaptador tiene 7.716.864 parametros en bf16 y se aplica sobre cinco proyecciones de atencion en cada una de las 24 capas del text tower. No contiene pesos de expertos.

Es un adaptador de investigacion orientado a competicion (White Circle Halo Competition, track `ft-inkling`), con licencia Apache 2.0 y libreria PEFT. No es un modelo autonomo: requiere el modelo base en la revision concreta `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9` y el loader de Halo para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el text tower de Inkling-2-Mini; rank 16, alpha 32, sobre cinco proyecciones de atencion en cada una de las 24 capas |
| Parametros totales | 7.716.864 (adaptador en bf16); el modelo base no se especifica en la informacion disponible |
| Parametros activos | no disponible (el adaptador no contiene pesos de expertos) |
| Longitud de contexto | no disponible (el limite practico de generacion usado en la evaluacion es de 768 tokens) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en bf16 y se recomienda mantenerlo sin fusionar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre cinco proyecciones de atencion en cada una de las 24 capas del text tower del modelo base. No modifica ni contiene pesos de expertos, lo que sugiere que el modelo base emplea una arquitectura con componentes tipo mixture of experts, aunque la informacion disponible no detalla la arquitectura completa de Inkling-2-Mini. El adaptador se entrena y evalua a esfuerzo de razonamiento minimo.

El entrenamiento uso 2.256 respuestas del modelo de publicacion a 282 preguntas (ocho por pregunta), muestreadas a esfuerzo de razonamiento minimo y temperatura 0,7. La recompensa de una respuesta correcta es `1 - (tokens generados / 768)`, nunca inferior a 0; las respuestas incorrectas o truncadas reciben 0. Se empleo GRPO offline de Halo 1.3.0 (`scripts/training/grpo/offline.py`) con perdida DAPO, learning rate 2e-5, una epoca, 71 pasos de optimizador, semilla 0 y 33 minutos en una H200. El reentrenamiento desde un checkout limpio tardo 27 minutos en una H200 y produjo los mismos pesos byte a byte. La receta esta en `competition/state_tracking/inkling2-mini-offline-grpo-lora.yaml`.

## Capacidades

- Seguimiento de estado (state tracking): seguir una lista de actualizaciones (movimientos, copias, intercambios) sobre un contador inicial y responder a preguntas sobre el valor resultante.
- Razonamiento eficiente: el adaptador reduce los tokens generados manteniendo o mejorando la precision, gracias al reward que penaliza la longitud.
- Razonamiento matematico basico: evaluado en problemas de MATH-500 y GSM8K con respuestas enteras, con mejora ligera de precision y reduccion de tokens.
- Evaluacion de expresiones Python: evaluado en CRUXEval-O (que devuelve una funcion Python), con mejora de precision y reduccion de tokens.
- Tareas de Reasoning Gym: evaluado en diez tareas, manteniendo precision y reduciendo tokens.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma general; el entrenamiento se limita al seguimiento de estado de un unico contador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio para el adaptador.

## Casos de uso

- Seguimiento de inventario o contadores en pipelines de agentes: el adaptador permite que el modelo siga una secuencia de movimientos, copias e intercambios sobre un contador y responda con el valor final usando menos tokens, lo que reduce coste y latencia en cadenas de razonamiento largas.
- Razonamiento eficiente en produccion: en tareas de matematica basica (MATH-500, GSM8K) el adaptador reduce los tokens generados (de 665 a 537 en la evaluacion) manteniendo la precision, util para abaratar inferencia en entornos con presupuesto de tokens.
- Evaluacion de codigo y expresiones: en tareas tipo CRUXEval-O el adaptador mejora la precision (de 59 a 60 aciertos) y reduce tokens (de 389 a 288), adecuado para asistentes que predicen el resultado de funciones Python.
- Investigacion en eficiencia de razonamiento: sirve como referencia reproducible para estudiar como el GRPO offline con reward dependiente de longitud afecta a la precision y al numero de tokens en tareas de razonamiento.
- Benchmarking de adaptadores LoRA: al ser un adaptador pequeno (7,7 M de parametros) y con receta reproducible, es util para comparar metodos de entrenamiento (GRPO offline vs. otras variantes) sobre el mismo modelo base.
- Tareas de Reasoning Gym: el adaptador mantiene 95 aciertos sobre 100 preguntas reduciendo tokens de 471 a 354, util en pipelines que encadenan muchas tareas de razonamiento y necesitan controlar el coste por consulta.
- Experimentos de competicion: el adaptador esta disenado para el track `ft-inkling` de la White Circle Halo Competition, por lo que sirve como punto de partida para participantes que quieran replicar o mejorar la receta.

## Benchmarks y rendimiento

| Test | Release (base) | Con adaptador |
|---|---|---|
| Preguntas retenidas (nombres de bins y redaccion distintos, una semilla; 54 respondidas por los tres modelos) | 49 aciertos, 453 tokens generados | 54 aciertos, 250 tokens generados |
| Preguntas de desarrollo (tres semillas, 180 respuestas cada uno) | 177 aciertos, 387 tokens | 179 aciertos, 227 tokens |
| 50 problemas publicos de matematica (MATH-500 y GSM8K, respuestas enteras, una semilla) | 45 aciertos, 665 tokens | 46 aciertos, 537 tokens |
| 64 preguntas CRUXEval-O (una semilla) | 59 aciertos, 389 tokens | 60 aciertos, 288 tokens |
| 100 preguntas de diez tareas de Reasoning Gym (una semilla) | 95 aciertos, 471 tokens | 95 aciertos, 354 tokens |

Notas de la model card: los recuentos de tokens son tokens generados, incluida la respuesta final. Todos los fallos del release en las preguntas retenidas fueron respuestas cortadas en el limite de 768 tokens. Seis preguntas retenidas quedan fuera de esa fila porque dos jobs alcanzaron su limite de tiempo y faltan 10 respuestas (6 del release y 4 del adaptador). En las 180 parejas de desarrollo el adaptador acerto tres preguntas en las que el release se corto y fallo una que el release tenia bien. Las filas de retenidas y matematicas se puntuaron en jobs separados en una H200.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Inkling-2-Mini, que no se detalla. El adaptador en si ocupa unos 15 MB en bf16 (7,7 M de parametros).
- GPU recomendadas: la model card documenta entrenamiento y evaluacion en una NVIDIA H200.
- Cabe en GPU consumer: no disponible; depende del modelo base.
- Opciones de despliegue: el unico metodo probado es el loader de Halo con el adaptador sin fusionar, mediante `python -m competition.state_tracking.evaluate`. No se ha probado ningun servidor. La sincronizacion de adaptadores de Halo esta rechazada para Inkling 2 Mini y ningun motor ha servido adaptadores de Mini segun la pagina de Halo. No se han probado vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El entrenamiento tardo 33 minutos en una H200 y el reentrenamiento 27 minutos en una H200.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card unicamente compara el adaptador con su modelo base (`thinkingmachines/Inkling-2-Mini`), por lo que no se puede establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La tarea es mas estrecha que el seguimiento de varias cantidades: cada respuesta depende de un unico contador inicial, que el modelo sigue a traves de movimientos, copias e intercambios. Ninguna pregunta pide combinar dos contadores seguidos. En un panel separado de 80 preguntas que piden la suma de dos bins, el adaptador acierta las 80 y el release 77; en 40 de ellas los dos bins provienen de dos contadores iniciales y ahi el resultado es 40 frente a 39.
- En 100 preguntas de Reasoning Gym el llamador detecta menos errores por el estado de finalizacion: ambos modelos fallan 5, pero cuatro de los cinco fallos del release son respuestas cortadas en el limite de tokens (detectables) y cuatro de los cinco del adaptador terminaron normalmente con respuesta incorrecta.
- El adaptador corresponde a la ejecucion con semilla de entrenamiento 0. Una segunda ejecucion con semilla 2 da 222 tokens con 59 de 60 aciertos en semilla de muestreo 0, frente a 226 y 59 de este. En 36 preguntas nuevas las ejecuciones con semillas 0, 2 y 3 aciertan las 36, igual que el release, y escriben un 38 %, 39 % y 40 % menos de tokens. Solo la semilla 3 se entreno para esa comprobacion y, con todas las respuestas correctas, no dice nada sobre precision. En una de las 36 las tres ejecuciones escriben 25 para un bin que contiene 28; la respuesta no depende de ese bin y las tres aciertan, mientras el release escribe 28.
- En 18 listas de 24 pasos (el doble de la longitud entrenada) el adaptador escribio un 47 % (texto truncado en la model card).
- Riesgo de alucinacion: no documentado especificamente; aplican los riesgos del modelo base.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no disponibles; el limite practico de generacion usado en la evaluacion es de 768 tokens.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial, pero el adaptador depende del modelo base y de su licencia, no detallada en la informacion disponible.
- Caveat importante para produccion: mantener el adaptador sin fusionar. Sus actualizaciones son pequenas frente a la precision de los pesos BF16. En una simulacion sobre dos muestras de los pesos base, almacenar los pesos fusionados en BF16 redondeo entre el 76 % y el 77 % de las entradas modificadas de vuelta al valor base, y lo restante tenia un coseno de 0,71 a 0,72 con la actualizacion pretendida. En FP32 se conservaron todas menos 105 de 3,7 millones de cambios muestreados. No se midio el comportamiento de un modelo fusionado: no se genero ni puntuo ningun modelo fusionado. Ademas, el adaptador solo se ha probado con el loader de Halo; no se ha probado ningun servidor.

## Enlaces

- Hugging Face: https://huggingface.co/erichyzhou/inkling-2-mini-state-tracking-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Writeup: https://huggingface.co/spaces/erichyzhou/halo-state
- Codigo (rama `work`): https://github.com/ericzhou12/halo/tree/work/competition/state_tracking
- Repositorio Halo: https://github.com/ericzhou12/halo
