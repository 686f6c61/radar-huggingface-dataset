# A-ramkumar-16/amend-smt-qwen3.5-4b-run1

## Resumen

AMEND-SMT run 1 es un adaptador LoRA (rank 32) para el modelo base Qwen3.5-4B, desarrollado por A-ramkumar-16 y entrenado mediante GRPO con el objetivo de enmendar conjuntos de reglas formales a partir de instrucciones en ingles sencillo. El sistema recibe un conjunto de reglas operativo escrito en un pequeno lenguaje de reglas y una modificacion en lenguaje natural, y debe devolver el conjunto de reglas actualizado completo dentro de un bloque `rules`. La verificacion se realiza con el solver SMT Z3 sobre todos los posibles inputs, evaluando dos condiciones: que la enmienda se aplique donde corresponde (in scope) y que el resto de reglas permanezcan logicamente identicas (out of scope).

El adaptador es relevante porque combina razonamiento simbolicamente verificable con un modelo de lenguaje de 4.000 millones de parametros, un enfoque poco habitual que sustituye la evaluacion por heuristica textual o por juicio humano por una comprobacion formal exhaustiva. Los resultados reportados en dominios no vistos durante el entrenamiento muestran una mejora sustancial frente al modelo base: de 0,315 a 0,844 en control de accesos a edificios y de 0,297 a 0,819 en politica de gastos.

