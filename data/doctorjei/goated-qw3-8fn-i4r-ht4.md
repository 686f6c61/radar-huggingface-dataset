# doctorjei/Goated-Qw3.8FN-I4R-HT4

## Resumen

Goated Qw3.8FN I4R-HT4 es una cuantizacion agresiva en formato GGUF del modelo Qwen3.8-Flash-Next, publicada por el usuario doctorjei. No es un modelo entrenado desde cero, sino una redistribucion de pesos del modelo base de Qwen en un formato propietario disenado para el runtime Goated, con expertos enrutados de 4 bits (I4R) almacenados en slabs alineados de 4 KiB para permitir streaming desde disco, y un tronco denso tambien en 4 bits (HT4). El objetivo es ejecutar un modelo de aproximadamente 51.200 millones de parametros totales en hardware con memoria limitada, como un AMD Strix Halo (gfx1151), manteniendo una calidad cercana a la de una tabla de embeddings de 8 bits.

La relevancia de esta publicacion reside en su enfoque de ingenieria de inferencia: separa los expertos enrutados en archivos con diseno de acceso por experto, incluye una tabla n-gram cuantizada en IQ4_NL que se lee de disco bajo demanda, y anade borradores de decodificacion especulativa (DFlash2 y MTP) para acelerar la generacion. El modelo conserva la modalidad image-text-to-text del modelo base, con un proyector de imagen en BF16.

El repositorio ocupa 171,5 GB y acumula 2.938 descargas. La licencia declarada es qwen-community-1.0, con el borrador DFlash2 bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y expertos enrutados (MoE), segun los metadatos del modelo base; no disponible el detalle completo |
| Parametros totales | 51.200.245.760 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; las pruebas de velocidad alcanzan 971K tokens de contexto |
| Tipos de cuantizacion | I4R (expertos enrutados, 4.125 bits por peso, rotacion de 128 puntos), HT4 (proyecciones densas), Q6_K (cabeza de salida), BF16 (normas y tensores pequenos), IQ4_NL (tabla n-gram), Q4_K_M (borrador DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta "other"); borrador DFlash2 bajo Apache 2.0 |
| Formato de pesos | GGUF (shards multiples, libreria gguf) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de transformer con atencion lineal y expertos enrutados, segun se deduce de las referencias de la model card a "routed experts", "shared experts", "attention" y "linear attention". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion de esta publicacion es exclusivamente de formato y runtime. Los expertos enrutados se cuantizan a 4 bits con una rotacion fija de 128 puntos (I4R), lo que da 4.125 bits por peso, y cada experto se empaqueta en un slab alineado a 4 KiB (layout I4R7S) de modo que una sola lectura carga un experto completo. Las proyecciones densas (atencion, atencion lineal y expertos compartidos) usan HT4, y la cabeza de salida usa Q6_K. La tabla n-gram por capa se cuantiza en IQ4_NL y se lee de disco segun se necesita, sin residir en memoria. El peso medio en runtime es de 4,27 bits por peso.

