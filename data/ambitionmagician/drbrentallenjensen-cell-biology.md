# ambitionmagician/drbrentallenjensen-cell-biology

## Resumen

drbrentallenjensen-cell-biology es un modelo especializado en biologia celular publicado por ambitionmagician (atribuido en la model card a Brent Allen Jensen, investigador independiente de Radical Blueprinting Research). Se trata de un modelo derivado de HuggingFaceTB/SmolLM3-3B al que se ha fusionado un adaptador especializado en biologia celular y que se distribuye unicamente en formato GGUF cuantizado (Q4_K_M, unos 1,9 GB de repositorio), pensado para ejecutarse en hardware de consumo y de forma totalmente offline.

El modelo responde a preguntas en ingles sobre el funcionamiento de las celulas, division celular, rutas de senalizacion, orgánulos y relacion entre fallos celulares y enfermedad. Su relevancia practica es la de un asistente de estudio ligero y portable: al estar cuantizado a ~3.075 millones de parametros en Q4_K_M y ser compatible con Ollama y llama.cpp, puede desplegarse sin conexion en portatiles o equipos sin GPU dedicada. El autor lo presenta explicitamente como una demo gratuita de un kit de mayor tamano.

La ficha se elabora a partir de los metadatos del Hub y de la model card, que ofrecen informacion muy limitada: hay un unico dato cuantitativo de calidad (una mejora de F1 en un examen interno de biologia celular) y no se publican especificaciones tecnicas de contexto, cuantizaciones alternativas ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B, con adaptador especializado fusionado y cuantizacion GGUF); detalles completos no disponibles |
| Parametros totales | 3.075.098.624 (~3,08 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; no se listan otras cuantizaciones |
| Idiomas soportados | Ingles (etiqueta `en`); no se declaran otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Tamano del repositorio | 1,9 GB |
| Pipeline | text-generation (conversacional) |
| Descargas / likes | 161 / 0 |
| Fecha de creacion / actualizacion | 2026-12-19 / 2026-12-25 |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer causal de tipo decoder-only de aproximadamente 3,08 mil millones de parametros, al que el autor ha fusionado un adaptador especializado en biologia celular. La model card no describe el procedimiento de entrenamiento del adaptador (si fue fine-tuning supervisado, DPO u otro metodo), ni el numero de tokens empleados, ni la composicion del dataset, ni si hubo alineamiento adicional con RLHF. Tras la fusion del adaptador, el modelo se cuantizo a GGUF Q4_K_M para su distribucion.

La unica innovacion declarada por el autor es la especializacion y la portabilidad: un modelo pequeno con una "receipt" de evaluacion interna propia («Sealed exam receipt») que reporta una mejora de +0,7304 en mean token-set F1 sobre el modelo base en un examen de biologia celular de retencion propio, con ejercicios plantillados en distribucion. El propio autor advierte que esa puntuacion de ejercicio no constituye una garantia de rendimiento en campo.

## Capacidades

- Generacion de texto en ingles centrada en biologia celular: funcionamiento de celulas, division celular, rutas de senalizacion y orgánulos.
- Explicaciones divulgativas simples y comparaciones entre conceptos u opciones.
- Resolucion guiada de ejemplos tipo problema (worked examples).
- Funcion de interrogatorio o cuestionario («quiz») para preparacion de examenes.
- Redaccion de preguntas dirigidas a un experto real.
- Relacion entre fallos celulares y enfermedad.
- Modo conversacional (tag `conversational`) y compatibilidad con endpoints.
- No se documenta soporte de tool calling, uso de agentes, razonamiento multi-paso, vision ni audio.
- Monolingue en ingles segun metadatos.

## Casos de uso

- Estudio para examenes de biologia celular: el modelo puede explicar conceptos paso a paso y generar preguntas de repaso, aprovechando su especializacion declarada y la mejora interna reportada sobre el modelo base.
- Repaso interactivo con cuestionarios: preguntar por orgánulos, fases del ciclo celular o rutas de senalizacion y pedir que formule preguntas de autoevaluacion; adecuado por su tamano reducido y ejecucion offline.
- Uso en campo o sin conexion: al distribuirse en GGUF y ejecutarse con Ollama o llama.cpp, sirve como referencia portatil en avion, zonas rurales o entornos sin acceso a internet.
- Apoyo a la docencia: redactar explicaciones introductorias o comparaciones de conceptos para material de aula, revisando siempre las afirmaciones criticas.
- Generacion de borradores de preguntas para expertos: ayudar a un estudiante o profesional a preparar una consulta estructurada sobre un mecanismo celular.
- Exploracion inicial de conexiones entre patologia celular y enfermedad: como primer borrador de hipotesis e ideas que despues deben contrastarse con fuentes primarias y literatura cientifica.
- Asistente de study partner en dispositivos modestos: integrarse en un flujo local de escritorio o portatil con Ollama sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion proporcionado por el autor es una metrica interna:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Examen propio de biologia celular (ejercicios plantillados en distribucion) | Mean token-set F1 (delta sobre SmolLM3-3B) | +0,7304 |

El autor aclara que esta puntuacion procede de ejercicios internos en distribucion y no garantiza rendimiento en uso real.

## Requisitos de hardware

- El archivo publicado es GGUF Q4_K_M de unos 1,9 GB, lo que permite ejecutarlo en CPU o GPU de consumo con pocos recursos.
- VRAM estimada: no disponible de forma oficial; por el tamano del archivo, cabe en GPUs de consumo actuales (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en equipos con 4-8 GB de memoria disponible, con carga adicional para contexto.
- GPU de servidor no necesarias; A100, H100 u otras GPU de datacenter son sobreespecificadas para este tamano.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-cell-biology`), llama.cpp y cualquier runner compatible con GGUF; se indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-cell-biology | ~3,08 mil millones | No disponible | Biologia celular | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | ~3,08 mil millones | No disponible en esta ficha | Generalista | Apache-2.0 | HF |
| Otros modelos especializados en dominio de ~3B | No disponible | No disponible | No disponible | No disponible | No disponible |

Frente al modelo base SmolLM3-3B, la version especializada anade el adaptador de biologia celular, la cuantizacion Q4_K_M y una mejora interna reportada de +0,7304 F1 en el examen propio, pero con la limitacion de ser monolingue en ingles frente al uso mas general del base. No se han identificado en la informacion disponible otros modelos especializados comparables en biologia celular para una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un modelo de demostracion pequeno: el autor advierte explicitamente que puede ser fluido y a la vez incorrecto («fluent and wrong»), con riesgo de alucinacion.
- La unica metrica de calidad es un examen interno de ejercicios plantillados en distribucion; no es garantia de rendimiento en campo ni en preguntas fuera de distribucion.
- No es sustituto del juicio de un profesional cualificado, de normativa vigente ni de procedimientos de laboratorio o sitio.
- Solo soporta ingles segun los metadatos; su uso en castellano no esta respaldado.
- No documenta longitudes de contexto, tool calling, capacidades de agente ni multimodalidad.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al base en punto flotante.
- Aunque la licencia es Apache-2.0 y permite uso comercial con atribucion, el modelo base y el adaptador heredan las condiciones de esa licencia; conviene revisar dichas obligaciones antes de integrarlo en produccion.
- Solo 161 descargas y 0 likes en el momento de la ficha: adopcion y validacion por la comunidad muy escasas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-cell-biology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-cell-biology
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Otros enlaces (papers, blogs, repos adicionales): no disponibles
