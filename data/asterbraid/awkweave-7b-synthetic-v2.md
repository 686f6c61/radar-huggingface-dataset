# asterbraid/awkweave-7b-synthetic-v2

## Resumen

Awkweave 7B Synthetic v2 es un ajuste fino por LoRA del modelo Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario asterbraid, orientado a una tarea muy concreta: traducir una peticion en ingles de procesamiento de texto, junto con una muestra representativa de la entrada, en un programa `awk` ejecutable. El modelo esta disenado para inferencia local y offline, sin necesidad de clave de API, y su contrato de salida exige un unico programa `awk` sin el ejecutable `awk`, sin nombre de fichero, sin Markdown y sin explicaciones.

La relevancia de esta ficha radica en que el autor publica una evaluacion rigurosa basada en ejecucion real: la prediccion se considera valida si `awk` la ejecuta sobre la entrada primaria y correcta si la salida coincide exactamente en dos entradas. Sobre el conjunto de test sintetico de 3000 filas, el modelo alcanza un 100 % de validez y correccion, frente al 0 % del modelo base bajo ese contrato estricto. En conjuntos fuera de distribucion (frozen y confirmation), el rendimiento es notablemente mejor que el de la version anterior, con 35/37 y 20/20 filas correctas respectivamente en formato Transformers.

El modelo tiene 7.615.616.512 parametros, una ventana de contexto de 32 768 tokens heredada de la familia Qwen2.5, licencia Apache 2.0 y pesos disponibles en safetensors y GGUF (Q4_K_M y Q8_0). Su ambito es estrictamente en ingles y su tarea es acotada a `awk`, por lo que no debe confundirse con un modelo de codigo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino por LoRA fusionado sobre Qwen/Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen2.5; no se especifica en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos Transformers en safetensors (precision no especificada) |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.6 mil millones de parametros con atencion causal estandar y ventana de contexto de 32 768 tokens. Sobre esa base se aplica un ajuste fino por LoRA que posteriormente se fusiona en los pesos ordinarios de Transformers, de modo que la inferencia se realiza con la libreria `transformers` sin adaptadores adicionales. El entrenamiento se apoyo en dos conjuntos de datos publicados por el autor: `asterbraid/awkweave-data` (39 familias gramaticales generadas sinteticamente) y `asterbraid/awkweave-realistic-data`, una expansion realista de 8 140 filas repartidas en 37 familias generales de `awk` que cubre tareas de red, inventario, syslog, agrupacion, sensores y formateo.

La innovacion principal no esta en la arquitectura, sino en la metodologia de evaluacion y en el contrato de salida. Todas las puntuaciones se obtienen con decodificacion greedy y una generacion por fila; se considera valida una prediccion si `awk` la ejecuta sobre la entrada primaria, y correcta si la salida coincide exactamente en dos entradas distintas. Solo se eliminan los tokens especiales finales; el Markdown nunca se repara. El modelo base falla el 100 % de las filas bajo este contrato porque envuelve las predicciones en bloques Markdown y suele emitir un comando de shell. Ademas, el paquete incluye un guardia de seguridad para la ejecucion con `--run` que permite solo procesamiento por stdin/stdout y rechaza operaciones de fichero, entorno, subproceso, tuberia y redireccion.

## Capacidades

