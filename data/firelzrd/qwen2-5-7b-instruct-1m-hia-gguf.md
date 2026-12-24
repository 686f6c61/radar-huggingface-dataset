# firelzrd/Qwen2.5-7B-Instruct-1M-HIA-GGUF

## Resumen

Qwen2.5-7B-Instruct-1M-HIA-GGUF es una cuantizacion GGUF del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, publicada por el usuario firelzrd para su uso con HIA (Hierarchical Indexed Attention). HIA es un mecanismo de atencion dispersa (sparse attention) aplicado en el propio motor de inferencia, sin modificar los pesos del modelo, que acelera drasticamente la generacion con contextos muy largos en llama.cpp sobre GPUs NVIDIA (CUDA) y AMD (HIP).

El modelo base es un transformer denso de 7.6 mil millones de parametros con una ventana de contexto de hasta 1 millon de tokens, orientado a generacion de texto conversacional en ingles. La aportacion de esta publicacion no es un modelo nuevo, sino un empaquetado especifico: el fichero `IQ4_NL.gguf` es una copia exacta de la cuantizacion publicada por bartowski, y la aceleracion proviene de la rama `hia-llama` del proyecto hiattn.

Es relevante ahora porque permite ejecutar contextos de 256k a casi 1M de tokens en hardware de consumo (por ejemplo, una RTX 3090) con velocidades de decodificacion muy superiores a la atencion completa: segun el autor, 73 tokens/s a 262k frente a 13.4 tokens/s con atencion completa en q8_0. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con atencion dispersa jerarquica HIA aplicada en el motor de inferencia |
| Parametros totales | 7.615.616.512 (7.6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) segun el modelo base; el ejemplo de uso del autor configura `-c 262144` |
| Tipos de cuantizacion | IQ4_NL (la publicada en este repo); el modelo base dispone de otras cuantizaciones GGUF por bartowski |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp con rama hia-llama) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2.5-Instruct-1M, con 7.6 mil millones de parametros y soporte nativo de contextos de hasta 1 millon de tokens mediante tecnicas de extension de contexto del modelo base. Los pesos de esta publicacion no han sido reentrenados ni modificados: se trata de una copia literal de la cuantizacion IQ4_NL de bartowski (revision `381ac20`), del mismo modo que se cubre con la licencia Apache 2.0.

La innovacion tecnica reside fuera de los pesos: HIA (Hierarchical Indexed Attention) es un mecanismo de atencion dispersa training-free que se ejecuta dentro de llama.cpp. Fragmenta el KV cache en grupos, planos y sub-bloques (parametros `HIATTN_READ_GROUPS`, `HIATTN_PLANES`, `HIATTN_ALIKE`, `HIATTN_SUBS`) y restringe la atencion a un subconjunto indexado de tokens, reduciendo el coste cuadratico de la atencion en secuencias largas. El autor indica que en un llama.cpp sin HIA los pesos se comportan como un GGUF normal con atencion completa. No se proporcionan detalles sobre el dataset de entrenamiento ni sobre fases de RLHF o DPO del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con contextos de hasta 1M de tokens en el modelo base.
- Comprension de contextos largos: el autor reporta que a 256k tokens HIA recupera 119 de 120 codigos ocultos frente a 120 con atencion completa, lo que indica una recuperacion practicamente intacta a esa escala.
- Razonamiento y seguimiento de instrucciones heredados de la linea Qwen2.5-Instruct-1M.
- Integracion con llama-server y API compatible con endpoints OpenAI (`endpoints_compatible`), lo que permite usar el servidor en pipelines existentes.
- Aceleracion especifica de decodificacion en contextos largos mediante HIA en GPUs NVIDIA y AMD.
- No se especifican en la informacion disponible capacidades de tool calling, agentes, vision o audio.

## Casos de uso

- Analisis de documentos muy largos: procesar libros tecnicos, expedientes o normativas de cientos de miles de tokens en una sola pasada, aprovechando que HIA mantiene una decodificacion de decenas de tokens/s a 262k.
- Revision de repositorios de codigo completos: cargar varios ficheros fuente en el contexto para preguntas cruzadas y deteccion de dependencias, con un coste de memoria manejable gracias a la cuantizacion IQ4_NL.
- Resumen y extraccion de informacion sobre transcripciones extensas: actas, audiencias o entrevistas de horas convertidas a texto, donde el modelo responde sobre fragmentos dispersos sin truncar.
- Asistente de investigacion sobre corpus personales: busquedas semistaticas y preguntas sobre colecciones de articulos o notas almacenadas en un fichero de contexto persistente con `-np 1`.
- Servidor local compatible con OpenAI para prototipos: el modelo expone `endpoints_compatible`, lo que permite sustituir una API remota en desarrollos locales con contextos muy superiores a los habituales en hardware de consumo.
- Pruebas de evaluacion de atencion dispersa: el propio repositorio sirve para medir la tasa de recuperacion de informacion (codigos ocultos) con HIA frente a atencion completa en distintas longitudes de contexto.
- Despliegue en estaciones con una unica RTX 3090: el autor reporta 73 tokens/s a 262k con HIA frente a 13.4 con atencion completa en q8_0, lo que hace viables aplicaciones interactivas sobre contextos de 256k en una sola GPU.

