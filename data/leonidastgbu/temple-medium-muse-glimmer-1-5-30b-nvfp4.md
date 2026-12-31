# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Temple-Medium-Muse-Glimmer-1.5-30B-NVFP4 es la variante cuantizada en NVFP4 (4 bits con escala de bloque) del modelo Temple-Medium-Muse-Glimmer-1.5-30B-Complete en su revision v4, publicada por el usuario LeonidasTGBU dentro de la familia Temple Models. Se trata de un ajuste fino de tipo "soup" con fusion de LoRA en FP32 a escala alpha=0.40 sobre un checkpoint previo (v3), entrenado con SFT enmascarado solo en respuestas y anclaje KL, y validado con un banco de cinco benchmarks mediante `lm_eval` sobre vLLM con tensor parallelism 2 en dos RTX 3090.

El problema que resuelve es doble: por un lado aplica un ajuste fino de razonamiento supervisado que, segun las mediciones del autor, eleva GPQA-Diamond de 45,45 % a 50,51 % manteniendo HumanEval en 89,63 %; por otro lado reduce el peso completo BF16 de 59,55 GB a 23,38 GB en NVFP4 (coseno de pesos 0,9955 sobre 416 capas lineales verificadas), con una variante adicional SuperTern-v3.5 de 15,91 GB que cabe en una RTX 3090 de 24 GB. Incluye ademas componentes de servicio y decodificacion especulativa (un drafter `dflash_drafter.pt` y un sidecar de cuantizacion de KV/head), y una compuerta Engram v2 reubicada en la capa 2 para corregir una regresion mid-loop de la version anterior.

