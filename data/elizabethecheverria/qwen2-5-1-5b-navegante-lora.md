# elizabethecheverria/qwen2.5-1.5b-navegante-lora

## Resumen

El modelo `qwen2.5-1.5b-navegante-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por elizabethecheverria para el modelo base Qwen/Qwen2.5-1.5B-Instruct. Se trata de un ajuste fino supervisado (SFT) orientado a una tarea muy especifica: el rol de Navegante dentro de un sistema multiagente que resuelve laberintos de 9x9. El adaptador no es un modelo autonomo, sino un complemento que debe cargarse sobre el modelo base mediante la libreria PEFT.

El problema que resuelve es acotado pero concreto: dado un prompt que describe el mapa del laberinto, la posicion actual, la meta y los vecinos disponibles con sus coordenadas y valores, el modelo debe responder en una unica linea con la jugada optima segun BFS (busqueda en anchura) y la coordenada copiada de la linea del vecino correspondiente. El formato de salida es estricto: `Meta hacia: D | Elijo: MOV | (f, c) | valor: 0 | adyacente: si`.

Es relevante en el contexto academico del curso Generative AI 580694 de la Universidad de Concepcion (UdeC), donde forma parte del Entregable 4 de un sistema multiagente junto a los roles de Critico y Arbitro, que siguen usando el modelo base sin ajustar. El adaptador tiene un tamano de repositorio de 0,1 GB, lo que refleja que solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-1.5B-Instruct (transformer decoder-only) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 1.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | es (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5 mil millones de parametros. La configuracion LoRA empleada es r=16, alpha=32, dropout=0.05, con modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizo con SFT (supervised fine-tuning), learning rate de 0.0002 con scheduler cosine y warmup de 0.05, una epoca, batch efectivo de 16 y 250 pasos totales. La loss se calculo unicamente sobre la respuesta, lo que es coherente con una tarea de generacion condicionada por prompt.

Los datos de entrenamiento consisten en 4000 pares generados a partir de 286 laberintos (semillas 100000+), con etiquetas producidas programaticamente mediante BFS, sin intervencion de otro modelo. Se verifico la separacion entre el conjunto de entrenamiento y los 20 laberintos de evaluacion. El entrenamiento se ejecuto en una Tesla T4 durante 117,1 minutos, y la loss de validacion descendio de 0.1188 a 0.0116. El script de regeneracion de datos esta disponible en el repositorio del proyecto (`src/datos_ft.py` en https://github.com/Cata-X/GenIA).

## Capacidades

- Generacion de la jugada optima en laberintos 9x9 segun BFS, en el rol de Navegante de un sistema multiagente.
- Produccion de una respuesta con formato estricto de una linea: `Meta hacia: D | Elijo: MOV | (f, c) | valor: 0 | adyacente: si`.
- Copia fiel de la coordenada del vecino elegido a partir de la linea correspondiente del prompt.
- Razonamiento de un solo paso sobre el estado del laberinto (posicion, meta, vecinos).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al espanol segun la model card.

## Casos de uso

- Sistema multiagente de resolucion de laberintos: el adaptador actua como Navegante dentro de una arquitectura donde el Critico y el Arbitro usan el modelo base, permitiendo especializar cada rol sin reentrenar el modelo completo.
- Evaluacion academica de ajuste fino con LoRA: sirve como caso de estudio reproducible para comparar SFT con etiquetas programaticas (BFS) frente a otras estrategias de entrenamiento.
- Generacion de datos sinteticos controlados: el pipeline de `src/datos_ft.py` puede reutilizarse para crear conjuntos de entrenamiento etiquetados por programa en tareas de planificacion sobre rejillas.
- Prototipado de agentes con roles especializados: al ser un adaptador ligero (0,1 GB), permite experimentar con la sustitucion de roles en un sistema multiagente sin asumir el coste de un modelo completo.
- Despliegue en hardware modesto: al combinarse con Qwen2.5-1.5B-Instruct, el conjunto cabe en GPUs de consumo, lo que facilita pruebas en entornos docentes o de investigacion con recursos limitados.
- Validacion de formato estricto en produccion: el modelo demuestra como un SFT con loss solo sobre la respuesta puede forzar una salida estructurada de una linea, util en pipelines que requieren parsing deterministico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador LoRA ocupa 0,1 GB y se suma al modelo base Qwen2.5-1.5B-Instruct.
- GPU de entrenamiento utilizada: Tesla T4 (117,1 minutos para 250 pasos).
- GPU recomendadas para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo base (1.5B) es plausible su ejecucion en GPUs de consumo, aunque no se confirma en la model card.
- Opciones de despliegue: la model card solo documenta el uso mediante `transformers` + `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-navegante-lora (este) | Adaptador LoRA sobre 1.5B | no disponible | Navegacion en laberintos 9x9 (rol Navegante) | Apache 2.0 | Hugging Face (20 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible en esta ficha | Generacion general, instrucciones | Apache 2.0 | Hugging Face |
| Alternativas de ajuste fino para tareas de planificacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este adaptador y otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en el rol de Navegante para laberintos 9x9; fuera de ese dominio su comportamiento no esta documentado.
- Requiere cargarse sobre la revision exacta del modelo base (`989aa7980e4cf806f80c7fef2b1adb7bc71aa306`) para garantizar compatibilidad.
- El formato de salida es estricto y cualquier desviacion puede romper el parsing aguas abajo; no se documenta tolerancia a variaciones.
- Los datos de entrenamiento son sinteticos y generados por BFS, por lo que el modelo puede fallar en laberintos con caracteristicas no representadas en las 286 instancias de entrenamiento.
- Riesgo de alucinacion en coordenadas o movimientos si el prompt no sigue el formato `navegante_v1.txt`.
- Capacidad multilingue limitada al espanol segun la model card; no se documenta soporte de otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos especificos, pero al ser un ajuste sobre un modelo general, puede heredar sesgos del modelo base.
- El numero de descargas (20) y likes (0) indica una adopcion muy limitada; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/elizabethecheverria/qwen2.5-1.5b-navegante-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto (script de datos): https://github.com/Cata-X/GenIA
