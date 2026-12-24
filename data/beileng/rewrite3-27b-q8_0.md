# beileng/rewrite3-27b-q8_0

## Resumen

rewrite3-27b-q8_0 es una cuantizacion GGUF Q8_0 de rewrite3-27B, un modelo de generacion de texto especializado en la reescritura de novelas web en chino. Lo publica el usuario beileng en Hugging Face y deriva del modelo base Qwen/Qwen3.8-27B, que aporta los 27.320.697.856 parametros de peso completos registrados en los metadatos del Hub. El problema que aborda es concreto: reescribir borradores con "sabor AIGC" para convertirlos en texto fluido, con estilo propio del autor y sin copiar literalmente el original.

El modelo se apoya en tres mecanismos propios: una cadena de razonamiento especializada en reescritura que mejora la generalizacion, un discriminador externo de calidad (el conjunto JEVnovel, con un evaluador de sentencias de 0,8B que puntua la probabilidad de que una frase sea "masiva de IA") y un modulo MTP (multi-token prediction) afinado para decodificacion especulativa que aumenta los tokens por segundo. El repositorio ocupa 29,0 GB y esta licenciado bajo Apache 2.0.

Su relevancia actual radica en que es la variante casi sin perdida de la familia GGUF: segun el autor, es la mas cercana a BF16 dentro de ese formato, por lo que sirve de peso de referencia para servir el modelo con llama.cpp en entornos locales sin renunciar a la calidad de la version de precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.8-27B, con modulo MTP embebido (`blk.64.nextn.*`) |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible en la informacion del repositorio; el ejemplo de arranque usa `-c 16384` |
| Tipos de cuantizacion | Q8_0 (este repositorio, GGUF). Otras variantes publicadas: BF16, FP8 W8A8, NVFP4 W4A4, IQ4_XS, Q4_K_M, Q3_K_M |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con etiqueta tambien `compressed-tensors`; biblioteca declarada: transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 27,32B parametros heredado de Qwen/Qwen3.8-27B, al que se le ha incorporado un modulo MTP (multi-token prediction) afinado especificamente para esta tarea. El archivo GGUF incluye la cabecera MTP dentro del propio fichero (`blk.64.nextn.*`), de modo que llama.cpp puede usar decodificacion especulativa con `--spec-type draft-mtp` sin un modelo borrador separado. La cuantizacion es Q8_0, es decir, 8 bits con escala por bloque; el autor la describe como el nivel "casi sin perdida" de la familia GGUF.

No se detallan en la model card los datos de entrenamiento (numero de tokens, composicion del dataset ni uso de RLHF/DPO). Si se describen dos innovaciones tecnicas: una cadena de razonamiento ("thinking") especializada en reescritura para mejorar la generalizacion y un discriminador externo, JEVnovel, que puntua a nivel de frase la probabilidad de que el texto sea "de IA" y se utiliza como senal de calidad durante el proceso de reescritura. El autor indica que el propio README se genero en gran parte con rewrite3.

## Capacidades

- Generacion de texto en chino orientada a reescritura creativa de novelas web.
- Cadena de razonamiento interna (etiquetas think) especializada en tareas de reescritura.
- Control de plagio estricto: restriccion dura de no copiar mas de 15 caracteres consecutivos del original; el autor reporta metricas de "desviacion del texto fuente" y de solapamiento literal maximo.
- Decodificacion especulativa via MTP integrado, con hasta 3 tokens borrador (`--spec-draft-n-max 3`).
- Evaluacion de calidad asistida: el backend asociado integra `locate` para localizar el cuerpo de texto y JEVnovel para puntuacion sentencia por sentencia.
- Integracion en modo conversacional (etiqueta `conversational`) y compatible con endpoints.
- Integracion mediante API con el backend `bei-leng/rewrite` y con SillyTavern.

## Casos de uso

- Reescritura de borradores de novelas web generados por IA: el modelo toma un capitulo con "sabor AIGC" y lo reescribe manteniendo la trama pero rompiendo los cliches; el backend `locate` + JEVnovel puntua el resultado antes de devolverlo.
- Deshumanizacion de texto para plataformas de ficcion china: dado que JEVnovel mide la probabilidad de que las frases parezcan generadas por IA, el modelo sirve para producir texto con huella humana y reducir el riesgo de deteccion automatica.
- Localizacion y reescritura de guiones o relatos: util para autores que quieren reescribir sus propios textos con un estilo mas propio sin que el modelo copie el original, gracias a la restriccion de 15 caracteres consecutivos.
- Integracion en asistentes de escritura (SillyTavern): el backend permite conectar el modelo a la interfaz del "tavern" chino para reescribir respuestas en tiempo real durante una partida.
- Servicio de reescritura via API: exposicion del endpoint HTTP del backend `bei-leng/rewrite` para que otras aplicaciones (editores, CMS) consuman la reescritura como servicio.
- Generacion aumentada de ficcion por lotes: con MTP habilitado y 16K de contexto, procesar capitulos largos en local en una GPU de 32-48 GB, aprovechando los tokens por segundo extra de la decodificacion especulativa.
- Evaluacion automatica de la calidad de nuestros propios textos: usar JEVnovel (evaluador 0,8B) como filtro de calidad antes de publicar contenido generado.

