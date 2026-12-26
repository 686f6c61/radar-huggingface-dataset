# larql/openai-gpt

## Resumen

`larql/openai-gpt` es un contenedor VINDEX3 publicado por `larql` que empaqueta los pesos originales en F32 del modelo GPT-1 de OpenAI (`openai-community/openai-gpt`, 117M de parametros, 2018) junto con la estructura del modelo como un grafo ejecutable e inspeccionable. No es un modelo nuevo ni un fine-tuning: los pesos se incluyen sin modificar y se anaden metadatos estructurales para que la herramienta LARQL pueda ejecutarlos y analizarlos.

El contenedor esta pensado para el runtime LARQL, una herramienta de inspeccion y ejecucion de modelos que permite generar texto y realizar capturas e intervenciones con su lenguaje de consulta LQL. La relevancia practica es acotada: sirve para estudiar o reproducir el comportamiento de GPT-1 (por ejemplo, su normalizacion del residual stream tras cada bloque de atencion y FFN, sin norma final) en un entorno instrumentado, no como modelo de produccion.

El modelo es de tipo base: completa texto y no dispone de plantilla de chat. El repositorio ocupa unos 0,5 GB, se publico el 23 de diciembre de 2026 y no registra descargas ni likes. Requiere LARQL v0.7.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-1); sin norma final, normalizacion del residual stream tras cada bloque de atencion y FFN |
| Parametros totales | 117M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se indica en la informacion disponible) |
| Tipos de cuantizacion | Pesos en F32 sin modificar; ejecucion opcional en Metal redondeando a F16; exportacion a GGUF no soportada |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor VINDEX3 (pesos F32 originales + grafo ejecutable) |
| Libreria | larql |
| Modelo base | `openai-community/openai-gpt@1e0d4f3028acbffb47fe933cea64619c5ec1a002` |
| Version minima de runtime | LARQL v0.7.0 |

## Arquitectura y entrenamiento

El contenedor envuelve GPT-1, un transformer decoder-only de 117M de parametros. La particularidad arquitectonica documentada es que GPT-1 normaliza el residual stream por si mismo despues de cada escritura de atencion y de la FFN, y carece de norma final; LARQL ejecuta ese bloque tal y como esta declarado, no con la variante de GPT-2. La ejecucion se realiza como un grafo ejecutable e inspeccionable, lo que permite consultar y modificar activaciones mediante LQL.

No se incluye en la informacion disponible detalle sobre datos de entrenamiento, numero de tokens, composicion del corpus, proceso de ajuste (RLHF, DPO u otro) ni innovaciones de entrenamiento. Tampoco se documenta el mecanismo de precision empleado en la prueba de exactitud (`hf-f64-accuracy/2`), que el contenedor supera en CPU segun se indica en `PROVENANCE.md`.

## Capacidades

- Generacion de texto autorregresiva y completado de secuencias (modelo base, sin plantilla de chat).
- Captura e intervencion de activaciones mediante LQL (lenguaje de consulta de LARQL).
- Inspeccion de la estructura interna del modelo a traves del grafo ejecutable.
- Ejecucion en CPU; desde LARQL v0.8.0 es posible ejecutarlo en GPU de Apple con `larql run --metal`.
- Carga por nombre corto con `larql pull openai-gpt` a partir de LARQL v0.8.0.
- No soportado: exportacion a GGUF y `INSERT` de compose, que se rechazan con un motivo explicito.
- No consta soporte de tool calling, razonamiento multi-paso, agentes, vision, audio ni modo "thinking". No hay informacion sobre capacidades multilingues.

## Casos de uso

