# emkey1/Gemma-4-12B-Aether-LoRA

## Resumen

Gemma-4-12B-Aether-LoRA es un adaptador LoRA (PEFT) publicado por el usuario emkey1 sobre el modelo base google/gemma-4-12B-it. Su proposito es ensenar al modelo a escribir programas en Aether, un lenguaje de programacion pequeno, de tipado estatico y con efectos explicitos, contratos y una API integrada de JSON/TOON, que por su novedad no aparece en los datos de entrenamiento de los modelos generalistas. El adaptador se distribuye en safetensors y ocupa 1,6 GB en el repositorio.

El modelo es un especialista de dominio: no busca mejorar capacidades generales, sino internalizar en los pesos el conocimiento que de otro modo habria que inyectar con una guia de unos 14.000 tokens en cada prompt. Segun la model card, con esa guia un modelo base fuerte ya rinde bien, y este fine-tune traslada ese conocimiento a los pesos para eliminar el coste de contexto y mejorar los aciertos al primer intento.

Es relevante ahora porque demuestra una estrategia practica de especializacion sobre lenguajes o DSLs emergentes: en lugar de prompting extenso, se entrena un adaptador pequeno que se puede fusionar o cuantizar a 8 bits (unos 12 GB), lo que lo hace desplegable en hardware modesto. La version actual (2026-11-07, con correccion de 2026-12-09) anade 298 pares de entrenamiento extraidos de fallos de la primera release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base google/gemma-4-12B-it); adaptador LoRA sobre el modelo base |
| Parametros totales | 12B (modelo base); el adaptador LoRA no especifica numero de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16, int8 (repositorio int8 publicado); el resto no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); existe version int8 para Ollama |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-12B-it, un transformer decoder-only de 12.000 millones de parametros. El entrenamiento es un fine-tune LoRA con PEFT: se congelan los pesos del modelo base y se entrenan matrices de baja dimension, lo que explica que el repositorio del adaptador ocupe solo 1,6 GB frente al tamano completo del modelo. La receta de la version actual mantiene el mismo esquema que la primera release pero anade 298 pares de entrenamiento adicionales, seleccionados a partir de tareas frescas que la primera version resolvio incorrectamente.

El objetivo del entrenamiento es que el modelo genere programas Aether correctos sin guia de lenguaje en el prompt. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realiza con el compilador de la release Aether 1.0 (version de lenguaje 2026-10-30-1), con temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion en las que el modelo ve el diagnostico del compilador y la salida observada.

## Capacidades

- Generacion de codigo en el lenguaje Aether: efectos explicitos en bloques `fx { }`, contratos `@pre`/`@post`, records con metodos, arrays y arrays bidimensionales, mapas `Map[Text, T]` y API integrada de JSON/TOON.
- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Razonamiento de codigo con bucle de reparacion: interpreta diagnosticos del compilador y corrige programas.
- Procesamiento de datos TOON y flujos de memoria (suite especifica de evaluacion).
- Resolucion de tareas algoritmicas en Aether (suite de algoritmos con 19 tareas).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling, function calling, agentes multi-paso, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de programas Aether sin guia en el prompt: el modelo escribe codigo valido directamente, eliminando la necesidad de incluir una guia de 14.000 tokens en cada peticion y reduciendo el coste de contexto.
- Asistentes de desarrollo para Aether: integrado en un editor o IDE, puede generar y reparar programas a partir de diagnosticos del compilador, ya que fue entrenado para interpretar la salida de errores.
- Pipelines de generacion y validacion de codigo: al ser un especialista, encaja en flujos donde se compila la salida y se reintenta con el error, aprovechando las dos rondas de reparacion evaluadas.
- Procesamiento de datos TOON: la suite de datos TOON es una de las areas donde el modelo muestra mejor rendimiento (13 de 14 tareas al primer intento en bf16), lo que lo hace util para transformaciones de datos estructurados.
- Despliegue en hardware limitado: la version int8 (unos 12 GB) permite ejecutarlo en equipos con GPU de consumo o en Ollama, siendo el miembro mas pequeno de la familia Aether.
- Prototipado y ensenanza del lenguaje Aether: sirve como generador de ejemplos y ejercicios en un lenguaje nuevo donde los modelos generalistas fallan sin guia.
- Evaluacion de estrategias de especializacion: util como referencia para investigar cuanto conocimiento de dominio se puede internalizar con un adaptador LoRA pequeno frente a prompting extenso.

## Benchmarks y rendimiento

Resultados con guia ausente en el prompt, temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion. Columnas: primer intento (tras reparacion).

