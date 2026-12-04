# ikatkov/Qwen3.8-27B-OCR-r4-FP8

## Resumen

Qwen3.8-27B-OCR-r4-FP8 es un ajuste fino del modelo multimodal Qwen/Qwen3.8-27B, desarrollado por el usuario ikatkov y publicado bajo licencia Apache 2.0. Su proposito es la transcripcion OCR de texto plano de alta precision sobre documentos tecnicos: revistas escaneadas, manuales de electronica, hojas de datos, tablas y esquemas de circuitos. El modelo se distribuye ya cuantizado en FP8 por bloques de 128x128, con un total de 27.781.427.952 parametros y un tamano de repositorio de 30,9 GB.

El modelo aborda tres problemas concretos de los modelos vision-lenguaje genericos: la invencion de listas de componentes secuenciales falsas en esquemas electronicos, los bucles infinitos de repeticion en paginas con puntos de relleno o anuncios clasificados, y la inyeccion de formato Markdown no deseado en la salida. Segun la model card, sobre un conjunto de 36 paginas problematicas el ajuste completa el 72 % sin bucles frente al 22 % del modelo base, y reduce la tasa de error de palabra en paginas tecnicas escaneadas en torno a un 59 % en ingles.

Es relevante para pipelines de digitalizacion documental porque mantiene la precision del BF16 con un rendimiento entre 2,2 y 2,4 veces superior en vLLM gracias a la cuantizacion FP8 por bloques y al uso de decodificacion especulativa con la cabeza MTP integrada de Qwen. La informacion disponible no detalla la longitud de contexto nativa ni los idiomas soportados de forma oficial; la model card menciona pruebas en ingles, ruso y polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia Qwen3.5, tag `qwen3_5`), con cabeza de prediccion multi-token (MTP) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de despliegue recomendada usa `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 por bloques de 128x128 (offline); variantes BF16, GGUF y MLX 8-bit en repositorios hermanos |
| Idiomas soportados | no disponible oficialmente; probado en ingles, ruso y polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 por bloques) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de tipo vision-lenguaje de la familia Qwen3.5, y anade un ajuste fino supervisado orientado a OCR. La cuantizacion FP8 se aplica offline con granularidad de bloque 128x128, el mismo esquema que los modelos FP8 oficiales de Qwen; la model card advierte explicitamente de que no debe pasarse el flag `--quantization fp8` en vLLM, porque este activaria una cuantizacion por tensor mas gruesa que degrada las etiquetas de los esquemas de circuitos.

El ajuste se realizo mediante LoRA con rango 16 y alpha 32 (el adaptador se publica por separado, 446 MB), y el repositorio incluye un script `merge_lora.py` para reconstruir los pesos completos en BF16 (52 GB). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La innovacion tecnica destacable es el uso de la cabeza MTP de Qwen como decodificador especulativo: con `num_speculative_tokens=2` se acepta el 97,5 % de los tokens propuestos sobre texto OCR, lo que aporta entre un 45 y un 60 % de velocidad adicional con salida greedy matematicamente identica.

## Capacidades

- Transcripcion OCR de texto plano en orden de lectura, columna por columna, sin inyectar encabezados Markdown, negritas, bloques de codigo ni subindices LaTeX.
- Lectura de esquemas de circuitos y layouts de PCB: designadores de componente (R12, C5, DD1, U3), valores (4.7k, 100nF) y numeros de pin de circuitos integrados pequenos.
- Procesamiento de tablas, hojas de datos, anuncios clasificados, indices y listas de piezas.
- Normalizacion de puntos de relleno, guiones y campos de formulario vacios a un unico espacio.
- Conservacion del idioma original sin traduccion ni resumen (probado en ingles, ruso y polaco).
- Salida determinista con `temperature=0`, adecuada para pipelines reproducibles.
- Soporte de decodificacion especulativa mediante MTP en vLLM.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no documentadas en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de revistas tecnicas historicas: el modelo transcribe paginas de 300 DPI en orden de lectura y conserva el idioma original, lo que permite procesar colecciones de los anos 1920 a 2020 sin traduccion ni postprocesado de formato. Con unas 1.100 paginas por hora en una H100 en BF16 y mas de 1.600 en FP8, es viable para fondos documentales de gran volumen.
- Extraccion de datos de esquemas electronicos: captura designadores, valores y numeros de pin sin inventar listas secuenciales falsas, lo que lo hace util para generar inventarios de componentes (BOM) a partir de manuales de servicio escaneados.
- Procesamiento de hojas de datos y manuales de servicio: la precision del 98,5 % de F1 a nivel de palabra en paginas tecnicas escaneadas en ingles y ruso reduce la necesidad de revision manual en la digitalizacion de documentacion de ingenieria.
- Pipelines de OCR en produccion con vLLM: el despliegue recomendado con `--max-model-len 32768`, 64 secuencias concurrentes y decodificacion especulativa MTP ofrece entre 2,2 y 2,4 veces la velocidad del BF16 sin perdida de precision, adecuado para servicios de digitalizacion bajo demanda.
- Procesamiento de anuncios clasificados e indices: el ajuste completa el 72 % de las paginas propensas a bucles sin repetir hasta el limite de tokens, frente al 22 % del modelo base, lo que evita costes de inferencia desperdiciados en estos documentos.
- Digitalizacion en estaciones de trabajo locales: la variante GGUF del mismo ajuste (30,0 GB) funciona en LM Studio y llama.cpp sobre macOS, Windows y Linux con unos 23 tokens por segundo en un M1 Max, lo que permite OCR de documentos sensibles sin salida a la nube.
- Extraccion de tablas y campos de formulario: la instruccion de convertir puntos de relleno y campos vacios en un unico espacio facilita el parseo posterior de tablas y formularios escaneados.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre numeros de revista excluidos del entrenamiento, con una NVIDIA H100 SXM de 80 GB y 32 peticiones concurrentes.

### Precision (F1 a nivel de palabra)

| Conjunto de prueba | Qwen3.8-27B base | r4 (BF16) | r4-FP8 (block-FP8) |
|---|---:|---:|---:|
| Paginas de revista limpias y estandar (ingles) | 99,7 % | 99,8 % | 99,8 % |
| Paginas tecnicas y de esquemas escaneadas (ingles, 26 paginas) | 96,2 % | 98,5 % | 98,5 % |
| Paginas tecnicas y de esquemas escaneadas (ruso, 12 paginas) | 96,8 % | 98,4 % | 98,5 % |
| Paginas de revista escaneadas aleatorias (40 paginas) | no disponible | 97,2 % | 97,2 % |
| Paginas dificiles propensas a bucles (36 paginas) | 22 % completadas (FP8) | 72 % completadas | 69 % completadas |

### Rendimiento en 1x NVIDIA H100 (80 GB)

| Configuracion | Escaneos estandar de 300 DPI (~2550x3300 px) | Escaneos de alta resolucion (4200 px) | Aceleracion frente a BF16 base |
|---|---:|---:|---:|
| Qwen3.8-27B base (BF16) | ~1.100 paginas/hora | ~760 paginas/hora | 1,0x |
| Qwen3.8-27B-FP8 base | ~1.635 paginas/hora | ~1.180 paginas/hora | 1,5x |
| r4 (BF16) | ~1.100 paginas/hora (dato truncado en la model card) | no disponible | no disponible |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 32 GB solo para pesos en FP8; se recomienda encajar en GPU de 48 a 80 GB para dejar margen a la cache KV y a las 64 secuencias concurrentes.
- GPU recomendadas: NVIDIA H100 SXM de 80 GB (configuracion de referencia de los benchmarks), A100 de 80 GB y GPUs de 48 GB para despliegues con menor concurrencia.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) con la variante FP8 completa; para equipos de escritorio la model card recomienda la variante GGUF (30,0 GB) con unos 31 GB de RAM o VRAM, viable en Apple Silicon con memoria unificada de 48 a 64 GB o superior.
- Opciones de despliegue: vLLM (recomendado para servidor, con plantilla de chat `chat_template.jinja` y formato de contenido `string`), llama.cpp y LM Studio (variante GGUF), mlx-vlm (variante MLX 8-bit, unos 12 tokens por segundo en M1 Max).
- Decodificacion especulativa: activar con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`; aporta entre un 45 y un 60 % de velocidad adicional con salida identica.
- Rendimiento estimado: entre 1.100 y 1.635 paginas por hora en una H100 segun configuracion; la model card cita entre 2,2 y 2,4 veces la velocidad del BF16 con MTP activado.
- En M1 Max: unos 23 tokens por segundo con la variante GGUF y unos 12 tokens por segundo con la variante MLX 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ikatkov/Qwen3.8-27B-OCR-r4-FP8 | 27,78 B | no disponible (despliegue a 32768) | OCR de documentos tecnicos y esquemas | Apache 2.0 | Hugging Face, 23 descargas |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | Vision-lenguaje generalista | Apache 2.0 (segun modelo base) | Hugging Face |
| ikatkov/Qwen3.8-27B-OCR-r4-GGUF | 27,78 B | no disponible | Mismo ajuste, formato GGUF para escritorio | Apache 2.0 | Hugging Face |
| ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit | 27,78 B | no disponible | Mismo ajuste, 8-bit para Apple Silicon | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos OCR especializados de otros desarrolladores.