El runtime Goated (doctorjei/goated-halo, tag goated-0.2.20261220 o posterior) implementa streaming de expertos con cache en dispositivo configurable mediante `--stream-experts` y `--expert-cache-bytes N`, decodificacion especulativa con el borrador DFlash2 de incoai (Q4_K_M) y, opcionalmente, MTP. Los pesos no son cargables con llama.cpp ni con Gufo estandar, aunque el autor indica que esta enviando pull requests a Gufo upstream.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen3.8-Flash-Next.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj en BF16.
- Conversaciones multi-turno de contexto muy largo: las pruebas del autor alcanzan 971K tokens de contexto con reutilizacion de cache.
- Decodificacion especulativa con borrador DFlash2 (por defecto) y MTP opcional, con tasas de aceptacion del 73,5% al 82,3% en las pruebas publicadas.
- Streaming de expertos desde disco para ejecucion con memoria limitada, con respuestas identicas a las obtenidas con todos los expertos en memoria.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un modelo de 51.200 millones de parametros en hardware con memoria unificada limitada, como un AMD Strix Halo: el streaming de expertos permite mantener los pesos en disco y cargar solo los expertos activos en una cache dimensionada a la memoria disponible. Con una cache de 22 GiB se cachean 9.224 de 24.576 expertos con un 79,9% de aciertos de ruta, y con 44 GiB se alcanza el 93,5%.
- Conversaciones de agente de contexto muy largo: el modelo mantiene sesiones de hasta 971K tokens reutilizando la cache de conversacion y prefilando solo los tokens nuevos de cada turno, con un coste de prefill de 0,845 a 1,032 ms por token nuevo en las pruebas del autor.
- Asistentes multimodales de imagen y texto en local: el proyector mmproj-BF16 permite procesar imagenes junto con texto sin depender de servicios en la nube, siempre que el runtime Goated este instalado.
- Evaluacion de tecnicas de cuantizacion extrema: el repositorio publica curvas de NLL frente a una tabla FP8G de referencia, lo que lo convierte en un banco de pruebas para estudiar el impacto de cuantizar tablas de embeddings y expertos a 4 bits.
- Investigacion en decodificacion especulativa: la combinacion de DFlash2 y MTP con tasas de aceptacion medidas (73,5% a 82,3%) sirve para validar estrategias de borrador en modelos MoE grandes.
- Despliegue en entornos sin GPU de gran formato: el formato GGUF con streaming de expertos permite servir el modelo desde almacenamiento NVMe en equipos con 22-44 GiB de memoria, a costa de un ancho de banda de lectura de 51,9 a 155,8 MiB por token segun el tamano de cache.
- Pruebas de integracion de runtimes alternativos: dado que los pesos requieren Goated y no cargan en llama.cpp, son utiles para desarrolladores que evaluan la portabilidad de formatos GGUF personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye medidas de calidad en forma de NLL (nats por token, menor es mejor) comparando la tabla IQ4_NL de esta version con una tabla FP8G de 8 bits en la misma compilacion:

| Texto | Tokens | Tabla FP8G | Tabla IQ4_NL (esta version) | Diferencia |
|---|---:|---:|---:|---:|
| Prosa (wikitext-2 test) | 56.728 | 1,058562 | 1,062492 | +0,37% (+0,09% a +0,63%) |
| Codigo y documentacion (Gufo, 2026) | 58.142 | 1,883539 | 1,880029 | -0,19% (-0,29% a -0,08%) |
| Tesis (2020, tecnica mixta) | 52.166 | 1,733578 | 1,733338 | -0,01% (-0,05% a +0,03%) |

En tres novelas la tabla IQ4_NL empata con FP8G (diferencias entre -0,01% y +0,03%). Los intervalos son del 95% por bootstrap sobre bloques de 512 tokens.

Rendimiento medido en la version 0.1 (mismos valores de pesos en layout I4R128), Strix Halo (gfx1151), una sesion, contexto de 1M de tokens, cache KV q8_0, MTP y temperatura 0:

| Contexto | Turnos | Prefill (ms por token nuevo) | Decode (ms por token) | Aceptacion MTP |
|---|---:|---:|---:|---:|
| 46K, arranque en frio | 1 | 0,845 | - | - |
| hasta 128K | 9 | 0,930 | 14,64 | 73,5% |
| 128K a 256K | 12 | 0,954 | 12,83 | 79,9% |
| 256K a 404K | 14 | 1,032 | 12,31 | 82,3% |

En una ejecucion diurna con sesion de escritorio abierta, de 91 turnos y hasta 971K tokens de contexto, las respuestas fueron identicas byte a byte hasta el turno 33 y entre un 5% y un 11% mas lentas por condiciones de ejecucion.

Streaming de expertos (runtime 0.2, gfx1151, 20 de diciembre):

