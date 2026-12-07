# ikatkov/Qwen3.8-27B-OCR-r4-FP8

## Resumen

Qwen3.8-27B-OCR-r4-FP8 es un ajuste fino del modelo vision-language Qwen/Qwen3.8-27B, desarrollado por el usuario ikatkov y publicado en Hugging Face. El modelo está especializado en OCR de texto plano de alta precision sobre documentos tecnicos: revistas escaneadas, libros de electronica, hojas de datos, tablas y esquematicos de circuitos. El material de prueba y entrenamiento cubre ingles, ruso y polaco, con documentos que abarcan desde la decada de 1920 hasta la de 2020.

El modelo resuelve tres problemas concretos del modelo base: la lectura precisa de designadores de componentes y valores en esquematicos de circuitos, la tendencia de los modelos vision-language a entrar en bucles de repeticion infinita con separadores de puntos y listados de anuncios, y la inyeccion de formato Markdown no deseado en la salida. Segun la model card, en un conjunto de 36 paginas problematicas, el 72 % termina sin bucles frente al 22 % del modelo base.

La version FP8 del repositorio pesa 30,9 GB y utiliza cuantizacion block-FP8 de 128x128, lo que permite desplegarlo en GPU de 48-80 GB con vLLM y decodificacion especulativa mediante Multi-Token Prediction. La licencia es Apache 2.0 y el modelo base declara 27.781.427.952 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (familia Qwen3.5, segun tags) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en vLLM en el ejemplo de la model card) |
| Tipos de cuantizacion | FP8 block-wise 128x128 (esta version); BF16, GGUF, MLX 8-bit y LoRA en otras variantes del autor |
| Idiomas soportados | Ingles, ruso y polaco (probados en la model card); no se declara una lista oficial de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer vision-language de la familia Qwen3.5 segun los tags del repositorio, con pipeline image-text-to-text. El ajuste fino se realizo mediante LoRA de rango 16 y alpha 32, segun la variante LoRA publicada por el mismo autor, y posteriormente se fusiono y cuantizo a FP8 con bloques de 128x128, el mismo esquema que usan los modelos FP8 oficiales de Qwen. La model card advierte que no debe pasarse el flag `--quantization fp8` en vLLM, ya que este aplicaria cuantizacion por tensor y degradaria las etiquetas de los esquematicos.

El entrenamiento se centro en documentos tecnicos escaneados de dominios especificos: revistas, manuales de servicio, hojas de datos y esquematicos de circuitos. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. El modelo incorpora la cabeza de Multi-Token Prediction (MTP) del modelo base, que en vLLM permite decodificacion especulativa con 2 tokens propuestos por paso y una tasa de aceptacion del 97,5 % sobre texto OCR, con salida greedy matematicamente identica.

## Capacidades

- Transcripcion OCR de texto plano de documentos tecnicos escaneados, columna por columna y en orden de lectura.
- Lectura de esquematicos de circuitos y layouts de PCB: designadores de componentes (R12, C5, DD1, U3), valores (4.7k, 100nF) y numeros de pin de circuitos integrados.
- Transcripcion de tablas, pies de foto, etiquetas y texto de formularios.
- Salida en texto plano sin Markdown, sin negritas, sin bloques de codigo y sin subindices LaTeX.
- Manejo de separadores de puntos y campos en blanco convirtiendolos en un unico espacio.
- Capacidad multilingue limitada a los idiomas probados: ingles, ruso y polaco.
- Modo conversacional a traves de plantilla de chat (chat_template.jinja) y API compatible con OpenAI.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de revistas tecnicas: el modelo transcribe paginas escaneadas a 300 DPI en orden de lectura, con un throughput de aproximadamente 1.100 paginas por hora en una H100 en BF16, adecuado para proyectos de archivo y preservacion documental.
- Extraccion de texto de manuales de servicio de electronica: lee designadores y valores de componentes en esquematicos sin inventar listas secuenciales falsas, lo que permite reconstruir listas de materiales a partir de documentacion antigua.
- Procesamiento de hojas de datos (datasheets): transcribe tablas de caracteristicas y numeros de pin con una F1 a nivel de palabra del 98,5 % en paginas tecnicas escaneadas en ingles, reduciendo la necesidad de revision manual.
- Digitalizacion de documentacion en ruso y polaco: el modelo mantiene el idioma original sin traducir, con una F1 del 98,5 % en paginas tecnicas rusas, util para archivos de la Europa del Este y la URSS.
- Pipeline de OCR en produccion con vLLM: el despliegue con `--speculative-config` y MTP ofrece un 45-60 % de velocidad adicional sobre el modelo base FP8, con salida greedy identica, adecuado para servicios de extraccion documental a gran escala.
- Procesamiento de anuncios clasificados y tablas de contenidos: el modelo completa el 72 % de las paginas propensas a bucles sin repeticiones infinitas, frente al 22 % del modelo base, lo que reduce los costes de post-procesado y los timeouts.
- Archivado de documentacion historica (1920-2020): el modelo ha sido probado en material de varias decadas, lo que lo hace util para proyectos de preservacion de revistas y manuales antiguos con tipografias y maquetaciones diversas.

