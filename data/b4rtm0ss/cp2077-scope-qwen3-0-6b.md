# b4rtm0ss/cp2077-scope-qwen3-0.6b

## Resumen

cp2077-scope-qwen3-0.6b es un adaptador LoRA sobre el modelo base Qwen3-0.6B-Base, desarrollado por el usuario b4rtm0ss, especializado en ingeniería inversa de binarios. Su tarea concreta es predecir el ámbito (scope) en C++ de una función sin nombre dentro del ejecutable Cyberpunk2077.exe (versión 2.5 del juego): es decir, determinar a qué clase pertenece la función como miembro, o bien su espacio de nombres o `(global)` si se trata de una función libre o de un inicializador dinámico.

El modelo forma parte del proyecto cp2077-symbols, cuyo objetivo es recuperar los nombres de símbolos del ejecutable. Dado que la búsqueda de un nombre de función se reduce drásticamente cuando se conoce su clase, este adaptador actúa como un clasificador previo que indica bajo qué clase buscar. No genera nombres, sino ámbitos. Se trata de una publicación de referencia: incluye pesos, vocabulario, predicciones de holdout y un decodificador pequeño, pero las herramientas que construyen las tarjetas de función a partir del ejecutable no son públicas.

Con solo 0,6 mil millones de parámetros en el modelo base y un adaptador LoRA de 0,1 GB, el modelo está pensado para ejecutarse localmente a gran volumen. Su relevancia radica en que demuestra que un modelo pequeño y especializado puede competir con agentes generales de gran tamaño en una tarea de clasificación estructurada muy concreta, a un coste computacional mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 0,6 mil millones (modelo base); adaptador LoRA adicional |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponible (la tarea es análisis de binarios, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen3-0.6B-Base, un transformer decoder-only de 0,6 mil millones de parámetros. El adaptador se distribuye en formato PEFT y se aplica sobre el modelo base para especializarlo en la predicción de ámbitos C++. La entrada consiste en una "tarjeta de función" (function card) que describe la función sin nombre, junto con texto de ensamblador enmascarado; la salida es un ámbito (clase, espacio de nombres o `(global)`).

El entrenamiento se realizó sobre funciones del ejecutable de Cyberpunk 2077 versión 2.5, con etiquetas derivadas de funciones que posteriormente fueron nombradas. El conjunto de holdout H2 comprende 867 funciones que no tenían nombre cuando se congelaron los datos de entrenamiento (2026-11-26) y que se nombraron después. De ellas, 600 son miembros de clase y 267 son funciones libres o inicializadores. La model card menciona una innovación técnica concreta: el enmascaramiento de lambdas (lambda masking), que la versión anterior del modelo no aplicaba. No se especifica el número de tokens de entrenamiento ni la composición completa del dataset. No se menciona RLHF ni DPO.

## Capacidades

- Predicción del ámbito C++ de funciones sin nombre en el ejecutable de Cyberpunk 2077: clase miembro, espacio de nombres o `(global)`.
- Clasificación sobre tarjetas de función construidas a partir del binario, con texto de ensamblador enmascarado.
- Salida de hasta 5 ámbitos candidatos con probabilidades asociadas.
- Integración en un pipeline de recuperación de símbolos: el ámbito predicho reduce el espacio de búsqueda de nombres.
- Combinación con un modelo de recalibración (gradient-boosted combiner) que mejora la calibración de las probabilidades usando el top-5 del modelo, un ranker de clases y votos de vecinos.
- No es un modelo de propósito general: no se documentan capacidades de generación de texto libre, código, matemáticas, visión ni tool calling.

## Casos de uso

- Clasificación masiva de funciones desconocidas: el modelo puede procesar un pool de 10.000 funciones sin nombre durante la noche en local y sin coste, ordenándolas por ámbito probable para priorizar búsquedas de nombres.
- Priorización de búsquedas de símbolos: dado que conocer la clase de una función reduce drásticamente el espacio de nombres a buscar, el modelo permite seleccionar los lotes de funciones con mayor probabilidad de éxito antes de lanzar búsquedas costosas.
- Triaje previo a un agente general: los resultados del modelo pueden servir como top-5 candidato para que un agente de mayor tamaño (por ejemplo, Opus) elija entre ellos, combinando el bajo coste del modelo local con la precisión del agente en los casos difíciles.
- Recuperación de funciones libres e inicializadores: el modelo muestra un rendimiento especialmente bueno en plantillas de funciones libres (`CreateHandle`, `CreateUniquePtr`, `rtti::CallFunction`), ámbitos que los modelos entrenados solo con etiquetas de miembros no pueden expresar.
- Análisis de binarios en ingeniería inversa de videojuegos: integrado en el proyecto cp2077-symbols para reconstruir la tabla de símbolos del ejecutable y facilitar el análisis de la lógica del juego.
- Investigación en clasificación de código a partir de ensamblador: como referencia reproducible para estudiar cómo modelos pequeños especializados compiten con agentes generales en tareas estructuradas de análisis de binarios.
- Despliegue en hardware de consumo: al caber en una RTX 2070 SUPER, permite ejecutar el pipeline completo de clasificación en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados sobre el holdout H2 (867 funciones):

| H2 rows | n | top-1 | top-5 | p ≥ 0.8: n, aciertos |
|---|---:|---:|---:|---|
| todas | 867 | 47,2% | 64,5% | 478, 69% |
| miembros | 600 | 41,0% | 56,0% | 330, 61% |
| namespace o `(global)` | 267 | 61,0% | 83,5% | 148, 86% |

Comparación con un modelo solo de tarjetas entrenado igual con etiquetas de miembros: 26,9% top-1 y 40,9% top-5 en H2.

El combinador recalibrado (validación cruzada de 5 folds sobre H2) alcanza 51,1% top-1, con 276 funciones a P ≥ 0,8 de las cuales el 92,4% son correctas; sus 100, 250 y 500 elecciones más confiadas son correctas en el 100%, 97,2% y 78,2% de los casos.

Comparación con agentes generales sobre 200 funciones de H2:

| 200 funciones H2 | este modelo | GLM-5.3-Flash | Sonnet 5.5 | Opus 5.5 |
|---|---:|---:|---:|---:|
| top-1 | 50,5% | 36,0% | 49,5% | 63,5% |
| top-5 | 68,0% | 58,5% | 70,0% | 75,0% |
| miembros, top-1 | 46,3% | 44,0% | 48,5% | 55,2% |
| namespace o `(global)`, top-1 | 59,1% | 19,7% | 51,5% | 80,3% |
| respuestas a p ≥ 0,5: n, aciertos | 179, 55% | 63, 56% | 103, 69% | 89, 85% |
| aciertos donde este modelo falla | | 13 | 25 | 37 |
| fallos donde este modelo acierta | | 42 | 27 | 11 |

Resultados de uso real en lotes de búsquedas de nombres:

| P del combinador | tarjetas buscadas | nombres recuperados |
|---|---:|---:|
| ≥ 0,898 (las 60 más confiadas de 3.897 desconocidas) | 60 | 39 (65%) |
| 0,6–0,9 | 144 | 36 (25%) |
| 0,4–0,6 | 159 | 18 (11%) |
| ≥ 0,8, de un segundo pool de 8.953 desconocidas | 128 | 42 (33%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6 mil millones de parámetros en el modelo base, la inferencia en FP16 requiere aproximadamente 1,2 GB solo para pesos, más el adaptador LoRA, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: el autor reporta ejecución en una RTX 2070 SUPER (8 GB de VRAM) para el pipeline completo de 867 funciones.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más; probablemente también en GPUs con menos VRAM.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-0.6B-Base, puede cargarse con la librería PEFT de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 1 segundo por función en solitario en una RTX 2070 SUPER; el run completo de 867 funciones tardó 1.369 segundos incluyendo carga, compartiendo la GPU con otro proceso de decodificación. Por lote de 25 funciones: 39 segundos de media.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 (200 H2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cp2077-scope-qwen3-0.6b | 0,6 B (base) + LoRA | No disponible | 50,5% | Apache 2.0 | Hugging Face |
| Claude Opus 5.5 (agente) | No disponible | No disponible | 63,5% | Propietaria | API de Anthropic |
| Claude Sonnet 5.5 (agente) | No disponible | No disponible | 49,5% | Propietaria | API de Anthropic |
| GLM-5.3-Flash (agente) | No disponible | No disponible | 36,0% | No disponible | API cloud de Ollama |

El modelo destaca por su coste: ejecuta localmente y sin coste por token, frente a las APIs de los agentes generales. Su precisión es inferior a Opus 5.5 pero está a la par de Sonnet 5.5 y por encima de GLM-5.3-Flash en esta tarea. Además, 110 de las 127 respuestas correctas de Opus ya estaban en el top-5 del modelo, lo que sugiere una estrategia de combinación eficiente.

## Limitaciones y advertencias

- Es un modelo de referencia: las herramientas que construyen las tarjetas de función a partir del ejecutable no son públicas, por lo que para usar el modelo sobre funciones nuevas hay que construir las tarjetas en el mismo formato manualmente.
- El modelo predice ámbitos, no nombres de funciones; no sustituye al pipeline completo de recuperación de símbolos.
- Las probabilidades brutas del modelo están sobreconfiadas; requieren el combinador de recalibración para ser fiables.
- Rendimiento limitado en miembros de clase (41,0% top-1) frente a funciones libres o inicializadores (61,0% top-1).
- Dependencia de la versión del juego: entrenado sobre Cyberpunk2077.exe versión 2.5; los cambios de versión pueden invalidar las tarjetas y los ámbitos.
- No se documentan sesgos lingüísticos ni de otro tipo, pero al no ser un modelo de lenguaje natural, las consideraciones habituales de sesgo no aplican directamente.
- Riesgo de alucinación en el sentido de predicciones de ámbito incorrectas con alta confianza; el uso del combinador mitiga parcialmente este riesgo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B-Base tiene su propia licencia que debe verificarse por separado.
- No se dispone de información sobre el contexto máximo soportado ni sobre cuantizaciones oficiales del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/b4rtm0ss/cp2077-scope-qwen3-0.6b
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Proyecto cp2077-symbols: https://codeberg.org/bartmoss/cp2077-symbols
