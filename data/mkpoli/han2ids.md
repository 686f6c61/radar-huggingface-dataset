# mkpoli/han2ids

## Resumen

han2ids es un modelo de vision-lenguaje compacto desarrollado por mkpoli (repositorio GitHub `mkpoli/han2ids`) que lee una imagen de un glifo Han (224×224 píxeles) y devuelve su secuencia de descripción ideográfica (IDS), por ejemplo `⿰𠤕⿱龴疋`. El problema que resuelve es la descomposición estructural automática de caracteres CJK raros, no codificados o mal reconocidos por OCR convencional, un caso habitual en digitalización de textos históricos, filología y análisis de vocabulario.

La versión actual es `v0.15-zitools-soup` (revisión `v0.15.0-zitools`). Se trata de un modelo encoder-decoder de 35,3M parámetros: un ViT-Small de `timm` como encoder (12 bloques, `d_model = 384`) y un decoder Transformer de 4 capas con vocabulario de 10.813 tokens que cubre caracteres de descripción ideográfica, caracteres Han Unicode con selectores de variación opcionales y cadenas de trazos `#(…)` para componentes no codificados. Es relevante ahora porque publica pesos en PyTorch y ONNX (incluida cuantización int8 de 22 MB + 18 MB), lo que permite ejecutarlo en CPU o en un navegador (demo web) con un modelo muy pequeño.

