# Aureliolo/SQLinguist-4B

## Resumen

SQLinguist-4B es un ajuste fino de Qwen/Qwen3.5-4B orientado a la generacion de consultas SQLite a partir de un esquema de base de datos y una pregunta formulada en lenguaje natural en diez idiomas. Lo desarrolla el autor Aureliolo y se publica bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la libreria transformers.

El modelo resuelve el problema del text-to-SQL multilingue: dado un esquema relacional y una pregunta en ingles, aleman, frances, japones, chino, espanol, vietnamita, portugues, italiano o hindi, devuelve la consulta SQL correspondiente. Frente al modelo base, el ajuste mejora la precision de ejecucion en 7,1 puntos porcentuales de media en los idiomas verificados por humanos, con intervalos de confianza del 95 % que excluyen el cero en todos ellos.

Es relevante porque demuestra que un modelo de aproximadamente 4B parametros puede alcanzar precisiones de ejecucion superiores al 80 % en ingles y aleman, y cerca del 80 % en espanol, con un coste de inferencia bajo (el autor reporta evaluacion en una GPU Kaggle T4 en FP16). El repositorio ocupa 18,7 GB, lo que sugiere la presencia de multiples precisiones o artefactos adicionales ademas de los pesos principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | Aproximadamente 4B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor evalua en FP16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | en, de, fr, ja, zh, es, vi, pt, it, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta para la tarea de text-to-SQL sobre SQLite. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion) ni el volumen total de tokens de entrenamiento. Tampoco se especifica si el ajuste empleo RLHF, DPO u otra tecnica de alineacion; la informacion disponible solo indica que se trata de un fine-tuning supervisado sobre el modelo base.

El conjunto de datos de ajuste es Aureliolo/sqlinguist-spider-multilingual, derivado de Spider y de sus variantes multilingues (incluido el conjunto dreamerdeo/multispider con configuracion with_English_value). El autor reporta que la evaluacion se realiza con decodificacion greedy por lotes en FP16, con el modo de razonamiento desactivado (thinking off), sobre una GPU Kaggle T4. La respuesta se extrae como el ultimo bloque SQL delimitado por vallas de codigo, cortado en su primera sentencia. El script de evaluacion (execacc.py) sigue la comprobacion de ejecucion de test-suite-sql-eval de Spider.

## Capacidades

- Generacion de consultas SQLite a partir de esquemas relacionales y preguntas en lenguaje natural.
- Soporte multilingue en diez idiomas: ingles, aleman, frances, japones, chino, espanol, vietnamita, portugues, italiano e hindi (devanagari).
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Capacidad de vision declarada por la etiqueta image-text-to-text del modelo base, aunque la model card no documenta casos de uso de vision para este ajuste.
- Razonamiento en modo thinking disponible en el modelo base; el autor lo desactiva durante la evaluacion.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistentes de analitica de negocio: un usuario formula en espanol una pregunta sobre ventas por region y el modelo genera la consulta SQLite contra el esquema de la base de datos, con una precision de ejecucion del 79,9 % en espanol segun las pruebas del autor.
- Interfaces de consulta en aplicaciones multilingues: el modelo cubre diez idiomas con precisiones entre el 69,9 % (vietnamita) y el 81,4 % (ingles), lo que permite ofrecer una unica capa de generacion de SQL para usuarios de distintos idiomas sin modelos separados por lengua.
- Generacion de consultas en herramientas de BI embebidas: con aproximadamente 4B parametros y evaluacion en una T4 en FP16, el modelo es viable en entornos con GPU de gama media para generar SQL bajo demanda en paneles de analitica.
- Educacion y formacion en SQL: el modelo puede traducir preguntas naturales a consultas SQLite para que estudiantes comparen su propia solucion con una generada automaticamente, aprovechando el soporte de espanol, portugues, frances e italiano.
- Prototipado de pipelines de datos: en tareas de exploracion de bases de datos SQLite, el modelo genera consultas iniciales a partir de descripciones del esquema, reduciendo el tiempo de escritura manual de consultas de filtrado y agregacion.
- Integracion en asistentes de desarrollo: el modelo puede recibir un esquema DDL y una pregunta en ingles o en otro de los diez idiomas y devolver una consulta ejecutable, util en entornos de pruebas con SQLite donde no se dispone de un motor de base de datos completo.
- Evaluacion comparativa de modelos text-to-SQL: el autor publica el script de evaluacion (execacc.py) y las tablas de resultados por idioma, lo que permite reproducir la medicion de precision de ejecucion en nuevos conjuntos de datos.

## Benchmarks y rendimiento

Los resultados declarados por el autor corresponden a precision de ejecucion (execution accuracy, EX) en el split dev de Spider multilingue, con decodificacion greedy en FP16 y thinking desactivado. La metrica mide la proporcion de preguntas en las que la consulta generada devuelve las mismas filas que la consulta gold de Spider sobre la base de datos original. No es test-suite accuracy.

Idiomas verificados por humanos:

| Idioma | Preguntas | Qwen3.5-4B | SQLinguist-4B | Cambio (puntos) | Intervalo 95 % |
|---|---|---|---|---|---|
| Todos los idiomas verificados | 8272 | 69,6 % (5761) | 76,8 % (6351) | +7,1 | [+5,4; +8,8] |
| Ingles (en) | 1034 | 76,2 % (788) | 81,4 % (842) | +5,2 | [+2,6; +7,7] |
| Aleman (de) | 1034 | 74,5 % (770) | 80,4 % (831) | +5,9 | [+3,5; +8,5] |
| Frances (fr) | 1034 | 73,2 % (757) | 78,6 % (813) | +5,4 | [+2,9; +7,9] |
| Japones (ja) | 1034 | 63,5 % (657) | 71,8 % (742) | +8,2 | [+5,5; +10,8] |
| Chino (zh) | 1034 | 68,7 % (710) | 75,8 % (784) | +7,2 | [+4,5; +9,9] |
| Espanol (es) | 1034 | 71,3 % (737) | 79,9 % (826) | +8,6 | [+6,3; +11,1] |
| Vietnamita (vi) | 1034 | 63,2 % (653) | 69,9 % (723) | +6,8 | [+4,2; +9,4] |
| Portugues (pt) | 1034 | 66,6 % (689) | 76,4 % (790) | +9,8 | [+7,1; +12,5] |

Idiomas traducidos automaticamente (no verificados por humanos):

| Idioma | Preguntas | Qwen3.5-4B | SQLinguist-4B | Cambio (puntos) | Intervalo 95 % |
|---|---|---|---|---|---|
| Italiano (it) | 1034 | 72,1 % (746) | 78,3 % (810) | +6,2 | [+3,6; +8,6] |
| Hindi (hi) | 1034 | 70,0 % (724) | 77,2 % (798) | +7,2 | [+4,5; +9,9] |

Notas del autor: los intervalos se obtienen por bootstrap emparejado y no estan ajustados por comparar diez idiomas. Con el texto de sistema en su propio turno, el modelo base varia como maximo 1,6 puntos en cualquier idioma y en ninguno de forma significativa. El autor desglosa tambien cuantas preguntas acierta solo cada modelo (por ejemplo, en portugues 51 solo el base frente a 152 solo el ajustado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de aproximadamente 4B parametros en FP16, la estimacion habitual ronda los 8-10 GB de VRAM, pero el autor no publica cifras de VRAM.
- GPU recomendadas: el autor evalua en una GPU Kaggle T4 en FP16, lo que indica que el modelo cabe en una GPU de 16 GB de VRAM en esa precision.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 16 GB o mas en FP16 (por ejemplo, RTX 4080, RTX 4090, RTX 5080); no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion se realizo con decodificacion greedy por lotes en FP16 sobre T4, pero no se publican tiempos por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en Spider (EX) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SQLinguist-4B | Aproximadamente 4B | No disponible | 81,4 % en (en), 79,9 % en (es), 76,8 % agregado | Apache 2.0 | Hugging Face, transformers |
| Qwen/Qwen3.5-4B (modelo base) | Aproximadamente 4B | No disponible | 76,2 % en (en), 71,3 % en (es), 69,6 % agregado | No disponible en la informacion | Hugging Face, transformers |
| Otros modelos text-to-SQL de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa documentada es frente al modelo base Qwen/Qwen3.5-4B, con ganancias de 5,2 a 9,8 puntos segun el idioma. No se han encontrado en la informacion proporcionada resultados de otros modelos text-to-SQL comparables en los mismos conjuntos multilingues.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card. Al estar ajustado sobre Spider y sus traducciones, el rendimiento puede degradarse fuera de dominios de esquemas similares.
- Riesgo de alucinacion: el modelo puede generar consultas SQL sintacticamente validas pero incorrectas respecto al esquema o a la pregunta; las precisiones de ejecucion reportadas (69,9 %-81,4 %) implican que entre un 18,6 % y un 30,1 % de las consultas no devuelven las filas esperadas segun el idioma.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada. Los idiomas con menor precision son vietnamita (69,9 %) y japones (71,8 %). El italiano y el hindi se evaluaron sobre conjuntos traducidos automaticamente y no verificados por humanos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B puede tener condiciones adicionales que no se detallan en la informacion disponible; conviene revisar la licencia del modelo base antes de desplegar en produccion.
- Caveats para produccion: las metricas son de execution accuracy sobre Spider dev, no de test-suite accuracy; los intervalos de confianza no estan ajustados por comparaciones multiples. El autor desactiva el modo thinking durante la evaluacion, por lo que el rendimiento con thinking activado no esta caracterizado. No se documentan cuantizaciones publicadas ni soporte de tool calling, lo que limita su integracion directa en pipelines de agentes.
- El recuento de parametros no esta verificado y el tamano del repositorio (18,7 GB) es mucho mayor que el de un unico conjunto de pesos de 4B en FP16, lo que sugiere artefactos adicionales no descritos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aureliolo/SQLinguist-4B
- Repositorio de codigo: https://github.com/Aureliolo/sqlinguist
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Aureliolo/sqlinguist-demo
- Conjunto de datos de ajuste: https://huggingface.co/datasets/Aureliolo/sqlinguist-spider-multilingual
- Script de evaluacion (execacc.py): https://github.com/Aureliolo/sqlinguist/blob/main/src/sqlpilot/execacc.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Articulo referenciado (arxiv:2503.02240): https://arxiv.org/abs/2503.02240
- Conjunto multilingue Spider (dreamerdeo/multispider): https://huggingface.co/datasets/dreamerdeo/multispider
- Conjunto Spider en portugues (Marchanjo/spider-pt): https://huggingface.co/datasets/Marchanjo/spider-pt
