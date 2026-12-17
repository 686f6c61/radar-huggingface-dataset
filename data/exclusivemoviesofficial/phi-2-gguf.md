# ExclusiveMoviesOfficial/phi-2-GGUF

## Resumen

`ExclusiveMoviesOfficial/phi-2-GGUF` es un espejo de cuantizaciones en formato GGUF del modelo `microsoft/phi-2`, un transformer decoder-only de 2.779.683.840 parametros (aproximadamente 2,7B) publicado por Microsoft. El repositorio no entrena ni modifica el comportamiento del modelo: reencoda los pesos originales para que puedan ejecutarse en llama.cpp y en entornos sin framework de GPU.

El interes practico de este repositorio es disponer de tres variantes GGUF listas para usar: una re-codificacion en fp16 (5,56 GB), una cuantizacion q4_0 (1,60 GB) y una q2_k (1,11 GB), con hashes sha256 publicados por archivo. Esto permite desplegar phi-2 en portatiles, CPUs y GPUs de gama media sin necesidad de infraestructura de inferencia pesada.

Conviene subrayar que el autor no aporta evaluaciones propias: cualquier cifra de rendimiento publicada para phi-2 corresponde a los pesos originales en `microsoft/phi-2`, no a estas cuantizaciones. La licencia declarada en el repositorio es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: microsoft/phi-2) |
| Parametros totales | 2.779.683.840 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, q4_0, q2_k (GGUF) |
| Idiomas soportados | en |
| Licencia | MIT (heredada de microsoft/phi-2) |
| Formato de pesos | GGUF (llama.cpp) |

Archivos publicados en el repositorio:

| Archivo | Tamano (bytes) | sha256 |
|---|---|---|
| `phi-2-fp16.gguf` | 5.563.095.936 | `73bdcdb4babfd892749e597ca94c82dea33ab8f098670efb8060422884526185` |
| `phi-2-q4_0.gguf` | 1.602.468.736 | `918808ea8cbc698837a2377b6f1a64d4e588864fddb933d347c1bf41fa956ac5` |
| `phi-2-q2_k.gguf` | 1.109.719.936 | `a046f22b0a7ee27f977cb9d07841e5522d423d84617cb25808d0007118b52ac1` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `microsoft/phi-2`: un transformer decoder-only denso de aproximadamente 2,7B de parametros. Este repositorio no incluye informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo fases de RLHF o DPO; esos detalles pertenecen a la model card de `microsoft/phi-2` y no se reproducen aqui.

Lo relevante desde el punto de vista tecnico es que los tres archivos son reencodificaciones de los mismos pesos, fijados en la revision `810d367871c1d460086d9f82db8696f2e0a0fcd0` de `microsoft/phi-2`. El archivo fp16 es una conversion sin perdida a 16 bits; q4_0 y q2_k son cuantizaciones con perdida que reducen el tamano a cambio de una degradacion de la calidad de salida. El repositorio no registra que version del conversor ni que comando se empleo para generarlos, lo que dificulta reproducir exactamente el proceso.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y respuesta a preguntas, heredados del modelo base phi-2.
- Generacion de codigo y matematicas, segun las capacidades del modelo original.
- Ejecucion local mediante llama.cpp y runtimes compatibles con GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles sin GPU: la variante q4_0 (1,60 GB) permite cargar el modelo en memoria RAM y ejecutarlo con llama.cpp en CPU, adecuado para prototipos y pruebas offline.
- Despliegue en dispositivos con poca memoria: q2_k (1,11 GB) reduce aun mas el requisito de memoria, util cuando el espacio es la restriccion principal y se acepta una perdida de calidad mayor.
- Evaluacion comparativa de cuantizaciones: disponer de fp16, q4_0 y q2_k del mismo modelo facilita medir el impacto de la cuantizacion en la calidad de salida sobre una misma tarea.
- Integracion en pipelines de generacion de codigo en local: al ser un modelo de 2,7B en ingles, puede usarse como asistente de autocompletado o generacion de fragmentos en entornos sin conexion.
- Chatbots y asistentes basicos en ingles: el tamano reducido permite servir respuestas de baja latencia en hardware modesto para casos de uso no criticos.
- Educacion y experimentacion: el repositorio sirve para estudiar el formato GGUF, el proceso de cuantizacion y el despliegue con llama.cpp sin requerir pesos de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara explicitamente que no publica ninguna cifra de benchmark, precision o calidad propia, y que no debe inferirse el rendimiento de las cuantizaciones a partir de los resultados publicados para el modelo base.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun tamano de archivo): aproximadamente 5,6 GB para fp16, 1,6 GB para q4_0 y 1,1 GB para q2_k, mas el overhead del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada; al ser un modelo de 2,7B, cabe en GPUs consumer de gama media, pero no se especifican modelos concretos.
- Cabe en GPU consumer: si, en principio cualquier GPU con memoria suficiente para el archivo elegido (por ejemplo, la variante q4_0 en GPUs de 4 GB o mas), aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otros runtimes compatibles con GGUF no se enumeran en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ExclusiveMoviesOfficial/phi-2-GGUF` | 2,78B | no disponible | MIT | GGUF | Cuantizaciones de phi-2 |
| `microsoft/phi-2` | 2,78B | no disponible | MIT | safetensors | Modelo base original |
| `ExclusiveMoviesOfficial/phi-2` | 2,78B | no disponible | MIT | safetensors | Republicacion byte-identica de los pesos base |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones q4_0 y q2_k son con perdida: su salida difiere de la del modelo a precision completa y la degradacion es mayor en q2_k.
- El repositorio no publica evaluaciones propias; no deben atribuirse a estas cuantizaciones los resultados de benchmarks de `microsoft/phi-2`.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado.
- No se documenta la longitud de contexto soportada en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de 2,7B; no se aportan datos especificos sobre sesgos.
- La licencia MIT del modelo base se reproduce en el repositorio, pero la model card incluye una clausula que declara los pesos como propiedad de Exclusive Movies LTD; conviene revisar el texto completo antes de un uso comercial.
- No se registra la version del conversor ni el comando usado para generar los GGUF, lo que limita la reproducibilidad.
- No se documentan capacidades de tool calling, agentes ni vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/phi-2-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-2
- Licencia del modelo base: https://huggingface.co/microsoft/phi-2/blob/main/LICENSE
- Republicacion de pesos base: https://huggingface.co/ExclusiveMoviesOfficial/phi-2
