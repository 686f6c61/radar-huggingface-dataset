# almiche/auction-kev-0.8b-q8

## Resumen

`auction-kev-0.8b-q8` es un modelo de clasificacion de texto en cinco grados, desarrollado por el usuario `almiche`, pensado para priorizar la investigacion de posibles lotes de inventario FBA de Amazon.ca en subastas. No es un modelo conversacional: se trata de un cabezal de decision ("pointer head") fusionado en un GGUF cuantizado en Q8_0, derivado de `Qwen/Qwen3.5-0.8B-Base` y del modelo `jaredpalmer/kev-0.8b`, que requiere un runtime compatible con SystemOne (un servidor privado de llama.cpp).

El modelo recibe una cadena corta de "cues" enmascaradas (terminos genericos de producto y condicion con etiquetas como BRAND, MODEL, MULTI_MODEL o EXACT_COUNT) y devuelve probabilidades sobre cinco grados de prioridad, desde "descartar" hasta "verificar primero". Su relevancia es acotada pero concreta: automatiza un paso de triaje en un flujo de evaluacion de subastas, con 296 descargas y licencia Apache 2.0.

Con 752.917.824 parametros y un repositorio de 0,8 GB, es un modelo pequeno orientado a inferencia local en GPU de consumo. No genera texto libre ni chat completions; su unica funcion es la clasificacion por grados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-0.8B-Base con cabezal de decision ("pointer head") fusionado |
| Parametros totales | 752.917.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`kev08.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B-Base` y de `jaredpalmer/kev-0.8b`, y anade un cabezal de decision entrenado que se fusiona en el archivo GGUF Q8_0. No es un modelo generativo en el sentido habitual: la model card indica explicitamente que no produce chat completions y que requiere un runtime SystemOne compatible con llama.cpp (probado con el build 13555, commit ddf699022, sobre una GTX 1660 Ti con Vulkan).

El pipeline de adaptacion uso 944 ejemplos historicos, 160 contrastes sinteticos de entrenamiento y una continuacion posterior sobre 276 descripciones adicionales. Un "teacher" etiqueto las cues enmascaradas. Las entradas emplean terminos genericos de producto y condicion con etiquetas como BRAND, MODEL, MULTI_MODEL y EXACT_COUNT, que actuan como pistas; el enmascarado puede eliminar contexto relevante. La evaluacion se realizo sobre una muestra de 93 lotes previamente examinados.

## Capacidades

- Clasificacion de texto en cinco grados de prioridad (1 a 5) para triaje de subastas.
- Salida de probabilidades por grado (`answers.rank.probabilities`), con opcion de ranking continuo mediante la suma de (g − 3) × ln(max(p[g], 1e-12)).
- Procesamiento de cadenas cortas de cues enmascaradas con etiquetas de pista (BRAND, MODEL, MULTI_MODEL, EXACT_COUNT).
- Integracion via endpoint HTTP `POST /v1/systemone` en un servidor llama.cpp privado compatible con SystemOne.
- No soporta generacion de texto libre, chat completions, tool calling, agentes ni capacidades multilingues declaradas.

## Casos de uso

- Triaje de lotes en subastas: el modelo recibe cues enmascaradas de un lote y devuelve una distribucion de probabilidad sobre cinco grados, permitiendo ordenar los lotes por prioridad de investigacion antes de la revision humana.
- Filtrado previo en pipelines de evaluacion de inventario FBA: se usa como primera etapa para descartar lotes usados, rotos o no minoristas (grado 1) y concentrar el esfuerzo humano en los grados 4 y 5.
- Priorizacion de revision manual: con la puntuacion continua derivada de las probabilidades, se puede construir un ranking ordenado de lotes para que un operador revise primero los de mayor probabilidad de interes.
- Deteccion de ambiguedad: el grado 3 senala lotes sellados o mixtos que requieren inspeccion adicional, util como senal de "revisar con cautela" en flujos automatizados.
- Integracion en un servicio privado de decision: al exponerse en un socket Unix privado via llama.cpp/SystemOne, puede alimentar un microservicio interno de scoring sin exponer datos de listados.
- Analisis historico de subastas: aplicar el modelo sobre descripciones historicas enmascaradas para estudiar la distribucion de grados y calibrar umbrales de revision.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| NDCG@25 | 93,92 % | Sobre muestra de 93 lotes previamente examinados |
| Coincidencia de grado | 71 de 93 | Mismo conjunto de evaluacion |
| Lotes grado 4 | 2 | Ambos en el top 25 |
| Lotes grado 5 | 0 | Sin casos en la muestra |

La model card advierte que la muestra es demasiado pequena para establecer recall de alta prioridad y que la tarea mide acuerdo con el teacher, no rentabilidad ni identidad del articulo.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB para el archivo Q8_0 de 0,8 GB, mas overhead del runtime.
- GPU probada: GTX 1660 Ti con backend Vulkan (build 13555 de llama.cpp, commit ddf699022).
- Cabe en GPU de consumo: si, en tarjetas con al menos ~2 GB de VRAM disponibles.
- Despliegue: servidor llama.cpp privado compatible con SystemOne, bindeado a un socket Unix privado; endpoint `POST /v1/systemone`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| auction-kev-0.8b-q8 | 752.917.824 | No disponible | Clasificacion en 5 grados (subastas) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-0.8B-Base | ~0,8B | No disponible | Modelo base generativo | No disponible en la informacion | Hugging Face |
| jaredpalmer/kev-0.8b | No disponible | No disponible | Modelo base del cabezal Kev | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera chat completions y requiere un runtime SystemOne compatible con llama.cpp.
- Las puntuaciones del modelo no estan calibradas.
- El enmascarado de las cues puede eliminar contexto importante; las etiquetas BRAND, MODEL, MULTI_MODEL y EXACT_COUNT son solo pistas.
- La evaluacion se basa en una muestra de 93 lotes, demasiado pequena para establecer recall de alta prioridad; solo habia dos lotes de grado 4 y ninguno de grado 5.
- El modelo mide acuerdo con un teacher, no puede establecer rentabilidad, identidad del articulo, elegibilidad ni seguridad.
- No debe usarse para pujar ni rechazar articulos de forma autonoma; se requiere revision humana y comprobaciones posteriores.
- El fine-tuning puede retener informacion de los ejemplos; se recomienda usar entradas enmascaradas y excluir detalles privados de listados.
- No se distribuyen registros privados de listados, archivos de entrenamiento ni predicciones por lote en el paquete.
- Idiomas soportados no disponibles; la model card esta en ingles y no declara cobertura multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/almiche/auction-kev-0.8b-q8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo base Kev: https://huggingface.co/jaredpalmer/kev-0.8b