- Analisis mecanistico de un transformer de 117M: inspeccionar activaciones en cada bloque con LQL para estudiar como se propaga la informacion en modelos pequenos y bien comprendidos.
- Educacion y formacion en IA: ejecutar un GPT-1 real en CPU y visualizar su grafo para explicar atencion, FFN y normalizacion del residual stream sin depender de hardware especializado.
- Reproducibilidad de experimentos historicos: comparar el comportamiento de GPT-1 con la implementacion de GPT-2 y verificar diferencias de normalizacion en igualdad de condiciones.
- Intervenciones controladas: usar las capturas y modificaciones de LQL para experimentos de edicion de activaciones o analisis de sesgo interno, al estar el grafo expuesto de forma ejecutable.
- Validacion de entornos LARQL: el contenedor supera la prueba `hf-f64-accuracy/2` en CPU, por lo que resulta util como caso de referencia al integrar o actualizar el runtime.
- Prototipado de herramientas de interpretabilidad: dado que los pesos son F32 sin modificar y la estructura esta declarada de forma explicita, se puede usar como banco de pruebas para nuevas consultas LQL o visualizadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de precision documentada es la referencia a la prueba de conformidad del registro de LARQL, `hf-f64-accuracy/2`, superada en CPU. En ejecucion con Metal se indica que el redondeo a F16 produce un error maximo de log-probabilidad de 1,4e-2 hasta 300 tokens, frente a 1,3e-5 en CPU, y que el token mas probable difiere en 1 de 300 posiciones.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa aproximadamente 0,5 GB con pesos F32, por lo que cabe holgadamente en cualquier GPU de consumo (cifra orientativa, no publicada por el autor).
- Ejecucion en CPU documentada: LARQL v0.7.0 o superior ejecuta generacion de texto y operaciones LQL en CPU.
- GPU de Apple: soportada con `larql run --metal` desde LARQL v0.8.0, con precision reducida a F16.
- No se documentan GPU NVIDIA recomendadas ni requisitos de memoria especificos.
- Despliegue: la via documentada es LARQL (`larql run hf://larql/openai-gpt "..."` y `larql pull openai-gpt`). La exportacion a GGUF esta explicitamente no soportada, por lo que llama.cpp u Ollama no estan cubiertos por el contenedor. No consta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Nota |
|---|---|---|---|---|---|
| `larql/openai-gpt` | 117M | no disponible | VINDEX3 / LARQL (CPU, Metal) | MIT | Contenedor con grafo ejecutable e inspeccionable |
| `openai-community/openai-gpt` | 117M | no disponible | Pesos PyTorch / Transformers | MIT | Modelo base original, sin grafo ni LQL |
| GPT-2 (familia) | 124M en adelante | 1024 en versiones posteriores | Pesos PyTorch / Transformers, GGUF | MIT | Arquitectura distinta (con norma final); no es equivalente funcionalmente |

No se dispone de comparativas de rendimiento publicadas para este contenedor frente a esas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser GPT-1 un modelo base de 2018, es razonable esperar sesgos en la generacion, pero no hay documentacion al respecto.
- Riesgo de alucinacion: un modelo base de 117M sin ajuste de instrucciones no esta orientado a respuestas factuales fiables; no debe usarse para preguntas y respuestas sin verificacion.
- Es un modelo base sin plantilla de chat: no responde a instrucciones formateadas como conversacion.
- Precedencia de runtime: requiere LARQL v0.7.0 o superior; versiones previas no pueden ejecutar el contenedor. El nombre corto y la ejecucion en Metal requieren v0.8.0 o superior.
- Funciones no disponibles: exportacion a GGUF y `INSERT` de compose no estan soportadas y se rechazan con un motivo.
- Precision: en Metal se redondea a F16, con error de log-probabilidad maximo de 1,4e-2 hasta 300 tokens y divergencia de token top en 1 de 300 posiciones.
- Licencia MIT: permite uso comercial, pero se recomienda conservar los textos de licencia del modelo base y del contenedor.
- Sin datos publicados de benchmarks, idiomas soportados, contexto ni latencia; cualquier evaluacion en produccion debe medirse directamente.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/larql/openai-gpt
- Modelo base: https://huggingface.co/openai-community/openai-gpt
- VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Proceso de verificacion y digests: https://huggingface.co/larql/openai-gpt/blob/main/PROVENANCE.md
- Licencia: https://huggingface.co/larql/openai-gpt/blob/main/LICENSE
