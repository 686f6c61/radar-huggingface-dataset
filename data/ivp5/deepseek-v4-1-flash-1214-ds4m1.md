# ivp5/DeepSeek-V4.1-Flash-1214-ds4m1

## Resumen

ivp5/DeepSeek-V4.1-Flash-1214-ds4m1 es una cuantizacion agresiva a 2 bits por peso de los 15.360 expertos del modelo MoE deepseek-ai/DeepSeek-V4.1-Flash-1214, empaquetada especificamente para ejecutarse en un unico Mac con chip M1 Max y 64 GB de memoria unificada. El pack lo publica el usuario ivp5 y solo es legible por su propio motor, ivp5/ds4-m1, derivado de antirez/ds4 sobre llama.cpp y GGML; ningun otro runtime interpreta estos ficheros.

El objetivo es doble: por un lado, demostrar que un modelo MoE de gran tamano puede servirse en hardware de consumo Apple Silicon mediante cuantizacion extrema de los expertos y paginacion desde SSD; por otro, ofrecer un agente de programacion local con 200.000 tokens de contexto que el autor reporta capaz de resolver 8 de 8 bugs reales descritos en una frase. El repo ocupa 263 GB, de los cuales 136,9 GB corresponden a los expertos a 2,02 bits por peso y 110,6 GB a dos tablas n-gram en 4 bits leidas fila a fila desde disco.

La relevancia actual es que combina tres tendencias: cuantizacion sub-3-bit de MoE, inferencia local en Apple Silicon con Metal, y despliegue de agentes de codigo sin GPU dedicada. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 15.360 expertos; incluye modelo draft para decodificacion especulativa y encoder de vision |
| Parametros totales | 485.268.480 segun metadatos del Hub (nota: el dato parece referirse a un subconjunto o estar mal reportado; el repo de 263 GB y los 15.360 expertos sugieren un modelo mucho mayor) |
| Parametros activos | no disponible |
| Longitud de contexto | 200.000 tokens (soporte declarado por el motor ds4-m1) |
| Tipos de cuantizacion | Expertos a 2,02 bits por peso (formato FIRwide); tablas n-gram a 4 bits; atencion, expertos compartidos y salida a 4 bits; core sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Formato propietario del motor ds4-m1 (FIRwide, .core, .bin); no es GGUF estandar pese al tag gguf |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 15.360 expertos. Esta ficha no contiene informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos no se han publicado en la informacion disponible.

La innovacion de este pack es la cuantizacion: los expertos se almacenan en ficheros FIRwide a 2,02 bits por peso, uno por capa, y se paginan desde SSD durante la inferencia, de modo que solo los expertos necesarios para cada token residen en memoria. Las dos tablas n-gram (engram_iq4nl.bin, 110,6 GB) se leen fila a fila desde disco. El core (cabecera, tokenizer, embeddings, router y normas) ocupa 2,5 GB; atencion, expertos compartidos y capa de salida van a 4 bits (5,0 GB). Se incluye un modelo draft (4,8 GB) para decodificacion especulativa, un directorio taught/ con correcciones aprendidas del modelo completo y factores de steering opcionales (/defused y /blackfrost, desactivados por defecto). El encoder de vision proviene de antirez/deepseek-v4.1-flash-gguf sin modificar.

## Capacidades

