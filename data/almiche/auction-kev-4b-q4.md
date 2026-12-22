# almiche/auction-kev-4b-q4

## Resumen

`almiche/auction-kev-4b-q4` es un modelo de clasificacion de texto en cinco grados, empaquetado en GGUF, disenado para priorizar la investigacion de lotes de subastas con posible inventario FBA de Amazon.ca. Lo publica el usuario `almiche` y deriva de dos modelos base: `Qwen/Qwen3.5-4B-Base` (arquitectura transformer de unos 4.207 millones de parametros) y `jaredpalmer/kev-4b`, del que hereda un cabezal de puntero entrenado para la tarea de decision.

No es un modelo conversacional: no genera respuestas de chat, sino que devuelve distribuciones de probabilidad sobre cinco grados (de 1, descartar, a 5, verificar primero) a partir de cadenas de senales enmascaradas. Requiere un runtime compatible con el protocolo SystemOne (`/v1/systemone`) sobre un servidor privado de llama.cpp, y las puntuaciones que produce no estan calibradas.

Su relevancia es acotada pero concreta: demuestra un patron de despliegue de modelos de decision pequenos y cuantizados (mezcla Q4_0/Q8_0, repo de 2,7 GB) ejecutables en GPU de consumo (probado en una GTX 1660 Ti con Vulkan) para tareas de triaje de alto volumen, con la advertencia explicita de que no debe usarse para pujar o rechazar articulos de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con cabezal de puntero entrenado para clasificacion por eleccion; no disponible el detalle exacto de capas |
| Parametros totales | 4.207.062.528 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mezcla de Q4_0 y Q8_0 (archivo `kev4.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B-Base` y de `jaredpalmer/kev-4b`, e incorpora un cabezal de puntero entrenado sobre el modelo base. La salida no es texto libre sino una eleccion entre cinco grados con probabilidades asociadas, consumida por un runtime compatible con SystemOne a traves de un endpoint `/v1/systemone`. El archivo `kev4.gguf` combina cuantizacion Q4_0 y Q8_0 en un unico paquete.

El pipeline de adaptacion uso 944 ejemplos historicos, 160 contrastes sinteticos de entrenamiento y una continuacion posterior sobre 276 descripciones adicionales. Un profesor etiqueto senales enmascaradas; las entradas emplean terminos genericos de producto y condicion junto con etiquetas como `BRAND`, `MODEL`, `MULTI_MODEL` y `EXACT_COUNT`, que actuan como pistas y pueden eliminar contexto relevante al enmascarar. No se documenta el uso de RLHF ni DPO, ni el numero de tokens de entrenamiento.

## Capacidades

- Clasificacion de texto en cinco grados discretos (1: descartar; 2: baja prioridad; 3: investigar ambiguedad o lotes sellados mixtos; 4: verificar producto minorista identificable sin uso; 5: verificar primero) con probabilidades por grado.
- Ranking continuo mediante la media ponderada por probabilidad de los grados.
- Procesamiento de cadenas de senales enmascaradas con etiquetas (`BRAND`, `MODEL`, `MULTI_MODEL`, `EXACT_COUNT`).
- Integracion via API HTTP (`POST /v1/systemone`) en un servidor llama.cpp privado compatible con SystemOne.
- No genera completaciones de chat ni texto libre.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Triaje de lotes de subasta para Amazon.ca FBA: el modelo recibe una cadena corta de senales enmascaradas (`digital camera MODEL EXACT_COUNT unused original box`) y devuelve probabilidades por grado para ordenar la cola de investigacion humana.
- Priorizacion de colas de revision: usar la media ponderada por probabilidad como puntuacion continua para ordenar cientos de lotes y asignar esfuerzo de verificacion a los de grado 4 y 5.
- Filtrado previo de lotes no aptos: los grados 1 y 2 permiten descartar o posponer lotes usados, rotos, de chatarra o industriales antes de que un operador los examine.
- Deteccion de ambiguedad en lotes sellados mixtos: el grado 3 senala casos que requieren inspeccion adicional en lugar de descarte o verificacion inmediata.
- Control de calidad del etiquetado: comparar las grades predichas con las asignadas por un profesor para detectar discrepancias en el proceso de anotacion.
- Monitorizacion de deriva en produccion: registrar la distribucion de probabilidades por grado a lo largo del tiempo para detectar cambios en la composicion de los lotes recibidos.
- Evaluacion comparativa de pipelines de enmascarado: medir como distintas estrategias de masking (que etiquetas se conservan) afectan a la concordancia con el profesor.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| NDCG@25 | 95,38 % | Sobre una muestra de 93 lotes previamente examinada |
| Concordancia de grado | 83 de 93 | Misma muestra; solo 2 lotes de grado 4 y ninguno de grado 5 |
| Recall de alta prioridad | No establecido | La muestra es demasiado pequena; ambos grados 4 aparecieron en el top 25 |

La tarea mide concordancia con el profesor, no rentabilidad ni identidad de articulo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,7 GB en GGUF con mezcla Q4_0/Q8_0; la inferencia cabe holgadamente en 4 GB de VRAM.
- GPU probada: GTX 1660 Ti con backend Vulkan (build 13555 de llama.cpp, commit ddf699022).
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM.
- Despliegue: servidor llama.cpp privado compatible con SystemOne, expuesto en un socket Unix privado; endpoint `POST /v1/systemone`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| almiche/auction-kev-4b-q4 | 4,2 B | No disponible | Clasificacion en 5 grados (subastas FBA) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B-Base | ~4 B | No disponible | Modelo base de proposito general | No disponible | Hugging Face |
| jaredpalmer/kev-4b | No disponible | No disponible | Modelo base de decision Kev | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Las puntuaciones no estan calibradas; las probabilidades no deben interpretarse como confianza absoluta.
- La evaluacion se basa en una muestra de 93 lotes con solo dos casos de grado 4 y ninguno de grado 5, insuficiente para establecer recall de alta prioridad.
- El enmascarado de entradas puede eliminar contexto importante; las etiquetas `BRAND`, `MODEL`, `MULTI_MODEL` y `EXACT_COUNT` son solo pistas.
- El modelo no puede establecer rentabilidad, identidad del articulo, elegibilidad ni seguridad.
- No debe usarse para pujar ni rechazar articulos de forma autonoma; requiere revision humana y comprobaciones posteriores.
- El ajuste fino puede retener informacion de los ejemplos de entrenamiento; deben usarse entradas enmascaradas y excluir detalles privados de listados.
- No genera chat: cualquier integracion que espere completaciones conversacionales fallara.
- Depende de un runtime especifico (SystemOne sobre llama.cpp) y de un esquema de peticion concreto.
- Riesgo de sesgo: no documentado; el modelo se entrena con datos historicos de subastas de un dominio muy concreto (Amazon.ca FBA).

## Enlaces

- Hugging Face: https://huggingface.co/almiche/auction-kev-4b-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo base Kev: https://huggingface.co/jaredpalmer/kev-4b
