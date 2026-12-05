# kingjones777/Wald-4B-SuperRoc-GGUF

## Resumen

Wald-4B SuperRoc GGUF es una cuantizacion en formato GGUF del modelo org2ai/Wald-4B, publicada por el usuario kingjones777. El modelo base cuenta con 4.326.350.848 parametros (aproximadamente 4,3 mil millones) y esta distribuido bajo licencia Apache 2.0. Esta version concreta emplea una cuantizacion Q4_0 en formato ROCm-FP4, un esquema de cuantizacion de 4 bits optimizado para hardware AMD, y esta empaquetada especificamente para el motor de inferencia local Super Roc sobre plataformas Strix Halo.

La relevancia de esta ficha radica en su caracter practico: no se trata de un modelo nuevo, sino de una distribucion de pesos optimizada para ejecucion local en hardware AMD con grafica integrada de gran capacidad de memoria (Ryzen AI Max+ 395 con 128 GB). El autor reporta metricas de rendimiento medidas en su propio entorno, incluyendo velocidades de generacion de entre 81 y 139 tokens por segundo y una perplejidad de 9,55 sobre un documento tecnico en ingles de 11.000 tokens, practicamente identica a la de una cuantizacion Q4_K_M estandar del mismo modelo (9,49).

El modelo soporta una ventana de contexto configurable de hasta 131.072 tokens en el motor Super Roc, dispone de modo de razonamiento (thinking) activable por peticion y declara compatibilidad con tool calling. No se dispone de informacion sobre la composicion del dataset de entrenamiento del modelo base ni sobre resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base org2ai/Wald-4B; pesos en formato GGUF) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (cargados en Super Roc; perplejidad medida a contexto 4096) |
| Tipos de cuantizacion | Q4_0 en formato ROCm-FP4 (un unico archivo publicado) |
| Idiomas soportados | no disponible (la model card no declara idiomas; la evaluacion de perplejidad se hizo sobre texto tecnico en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Wald-4B-Q4_0-ROCmFP4-FAST-imatrix.gguf, 2,51 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base org2ai/Wald-4B en la documentacion proporcionada. Los pesos distribuidos en este repositorio son una cuantizacion a 4 bits (Q4_0) en el esquema ROCm-FP4, generada con el metodo de cuantizacion con matriz de importancia (imatrix) y etiquetada como FAST. El autor indica que parte del trabajo de llama.cpp y ggml realizado por el equipo ROCmFPX y por Donato Capitella para los builds de Strix Halo.

Tampoco se detallan los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset ni si el modelo base paso por fases de RLHF o DPO. La unica innovacion tecnica documentada es la propia cuantizacion ROCm-FP4, orientada a acelerar la inferencia en GPUs AMD (gfx1151) y a mantener la calidad respecto a cuantizaciones de 4 bits convencionales, con una diferencia de perplejidad de 0,06 puntos frente a Q4_K_M.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y se sirve con un chat template que admite activacion del modo de razonamiento.
- Modo de razonamiento (thinking): desactivado por defecto en el comando de ejemplo; se activa por peticion mediante chat_template_kwargs.enable_thinking (etiquetas think).
- Tool calling / function calling: el autor reporta 7 de 8 llamadas correctas en modo requerido y 7 de 8 en modo automatico.
- Generacion de codigo: el autor mide 139,6 tokens por segundo como media de dos prompts de codigo.
- Cache de prompt: en la segunda vuelta de una conversacion se reutilizaron 6.955 de 6.979 tokens del prompt.
- Contexto largo: carga hasta 131.072 tokens en el motor Super Roc.
- Capacidades multilingues: no disponibles (no declaradas).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el modelo puede servir conversaciones multi-turno con cache de prompt eficiente (6.955 de 6.979 tokens reutilizados en la segunda vuelta), lo que reduce el coste de recalculo en dialogos largos sobre hardware Strix Halo.
- Generacion de codigo en entornos de desarrollo integrados: con 139,6 tokens por segundo en generacion de codigo y soporte de tool calling, es adecuado para autocompletado y generacion de funciones dentro de un IDE conectado a un endpoint local compatible con la API de OpenAI.
- Automatizacion de agentes con llamadas a herramientas: la tasa de exito reportada (7 de 8 en modos requerido y automatico) permite construir flujos de varios pasos donde el modelo decide que funcion invocar, siempre con validacion adicional en produccion.
- Procesamiento de documentacion tecnica extensa: con contexto de hasta 131.072 tokens y una perplejidad de 9,55 sobre un documento tecnico de 11.000 tokens, sirve para resumir, extraer y responder preguntas sobre manuales y especificaciones largas.
- Despliegue en equipos sin GPU dedicada: al ejecutarse sobre grafica integrada con 128 GB de memoria unificada, permite inferencia local de un modelo de 4,3 mil millones de parametros sin depender de una GPU de datacenter.
- Prototipado y experimentacion con cuantizaciones ROCm-FP4: util para desarrolladores que quieran evaluar el rendimiento de este esquema de cuantizacion frente a Q4_K_M en sus propias cargas de trabajo.
- Integracion via Lemonade: el autor documenta el uso del modelo desde el cliente Lemonade con configuracion de binario ROCm, lo que facilita su incorporacion a entornos de escritorio ya existentes.

## Benchmarks y rendimiento

El autor publica metricas de inferencia medidas en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0, con una peticion simultanea y fecha 2026-11-23. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Perplejidad (documento tecnico en ingles de 11K tokens, contexto 4096) | 9,55 |
| Perplejidad de referencia (Q4_K_M del mismo modelo) | 9,49 |
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 3.212,1 |
| Prompt tok/s (p8k) | 3.297,6 |
| Generacion tok/s (p1k) | 81,17 |
| Generacion tok/s (p8k) | 137,03 |
| Generacion de codigo tok/s | 139,6 (media de 2 prompts) |
| Tool calls (requerido) | 7/8 |
| Tool calls (automatico) | 7/8 |
| Cache de prompt, turno 2 (tokens cacheados / prompt) | 6.955 / 6.979 |
| Contexto cargado | 131.072 tokens |
| Drafter (decodificacion especulativa) | desactivado |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 2,51 GB; en la plataforma medida se ejecuta sobre 128 GB de memoria unificada. No se dispone de una estimacion de VRAM minima oficial.
- GPU recomendadas: el autor lo valida en Ryzen AI Max+ 395 (gfx1151) con grafica integrada Strix Halo. No se documenta compatibilidad con GPU dedicadas NVIDIA o AMD de datacenter.
- GPU de consumo: no se confirma su funcionamiento en tarjetas consumer convencionales; el formato ROCm-FP4 esta orientado a hardware AMD con soporte ROCm.
- Opciones de despliegue: motor Super Roc (comando superroc serve), cliente Lemonade y, por herencia de llama.cpp/ggml, potencialmente otros runners compatibles con GGUF (no verificado por el autor).
- Latencia y throughput: 81,17 tok/s en generacion con prompt de 1K y 137,03 tok/s con prompt de 8K; 3.212 a 3.298 tok/s en procesamiento de prompt; tiempo de carga de 2 s.
- Contexto: 131.072 tokens cargados en el motor, con una sola peticion simultanea en las pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Wald-4B SuperRoc GGUF (este) | 4,3 mil millones | 131.072 tokens (Super Roc) | Q4_0 ROCm-FP4 | Apache 2.0 | Optimizado para Strix Halo y ROCm |
| org2ai/Wald-4B (base) | 4,3 mil millones | no disponible | pesos originales | Apache 2.0 | Modelo de referencia sin cuantizar |
| Q4_K_M del mismo modelo | 4,3 mil millones | no disponible | Q4_K_M | Apache 2.0 | Perplejidad 9,49; referencia de calidad |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida de calidad medible: la perplejidad sube de 9,49 (Q4_K_M) a 9,55, una diferencia pequena pero no nula.
- El modelo base tiene solo 4,3 mil millones de parametros, por lo que su capacidad de razonamiento complejo y de conocimiento factual es limitada en comparacion con modelos de mayor tamano.
- No se declaran idiomas soportados; la evaluacion se realizo unicamente sobre texto en ingles, por lo que el rendimiento en castellano no esta verificado.
- La tasa de exito en tool calling es del 87,5 % (7 de 8), insuficiente para produccion sin validacion y reintentos.
- El formato ROCm-FP4 esta atado a hardware AMD con soporte ROCm; no se garantiza su funcionamiento en otras plataformas.
- Las metricas publicadas corresponden a un unico entorno, una sola peticion simultanea y una version release candidate del motor, por lo que no deben extrapolarse a otros despliegues.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; en un modelo de este tamano el riesgo es relevante.
- Sesgos conocidos: no disponibles (no se documenta ninguna evaluacion de sesgo).
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene conservar los avisos de atribucion y verificar las condiciones del modelo base org2ai/Wald-4B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Wald-4B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/org2ai/Wald-4B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
