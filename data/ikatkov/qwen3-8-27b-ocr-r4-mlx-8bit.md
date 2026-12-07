# ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit

## Resumen

Qwen3.8-27B-OCR-r4-MLX-8bit es un ajuste fino (fine-tuning) del modelo vision-language Qwen/Qwen3.8-27B, desarrollado por el usuario ikatkov y publicado en Hugging Face. Está especializado en OCR de texto plano de alta precision sobre documentos tecnicos: revistas escaneadas, libros de electronica, hojas de datos, tablas y esquemas de circuitos. El autor lo ha validado con material en ingles, ruso y polaco que abarca desde la decada de 1920 hasta la de 2020.

El modelo resuelve dos problemas concretos del modelo base: por un lado, mejora la lectura de esquemas de circuitos e imagenes de PCB, capturando designadores de componentes (R12, C5, U3), valores (4.7k, 100nF) y numeros de pin sin inventar listas secuenciales falsas; por otro lado, reduce drasticamente los bucles de repeticion infinita tipicos de los modelos vision-language en paginas con puntos de relleno, anuncios clasificados o lineas de rejilla. Segun la model card, en un conjunto de 36 paginas problematicas el 72% termina limpiamente en una sola lectura completa, frente al 22% del modelo base en FP8.

Esta variante concreta es la build MLX en 8 bits, pensada para Apple Silicon mediante la libreria mlx-vlm. El repositorio ocupa 29.5 GB y el modelo tiene 27.356.728.560 parametros segun los safetensors. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (base Qwen3.8-27B, familia qwen3_5) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX, group_size=64, bits=8, mode=affine); el autor publica tambien variantes FP8, GGUF y LoRA |
| Idiomas soportados | no disponible en metadatos; validado por el autor en ingles, ruso y polaco |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 8-bit), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer vision-language de la familia qwen3_5, y se ha ajustado mediante LoRA de rango 16 y alpha 32 (el autor publica el adaptador por separado en 446 MB e incluye un script merge_lora.py para reconstruir los pesos completos en BF16, 52 GB). La build de este repositorio se ha convertido con mlx-vlm 0.8.0 a 8 bits con group_size=64 y modo affine.

El ajuste se ha orientado a OCR de texto plano: el autor indica que el modelo transcribe pagina a pagina en orden de lectura, columna a columna, sin inyectar encabezados Markdown, negritas, bloques de codigo ni subindices LaTeX rotos. Tambien se han ajustado los valores por defecto de generacion (chat_template.jinja y generation_config.json) para desactivar el modo de razonamiento (reasoning_effort="xhigh") y la temperatura 1.0 del modelo base, dejando el OCR en modo no-thinking y greedy. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de la mencion a material ingles, ruso y polaco de 1920 a 2020.

Una innovacion destacable del modelo base que el autor aprovecha en otras variantes es la decodificacion especulativa Multi-Token Prediction (MTP) integrada en Qwen3.8, con una tasa de aceptacion de borradores del 94% en llama.cpp. Esta build MLX, segun la model card, todavia no soporta MTP y decodifica un token por paso.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text) con foco en transcripcion literal.
- OCR de texto plano de alta precision en documentos tecnicos escaneados: revistas, libros de electronica, hojas de datos y tablas.
- Lectura de esquemas de circuitos e imagenes de PCB: designadores de componentes, valores y numeros de pin.
- Transcripcion multicolumna en orden de lectura, preservando el idioma original sin traducir ni resumir.
- Manejo de material multilingue: validado en ingles, ruso y polaco.
- Salida de texto plano limpia, sin Markdown ni LaTeX inyectados.
- Reduccion de bucles de repeticion en paginas con puntos de relleno, anuncios o rejillas.
- Modo no-thinking y decodificacion greedy por defecto para OCR.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta variante especializada.

## Casos de uso

- Digitalizacion de revistas tecnicas historicas: el modelo transcribe paginas escaneadas columna a columna en orden de lectura, lo que permite convertir hemerotecas de los anos 20 a los 2000 en texto plano indexable sin postprocesado de Markdown.
- Extraccion de texto de libros de electronica y hojas de datos: al leer designadores (R12, C5, U3) y valores (4.7k, 100nF) sin inventar listas secuenciales, es adecuado para generar inventarios de componentes a partir de esquemas escaneados.
- Procesamiento de esquemas de circuitos y PCB: la captura de numeros de pin y etiquetas pequenas permite alimentar herramientas de verificacion o documentacion tecnica a partir de imagenes de alta resolucion (hasta 4200 px).
- Pipelines de OCR a gran escala en servidor: la variante FP8 del mismo ajuste alcanza entre 1.700 y 2.730 paginas por hora en una H100 SXM de 80 GB con 32 peticiones concurrentes, lo que la hace apta para lotes masivos de escaneos a 300 DPI.
- Archivo y preservacion digital en bibliotecas: la validacion en ruso y polaco, ademas de ingles, permite procesar fondos multilingues sin cambiar de modelo.
- Automatizacion de extraccion de tablas y listados de piezas: las paginas con puntos de relleno y listados de componentes, que provocan bucles en el modelo base, terminan limpiamente en el 72% de los casos en una sola lectura, lo que reduce la intervencion manual en revision.
- Prototipado local en Apple Silicon: con la build MLX 8-bit se puede ejecutar en un Mac de 64 GB de memoria unificada (unos 30 GB) para probar prompts de OCR antes de desplegar en servidor.

