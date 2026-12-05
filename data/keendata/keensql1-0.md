# Keendata/KeenSQL1.0

## Resumen

KeenSQL1.0 es un modelo de lenguaje de aproximadamente 9.000 millones de parametros especializado en Text-to-SQL para bases de datos SQLite, desarrollado por Keendata. Se construye a partir de Qwen3.5-9B mediante un ajuste fino supervisado (SFT) de parametros completos seguido de un entrenamiento con refuerzo (GRPO con penalizacion KL respecto a la referencia) sobre recompensas basadas en ejecucion. El modelo no es un generador de SQL de un solo tiro: esta disenado para operar dentro de un bucle de agente que inspecciona el esquema, lanza consultas de sondeo y finalmente emite una unica sentencia SQL.

La relevancia actual del modelo reside en su enfoque de protocolo de agente con herramientas: dado un enunciado en lenguaje natural, un esquema de base de datos y evidencia opcional, el modelo alterna llamadas a una herramienta `sqlite_query` (hasta 8 turnos) hasta producir la respuesta final. Este diseno lo alinea con el paradigma de agentes que razonan y actuan sobre entornos, en lugar de modelos que responden de memoria.

Arquitectonicamente hereda de Qwen3.5 una atencion hibrida lineal/completa con 32 capas, 4096 dimensiones ocultas, 16 cabezas de atencion y 4 cabezas KV, mRoPE parcial (0.25) y un vocabulario de 248.320 tokens. Su ventana de contexto alcanza 262.144 tokens. El checkpoint final corresponde al paso global 240 del entrenamiento por refuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hibrida (atencion lineal/completa), `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 9.409.813.744 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer hibrido con atencion lineal y atencion completa combinadas, 32 capas, 4096 dimensiones ocultas, 16 cabezas de atencion con 4 cabezas KV (head_dim 256) y mRoPE con fraccion parcial de 0.25. El vocabulario es de 248.320 tokens. Aunque el checkpoint conserva la torre de vision de la arquitectura multimodal de Qwen3.5, esta no se utiliza: el modelo es de texto en la practica.

El entrenamiento se realizo en dos fases. Primero, un SFT de parametros completos sobre Qwen3.5-9B que alcanzo el paso global 286. Despues, un ajuste fino por refuerzo de 240 pasos de optimizador con GRPO, usando 8 grupos de preguntas x 3 candidatos x 8 rollouts por paso, optimizador AdamW con learning rate 1e-6, warmup de 7 pasos y decaimiento coseno hasta 0.3x. La penalizacion KL respecto al modelo de referencia se controla con un objetivo de 0.03 nats/token y un coeficiente adaptativo en el rango [0.02, 0.5]. Las recompensas se basan en la ejecucion real de las consultas SQL generadas.

Una innovacion destacable es la modificacion de la plantilla de chat: el autor sustituye la plantilla estandar de Qwen3.5 por una variante de "cabecera plana" que no emite bloque de razonamiento (etiquetas think). El motivo es que la plantilla original marca el ultimo turno de usuario no-tool con un bloque think vacio y cerrado, lo que actua como senal de "turno final" que un rollout no puede reproducir. Cargar el modelo con la plantilla por defecto provoca un desajuste entre entrenamiento e inferencia y degrada la precision de forma sustancial.

## Capacidades

- Generacion de SQL para SQLite a partir de lenguaje natural, con soporte de evidencia opcional.
- Bucle de agente multi-turno: inspeccion de esquema, consultas de sondeo y emision de la respuesta final.
- Uso de herramientas (tool calling) mediante la herramienta `sqlite_query`, que acepta una unica sentencia SQL y devuelve filas o un error.
- Protocolo de agente estricto: maximo 8 llamadas a herramienta mas 1 respuesta final, 2048 tokens por turno y 2048 tokens por observacion.
- Razonamiento iterativo guiado por observaciones del entorno (resultado de las consultas ejecutadas).
- Autoconsistencia: el modelo genera diversidad suficiente para que el voto mayoritario sobre k muestras mejore la fiabilidad.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode); la torre de vision existe pero no se usa.

## Casos de uso

- Analitica de negocio sobre SQLite: un analista formula preguntas en lenguaje natural sobre una base de datos local y el modelo, operando en el bucle de agente, inspecciona el esquema y devuelve la consulta SQL ejecutable. Es adecuado porque su entrenamiento por recompensa de ejecucion penaliza consultas que no se ejecutan.
- Generacion de consultas en pipelines de datos: integrado como paso previo a la ejecucion, el modelo produce SQL validado contra el esquema real antes de lanzarlo en un job de ETL, reduciendo errores de sintaxis y de nombres de columnas.
- Asistentes de BI embebidos: en una aplicacion de business intelligence sobre SQLite, el modelo puede gestionar la traduccion pregunta-SQL de forma interactiva, usando las observaciones de consultas de sondeo para corregir supuestos sobre el esquema.
- Educacion y formacion en SQL: el modelo puede explicar y construir consultas paso a paso, mostrando el proceso de inspeccion del esquema y las consultas de sondeo, lo que resulta util en entornos de aprendizaje.
- Automatizacion de tareas de extraccion de datos: dado un esquema y una pregunta concreta, el agente ejecuta consultas de sondeo para verificar tipos y valores antes de emitir la consulta final, lo que mejora la robustez en bases de datos poco documentadas.
- Evaluacion de calidad de esquemas: el modelo puede usarse para detectar ambiguedades en el diseno de una base de datos SQLite, ya que sus consultas de sondeo revelan supuestos que fallan cuando el esquema es confuso.
- Prototipado rapido de interfaces de consulta: equipos que construyen un chatbot interno sobre una base de datos SQLite pueden desplegar el modelo con el protocolo de agente para obtener respuestas verificables por ejecucion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre BIRD dev (1.534 preguntas, autoconsistencia):

| Checkpoint | sc_ex (k=8) | pass@8 | tasa de protocolo con todos los intentos |
|---|---|---|---|
| Punto de partida SFT (paso 286) | 0.6851 | 0.7992 | 0.8801 |
| RFT paso 120 | 0.6930 | 0.7621 | 0.9720 |
| KeenSQL1.0 (RFT paso 240) | 0.7053 | 0.7901 | 0.8911 |

A mayores presupuestos de muestreo (paso 240): sc_ex@16 = 0.7112, sc_ex@32 = 0.7125, pass@32 = 0.8305.

Desglose por dificultad (BIRD dev, sc@8):

| Dificultad | Preguntas | SFT inicial | KeenSQL1.0 | Delta |
|---|---|---|---|---|
| simple | 925 | 0.7351 | 0.7514 | +1.63 |
| moderate | 464 | 0.6207 | 0.6466 | +2.59 |
| challenging | 145 | 0.5724 | 0.6000 | +2.76 |

Split interno retenido (323 preguntas, n=2, temperatura 0.7): precision de ejecucion ponderada de 0.6502 en el punto de partida SFT, 0.7167 en el pico (paso 120) y 0.6796 en el paso 240. El autor advierte que este split interno discrepa del conjunto completo BIRD dev y que sus oscilaciones entre pasos (aproximadamente mas o menos 1.5 puntos) estan dominadas por ruido de muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (9.4B parametros) se requieren aproximadamente 19-20 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 24 GB en adelante para contexto moderado.
- Cuantizacion: la model card no publica variantes cuantizadas; para reducir requisitos habria que generar versiones GGUF/AWQ por cuenta propia (no disponibles oficialmente).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para precision reducida o contexto corto. En consumer GPU de 24 GB puede caber en bfloat16 con contexto limitado, aunque el contexto maximo de 262.144 tokens excede con creces esa memoria.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeenSQL1.0 | ~9B | 262.144 | Text-to-SQL agente sobre SQLite, RL por ejecucion | apache-2.0 | Hugging Face, 181 descargas |
| Qwen3.5-9B (base) | ~9B | 262.144 | Modelo generalista multimodal | no disponible en la informacion | Hugging Face (referenciado como base) |
| Alternativas Text-to-SQL especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria con datos verificables de parametros, contexto y rendimiento, por lo que la comparativa se limita al modelo base y se indica "no disponible" para el resto.

## Limitaciones y advertencias

- Solo SQLite: entrenado y evaluado exclusivamente sobre bases de datos SQLite; otros dialectos no han sido probados.
- El esquema debe proporcionarse en el prompt: el modelo no se conecta a ninguna base de datos por si mismo.
- Requiere el bucle de agente: cargado como un modelo de chat plano, sin el protocolo de herramienta y el presupuesto de turnos, la calidad cae de forma acusada.
- Plantilla de chat obligatoria: debe usarse la plantilla propia del repositorio (cabecera plana, sin bloque think); la plantilla estandar de Qwen3.5 provoca un desajuste entre entrenamiento e inferencia y degrada la precision.
- Deriva en el entrenamiento tardio: a partir del paso 120 aproximadamente, la penalizacion KL alcanzo su punto de operacion, aumento la diversidad de salida y cayo el consenso de autoconsistencia. Para maxima estabilidad, el autor recomienda evaluar tambien el paso 120.
- La autoconsistencia exige k mayor o igual a 8 para compensar; con k=2 los resultados son considerablemente peores.
- pass@8 es ligeramente inferior al del punto de partida SFT (0.7901 frente a 0.7992): el refuerzo mejoro la fiabilidad por muestra bajo voto mayoritario, no el techo de capacidad.
- Validacion limitada: el split interno retenido es pequeno (323 preguntas) y de un conjunto estrecho de bases de datos, con ruido de muestreo de aproximadamente mas o menos 1.5 puntos.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion de esquema: al no conectarse a la base de datos, el modelo depende de la inspeccion via herramienta; fuera del bucle puede inventar tablas o columnas.
- Uso comercial: la licencia apache-2.0 lo permite, pero el autor no ofrece garantias sobre precision en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Keendata/KeenSQL1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark BIRD: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