## Benchmarks y rendimiento

El autor publica resultados de velocidad de generacion (tokens/s) medidos en RTX 3090, con una GPU salvo indicacion:

| Contexto | Atencion completa, q8_0 | Atencion completa, f16 | HIA, q8_0 |
|---|---|---|---|
| 131k | 26.3 | 67.6 | 78.9 |
| 262k | 13.4 | 42.9 | 73.0 |
| 512k | 7.2 (2 GPU) | 25.4 (2 GPU) | 70.2 (2 GPU), 66.0 |
| 993k | 3.6 (2 GPU) | no cabe | 47.0 |

Resultados de recuperacion de informacion (codigos ocultos):

| Contexto | HIA | Atencion completa |
|---|---|---|
| 256k | 119/120 | 120/120 |
| ~1M | 0/40 | 0/40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4.4 GB, coherente con una cuantizacion IQ4_NL de un modelo de 7.6B; el KV cache es el factor dominante a partir de 128k (usando `-ctk q8_0 -ctv q8_0` como en el ejemplo del autor).
- GPUs recomendadas: RTX 3090 segun las mediciones del autor (una GPU hasta 262k; dos GPU para 512k en atencion completa y opcionalmente para 993k).
- Compatibilidad: NVIDIA (CUDA) y AMD (HIP) mediante la rama `hia-llama` de haittn.
- Si cabe en GPU de consumo: si, el fichero de pesos cabe en una GPU de 8-12 GB; a 262k y mas el KV cache empuja los requisitos por encima, segun la configuracion de cuantizacion del cache.
- Opciones de despliegue: unicamente llama.cpp con la rama `hia-llama` del proyecto hiattn (mediante `build/bin/llama-server`); en un llama.cpp sin HIA funciona como GGUF estandar con atencion completa. La opcion `-np 1` es obligatoria porque HIA requiere un unico texto en cache.
- Latencia y throughput: segun la tabla anterior (78.9 tokens/s a 131k, 73.0 a 262k, 47.0 a 993k con HIA).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (contexto largo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-1M-HIA-GGUF (este) | 7.6B | hasta 1M | 73 tok/s a 262k (HIA, 1 GPU) | Apache 2.0 | Hugging Face, requiere rama hia-llama de haittn |
| Qwen2.5-7B-Instruct-1M (original, GGUF de bartowski) | 7.6B | hasta 1M | 13.4 tok/s a 262k (atencion completa q8_0) | Apache 2.0 | Hugging Face, llama.cpp estandar |
| Qwen2.5-7B-Instruct (sin 1M) | 7.6B | 128k | no disponible | Apache 2.0 | Hugging Face, ampliamente soportado |
| Gemma 2 9B | 9B | 8k | no aplica (contexto corto) | Gemma terms | Hugging Face |

Los datos de rendimiento de los modelos comparables en la tabla proceden unicamente de las mediciones del autor para las dos variantes de Qwen2.5-7B-Instruct-1M; no se dispone de cifras verificadas de los demas.

## Limitaciones y advertencias

- Aproximadamente 1M de tokens el modelo no recupera informacion (0/40 en la prueba del autor): se necesita Dual Chunk Attention, que llama.cpp no implementa.
- El modelo esta etiquetado solo para ingles; el rendimiento en otros idiomas no esta verificado en esta publicacion.
- `-np 1` es obligatorio con HIA: no se puede paralelizar el procesamiento de varias secuencias en un mismo servidor.
- Requiere compilar y usar una rama especifica de llama.cpp (`hia-llama`); no funciona con Ollama, vLLM ni TGI en la informacion disponible.
- La cuantizacion IQ4_NL introduce perdida de precision respecto al modelo en bf16/f16; los resultados de recuperacion estan medidos con esta cuantizacion.
- Riesgo de alucinacion en contextos muy largos cuando la informacion esta repartida en extremos opuestos del contexto, agravado por la atencion dispersa a partir de 512k.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar tambien las condiciones del modelo base Qwen2.5-7B-Instruct-1M, que comparte licencia.
- El modelo es una copia de la cuantizacion de bartowski; los issues de calidad de los pesos deben reportarse en origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/firelzrd/Qwen2.5-7B-Instruct-1M-HIA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Cuantizacion original: https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-1M-GGUF
- Codigo hiattn: https://github.com/firelzrd/hiattn
- Rama hia-llama: https://github.com/firelzrd/hiattn/tree/hia-llama
- Documentacion de HIA: https://github.com/firelzrd/hiattn/blob/hia-llama/docs/hiattn.md
- Paper (ingles): https://github.com/firelzrd/hiattn/releases/latest/download/hia_en.pdf
- Paper (japones): https://github.com/firelzrd/hiattn/releases/latest/download/hia_ja.pdf
