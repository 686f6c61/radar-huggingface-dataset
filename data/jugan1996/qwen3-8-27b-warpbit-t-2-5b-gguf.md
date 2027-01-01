# Jugan1996/Qwen3.8-27B-WarpBit-T-2.5b-GGUF

## Resumen

Qwen3.8-27B-WarpBit-T-2.5b-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen3.8-27B, publicada por el usuario Jugan1996 y creada con el esquema de cuantizacion WarpBit (variante `T-2.5b`). El repositorio empaqueta el backbone de lenguaje en un unico fichero de 12,70 GiB acompanado de un proyector visual alineado (`mmproj`, 308,35 MiB), lo que habilita entradas multimodales de imagen ademas de texto.

El modelo conserva 25.237.448.608 parametros en los metadatos del Hub, con licencia Apache-2.0. Su relevancia practica radica en el perfil de ejecucion verificado por el autor: 13,28 GiB de VRAM pico en texto sobre una NVIDIA L4 de 24 GB, con 14,76 tok/s de decodificacion y 669,4 tok/s de prefill para 2048 tokens. Eso lo situa en el rango de GPUs de consumo de 16 GB o mas, algo especialmente util para un modelo de escala 27B con capacidad multimodal.

El perfil de calidad reportado es WikiText-2 PPL 7,86 en evaluacion completa y 6,39 con `8x2048`, y la torre visual asociada iguala la salida BF16 en 4 de 4 casos, con `top1` del 98,96%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita; el tag `qwen3_5` y la nomenclatura del modelo apuntan a la familia Qwen3, pero la model card no detalla la arquitectura interna |
| Parametros totales | 25.237.448.608 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; la model card menciona una evaluacion con ventana de `8x2048` tokens |
| Tipos de cuantizacion | WarpBit `T-2.5b` para el backbone de lenguaje y WarpBit `H-5.5b` para el proyector visual (`mmproj`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico para el backbone y fichero `mmproj` separado para vision) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. Lo que si se detalla es el proceso de compresion: el backbone de lenguaje se transforma a una representacion WarpBit etiquetada como `T-2.5b` (12,70 GiB) y el proyector visual se comprime con la variante `H-5.5b` (308,35 MiB), manteniendose alineado con el backbone para aceptar imagenes como entrada. El resultado es una distribucion de un solo fichero principal mas el `mmproj`, pensada para runtimes que consumen GGUF adicionales de proyeccion.

El autor reporta una verificacion de calidad de la cuantizacion: perplejidad WikiText-2 de 7,86 en la evaluacion completa y 6,39 en la configuracion `8x2048`, y una coincidencia exacta del 4/4 frente a BF16 en la torre visual, con un `top1` del 98,96%. La decodificacion con `M=1` y CUDA Graph alcanza el 68,3% del ancho de banda end-to-end, dato que sugiere un kernel de atencion y matmul razonablemente optimizado para el formato comprimido. No se aporta informacion sobre corpus de entrenamiento, numero de tokens, datos de composicion ni sobre fases de alineamiento como RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con decodificacion, prefill y atencion a contexto largo (la evaluacion reportada usa ventanas de `8x2048` tokens).
- Procesamiento de entradas visuales mediante el proyector `mmproj-Qwen3.8-27B-WarpBit-H-5.5b.gguf`, lo que permite preguntas sobre imagenes y tareas de vision-lenguaje.
- Razonamiento y generacion de codigo y matematicas: se heredan del modelo base Qwen, aunque la model card no aporta evaluaciones especificas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte multilingue: no disponible (los idiomas no figuran en los metadatos).
- Tool calling y function calling: no disponible de forma explicita en la model card.
- Agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo de razonamiento con etiquetas think: no se menciona en la model card.

## Casos de uso