El repositorio ocupa 0,3 GB, emplea la libreria PEFT, y se distribuye bajo licencia MIT exclusivamente para el adaptador, el codigo y los datos de la tarea; el modelo base Qwen3.5-4B queda fuera de esa licencia y se rige por sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32) sobre Qwen3.5-4B; arquitectura del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (adaptador PEFT; el repo ocupa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el entrenamiento limita la generacion a 1.024 tokens nuevos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (las tareas de entrenamiento y evaluacion estan en ingles) |
| Licencia | MIT para el adaptador, el codigo y los datos; el modelo base Qwen3.5-4B se usa bajo sus propios terminos |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B mediante PEFT con rango LoRA 32. El entrenamiento emplea GRPO (Group Relative Policy Optimization), con funcion de ventaja definida como la recompensa menos la media del grupo, ejecutado sobre Tinker. La configuracion consta de 100 pasos, 16 grupos de tareas retenidos por paso, 8 respuestas por grupo y descarte de grupos en los que todas las respuestas empatan. La tasa de aprendizaje es 1e-5, la temperatura de muestreo 1,0 y el limite de generacion de 1.024 tokens nuevos.

Los datos de entrenamiento consisten en 3.000 tareas generadas sinteticamente sobre tres dominios: seguridad de laboratorio, prestamo de biblioteca y membresia de clubes. Un dominio de desarrollo independiente (equipaje de aerolinea) se reservo unicamente para monitorizar el entrenamiento. La recompensa proviene de Z3, que verifica sobre todos los inputs posibles que la enmienda se cumple en su ambito de aplicacion y que el comportamiento fuera de ese ambito es logicamente equivalente al conjunto de reglas original; la respuesta solo puntua 1 si ambas comprobaciones pasan. Una respuesta truncada por el limite de longitud puntua 0.

## Capacidades

- Enmienda de conjuntos de reglas formales a partir de instrucciones en lenguaje natural en ingles.
- Generacion del conjunto de reglas actualizado completo dentro de un bloque `rules`.
- Razonamiento logico verificable mediante SMT (Z3) sobre el espacio completo de inputs.
- Distincion entre cambios dentro del ambito de la enmienda y preservacion del comportamiento fuera de el.
- Generacion de texto y codigo orientada al pequeno lenguaje de reglas del benchmark.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidades multilingues, de vision o de audio: no disponibles.

## Casos de uso

- Gestion automatizada de politicas de control de acceso: el adaptador puede aplicar cambios del tipo "los visitantes con escolta pierden su exencion" sobre reglas de acceso a edificios, con la garantia de que el resto de permisos no se altera, gracias a la verificacion formal con Z3.
- Mantenimiento de politicas de gastos en sistemas empresariales: permite introducir modificaciones en lenguaje natural sobre normativas de reembolso y obtener una version actualizada logicamente coherente, reduciendo el riesgo de regresiones en reglas no afectadas.
- Generacion de reglas para motores de autorizacion en backend: el modelo produce conjuntos de reglas que pueden comprobarse formalmente antes de desplegarlos en un motor de politicas, integrándose en un pipeline de CI que ejecute Z3 como paso de validacion.
- Prototipado de sistemas expertos en dominios acotados: util para equipos que quieren convertir especificaciones en ingles en reglas ejecutables y verificables en dominios con conjuntos moderados de condiciones, como prestamo de biblioteca o membresia de clubes.
- Evaluacion de investigacion en RL con recompensas verificables: sirve como referencia reproducible de entrenamiento GRPO con recompensa proporcionada por un solver SMT, dado que el codigo de generacion de tareas, evaluador y entrenamiento es publico.
- Investigacion sobre reduccion de alucinacion en tareas de reescritura de reglas: el modelo demuestra que una verificacion simbolica externa puede usarse como senal de recompensa para reducir errores logicos, util como linea base en experimentos similares.
- Auditoria asistida de normativas: el modelo puede proponer la version enmendada de una politica y un verificador Z3 puede comprobar que no se han roto reglas ajenas al cambio, como primer filtro en revisiones de cumplimiento.

## Benchmarks y rendimiento

Resultados en dominios no vistos durante entrenamiento ni seleccion de checkpoint, 150 tareas por dominio, 8 respuestas por tarea, temperatura 0,7.

| Dominio | Base Qwen3.5-4B | Este adaptador (run 1) | Mejora |
|---|---|---|---|
| Control de acceso a edificios | 0,315 | 0,844 (+/- 0,049) | +0,529 |
| Politica de gastos | 0,297 | 0,819 (+/- 0,052) | +0,522 |

Un segundo entrenamiento con semilla distinta obtuvo 0,847 y 0,818 en los mismos tests. La ganancia emparejada frente al modelo base es de aproximadamente +0,52 en ambos dominios, con un intervalo del 95% de aproximadamente +/- 0,06.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador ocupa 0,3 GB y se anade a los pesos del base Qwen3.5-4B.
- GPU recomendadas: no disponibles.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: el uso documentado es PEFT con Transformers (`PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-4B`). No se documentan opciones de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (adaptadores LoRA orientados a enmienda de reglas formales verificadas con Z3) ni resultados de otros adaptadores sobre las mismas tareas.

## Limitaciones y advertencias

- Debilidad conocida: las tareas de tipo `replace_exception` (exenciones que "pasan de X a Y") siguen fallando en su mayoria.
- Entre un 5% y un 8% de las respuestas en tareas dificiles superan el limite de 1.024 tokens y puntuan 0 por truncamiento.
- Los datos son sinteticos y se construyen a partir de un numero moderado de plantillas de frases escritas a mano; el adaptador no se ha probado en documentos de politicas reales.
- El adaptador solo se ha evaluado en ingles y en dominios concretos (seguridad de laboratorio, prestamo de biblioteca, membresia de clubes para entrenamiento; control de acceso a edificios, politica de gastos y equipaje de aerolinea para evaluacion).
- La licencia MIT cubre el adaptador, el codigo y los datos de la tarea; el modelo base Qwen3.5-4B no esta cubierto por dicha licencia y debe cumplirse con sus propios terminos en uso comercial.
- La evaluacion depende completamente de Z3 sobre el lenguaje de reglas definido en el benchmark; fuera de ese formato no hay garantia de correccion.
- Riesgo de alucinacion no evaluado fuera de las tareas sinteticas; los resultados reportados no deben extrapolarse sin validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/A-ramkumar-16/amend-smt-qwen3.5-4b-run1
- Repositorio de codigo, generador de tareas, evaluador y resultados: https://github.com/Ananthr16/amend-smt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
