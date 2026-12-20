# mkpoli/han2ids

## Resumen

han2ids es un modelo de vision-lenguaje especializado en la transcripcion de glifos Han a secuencias de descripcion ideografica (IDS, por sus siglas en ingles). Desarrollado por mkpoli, resuelve un problema muy concreto dentro del procesamiento de texto CJK: dado un glifo Han renderizado o escaneado, devuelve una secuencia IDS que describe su composicion estructural, por ejemplo `⿰𠤕⿱龴疋`. El modelo acepta una imagen de 224x224 y emite una secuencia de tokens IDS, lo que permite indexar, buscar o describir caracteres Han incluso cuando no estan codificados en Unicode.

La version actual es `v0.14-zitools-soup`, entrenada con etiquetas del proyecto yi-bai/ids (nivel `lv1`) y orientada a glifos impresos limpios, estilos no Mincho, recortes historicos, escritura manual y escaneos ruidosos sin preprocesado. Con 35,3 millones de parametros, es un modelo compacto que se puede ejecutar en CPU o en GPU de consumo, y se distribuye tanto en PyTorch como en ONNX con cuantizacion int8.

Su relevancia radica en que cubre un nicho poco atendido por los modelos generalistas: la descomposicion estructural de caracteres Han para tareas de OCR, indexacion lexicografica y analisis de fuentes historicas, con un rendimiento medido en benchmarks publicos y una huella de despliegue muy reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT-Small (timm `vit_small_patch16_224.augreg_in21k_ft_in1k`) + decoder Transformer pre-norm de 4 capas |
| Parametros totales | 35,3 millones (embeddings de entrada/salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_len = 48` tokens en el decoder |
| Tipos de cuantizacion | fp32 y int8 dinamica (exportacion ONNX) |
| Idiomas soportados | zh, ja, ko |
| Licencia | Mixta (`mixed-source-weights`), codigo MIT; pesos derivados de fuentes con terminos separados |
| Formato de pesos | PyTorch (`.pt`, 158 MB) y ONNX (encoder y decoder separados, fp32 e int8) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder. El encoder es un ViT-Small de timm con 12 bloques Transformer, `d_model = 384` y entrada de 224x224 pixeles. El decoder consta de 4 capas Transformer pre-norm con 6 cabezas, `d_model = 384`, FFN de 1536 y activacion GELU, con una longitud maxima de 48 tokens. El vocabulario tiene 10.811 tokens e incluye caracteres de descripcion ideografica (incluidos operadores parametrizados como `⿻[1:]`), caracteres Han de Unicode con selectores de variacion opcionales y cadenas de trazos `#(...)` para componentes no codificados. La decodificacion usa una mascara gramatical de pila de operandos IDS consciente del presupuesto.

El entrenamiento de `v0.14-zitools-soup` promedia las epocas 1 y 2 partiendo de `v0.13-zitools`, con 13.978 pasos de optimizador, tamano de lote 48, AdamW con learning rate de `1.5e-5` para el encoder y `4e-5` para el decoder, autocast en bf16 y destilacion KL desde `v0.13` sobre vistas limpias con peso 0,5 y temperatura 1,5. Las fuentes de Extension J y HNG (15, 25 y 26) se mantienen fuera del entrenamiento. El conjunto de entrenamiento suma 335.490 imagenes por epoca, con un 50% renderizadas con dano simulado de escaneo: 217.977 renders de fuentes (Noto Serif CJK, IPAmj Mincho, Jigmo y 16 caras de estilo), 45.000 glifos compuestos aleatoriamente de 2 y 3 componentes, 25.695 glifos manuscritos de MakeMeAHanzi, 25.000 glifos compuestos con cadenas de trazos `#(...)` u operadores `[...]` y 21.818 glifos historicos del HNG basic dataset.

## Capacidades

- Transcripcion de glifos Han a secuencias IDS a partir de una imagen de 224x224.
- Manejo de caracteres Han de Unicode con selectores de variacion opcionales.
- Soporte de operadores IDS parametrizados (`⿻[1:]`) y cadenas de trazos `#(...)` para componentes sin codificar.
- Reconocimiento en glifos impresos limpios, estilos no Mincho, recortes historicos, escritura manual y escaneos ruidosos sin preprocesar.
- Decodificacion con mascara gramatical de pila de operandos IDS y presupuesto de longitud.
- Salida con lectura, lectura unificada y confianza; opcion `--top-k 3` para candidatos ordenados por beam.
- Capacidades multilingues limitadas a zh, ja y ko en el ambito de glifos Han.
- No dispone de tool calling, function calling, modo thinking, agentes ni capacidades de audio.

## Casos de uso

- OCR de documentos historicos: el modelo procesa recortes de glifos escaneados con ruido (el benchmark `evidence-crops-1000` alcanza un 40,30% de acierto bruto) y devuelve la secuencia IDS, util para catalogar caracteres en archivos digitalizados.
- Indexacion lexicografica de caracteres no codificados: al convertir un glifo en IDS, se puede buscar por componentes estructurales en bases de datos de caracteres Han raros, algo imposible con busqueda por codigo Unicode.
- Analisis de fuentes tipograficas: permite verificar que un glifo renderizado con una fuente concreta corresponde a la composicion IDS esperada, como control de calidad en pipelines de generacion de fuentes CJK.
- Reconocimiento de escritura manual de caracteres Han: el modelo se entreno con 25.695 glifos manuscritos de MakeMeAHanzi, por lo que puede asistir en aplicaciones de aprendizaje de caligrafia o digitalizacion de notas.
- Procesamiento de glifos historicos: con 21.818 glifos del HNG basic dataset en entrenamiento, es adecuado para proyectos de filologia que trabajan con formas antiguas o variantes regionales.
- Integracion en pipelines de OCR CJK: al exportarse en ONNX int8 (encoder de 22 MB y decoder de 18 MB), se puede incrustar en sistemas de OCR existentes para anadir una capa de descripcion estructural sin gran coste computacional.
- Demos interactivas en navegador: el autor publica una demo en `https://ids.mkpo.li/ocr/`, y el modelo cabe en entornos web o de escritorio con recursos limitados.

## Benchmarks y rendimiento

Resultados del benchmark sin preprocesado (`n = 5.206`, decodificacion greedy, normalizacion minima de polaridad y padding):

| Track | Imagenes | `v0.13` raw | `v0.14-soup` raw | Delta |
|---|---:|---:|---:|---:|
| `yibai-lv1-test` (general) | 500 | 87,00% | 88,00% | +1,00 |
| `yibai-lv1-test` + manchas oscuras | 538 | 79,93% | 83,83% | +3,90 |
| `yibai-lv1-test` + ruido combinado | 538 | 72,86% | 78,81% | +5,95 |
| `yibai-syntax-synth-500` (`#()`/`[]`) | 500 | 33,40% | 35,60% | +2,20 |
| `evidence-crops-1000` | 1.000 | 39,50% | 40,30% | +0,80 |
| `extj` (zero-shot) | 1.000 | 79,90% | 80,30% | +0,40 |
| `ws2024` (zero-shot) | 300 | 76,33% | 77,33% | +1,00 |
| `historical-source-disjoint` | 792 | 61,24% | 61,11% | -0,13 |

La exportacion ONNX int8 cuantizada dinamicamente obtiene resultados dentro de 0,4 puntos del fp32 en 900 imagenes del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint PyTorch pesa 158 MB; en fp32 ocupa aproximadamente 140 MB de pesos, y en ONNX int8 el encoder pesa 22 MB y el decoder 18 MB, por lo que la huella total ronda los 40 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GPUs integradas y tambien en CPU.
- Cabe en GPU de consumo sin problema; incluso en Raspberry Pi o entornos embebidos con ONNX int8.
- Opciones de despliegue: el repositorio oficial usa PyTorch (`pip install git+https://github.com/mkpoli/han2ids`) y el CLI `han2ids glyph.png --checkpoint ...`; tambien hay exportacion ONNX con encoder y decoder separados, lo que permite integrarlo en runtimes ONNX. No se documenta soporte directo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo estandar.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos equivalentes en la informacion proporcionada. Los modelos generalistas de vision-lenguaje (como Qwen-VL, LLaVA o PaliGemma) no estan especializados en transcripcion IDS de glifos Han, y no se han encontrado alternativas especificas de la misma categoria en los datos disponibles.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| han2ids `v0.14-zitools-soup` | 35,3M | 48 tokens (decoder) | Glifo Han a IDS | Mixta (`mixed-source-weights`) | Hugging Face y GitHub |
| Alternativas especializadas en IDS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena principalmente con glifos impresos y manuscritos de fuentes y datasets concretos (Noto Serif CJK, IPAmj Mincho, Jigmo, MakeMeAHanzi, HNG); puede degradarse en estilos tipograficos no representados.
- Riesgo de alucinacion: en glifos ambiguos o danados, la decodificacion greedy puede producir secuencias IDS plausibles pero incorrectas; se recomienda usar `--top-k 3` y revisar la confianza.
- Limitaciones de contexto: el decoder tiene `max_len = 48` tokens, insuficiente para glifos con composiciones muy profundas o cadenas de trazos extensas.
- Rendimiento limitado en glifos sinteticos con `#()`/`[]`: el benchmark `yibai-syntax-synth-500` solo alcanza el 35,60%, muy por debajo del 88% en `yibai-lv1-test`.
- Restricciones de licencia: los pesos derivan de fuentes y datasets con terminos separados (SIL OFL 1.1, IPA Font License v1.0, CC0 1.0, MIT, CC BY-SA 4.0 / GPL-2.0-or-later y Arphic Public License); es obligatorio revisar `NOTICE.md` y `LICENSES/` antes de uso comercial.
- Caveat para produccion: el modelo solo cubre zh, ja y ko en el ambito de glifos Han; no es un OCR completo ni un modelo de lenguaje general.
- El benchmark `historical-source-disjoint` muestra una ligera regresion (-0,13 puntos) en `v0.14-soup` frente a `v0.13`, por lo que en glifos historicos fuera de distribucion conviene validar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mkpoli/han2ids
- Repositorio GitHub: https://github.com/mkpoli/han2ids
- Demo en navegador: https://ids.mkpo.li/ocr/
- Resultados de benchmark: https://github.com/mkpoli/han2ids/blob/main/benchmark/RESULTS.md
- Aviso de licencias: https://huggingface.co/mkpoli/han2ids/blob/main/NOTICE.md
- Dataset yi-bai/ids: https://github.com/yi-bai/ids
- HNG basic dataset: https://github.com/chise/hng-basic-data
- MakeMeAHanzi: https://github.com/skishore/makemeahanzi