El modelo se entrenó con etiquetas de `yi-bai/ids` (`lv1`), miles de shards pre-renderizados de `han-compose` en cuatro estilos (regular, sans, serif, woodblock) y degradaciones de escaneo de imprenta Ming (microfilm, 1bit_shatter, 1bit_clump, letterpress). La licencia de los pesos es mixta (`mixed-source-weights`), derivada de fuentes y datasets con términos distintos (SIL OFL 1.1, IPA Font License, CC0, MIT, CC BY-SA 4.0/GPL-2.0-or-later y Arphic Public License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer: ViT-Small (`vit_small_patch16_224.augreg_in21k_ft_in1k`, 12 bloques, `d_model = 384`) + decoder Transformer de 4 capas (6 cabezas, FFN 1536, GELU, `max_len = 48`) |
| Parametros totales | 35,3M (embeddings de entrada/salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada 224×224 píxeles; secuencia de salida `max_len = 48` tokens |
| Tipos de cuantizacion | fp32 y int8 (ONNX: `encoder-int8.onnx`, `decoder-int8.onnx`) |
| Idiomas soportados | zh, ja, ko |
| Licencia | `other` / `mixed-source-weights` (código MIT; pesos con términos mixtos) |
| Formato de pesos | PyTorch (`.pt`, 158 MB) y ONNX (fp32 e int8, encoder y decoder separados) |

## Arquitectura y entrenamiento

El modelo procesa una única imagen de 224×224 con un ViT-Small preentrenado (`augreg_in21k_ft_in1k`) y genera una secuencia IDS con un decoder Transformer de 4 capas pre-norm. El vocabulario de 10.813 tokens incluye caracteres de descripción ideográfica (IDS, incluidos operadores parametrizados como `⿻[1:]`), caracteres Han Unicode con selectores de variación opcionales y cadenas de trazos `#(…)` para componentes no codificados. La decodificación aplica una máscara gramatical de pila de operandos IDS con conciencia de presupuesto, lo que hace que la salida generada por beam search sea sintácticamente válida como secuencia IDS.

La release `v0.15-zitools-soup` es un "soup" (`0.80 × v0.15-ep2 + 0.20 × v0.14-soup`) continuado desde `v0.14-zitools-soup` durante 2 epochs, con batch 64, AdamW (encoder `1.5e-5`, decoder `8e-5`), autocast en bf16 y destilación KL con peso 0.15. Los datos de entrenamiento combinan 13.990 shards pre-renderizados de `han-compose` de IDS complicados o inusuales en cuatro estilos, degradaciones de escaneo de tipografía Ming móvil e imágenes etiquetadas de `yi-bai/ids` (`lv1`). Las fuentes de Extension J y HNG (sources 15, 25 y 26) se mantienen fuera del entrenamiento para usarse como evaluación.

## Capacidades

- Reconocimiento de imagen a texto: dado un recorte de glifo Han en 224×224, devuelve la secuencia IDS correspondiente (p. ej. `⿰𠤕⿱龴疋`).
- Generación de IDS con gramática válida mediante máscara de pila de operandos IDS, incluidos operadores parametrizados como `⿻[1:]`.
- Manejo de componentes no codificados en Unicode mediante cadenas de trazos `#(…)`.
- Soporte de caracteres Han con selectores de variación opcionales.
- Reconocimiento zero-shot de Extension J y de la colección WS2024 (evaluado sin entrenamiento sobre esas fuentes).
- Robustez frente a estilos tipográficos (regular, sans, serif, woodblock), escritura manual y degradaciones de escaneo de imprenta Ming (microfilm, 1-bit con rotura o agrumado, letterpress).
- Salida con top-k mediante beam search (`--top-k 3`) y confianza por línea.
- No dispone de capacidades de tool calling, agentes, multi-turno ni audio.

## Casos de uso

- Digitalización de textos impresos históricos: al procesar un escaneo (microfilm o letterpress) se obtiene la secuencia IDS de cada glifo, lo que permite buscar caracteres raros o no codificados por su estructura en lugar de por su forma.
- OCR de bajo recurso y vocabulario especializado: para glifos no recogidos en Unicode o con errores de OCR convencional, el IDS recuperado permite identificar el componente con búsquedas estructurales en bases de datos de glifos.
- Filología y crítica textual: al catalogar glifos variantes en manuscritos o ediciones Ming, el modelo transcribe la composición (radical + fonético) de forma homogénea, facilitando la colación de testimonios.
- Lexicografía CJK: agregación automática de variantes de caracteres raros a partir de un corpus de recortes y alineación de cada glifo con su formulario IDS normalizado.
- Búsqueda estructural en catálogos de glifos: indexar una colección de imágenes de glifos por IDS para permitir consultas del tipo "todos los caracteres con componente X" sin transcripción manual.
- Inferencia en navegador o en dispositivo con recursos limitados: gracias a los ONNX int8 (22 MB + 18 MB), se puede ejecutar el reconocimiento en una demo web o en una pipeline de CPU sin GPU, como en la demo `ids.mkpo.li/ocr/`.
- Investigación en reconstitución de glifos: combinar la salida IDS con herramientas de composición como `han-compose` para regenerar variantes tipográficas coherentes.

## Benchmarks y rendimiento

Resultados del benchmark de 16 pistas (`n = 18.009`, decodificación greedy, normalización mínima de polaridad y padding), comparando `v0.14-soup` y `v0.15-soup`:

| Pista | Imagenes | `v0.14-soup` | `v0.15-soup` | Delta |
|---|---:|---:|---:|---:|
| `unencoded-crops-fresh` | 216 | 38,89% | **42,59%** | +3,70 |
| `historical-source-disjoint` | 792 | 59,47% | **62,12%** | +2,65 |
| `handwriting` | 476 | 81,72% | **82,56%** | +0,84 |
| `scan-camera-stress` | 600 | 81,67% | **82,50%** | +0,83 |
| `evidence-crops-1000` | 1.000 | 39,20% | **39,90%** | +0,70 |
| `yibai-lv1-test` | 538 | 83,64% | **84,01%** | +0,37 |
| `hist-char-disjoint` | 555 | 30,09% | **30,45%** | +0,36 |
| `styles-expanded` | 3.894 | 80,10% | **80,17%** | +0,07 |
| `big-fonts` | 5.000 | 79,06% | **79,10%** | +0,04 |
| `extj` (zero-shot) | 1.000 | 78,00% | 78,00% | +0,00 |
| `unencoded` / `rare-covers-500` | 438 | 10,33% / 2,90% | 10,33% / 2,90% | +0,00 |
| `specialty-styles` | 2.400 | **77,83%** | 77,79% | -0,04 |
| `ws2024` (zero-shot) | 300 | **77,33%** | 76,67% | -0,66 |
| `unencoded-crops` | 300 | **30,67%** | 30,00% | -0,67 |
| `yibai-syntax-synth-500` (`#()`/`[]`) | 500 | **35,60%** | 16,60% | -19,00 |
| **Macro (15 pistas, excl. syntax-synth)** | 17.509 | 56,73% | **57,27%** | **+0,55** |

Pruebas de estrés fuera de entrenamiento: IDS complicados o inusuales de `han-compose` (`n = 40`) `17,5% → 27,5%` (+10,0 pp); degradación `1bit_shatter` de imprenta Ming (`n = 200`) `27,0% → 50,5%` (+23,5 pp).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño (35,3M parámetros). El checkpoint PyTorch ocupa 158 MB en disco; los ONNX int8 suman 22 MB (encoder) + 18 MB (decoder). En la práctica cabe en cualquier GPU con varios GB de VRAM sobrantes.
- GPU recomendadas: cualquier GPU moderna; no necesita A100 ni H100. Funciona en RTX 3090/4090, RTX 4060 y similares, y también en CPU.
- Cabe en GPU de consumo: sí, incluida cualquier RTX o GTX moderna con soporte adecuado de PyTorch; el modelo también es viable en CPU con los ONNX int8.
- Opciones de despliegue: inferencia con PyTorch a través del CLI `han2ids` del repositorio GitHub; ONNX Runtime para encoder/decoder (incluida integración en navegador); no se han publicado integraciones específicas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la documentación liberada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Rendimiento |
|---|---:|---|---|---|---|
| mkpoli/han2ids (`v0.15-zitools-soup`) | 35,3M | Imagen 224×224, salida `max_len = 48` | `mixed-source-weights` | Pesos en HF (PyTorch y ONNX), CLI y demo web | Macro 57,27% en benchmark de 16 pistas |
| yi-bai/ids (`lv1` etiquetas) | no disponible | no disponible | MIT (código) | GitHub | Usado como fuente de etiquetas; no es un modelo image-to-text comparable |
| MakeMeAHanzi | no disponible | no disponible | Arphic Public License | GitHub | Fuente de datos de trazos; no es un modelo compacto comparable |
| `han-compose` | no disponible | no disponible | no disponible | GitHub | Generador de IDS, no modelo reconocedor |

No se han identificado otros modelos image-to-text de IDS con pesos abiertos en la información disponible; la comparativa por tanto es limitada.

## Limitaciones y advertencias

- Rendimiento muy bajo en pistas de glifos no codificados (`unencoded-crops`: 30,0%; `rare-covers-500`: 2,90%), lo que limita su uso en los casos de mayor interés filológico.
- La pista sintética de sintaxis `#()`/`[]` retrocede notablemente en `v0.15` (de 35,60% a 16,60%), así que la generación de cadenas de trazos para componentes no codificados es poco fiable en esta release.
- Puede generar IDS plausibles pero incorrectas: la máscara gramatical garantiza validez sintáctica, no corrección estructural ni identidad del glifo; conviene revisar la confianza o usar `--top-k`.
- El alcance lingüístico es solo zh, ja y ko; no se documenta soporte para otras escrituras.
- Licencia de pesos mixta (`mixed-source-weights`): los pesos derivan de fuentes y datasets con términos distintos (SIL OFL 1.1, IPA Font License v1.0, CC0, MIT, CC BY-SA 4.0 / GPL-2.0-or-later, Arphic Public License). Antes de uso comercial o redespliegue hay que revisar `NOTICE.md` y la carpeta `LICENSES/`; el código es MIT.
- Los modelos de 35,3M suelen presentar sesgos heredados de las fuentes de entrenamiento (predominio de estilos y variantes tipográficas específicas); no se ha publicado un análisis de sesgos.
- Las fuentes Extension J y HNG (sources 15, 25, 26) están fuera de entrenamiento; el rendimiento zero-shot en ellas es mucho menor que en datos vistos.
- Los resultados de benchmarks son autoinformados por el autor; no se han verificado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkpoli/han2ids
- Repositorio GitHub: https://github.com/mkpoli/han2ids
- Release `v0.15.0-zitools`: https://github.com/mkpoli/han2ids/releases/tag/v0.15.0-zitools
- Resultados de benchmark: https://github.com/mkpoli/han2ids/blob/main/benchmark/RESULTS.md
- Demo en navegador: https://ids.mkpo.li/ocr/
- Aviso de licencias: https://huggingface.co/mkpoli/han2ids/blob/main/NOTICE.md
- `yi-bai/ids`: https://github.com/yi-bai/ids
- `han-compose`: https://github.com/mkpoli/han-compose
- HNG basic dataset: https://github.com/chise/hng-basic-data
- MakeMeAHanzi: https://github.com/skishore/makemeahanzi