- Generacion de texto en modo agente de programacion (coding agent) y como servidor local.
- Razonamiento multi-paso y resolucion de bugs a partir de informes de una frase (8 de 8 reportados por el autor).
- Uso de herramientas y edicion de codigo en sesiones de agente, con contexto de 200.000 tokens.
- Vision: incluye encoder de imagen heredado del pack de antirez.
- Decodificacion especulativa mediante modelo draft incluido.
- Steering experimental (/defused, /blackfrost) para modificar el comportamiento, desactivado por defecto.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codigo local en un M1 Max de 64 GB: el motor ds4-agent arranca con `--ctx 200000` y resuelve tareas de edicion de codigo sin conexion ni GPU dedicada, aprovechando la paginacion de expertos desde SSD.
- Correccion de bugs en proyectos pequenos y medianos: el autor reporta 8 de 8 bugs reales corregidos en 1,5 a 15 minutos cada uno, lo que encaja en flujos de mantenimiento de repositorios personales.
- Servidor local de generacion de texto: el pack puede exponerse como servidor HTTP (opcion documentada en ds4-m1) para alimentar herramientas internas de desarrollo.
- Analisis de imagenes en local: el encoder de vision incluido permite describir o interpretar capturas y diagramas sin salir del equipo.
- Prototipado de agentes con contexto largo: 200.000 tokens permiten cargar repositorios completos o documentacion extensa en una sola sesion.
- Evaluacion de cuantizacion extrema: util para investigadores que quieran medir la degradacion de un MoE a 2 bits por peso comparando la distancia en nats por token frente al modelo completo (0,06 a 0,10 nats segun condiciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas propias de rendimiento y calidad:

| Metrica | Valor |
|---|---|
| Escritura en sesiones de agente (M1 Max 64 GB) | 32-33 tok/s |
| Lectura | 250-280 tok/s |
| Distancia al modelo completo, todos los expertos en memoria | 0,06 nats/token |
| Distancia al modelo completo, servido con memoria propia | 0,08 nats/token |
| Distancia al modelo completo, con otros programas grandes activos | 0,10 nats/token |
| Bugs reales corregidos de informe de una frase | 8 de 8 (1,5-15 min cada uno) |
| Bucles infinitos evitados | 9 de 10 registrados |

Comparacion en QuantMark (siete filas publicas, segun el autor): exlr8 0,011 (un cuarto mas de bits), FITQ2 0,013, exlr8-k2 0,023 (mismo tamano), version anterior de este pack 0,035.

## Requisitos de hardware

- VRAM/memoria unificada: disenado para 64 GB en un M1 Max; el repo completo ocupa 263 GB en disco y los expertos se paginan desde SSD.
- GPU: Apple Silicon con Metal; no hay soporte documentado para NVIDIA ni AMD.
- No cabe en GPUs de consumo NVIDIA (RTX 4090, etc.) porque el runtime es exclusivo de Apple Silicon.
- Despliegue: exclusivamente mediante el motor ivp5/ds4-m1 (`make deepseek-setup` y `ds4-agent --ctx 200000`); no es compatible con vLLM, llama.cpp estandar, Ollama ni TGI.
- Throughput reportado: 32-33 tok/s de escritura en sesiones de agente y 250-280 tok/s de lectura en M1 Max de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ivp5/DeepSeek-V4.1-Flash-1214-ds4m1 | MoE, 15.360 expertos (2,02 bits/peso) | 200.000 | MIT | Solo motor ds4-m1 en Apple Silicon |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | MoE completo | no disponible | MIT | Pesos completos en Hugging Face |
| antirez/deepseek-v4.1-flash-gguf | Cuantizacion GGUF del mismo base | no disponible | no disponible | llama.cpp y derivados |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | FP8 del mismo base | no disponible | MIT | Pesos FP8 en Hugging Face |

## Limitaciones y advertencias

- Solo lo lee el motor ivp5/ds4-m1; no es un GGUF estandar aunque lleve el tag gguf. Cualquier otro runtime fallara.
- La cuantizacion a 2,02 bits por peso introduce degradacion medible (0,06-0,10 nats/token frente al modelo completo) y el autor reconoce que otros packs rinden mejor en QuantMark cuando caben en memoria.
- Requiere 263 GB de disco y un Mac con 64 GB de memoria unificada; el rendimiento depende de la velocidad del SSD por la paginacion de expertos.
- El dato de parametros totales del Hub (485.268.480) es inconsistente con el tamano del repo y los 15.360 expertos; conviene verificarlo antes de citarlo.
- Los factores /blackfrost derivan de Blackfrost-AI/Ablagent (Apache 2.0) y de un modelo MIT; revisar BLACKFROST-LICENSE.txt si se usan.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible.
- Idiomas soportados no documentados; no asumir cobertura multilingue.
- El proyecto esta en evolucion activa (creado el 27-12-2026, actualizado el 30-12-2026) y algunos ficheros del repo son de versiones antiguas y no se descargan en la instalacion.

## Enlaces

- Hugging Face: https://huggingface.co/ivp5/DeepSeek-V4.1-Flash-1214-ds4m1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor ds4-m1: https://github.com/ivp5/ds4-m1
- Cambios del motor: https://github.com/ivp5/ds4-m1/blob/main/m1max/CHANGES.md
- Documentacion de /defused y /blackfrost: https://github.com/ivp5/ds4-m1/blob/main/m1max/README.md#defused-and-blackfrost
- Pack GGUF de antirez: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf
- Motor base antirez/ds4: https://github.com/antirez/ds4
- Blackfrost-AI/Ablagent: https://github.com/Blackfrost-AI/Ablagent
- Modelo DERISKED-FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
