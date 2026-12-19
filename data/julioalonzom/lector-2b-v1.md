# julioalonzom/lector-2b-v1

## Resumen

`lector-2b-v1` es un modelo de vision-lenguaje especializado en OCR diplomatico de paginas completas de impresos latinos historicos (siglos XVI a XX), desarrollado por julioalonzom como un fine-tune completo de `Qwen/Qwen3.5-2B`. Su salida no es texto plano, sino Markdown estructurado con notas al pie (`^[...]`), notas marginales (`^[⟦M⟧ ...]`) y continuaciones de notas (`⟦CONTINUED-NOTE⟧`), lo que lo hace directamente consumible por pipelines editoriales y de humanidades digitales.

El modelo tiene 2.213.241.664 parametros en `bfloat16`, se distribuye bajo licencia Apache 2.0 y esta entrenado durante 2 epocas sobre 3.732 paginas y 2.000 lineas de latin historico, con la cara mas larga de la imagen redimensionada a 1280 px. Su relevancia actual es acotada pero clara: cubre un nicho (transcripcion diplomatica de impresos escolasticos latinos) que los VLM generalistas resuelven mal, y lo hace con un modelo de 2B desplegable en hardware modesto.

Conviene senalar que el propio autor lo marca como **superseded** por `julioalonzom/lector-4b-v2`, que reduce el error en impresos latinos de epoca moderna temprana y moderna, sube la resolucion de entrada a 1600 px y preserva de forma nativa la `ſ` larga. Este checkpoint se mantiene online para reproducir resultados de benchmark anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer, derivada de Qwen3.5-2B (detalles internos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 2.213.241.664 (2,21 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en `bfloat16` |
| Idiomas soportados | Latin (`la`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (libreria `transformers`); tamano del repo 4,4 GB |
| Pipeline | `image-text-to-text` |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Resolucion de entrada | Lado mas largo a 1280 px; `min_pixels=256*32*32`, `max_pixels=1280*1280` |
| Dataset de entrenamiento | 3.732 paginas + 2.000 lineas de latin historico; benchmark `julioalonzom/lector-bench` |
| Decodificacion recomendada | `bfloat16`, greedy (`temperature=0`, `repetition_penalty=1.0`), `max_new_tokens=3500`, `enable_thinking=False` |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (no LoRA ni adaptador) del checkpoint `Qwen/Qwen3.5-2B` en `bfloat16`, lo que implica que tanto el codificador visual como el decodificador de lenguaje del modelo base fueron actualizados. La model card no detalla la arquitectura interna del backbone (numero de capas, dimensiones, mecanismo de atencion ni detalles del proyector vision-lenguaje), por lo que esos datos deben consultarse en la documentacion de Qwen3.5-2B.

El entrenamiento consistio en 2 epocas sobre 3.732 paginas de impresos latinos historicos y 2.000 lineas sueltas, con el mismo dataset y el mismo prompt que `lector-4b-v1`, y con la imagen redimensionada a 1280 px en su lado mas largo. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el objetivo declarado es una tarea de transcripcion supervisada. Una decision de diseno destacable es la normalizacion de la `ſ` larga a `s`, que simplifica la salida pero limita la fidelidad diplomatica estricta.

## Capacidades

- Transcripcion OCR diplomatica de paginas completas de impresos latinos historicos (siglos XVI a XX), no solo de lineas aisladas.
- Generacion de Markdown estructurado con notas al pie (`^[...]`), notas marginales (`^[⟦M⟧ ...]`) y notas continuadas (`⟦CONTINUED-NOTE⟧`).
- Manejo de tipografia historica latina, con normalizacion de `ſ` larga a `s`.
- Entrada multimodal imagen-texto: requiere una unica pagina en vertical, en RGB, con la imagen acompanada de un turno de usuario de texto (el `prompt.txt` del repositorio, usado literalmente).
- Capacidad conversacional heredada del pipeline `image-text-to-text` del modelo base, aunque el uso previsto es de un solo turno por pagina.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision general fuera del dominio OCR ni audio.
- El modo de pensamiento se desactiva explicitamente (`enable_thinking=False`) en la configuracion de decodificacion recomendada.

## Casos de uso

- Digitalizacion de fondos antiguos en bibliotecas y archivos: el modelo procesa paginas completas de impresos escolasticos latinos y devuelve Markdown con notas al pie y marginales ya separadas estructuralmente, lo que reduce el trabajo de marcado posterior en plataformas de humanidades digitales.
- Edicion critica y filologia: la salida con `^[...]` y `^[⟦M⟧ ...]` permite reconstruir el aparato de notas de ediciones antiguas sin post-procesado manual de la maquetacion, util para generar ediciones diplomaticas de referencia.
- Reproduccion de resultados de investigacion: al estar mantenido online como checkpoint historico, sirve para replicar exactamente las cifras de `lector-bench` v0 publicadas por el autor, algo necesario en trabajos comparativos de OCR historico.
- Procesamiento por lotes en infraestructura modesta: con 2,21 B de parametros en `bfloat16` (repo de 4,4 GB), cabe en una unica GPU de gama media-alta y permite digitalizar lotes de paginas sin depender de APIs externas ni de modelos de decenas de miles de millones de parametros.
- Entrenamiento de modelos derivados o distillation: al ser un fine-tune completo con licencia Apache 2.0, puede usarse como punto de partida o como profesor para destilar un modelo especifico de una coleccion concreta (por ejemplo, un fondo de una sola imprenta o siglo).
- Extraccion de texto para motores de busqueda academica: la salida Markdown normalizada (con `ſ` a `s`) es directamente indexable, lo que facilita busqueda full-text sobre corpus latinos digitalizados.
- Preprocesado de corpus para entrenamiento de modelos de latin: las transcripciones generadas pueden alimentar corpus de entrenamiento o evaluacion de modelos de lenguaje en latin, con la ventaja de que el formato de notas ya viene etiquetado.

## Benchmarks y rendimiento

Evaluacion sobre `lector-bench` v0, con `md_cer` plegado y aplicando el guardia de bucles (`lector.prompts.unloop`):

| Split | `md_cer` | `omit30` / `insert30` | Notas marginales |
|---|---:|---:|---:|
| Split publico (86 paginas) | 0,066 | 6 / 3 | 48 / 103 |
| Todo `v0` (146 paginas, incluye split privado) | 0,092 | No disponible | No disponible |

Rendimiento por tipo de impreso segun la model card:

| Tipo de impreso | `md_cer` |
|---|---:|
| Impresos modernos (siglos XIX-XX) | 0,002 - 0,04 |
| Banez 1602 (impreso moderno temprano denso) | 0,449 |
| Alvarez 1610 | 0,053 |

No se han publicado en la informacion disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: en torno a 4,5-5 GB solo para pesos (2,21 B x 2 bytes), mas el coste de las activaciones y del codificador visual; con `max_pixels=1280*1280` y `max_new_tokens=3500` el pico realista se situa aproximadamente entre 6 y 10 GB.
- GPU recomendadas: cualquier GPU con 8-12 GB o mas de VRAM es suficiente; encajan RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10G, L4, A100 y H100. En A100/H100 el modelo queda muy sobredimensionado en memoria y el cuello de botella pasa a ser el preprocesado de imagen.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en `bfloat16`; con cuantizacion a 8 bits o 4 bits (no documentada por el autor, pero aplicable via `bitsandbytes` o similares) podria bajar a rangos de 3-4 GB, aunque no hay cifras verificadas.
- Opciones de despliegue: `transformers` es la via documentada (el modelo usa `library_name: transformers` y esta marcado como `endpoints_compatible`). El soporte en vLLM, TGI, llama.cpp u Ollama no esta documentado en la informacion disponible; al ser un VLM con `safetensors`, las opciones mas directas son `transformers` y servidores compatibles con el pipeline `image-text-to-text`.
- Latencia y throughput: no disponibles. La decodificacion es greedy con `max_new_tokens=3500`, por lo que el coste por pagina depende del numero de tokens generados; no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en OCR historico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `julioalonzom/lector-2b-v1` | 2,21 B | No disponible | `md_cer` 0,066 en split publico de `lector-bench` v0 (86 paginas) | Apache 2.0 | Hugging Face |
| `julioalonzom/lector-4b-v2` | No disponible en la informacion proporcionada (la nomenclatura sugiere ~4 B) | No disponible | Segun el autor, error sustancialmente menor en impresos latinos de epoca moderna temprana y moderna; 1600 px de resolucion; preserva `ſ` larga | No disponible en la informacion proporcionada | Hugging Face |
| `julioalonzom/lector-4b-v1` | No disponible en la informacion proporcionada | No disponible | Entrenado con el mismo dataset y prompt que `lector-2b-v1` | No disponible en la informacion proporcionada | Hugging Face |
| `Qwen/Qwen3.5-2B` (modelo base) | ~2 B | No disponible | No especializado en OCR diplomatico latino; no hay cifras en `lector-bench` en la informacion disponible | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos OCR generalistas (por ejemplo, familias tipo Donut, TrOCR o VLM de proposito general) sobre `lector-bench`, por lo que la comparativa se limita a la propia familia `lector` y al modelo base.

## Limitaciones y advertencias

- Checkpoint marcado como **superseded** por `lector-4b-v2`: para uso nuevo se recomienda el modelo sucesor, y este solo deberia emplearse para reproducir resultados anteriores.
- Normaliza la `ſ` larga a `s`, por lo que no sirve para transcripcion diplomatica estricta que exija preservar esa grafia.
- Propenso a bucles de repeticion en impresos modernos tempranos densos, notas al pie en griego y paginas cortas de final de libro; la model card exige aplicar el guardia `lector.prompts.unloop` en post-procesado.
- Degrada de forma marcada en impresos modernos tempranos densos: `md_cer` de 0,449 en Banez 1602 frente a 0,002-0,04 en impresos de los siglos XIX-XX.
- Emite ocasionalmente `⟦R⟧` dentro de etiquetas de nota marginal; debe tratarse como marcador de nota marginal (`⟦M⟧`).
- Idioma unico: latin (`la`). No hay soporte documentado para castellano, frances, aleman ni otras lenguas, ni para manuscritos.
- Entrada restringida a una unica pagina en vertical; los pliegos dobles deben dividirse por el pliegue antes de la inferencia.
- Requiere usar literalmente el `prompt.txt` del repositorio como turno de usuario; desviarse de ese prompt no esta validado.
- Riesgo de alucinacion en regiones densas o de baja calidad: no hay en la informacion disponible datos de tasas de insercion/omision mas alla de `omit30`/`insert30` (6/3) en el split publico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B y las condiciones de su licencia deben verificarse antes de explotacion comercial.
- No hay informacion sobre sesgos, datos de entrenamiento mas alla del recuento de paginas y lineas, ni evaluacion fuera de `lector-bench`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julioalonzom/lector-2b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo sucesor: https://huggingface.co/julioalonzom/lector-4b-v2
- Checkpoint hermano: https://huggingface.co/julioalonzom/lector-4b-v1
- Dataset de benchmark: https://huggingface.co/datasets/julioalonzom/lector-bench
- Codigo y evaluacion: https://github.com/julioalonzom/lector