| Cache de expertos | Expertos cacheados | Aciertos de ruta | Lectura por token |
|---:|---:|---:|---:|
| 44 GiB | 18.545 de 24.576 | 93,5% | 51,9 MiB |
| 22 GiB | 9.224 de 24.576 | 79,9% | 155,8 MiB |

La velocidad con streaming no se ha medido todavia.

## Requisitos de hardware

- VRAM/memoria estimada: el peso medio en runtime es de 4,27 bits por peso sobre 51.200 millones de parametros, lo que da aproximadamente 27 GB solo para pesos; el repositorio completo ocupa 171,5 GB. Con streaming de expertos el modelo puede ejecutarse con cache de 22 GiB (9.224 expertos) o 44 GiB (18.545 expertos), segun las pruebas del autor.
- GPU recomendadas: las pruebas publicadas se realizaron en AMD Strix Halo (gfx1151) con memoria unificada. No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no hay datos publicados; el requisito de memoria (22-44 GiB de cache mas cache KV q8_0 para contextos de hasta 1M de tokens) excluye las GPU de consumo habituales salvo configuraciones con memoria unificada grande.
- Opciones de despliegue: exclusivamente el runtime Goated (doctorjei/goated-halo, tag goated-0.2.20261220 o posterior). llama.cpp y Gufo estandar no pueden cargar estos pesos actualmente.
- Latencia y throughput: en Strix Halo, decode de 12,31 a 14,64 ms por token (68 a 81 tokens por segundo) con MTP y contextos de 46K a 404K; prefill de 0,845 a 1,032 ms por token nuevo. Con streaming de expertos la velocidad no esta medida; la lectura por token es de 51,9 MiB con cache de 44 GiB y 155,8 MiB con cache de 22 GiB.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas de la misma categoria, ya que no hay benchmarks de tareas publicados ni informacion sobre los modelos competidores en la documentacion proporcionada. La unica referencia interna es la comparacion de la tabla IQ4_NL frente a la tabla FP8G de 8 bits del mismo modelo, descrita en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Goated Qw3.8FN I4R-HT4 | 51.200 millones | no disponible (probado hasta 971K) | qwen-community-1.0 | GGUF, solo runtime Goated |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia exclusiva del runtime Goated: los pesos no cargan en llama.cpp ni en Gufo estandar. El autor indica que esta enviando pull requests a Gufo, pero no hay garantia de soporte futuro.
- La velocidad con streaming de expertos no se ha medido; solo se conocen los aciertos de ruta y la lectura por token, que con cache de 22 GiB alcanza 155,8 MiB por token.
- La cuantizacion de la tabla n-gram a IQ4_NL introduce un coste de calidad medible en prosa (wikitext-2: +0,37% de NLL, con intervalo de +0,09% a +0,63%), aunque en codigo y documentacion mejora ligeramente (-0,19%).
- Los datos de rendimiento corresponden a la version 0.1 (mismos valores de pesos, layout I4R128) y a un unico hardware (Strix Halo, gfx1151); no hay mediciones para GPU de NVIDIA ni para otros aceleradores.
- La model card no documenta idiomas soportados, sesgos, riesgo de alucinacion ni capacidades de tool calling o agentes; no se puede asumir su disponibilidad en produccion.
- La licencia qwen-community-1.0 puede imponer restricciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar el modelo en produccion.
- La version 0.2 cambia la organizacion de archivos (dos shards principales en lugar de cuatro); es necesario descargar de nuevo los pesos y el archivo MTP y eliminar los shards antiguos.
- Los archivos deben mantenerse en una misma carpeta: el primer shard referencia la tabla n-gram y el runtime localiza los demas shards y el proyector de imagen junto a el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/doctorjei/Goated-Qw3.8FN-I4R-HT4
- Runtime Goated: https://github.com/doctorjei/goated-halo
- Borrador DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