## Limitaciones y advertencias

- El ajuste esta especializado en OCR de texto plano: no debe esperarse buen rendimiento en dialogos generales, razonamiento abstracto o generacion creativa, tareas para las que conviene usar el modelo base.
- La model card no documenta sesgos especificos; al entrenarse sobre material de los anos 1920 a 2020 pueden persistir sesgos presentes en esos documentos (terminologia obsoleta, estereotipos de epoca).
- Riesgo de alucinacion reducido pero no eliminado: el ajuste mitiga la invencion de listas de componentes falsas, pero no hay garantia de transcripcion literal en documentos muy degradados.
- El 28 % de las paginas propensas a bucles sigue sin completarse limpiamente en la variante BF16 y el 31 % en FP8; conviene monitorizar la longitud de salida y aplicar limites de tokens.
- No se especifican la longitud de contexto nativa ni la lista oficial de idiomas soportados; las pruebas se limitan a ingles, ruso y polaco.
- Advertencia de despliegue: no pasar `--quantization fp8` en vLLM, ya que activa cuantizacion por tensor y degrada las etiquetas de los esquemas de circuitos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen debe verificarse por separado para confirmar compatibilidad.
- El modelo tiene un volumen de adopcion muy bajo (23 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que carece de validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante GGUF: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-GGUF
- Variante MLX 8-bit: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit
- Adaptador LoRA: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-LoRA