| Suite | Tareas | Base sin guia | Este modelo bf16 | Este modelo int8 | Base + guia 14K |
|---|---:|---:|---:|---:|---:|
| core | 35 | 0 (3) | 33 (34) | 33 (34) | 29 (35) |
| hard: TOON | 14 | 0 (0) | 13 (14) | 12 (14) | 3 (11) |
| hard: otros | 5 | 0 (0) | 0 (3) | 0 (2) | 2 (4) |
| algorithms | 19 | 0 (1) | 19 (19) | 18 (18) | 14 (17) |
| **total principal** | **73** | **0 (4)** | **65 (70), 89%** | **63 (68), 86%** | **48 (67)** |
| held-out: surface | 15 | 0 (0) | 10 (12) | 10 (11) | 10 (13) |
| held-out: algorithmic | 14 | 0 (0) | 11 (11) | 10 (11) | 6 (11) |
| held-out: specification | 12 | 0 (0) | 8 (9) | 8 (8) | 6 (8) |
| held-out: TOON / memory | 12 | 0 (0) | 4 (5) | 4 (4) | 4 (9) |
| **total held-out** | **53** | **0 (0)** | **33 (37), 62%** | **32 (34), 60%** | **26 (41)** |

Datos adicionales de la model card: en 1.026 tareas frescas a int8, dos ejecuciones de esta receta fallan 134 y 141 primeros intentos frente a 188 y 163 de la primera release (unas 3,7 puntos menos de media); tras la correccion de cuatro tareas defectuosas, 132 y 139 frente a 185 y 161 sobre 1.022 tareas. En las 126 tareas de benchmark, esta version esta a la par de la primera release: 95 frente a 93 al primer intento y 102 frente a 106 tras reparacion, sin diferencias significativas. Una segunda semilla no publicada de la misma receta puntua 99 (109) a 16 bits. El hermano mayor de 35B MoE a 4 bits (20,9 GB) obtiene puntuaciones similares en las 126 tareas y genera unas 5,6 veces mas rapido.

## Requisitos de hardware

- VRAM estimada: unos 12 GB en int8 segun la model card; en bf16 se requiere aproximadamente el doble (no confirmado en la informacion disponible).
- El adaptador LoRA por si solo ocupa 1,6 GB, pero requiere cargar el modelo base de 12B para inferencia.
- Cabe en GPU de consumo con 12-16 GB de VRAM en int8; en bf16 se necesitan GPU de 24 GB o superiores.
- GPU recomendadas: no disponibles de forma explicita; por tamano, encaja en RTX 4090, A100 y H100 en bf16, y en GPUs de 12-16 GB en int8.
- Despliegue: version int8 publicada para Ollama (emkey1/Gemma-4-12B-Aether-int8); soporte de PEFT para cargar el adaptador sobre el modelo base. Otras opciones como vLLM, llama.cpp o TGI no se mencionan en la informacion disponible.
- Consumo de memoria observado: 29 GB en una pasada de evaluacion para esta version, frente a 21 GB de la primera release a 8 bits con la misma arquitectura.
- Latencia y throughput: no disponibles; la model card solo compara velocidad relativa con el hermano de 35B MoE (unas 5,6 veces mas rapido este ultimo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Aether-LoRA (este) | 12B | no disponible | 89% principal, 62% held-out (bf16, sin guia) | apache-2.0 | Hugging Face, int8 para Ollama |
| google/gemma-4-12B-it (base) | 12B | no disponible | 0% sin guia; 48/73 principal con guia 14K | no disponible en la informacion | Hugging Face |
| emkey1/Qwen3.6-35B-A3B-Aether | 35B (MoE, A3B) | no disponible | similar en 126 tareas; mejor en held-out a tamano completo; 5,6x mas rapido a 4 bits | no disponible en la informacion | Hugging Face |
| emkey1/Qwen3.8-27B-Aether | 27B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es un especialista de Aether: segun la model card, escribe Python mucho peor y probablemente peor codigo en otros lenguajes. Para tareas generales debe usarse el modelo base.
- Rendimiento limitado en la suite hard de "otros" (0 de 5 al primer intento) y en held-out de TOON/memory (4 de 12), lo que indica dificultades en tareas fuera de los patrones de entrenamiento.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion en APIs o construcciones de Aether no cubiertas por los pares de entrenamiento, especialmente por la novedad del lenguaje.
- Los datos de evaluacion tienen incertidumbre: una segunda semilla de la misma receta difiere en 15 de 126 tareas, y cuatro tareas del conjunto de 1.026 se identificaron como defectuosas; el resto (826) no se ha revisado.
- El conjunto de tareas frescas comparte autor y categorias con los pares de entrenamiento, lo que puede sobreestimar la ganancia; la model card reconoce que se desconoce si el beneficio proviene de apuntar a fallos o de cualquier par de este tipo.
- No se detallan sesgos conocidos, restricciones adicionales de licencia comercial (mas alla de apache-2.0) ni limitaciones de contexto en la informacion disponible.
- Consumo de memoria elevado en evaluacion (29 GB en una pasada) a considerar en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/emkey1/Gemma-4-12B-Aether-LoRA
- Version int8 para Ollama: https://huggingface.co/emkey1/Gemma-4-12B-Aether-int8
- Version fusionada: https://huggingface.co/emkey1/Gemma-4-12B-Aether
- Hermano mayor Qwen3.6-35B-A3B-Aether: https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
- Hermano Qwen3.8-27B-Aether: https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