- Traduccion de peticiones en ingles de procesamiento de texto a programas `awk` ejecutables, a partir de una descripcion y una muestra de entrada representativa.
- Cumplimiento estricto del contrato de salida: un unico programa `awk` sin ejecutable, sin nombre de fichero, sin Markdown y sin explicacion.
- Generacion verificada por ejecucion: el autor reporta validacion mediante ejecucion real de `awk` sobre entradas primaria y secundaria.
- Procesamiento de tareas de `awk` de dominio general: sumas acumuladas, seleccion de columnas, agregacion, formateo, analisis de syslog, inventario, sensores y flujos de red.
- Soporte de conversacion mediante plantilla de chat de Qwen (`apply_chat_template` con `add_generation_prompt`).
- Capacidades de generacion de codigo y razonamiento heredadas del modelo base, aunque el ajuste las especializa en la sintaxis de `awk`.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Extraccion de campos en pipelines de datos locales: el modelo genera un programa `awk` a partir de una descripcion y una muestra de entrada, y ese programa se ejecuta con el guardia de seguridad incluido para procesar ficheros de texto sin salir de la maquina.
- Limpieza y reformateo de logs de sistema: tareas de syslog, inventario y sensores incluidas en las 37 familias de la expansion realista permiten generar filtros `awk` para normalizar lineas antes de ingerirlas en un sistema de observabilidad.
- Automatizacion de scripts en entornos sin red: al ser un modelo local sin clave de API, puede integrarse en estaciones aisladas o entornos air-gapped donde no se permite enviar datos a servicios externos.
- Generacion asistida de comandos en herramientas CLI: el paquete incluye un CLI (`awkweave`) que lee la entrada estandar y ejecuta el programa generado, util para terminales interactivas o scripts de shell.
- Evaluacion y banco de pruebas de modelos de codigo: la metodologia de ejecucion verificada (validez sobre entrada primaria y correccion exacta en dos entradas) sirve como referencia para disenar evaluaciones propias de generacion de codigo ejecutable.
- Despliegue cuantizado en portatiles y equipos de desarrollo: las builds GGUF Q4_K_M y Q8_0 permiten ejecutar el modelo con llama.cpp u Ollama en hardware de consumo para tareas de transformacion de texto puntuales.
- Prototipado de traduccion texto-a-programa: util para investigar ajuste fino por LoRA en dominios muy acotados con conjuntos sinteticos y validacion por ejecucion.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a una metrica propia basada en ejecucion de `awk`. Todas las puntuaciones son greedy y con una generacion por fila.

| Modelo | Test valido | Test correcto | Dev valido | Dev correcto | Frozen valido | Frozen correcto |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder base | 0,0 % (0/3000) | 0,0 % (0/3000) | 0,0 % (0/33) | 0,0 % (0/33) | 0,0 % (0/37) | 0,0 % (0/37) |
| Awkweave stage 1 | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 78,8 % (26/33) | 15,2 % (5/33) | 83,8 % (31/37) | 18,9 % (7/37) |
| Awkweave 7B Synthetic v2 | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 97,0 % (32/33) | 78,8 % (26/33) | 94,6 % (35/37) | 29,7 % (11/37) |

Resultados de generalizacion en los conjuntos frozen y confirmation de `asterbraid/awkweave-realistic-data`, excluidos del entrenamiento y de la seleccion de checkpoint:

| Modelo | Frozen valido | Frozen correcto | Confirmation valido | Confirmation correcto | Dev correcto | Synthetic correcto |
|---|---:|---:|---:|---:|---:|---:|
| Awkweave 7B, Transformers | 35/37 | 14/37 | 18/20 | 9/20 | 32/33 | 3000/3000 |
| Awkweave 7B, Q4_K_M | 36/37 | 16/37 | 18/20 | 9/20 | 32/33 | 3000/3000 |
| Awkweave 7B Synthetic v2, Transformers | 37/37 | 35/37 | 20/20 | 20/20 | 32/33 | 3000/3000 |
| Awkweave 7B Synthetic v2, Q4_K_M | 37/37 | 36/37 | 20/20 | 17/20 | 30/33 | 3000/3000 |