## Benchmarks y rendimiento

El autor publica una tabla comparativa entre formatos de cuantizacion con la misma consulta de seis prompts, misma maquina y KV cache en bf16. La columna JEV es la probabilidad media a nivel de frase de "sabor IA" (mas bajo es mejor); 0,08 o menos se considera limpio, 0,08-0,12 es el rango normal de reescritura y a partir de 0,2 es evidente. Los tiempos incluyen el proceso de razonamiento y el texto completo.

| Formato | JEV medio (menor) | Desviacion del texto fuente (mayor) | Copia consecutiva maxima (car.) | Copia total | Longitud del texto | Muestras demasiado largas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |
| Q8_0 (GGUF) | — | — | — | — | — | — | — |

El autor concluye que FP8 es la variante preferente, IQ4_XS es casi el doble de rapida con JEV solo ligeramente peor y NVFP4 tiene ventaja de memoria en Blackwell pero peor JEV. No se han publicado resultados de benchmarks en la informacion disponible para Q8_0, BF16, Q3_K_M, Q4_K_M ni IQ3_XS.

## Requisitos de hardware

- VRAM estimada para Q8_0: 29,0 GB (27,05 GiB) solo para los pesos; con contexto de 16K y KV cache en bf16 hay que sumar varios GB adicionales.
- GPU recomendadas: una GPU con 48 GB (A6000, L40S) o H100 80 GB para servir con holgura; en 32 GB (RTX 5090 32GB) entra el fichero de pesos pero queda muy poco margen para el KV cache.
- No cabe en GPU de consumo de 16/24 GB en Q8_0; para esas tarjetas el autor remite a IQ4_XS (15,5 GB) o Q4_K_M (17,0 GB) y avisa de que Q4_K_M no entra en 16 GB y que para ese caso conviene IQ4_XS.
- Despliegue: llama.cpp con soporte MTP (nightly b12374 o superior) mediante `llama-server -m rewrite3-27b-Q8_0.gguf -c 16384 --n-gpu-layers 99 --spec-type draft-mtp --spec-draft-n-max 3`. Para vLLM el autor recomienda cambiar a los repositorios BF16, FP8 o NVFP4.
- Latencia/throughput: no hay cifras concretas para Q8_0; como referencia, IQ4_XS con MTP hicieron seis prompts largos en 41 s de media y FP8 en 71 s.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rewrite3-27b-q8_0 (este) | 27,32 B | Ocho bits GGUF Q8_0 | No disponible (ejemplo: 16K) | Solo comparativa interna de cuantizaciones (JEV) | Apache 2.0 | HF y ModelScope |
| rewrite3-27b-fp8 | Igual | FP8 W8A8, 35,9 GB | No disponible | JEV 0,0966 | Apache 2.0 | HF y ModelScope |
| rewrite3-27b-iq4xs | Igual | 4 bits GGUF, 15,5 GB | No disponible | JEV 0,0982 | Apache 2.0 | HF y ModelScope |
| Qwen/Qwen3.8-27B (base) | 27 B | BF16 y derivadas | No disponible | No disponible | No disponible en esta ficha | HF |

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado para chino; no se aportan garantias de calidad en castellano u otros idiomas.
- Riesgo de "inflado" de longitud: en la evaluacion del autor, FP8 produjo 3 de 6 respuestas mas largas que la entrada; para evitarlo hay que fijar en la peticion de sistema una longitud maxima estricta.
- La modelo card no documenta sesgos, datos de entrenamiento ni protocolo completo de evaluacion; la metrica JEV es propia del autor y no un benchmark publico estandarizado.
- Riesgo de alucinacion en reescritura creativa: no hay metricas de fidelidad factual publicadas, solo de fidelidad a la forma del texto.
- En Q8_0 no se ha ejecutado la evaluacion JEV de seis prompts; el comportamiento real del conciso es una extrapolacion del autor respecto a FP8/IQ4_XS.
- La licencia es Apache 2.0, permitida para uso comercial; no obstante, se recomienda verificar que el modelo base Qwen/Qwen3.8-27B tenga la misma licencia y condiciones.
- El nombre de repositorio con 246 descargas y un solo "like" indica un proyecto de autor individual temprano; la actualizacion mas reciente es del 23-12-2026 y las variantes Q3/Q4 rectangular aun no se han medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite3-27b-q8_0
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Variante BF16: https://huggingface.co/beileng/rewrite3-27b-bf16
- Variante FP8: https://huggingface.co/beileng/rewrite3-27b-fp8
- Variante NVFP4: https://huggingface.co/beileng/rewrite3-27b-nvfp4
- Variante IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs
- Variante Q4_K_M: https://huggingface.co/beileng/rewrite3-27b-q4km
- Variante Q3_K_M: https://huggingface.co/beileng/rewrite3-27b-q3km
- ModelScope (misma organizacion "alkaid55555"): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q8_0