## Benchmarks y rendimiento

Datos publicados por el autor. Las pruebas de precision se ejecutaron en una NVIDIA H100 SXM de 80 GB con 32 peticiones concurrentes, sobre numeros de revista excluidos del entrenamiento. La metrica de precision es F1 a nivel de palabra.

| Conjunto de prueba | Qwen3.8-27B base | r4 (BF16) | r4-FP8 (Block-FP8) |
|---|---:|---:|---:|
| Paginas de revista limpias y estandar (ingles) | 99,7% | 99,8% | 99,8% |
| Paginas tecnicas y esquematicas escaneadas (ingles, 26 paginas) | 96,2% | 98,5% | 98,5% |
| Paginas tecnicas y esquematicas escaneadas (ruso, 12 paginas) | 96,8% | 98,4% | 98,5% |
| Paginas de revista escaneadas aleatorias (40 paginas) | no disponible | 97,2% | 97,2% |
| Paginas dificiles propensas a bucles (36 anuncios, indices, listas de piezas) | 22% terminadas (FP8) | 72% terminadas | 69% terminadas |

Rendimiento en 1x NVIDIA H100 (80 GB):

| Configuracion de servicio | Escaneos estandar 300 DPI (aprox. 2550x3300 px) | Escaneos de alta resolucion 4200 px | Aceleracion vs. base BF16 |
|---|---:|---:|---:|
| Qwen3.8-27B base (BF16) | aprox. 1.100 paginas/hora | aprox. 760 paginas/hora | 1,0x |
| Qwen3.8-27B-FP8 base | aprox. 1.635 paginas/hora | aprox. 1.180 paginas/hora | 1,5x |
| r4 (BF16) | aprox. 1.130 paginas/hora | aprox. 800 paginas/hora | 1,0x |
| r4-FP8 (Block-FP8) | aprox. 1.700 paginas/hora | aprox. 1.180 paginas/hora | 1,5x |
| r4-FP8 + decodificacion especulativa MTP k=2 | aprox. 2.730 paginas/hora | aprox. 1.720-1.860 paginas/hora | 2,3x-2,5x |

En Apple Silicon, el autor reporta aproximadamente 11,5-12 tok/s de generacion y unos 6 s de carga en un M1 Max de 64 GB con esta build MLX 8-bit. La variante GGUF con MTP alcanza aproximadamente 28-30 tok/s en el mismo equipo.

## Requisitos de hardware

- VRAM / memoria estimada: aproximadamente 30 GB de memoria unificada para esta build MLX 8-bit; la variante FP8 necesita unos 32 GB de pesos y encaja en GPUs de 48-80 GB; la GGUF requiere unos 31 GB de RAM/VRAM.
- GPU recomendadas en servidor: NVIDIA H100 SXM de 80 GB para las pruebas de referencia; cualquier GPU con 48 GB o mas para la variante FP8 en vLLM.
- Apple Silicon: Mac con 48-64 GB o mas de memoria unificada (probado en M1 Max de 64 GB).
- Cabe en GPU de consumo: no disponible para esta variante de 27B en 8 bits; el autor no reporta pruebas en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: mlx-vlm (CLI y Python) para esta build; LM Studio y llama.cpp para la variante GGUF; vLLM para la variante FP8 en servidor.
- Latencia y throughput: aproximadamente 12 tok/s en M1 Max de 64 GB con mlx-vlm (sin MTP); aproximadamente 28-30 tok/s con la GGUF y MTP en el mismo equipo; hasta 2.730 paginas/hora en H100 con la variante FP8 y MTP k=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit | 27,36 B | no disponible | OCR de documentos tecnicos, build MLX 8-bit | apache-2.0 | Hugging Face |
| ikatkov/Qwen3.8-27B-OCR-r4-FP8 | no disponible | no disponible | OCR de documentos tecnicos, servidor vLLM | apache-2.0 | Hugging Face |
| ikatkov/Qwen3.8-27B-OCR-r4-GGUF | no disponible | no disponible | OCR de documentos tecnicos, escritorio con MTP | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | Vision-language generalista | no disponible | Hugging Face |

No se dispone de datos de benchmarks frente a otros modelos de OCR especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Esta build MLX no soporta todavia la decodificacion especulativa MTP, por lo que es aproximadamente 2,5 veces mas lenta que la variante GGUF en el mismo hardware Apple.
- El ajuste esta orientado a OCR de texto plano: no se han documentado capacidades de tool calling, agentes ni razonamiento multi-paso para esta variante.
- La validacion linguistica se limita a ingles, ruso y polaco; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en esquemas y tablas complejas: aunque el ajuste reduce la invencion de listas de componentes, el autor no garantiza ausencia total de errores en material muy degradado.
- En el conjunto de paginas propensas a bucles, el 28% de las paginas no termina limpiamente en una sola lectura con la variante BF16 (31% en FP8), lo que exige revision o reintentos en produccion.
- El modelo base activa por defecto razonamiento con etiquetas think y temperatura 1.0; el ajuste incluye valores por defecto de OCR no-thinking y greedy, pero si se sobreescriben hay que tener en cuenta ese comportamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B, cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene 95 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante FP8 (servidor): https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-FP8
- Variante GGUF (escritorio): https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-GGUF
- Adaptador LoRA: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-LoRA
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