## Benchmarks y rendimiento

Los benchmarks fueron ejecutados por el autor sobre numeros de revista excluidos del entrenamiento, en una NVIDIA H100 SXM de 80 GB con 32 peticiones concurrentes.

| Conjunto de prueba | Qwen3.8-27B base | r4 (BF16) | r4-FP8 |
|---|---:|---:|---:|
| Paginas de revista limpias (ingles) | 99,7 % | 99,8 % | 99,8 % |
| Paginas tecnicas y esquematicos escaneados (ingles, 26 paginas) | 96,2 % | 98,5 % | 98,5 % |
| Paginas tecnicas y esquematicos escaneados (ruso, 12 paginas) | 96,8 % | 98,4 % | 98,5 % |
| Paginas de revista aleatorias escaneadas (40 paginas) | no disponible | 97,2 % | 97,2 % |
| Paginas propensas a bucles (36 anuncios, indices, listas) | 22 % completadas (FP8) | 72 % completadas | 69 % completadas |

| Configuracion de servicio | Escaneos estandar 300 DPI | Escaneos de alta resolucion 4200 px | Aceleracion vs. base BF16 |
|---|---:|---:|---:|
| Qwen3.8-27B base (BF16) | ~1.100 paginas/hora | ~760 paginas/hora | 1,0x |
| Qwen3.8-27B base (FP8) | ~1.635 paginas/hora | ~1.180 paginas/hora | 1,5x |
| r4 (BF16) | ~1.130 paginas/hora | no disponible | no disponible |

La model card indica que la version FP8 es entre 2,2 y 2,4 veces mas rapida que BF16 con MTP habilitado y sin perdida de precision. La tabla de throughput proporcionada esta truncada en el material disponible, por lo que no se incluyen las cifras completas de la variante FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32 GB solo para los pesos en FP8; se recomienda reservar 48-80 GB de GPU para el modelo completo con cache KV.
- GPU recomendadas: NVIDIA H100 SXM de 80 GB (usada en los benchmarks del autor), A100 de 80 GB y GPUs de 48 GB en adelante.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) en esta version FP8; la variante GGUF de 30 GB requiere aproximadamente 31 GB de RAM o VRAM y puede ejecutarse en Apple Silicon con memoria unificada de 48-64 GB o mas.
- Opciones de despliegue: vLLM (recomendado para servidor, con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`), llama.cpp y LM Studio (variante GGUF), mlx-vlm (variante MLX 8-bit para Apple Silicon).
- Latencia y throughput: aproximadamente 1.635 paginas por hora en H100 con la configuracion descrita para escaneos de 300 DPI; la model card reporta 28-30 tok/s en un M1 Max con la variante GGUF y 12 tok/s con la variante MLX 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ikatkov/Qwen3.8-27B-OCR-r4-FP8 | 27,8 B | 32.768 tokens (config. vLLM) | OCR de documentos tecnicos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,8 B | no disponible | Vision-language general | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 (base cuantizado) | 27,8 B | no disponible | Vision-language general | Apache 2.0 | Hugging Face |

La model card solo proporciona comparaciones directas contra el modelo base y su version FP8, con los resultados de F1 y throughput ya recogidos en la seccion de benchmarks. No se dispone de datos sobre otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en OCR de texto plano; no se documentan capacidades de razonamiento general, codigo o matematicas mas alla de las del modelo base.
- Los idiomas probados son ingles, ruso y polaco; el rendimiento en otros idiomas no esta documentado y puede degradarse.
- La cuantizacion FP8 requiere cargarse sin el flag `--quantization fp8` en vLLM; aplicarlo degrada la precision en etiquetas de esquematicos.
- El modelo puede seguir entrando en bucles en el 28-31 % de las paginas propensas a repeticiones, por lo que se recomienda imponer limites de tokens y post-procesado.
- Riesgo de alucinacion en documentos muy degradados o con tipografias poco legibles; la F1 del 98,5 % en paginas tecnicas implica un margen de error no nulo.
- La model card no detalla sesgos conocidos ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no probados.
- El contexto maximo documentado es de 32.768 tokens en la configuracion de vLLM; no se especifica si el modelo soporta ventanas mayores.
- El repositorio tiene 58 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante GGUF: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-GGUF
- Variante MLX 8-bit: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit
- Variante LoRA: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-LoRA