Advertencias metodologicas publicadas por el autor: el conjunto de test contiene 3000 filas generadas gramaticalmente de 39 familias originales y mide solo comportamiento en distribucion, pues los textos de entrada son disjuntos pero los pares peticion/programa pueden repetirse. El conjunto dev contiene 33 tareas escritas a mano que se usaron para guiar la expansion realista, por lo que es datos de desarrollo y no un test intacto. El conjunto frozen contiene 37 tareas de red, inventario, syslog, grupos, sensores y formateo, excluidas de todo entrenamiento y ajuste. Existe tambien un conjunto confirmation de 20 filas. Las predicciones y resumenes completos estan en `evaluation/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de 16 bits: alrededor de 15 GB solo para pesos, mas la cache KV, por lo que se recomienda un minimo de 18-24 GB para uso comodo con contexto largo.
- VRAM estimada con cuantizacion Q8_0: aproximadamente 8-9 GB, adecuada para GPUs de 12 GB o superiores.
- VRAM estimada con cuantizacion Q4_K_M: aproximadamente 4,5-5,5 GB, con margen para la cache KV; cabe en GPUs de consumo de 8 GB.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para la version Transformers a precision completa; RTX 3090, RTX 4070 Ti o superiores para Q8_0; RTX 3060 12 GB, RTX 4060 Ti 16 GB o Apple Silicon con 8-16 GB de memoria unificada para Q4_K_M.
- Opciones de despliegue: `transformers` con la API de alto nivel (`awkweave.model.generate_program`) o de bajo nivel (`AutoModelForCausalLM`), llama.cpp (`llama-server -m awkweave-7b-synthetic-v2.Q4_K_M.gguf --host 127.0.0.1 --port 80`), Ollama (`ollama create awkweave-7b-synthetic-v2 -f Modelfile`) y text-generation-inference (la model card incluye la etiqueta `text-generation-inference`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor fija `max_new_tokens=192` en el ejemplo de generacion, lo que sugiere programas cortos y latencias bajas en hardware moderno, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea `awk` (frozen correcto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Awkweave 7B Synthetic v2 (Transformers) | 7,6 B | 32 768 | 35/37 | Apache 2.0 | Hugging Face, pesos safetensors y GGUF |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | 32 768 | 0/37 bajo el contrato estricto | Apache 2.0 | Hugging Face |
| Awkweave 7B (version anterior, Transformers) | 7,6 B | 32 768 | 14/37 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables especializados en traduccion texto-a-`awk` en la informacion proporcionada, por lo que la comparativa se limita a las versiones documentadas por el propio autor. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Limitaciones y advertencias

- Ambito muy restringido: el modelo solo genera programas `awk`; no debe utilizarse como modelo de codigo generalista ni para otros lenguajes.
- Idioma unico: la model card declara solo ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion en sintaxis `awk`: aunque el modelo acierta el 100 % en el conjunto sintetico en distribucion, la correccion exacta en datos fuera de distribucion baja al 29,7 % en el conjunto frozen (11/37 en la tabla principal) y al 35/37 en la version con la expansion realista; es decir, la generalizacion a tareas nuevas no es perfecta.
- Diferencia de contrato: el modelo base obtiene 0 % porque envuelve las salidas en Markdown; si el consumidor espera otro formato de salida, debera adaptar el prompt o reparar la salida.
- Dependencia de un interprete `awk` externo: el CLI requiere Python 3.10+ y un ejecutable `awk`; el guardia de seguridad solo permite stdin/stdout y rechaza ficheros, entorno, subprocesos, tuberias y redirecciones, lo que limita los programas que se pueden ejecutar automaticamente.
- Riesgos de ejecucion de codigo generado: incluso con el guardia, ejecutar programas generados por un modelo en produccion exige sandboxing adicional y revision humana; el modelo no garantiza que el programa sea seguro ni eficiente.
- Caveats en la evaluacion: el conjunto de test sintetico mide solo comportamiento en distribucion (los pares peticion/programa pueden repetirse) y el conjunto dev no es un test intacto; las cifras de 100 % no deben interpretarse como generalizacion real.
- Repositorio reciente y de baja adopcion: 0 descargas y 0 likes en el momento de la consulta, con un unico autor; no hay evidencia comunitaria de uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y el contenido de los conjuntos de datos derivados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/asterbraid/awkweave-7b-synthetic-v2
- Conjunto de datos principal: https://huggingface.co/datasets/asterbraid/awkweave-data
- Conjunto de datos realista: https://huggingface.co/datasets/asterbraid/awkweave-realistic-data
- Demo interactiva: https://huggingface.co/spaces/asterbraid/awkweave-7b-synthetic-v2-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Documentacion de Ollama incluida en el repositorio: fichero `OLLAMA.md` y `Modelfile` en el repositorio del modelo
- Evaluacion completa: carpeta `evaluation/` en el repositorio del modelo (predicciones y resumenes detallados)