- **Asistente multimodal sobre documentos escaneados**: la combinacion de backbone 27B y `mmproj` permite recibir imagenes de facturas, formularios o capturas y responder preguntas sobre su contenido, con prefill de 669 tok/s que reduce la latencia inicial en paginas complejas.
- **Despliegue en hardware de consumo de 16 GB**: el pico de 13,28 GiB en texto permite ejecutar un modelo de escala 27B en tarjetas como la RTX 4080 o superiores, sin recurrir a precisiones mixtas adicionales ni a particiones de capas.
- **Atencion al cliente o asistentes conversacionales multi-turno**: la ventana evaluada de `8x2048` tokens y un ratio de decodificacion de 14,76 tok/s sobre L4 hacen viable mantener historiales largos con respuestas interactivas en entornos de baja concurrencia.
- **Generacion de codigo asistida en IDE o pipelines**: si el modelo base conserva las capacidades de codigo de la familia Qwen, puede integrarse en tareas de autocompletado y generacion de parches; el coste de memoria lo hace compatible con estaciones de trabajo de un solo GPU.
- **Copia de respaldo cuantizada para entornos de evaluacion**: al tratarse de un unico GGUF de 12,70 GiB mas el proyector de 308,35 MiB, es util para comparar la calidad de WarpBit frente a BF16 en pruebas de regresion con el runtime oficial.
- **Procesamiento batch offline de imagenes y texto**: el prefill alto (669,4 tok/s) favorece escenarios donde el coste dominante son las entradas largas y las salidas cortas, como clasificacion o extraccion de datos estructurados.
- **Investigacion sobre cuantizacion**: el repositorio sirve como referencia reproducible para medir el impacto de WarpBit `T-2.5b`/`H-5.5b` en perplejidad y en alineamiento de la torre visual.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| WikiText-2 PPL (evaluacion completa) | 7,86 |
| WikiText-2 PPL (`8x2048`) | 6,39 |
| Coincidencia exacta de la torre visual frente a BF16 | 4/4 |
| `top1` de la torre visual | 98,96% |
| VRAM pico (texto, NVIDIA L4 24 GB) | 13,28 GiB |
| Decodificacion (`M=1`, CUDA Graph) | 14,76 tok/s (68,3% de ancho de banda end-to-end) |
| Prefill (2048 tokens) | 669,4 tok/s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible, por lo que no se ofrece comparativa numerica con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en texto: 13,28 GiB pico segun la medicion del autor sobre NVIDIA L4 de 24 GB; cabe en GPUs de 16 GB y superiores. Para el modo multimodal hay que sumar la memoria del proyector visual (308,35 MiB en disco, con overhead adicional en VRAM no cuantificado en la model card).
- GPU recomendadas: NVIDIA L4 (perfil verificado), A100 y H100 para despliegues de mayor concurrencia o prefill masivo; tarjetas de consumo de 16 GB o mas (RTX 4080, RTX 4090, RTX 5090) para uso individual.
- Encaje en GPU de consumo: si, la medicion de 13,28 GiB deja margen para el contexto KV cache en GPU de 16 GB siempre que no se aumente mucho la longitud de contexto; en 24 GB el margen es amplio.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; la model card remite al runtime propio de WarpBit (`github.com/Lishu-Technologies/WarpBit`) para los kernels del formato comprimido; vLLM y TGI no se mencionan en la informacion disponible y el soporte WarpBit no esta confirmado en ellos.
- Latencia y throughput: 14,76 tok/s de decodificacion (`M=1`, CUDA Graph) y 669,4 tok/s de prefill a 2048 tokens, medidos sobre una NVIDIA L4. No se han publicado cifras para otras GPUs ni para concurrencia mayor.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas ni de especificaciones de contexto para establecer comparaciones numericas. A continuacion se indica la disponibilidad de referencias para el mismo tipo de uso (modelos GGUF cuantizados de escala 27B-30B con soporte multimodal):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-WarpBit-T-2.5b-GGUF (este) | 25.237.448.608 | No disponible (`8x2048` en evaluacion) | Apache-2.0 | Hugging Face, runtime WarpBit |
| Otros releases GGUF de la familia Qwen3 27B | No disponible | No disponible | Apache-2.0 (segun familia) | No verificado |
| Modelos cuantizados de 30B con `mmproj` | No disponible | No disponible | Variable | No verificado |

No disponible informacion de benchmarks comparativos entre estas alternativas en el material proporcionado.

## Limitaciones y advertencias

- La model card no documenta datos de entrenamiento, composicion del dataset, sesgos ni evaluaciones de seguridad; no hay garantia sobre el comportamiento del modelo base.
- Riesgo de alucinacion y errores factuales: al no haber benchmarks estandar ni una evaluacion de calidad amplia, el unico dato de calidad reportado es la perplejidad WikiText-2, que no mide fidelidad factual.
- El fichero pertenece a un autor individual del Hub con 0 descargas y 0 likes en el momento de la publicacion, y el modelo base (Qwen3.8-27B) no aparece referenciado en el README con un enlace al repositorio original; la trazabilidad del modelo fuente no esta verificada.
- La licencia del repo es Apache-2.0, pero corresponde revisar la licencia del modelo base y de los pesos de origen antes de uso comercial, ya que la model card no enlaza a ellos.
- El formato WarpBit `T-2.5b`/`H-5.5b` depende del runtime de Lishu-Technologies; en herramientas que solo soportan cuantizaciones GGUF estandar (Q4_K, Q8_0, etc.) puede no cargarse correctamente.
- Idiomas soportados no declarados: no hay confirmacion de cobertura multilingue mas alla del texto generado.
- No se menciona soporte de tool calling, agentes ni etiquetas think; si esas funciones son necesarias, deben validarse empiricamente antes de llevarlas a produccion.
- La medicion de 13,28 GiB se realizo con profiling de texto; al activar entradas de imagen hay que recalibrar el consumo de VRAM y el rendimiento de prefill.
- No figura ninguna fecha de vigencia ni proceso de mantenimiento del repositorio; se desconoce si habra actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.8-27B-WarpBit-T-2.5b-GGUF
- Runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- No consta ningun paper, blog o demo adicional en la informacion proporcionada.