La relevancia inmediata es practica: el repositorio expone una version cuantizada lista para servir con vLLM en hardware de consumo alto o profesional de gama media, con licencia Apache 2.0 y trazabilidad completa mediante ficheros de "recibo" JSON con las metricas de cada palanca de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (familia propietaria Muse-Glimmer 1.5; componentes Engram v2, WS-Loop-K3 y capas lineales cuantificadas; tipo base no confirmado) |
| Parametros totales | No disponible (el nombre indica 30B, sin verificar por el autor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (formato NVFP4A16, 4 bits con bloque de escala); variantes adicionales BF16 completo y SuperTern-v3.5 (`vq4d_256`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 110,5 GB; variante NVFP4 de 23,38 GB) |

Datos adicionales del repositorio: 72 descargas, 0 likes, creado el 2026-12-26 y actualizado el 2026-12-31. Etiquetado como 8-bit en los tags de Hugging Face pese a describirse como NVFP4. Pipeline no disponible.

## Arquitectura y entrenamiento

La model card no describe la arquitectura completa del backbone mas alla de referencias a componentes propios: bloques de atencion o capas lineales (416 lineas verificadas en la cuantizacion), un mecanismo de memoria engramatica denominado Engram v2 con una compuerta `HotSwapEngramGate`, un bucle de inferencia `WS-Loop-K3` y un drafter de decodificacion especulativa (`dflash_drafter.pt`). En v4 la compuerta Engram se mueve de la capa 26 (dentro del bucle) a la capa 2 (pre-bucle), lo que segun el autor elimina la regresion de NLL observada en v3: el delta pasa de +0,21912 NLL a -0,00054 NLL sobre 1211 aciertos de cartucho.

El entrenamiento del checkpoint base v4 consiste en un LoRA SFT enmascarado solo en el turno del asistente, con anclaje KL (`KL_BETA=0.50`), fusionado en FP32 sobre 566 de 566 tensores con escala de soup alpha=0.40. El autor reporta una NLL en held-out de Riemann-8K-SFT de 1,06532 frente a 1,14773 en v3 (delta -0,08241) y un KL de test de 0,22194. El drafter especulativo se reajusta tras la fusion reduciendo su MSE de 3,8176 a 3,2016. No se indica numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO aparte del SFT descrito.

La cuantizacion NVFP4 reporta 23,380 GB frente a 22,0 GB en la version previa, con coseno de pesos 0,9955. La variante SuperTern-v3.5 (`vq4d_256`) ocupa 15,911 GB con coseno 0,9474 y cabe en 24 GB de VRAM.

## Capacidades

- Generacion de texto y razonamiento de nivel avanzado: GPQA-Diamond 50,51 % en formato zero-shot.
- Generacion de codigo: HumanEval instruct pass@1 de 89,63 %, en paridad con la version anterior.
- Aritmetica y problemas de matematicas de primaria: GSM8K strict-match 92,27 %.
- Razonamiento cientifico de opcion multiple: ARC-Challenge 63,65 %.
- Seguimiento de instrucciones: IFEval 27,73 % en estricto por prompt y 45,80 % en laxo por instruccion.
- Modo de razonamiento explicito mediante etiquetas think, presente en las tres muestras greedy de control (3/3) tras la fusion, sin deriva de plantilla.
- Decodificacion especulativa soportada con el drafter incluido (`dflash_drafter.pt`).
- Memoria externa o engramatica opcional mediante Engram v2 con compuerta conmutable, evaluada con 1211 aciertos de cartucho.
- Soporte de cuantizacion de la cabeza y de KV mediante `kv_qat_fhead_sidecar.safetensors`.
- Soporte de ejecucion distribuida con vLLM en tensor parallelism 2.
- Tool calling, function calling, capacidades de agente multi-paso, vision, audio y cobertura multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico asistido en dominios de posgrado: preguntas de fisica, quimica y biologia de nivel avanzado. El modelo alcanza 50,51 % en GPQA-Diamond zero-shot, lo que lo hace util como primer filtro en pipelines de generacion de conjuntos de entrenamiento con verificacion humana posterior.
- Generacion y revision de codigo en entornos de desarrollo: con HumanEval de 89,63 % pass@1, puede emplearse para autocompletar funciones a partir de docstrings, generar tests unitarios y proponer parches en revisiones de pull request, siempre con ejecucion en CI para validar.
- Resolucion de problemas matematicos estructurados: 92,27 % en GSM8K permite usar el modelo en tutoria automatizada o en la generacion de soluciones paso a paso en aplicaciones educativas de nivel escolar, con verificacion simbolica adicional.
- Seguimiento de instrucciones en sistemas de extraccion estructurada: los resultados de IFEval indican que el modelo cumple restricciones de formato de forma moderada, por lo que resulta adecuado para tareas de clasificacion, resumen con plantilla y extraccion de campos donde se aplica validacion posterior con JSON Schema.
- Inferencia local en estacion de trabajo con una sola RTX 3090: la variante SuperTern-v3.5 de 15,91 GB cabe en 24 GB de VRAM, lo que permite desplegar un modelo de razonamiento en entornos sin GPU de centro de datos, con perdida de calidad medida (coseno 0,9474).
- Servicio de alto rendimiento con decodificacion especulativa: el drafter incluido reduce el coste por token en generacion autoregresiva, util en entornos de chat interactivo donde la latencia percibida es critica.
- Pipelines de evaluacion y ajuste continuo: la inclusion de ficheros de recibo JSON con las metricas por palanca (soup, Engram, drafter, cuantizacion) permite reproducir y auditar cada cambio en un proceso de mejora iterativa del modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con `lm_eval` sobre vLLM (tp=2) en dos RTX 3090, comparando la version v3 NVFP4 con la v4 alpha=0.40 soup NVFP4:

| Benchmark | v3 NVFP4 | v4 NVFP4 | Delta |
|---|---:|---:|---:|
| GPQA-Diamond (zero-shot) | 45,45 % | 50,51 % | +5,06 pp |
| HumanEval (instruct, pass@1) | 89,63 % | 89,63 % | 0,00 pp |
| IFEval (strict por prompt) | 27,36 % | 27,73 % | +0,37 pp |
| IFEval (laxo por instruccion) | 45,20 % | 45,80 % | +0,60 pp |
| GSM8K (strict-match) | 93,18 % | 92,27 % | -0,91 pp |
| ARC-Challenge | 65,78 % | 63,65 % | -2,13 pp |
| Media macro de 5 benchmarks | 64,28 % | 64,76 % | +0,48 pp |

Metricas internas de palancas (v3 a v4):

| Metrica | v3 | v4 | Verdict |
|---|---:|---:|---|
| NLL held-out Riemann-8K-SFT | 1,14773 | 1,06532 | -0,08241 (KL test 0,22194) |
| Sanidad greedy tras fusion (etiquetas think) | 0/3 degeneradas | 0/3 degeneradas (3/3 think) | Sin deriva |
| Engram v2 (NLL on vs off) | +0,21912 (regresion en L26) | -0,00054 (L2) | Positivo, 1211 aciertos |
| MSE oculto del drafter | 3,8176 | 3,2016 | Convergido |
| Tamano BF16 completo | 59,55 GB | 59,553 GB | 566/566 LoRA fusionado |
| NVFP4 tamano / coseno | 22,0 GB | 23,380 GB / 0,9955 | 416/416 lineales |
| SuperTern-v3.5 tamano / coseno | v2 (`packed_5trit`) | 15,911 GB / 0,9474 | Cabe en 1x RTX 3090 |

No se han publicado comparaciones frente a modelos de terceros en la informacion disponible.

## Requisitos de hardware

- Variante NVFP4: 23,38 GB de pesos; en la practica requiere espacio adicional para KV cache y activaciones, por lo que el autor la ejecuto en configuracion de dos RTX 3090 (24 GB cada una) con vLLM y tensor parallelism 2.
- Variante SuperTern-v3.5: 15,911 GB de pesos; cabe en una unica RTX 3090 de 24 GB segun el autor, dejando margen para cache de contexto.
- Variante BF16 completa: 59,553 GB; requiere al menos 80 GB de VRAM agregada, por ejemplo dos A100 de 80 GB, o descarga a CPU con `llama.cpp` u offload, opcion no documentada por el autor.
- No es viable en GPUs de consumo de 8 a 16 GB salvo cuantizaciones adicionales no publicadas; la variante NVFP4 de 23,38 GB tampoco cabe en una RTX 4090 de 24 GB con margen suficiente para KV cache en contextos largos.
- Opciones de despliegue confirmadas: vLLM (con tp=2 verificado). Otras alternativas como llama.cpp, Ollama o TGI no estan documentadas; dado que el repositorio solo publica safetensors en NVFP4 y SuperTern, la conversion a GGUF no es directa.
- Decodificacion especulativa: soportada con el drafter `dflash_drafter.pt` incluido, con MSE convergido de 3,2016.
- Latencia y throughput: no disponibles. La unica referencia indirecta es que la evaluacion se ejecuto con dos RTX 3090 y tp=2.

## Comparativa con modelos similares

No se dispone de modelos comparables identificados en la informacion proporcionada. El modelo pertenece a una familia propietaria del autor (Temple Models / Muse-Glimmer 1.5) sin publicaciones cruzadas frente a alternativas de terceros. La unica comparacion disponible es interna, entre las versiones v3 y v4 del propio modelo, recogida en la seccion de benchmarks.

| Aspecto | Temple-Medium-Muse-Glimmer-1.5-30B v4 (NVFP4) | Alternativas |
|---|---|---|
| Parametros | 30B indicados en el nombre, no verificados | no disponible |
| Contexto | no disponible | no disponible |
| GPQA-Diamond | 50,51 % | no disponible |
| HumanEval | 89,63 % | no disponible |
| Licencia | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- El autor indica explicitamente que el recuento de parametros no esta verificado; el nombre del modelo (30B) no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- Regresiones en v4 frente a v3: GSM8K baja 0,91 pp y ARC-Challenge baja 2,13 pp. La mejora neta proviene basicamente de GPQA-Diamond.
- IFEval en estricto es bajo (27,73 %), lo que indica cumplimiento limitado de restricciones de formato complejas; no es adecuado para tareas donde el formato de salida sea critico sin validacion posterior.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados no incluyen evaluaciones de factualidad.
- Idiomas soportados no disponibles; no hay evidencia de calidad multilingue.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial; no obstante, el modelo depende de un checkpoint base propio del autor y de componentes propietarios (Engram v2, WS-Loop-K3, SuperTern) cuya documentacion no detalla si se cubren bajo la misma licencia.
- Las metricas provienen exclusivamente del autor, sin replicacion independiente; el repositorio tiene 0 likes y 72 descargas en el momento de la consulta, por lo que no existe validacion de terceros.
- El etiquetado en Hugging Face incluye `8-bit` junto a `nvfp4` y el resultado es de 4 bits; conviene verificar el formato real antes de desplegar.
- La cuantizacion SuperTern-v3.5 con coseno 0,9474 implica una degradacion medible de pesos; debe evaluarse en la tarea concreta antes de usarla en produccion.
- La ejecucion de referencia se hizo con vLLM y tp=2; no hay garantia de compatibilidad con otros runtimes ni con cuantizaciones de contexto KV adicionales fuera del sidecar publicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Complete
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
