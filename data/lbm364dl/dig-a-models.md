# lbm364dl/dig-a-models

## Resumen

`lbm364dl/dig-a-models` es un paquete de pesos y artefactos de inferencia publicado por el desarrollador independiente lbm364dl dentro del proyecto `dig-a`, orientado a la extracción fiable de tablas históricas, texto corrido, encabezados y cajas delimitadoras de celdas en documentos de archivo. No es un único modelo, sino una suite de cuatro redes especializadas que se distribuyen conjuntamente: `DigaLayoutNet` (detección de regiones de página y polígonos de líneas de texto), `DigaRestoreNet` (restauración de escaneos y fotografías de móvil), `DigaCellNet` (OCR de celdas históricas sin VLM) y `DigaVLM` (VLM con grounding para tablas y bloques de página).

La relevancia del paquete reside en su enfoque de despliegue: todo el pipeline puede ejecutarse de extremo a extremo en una única GPU NVIDIA o en CPU pura mediante ONNX Runtime y `llama.cpp`, sin dependencia de PyTorch. `DigaVLM` se construye como un LoRA sobre `datalab-to/chandra-ocr-2` (basado en Qwen3.5-4B), con pesos publicados en GGUF (variantes `HYBRID_Q4MLP`, `Q4_K_M` y proyectores multimodales `mmproj-q8_0` y `mmproj-f16`). El repositorio ocupa 8,3 GB e incluye también artefactos ONNX y safetensors.

El proyecto se publica bajo licencia MIT, aunque los pesos de `DigaVLM` derivan de un modelo base con sus propios términos que conviene revisar antes de un despliegue comercial. La model card reporta métricas sobre conjuntos de libros históricos no vistos, con particiones separadas por libro completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite heterogénea: ConvNeXt-Tiny + FPN + DBNet (`DigaLayoutNet`), NAFNet residual U-Net (`DigaRestoreNet`), ConvNeXt-Small 2D + Transformer de 6 capas + CTC (`DigaCellNet`), y LoRA sobre VLM Qwen3.5-4B / `chandra-ocr-2` (`DigaVLM`) |
| Parametros totales | 28,66M (`DigaLayoutNet`) + 19,44M (`DigaRestoreNet`) + 52,41M (`DigaCellNet`) + 4,69B (`DigaVLM`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: `HYBRID_Q4MLP`, `Q4_K_M`; proyectores `mmproj-q8_0`, `mmproj-f16`; ONNX INT8 para `DigaCellNet` en preset CPU |
| Idiomas soportados | no disponible |
| Licencia | MIT (revisar términos del modelo base `datalab-to/chandra-ocr-2` / Qwen3.5 para uso downstream) |
| Formato de pesos | GGUF, ONNX, safetensors, PyTorch (`best.pt`) y adaptadores LoRA (`best_adapter/`) |

## Arquitectura y entrenamiento

La suite combina cuatro componentes con arquitecturas y responsabilidades diferenciadas. `DigaLayoutNet v1` emplea un backbone ConvNeXt-Tiny con FPN y una cabeza DBNet con stride 2 para segmentar regiones de página (`table`, `heading`, `running_head`, `footnote`, `paragraph`, `figure`) y polígonos de líneas de texto. `DigaRestoreNet` es una U-Net residual NAFNet orientada a restaurar iluminación, sangrado de tinta y artefactos en escaneos de archivo y fotografías de móvil. `DigaCellNet v2b` combina un encoder ConvNeXt-Small 2D con un Transformer de 6 capas y decodificación CTC para OCR de celdas históricas (cifras, dittos y claves en superíndice) sin recurrir a un VLM.

`DigaVLM v3` es un ajuste LoRA sobre `datalab-to/chandra-ocr-2` (Qwen3.5-4B) especializado en tablas con grounding (GFT), bloques de página, estructura jerárquica de tablas y arbitraje con zoom. La model card indica que las particiones de entrenamiento, validación y test están separadas estrictamente por libro completo (`src/diga/models/splits.toml`), lo que permite reportar métricas sobre libros no vistos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Detección de regiones de página y polígonos de líneas de texto (`DigaLayoutNet`).
- Restauración de imágenes de documentos: corrección de iluminación, sangrado de tinta y artefactos de fotografía con móvil (`DigaRestoreNet`).
- OCR de celdas históricas independiente de VLM, incluyendo cifras, dittos y claves en superíndice (`DigaCellNet`).
- Extracción con grounding de tablas (GFT), bloques de página y estructura multi-nivel de tablas (`DigaVLM`).
- Arbitraje con zoom sobre regiones de tabla para desambiguar celdas.
- Salida en un DSL validado para las tareas de bloques y estructura de página.
- Ejecución end-to-end en GPU única o en CPU pura mediante ONNX Runtime y `llama.cpp`, sin PyTorch.
- Compatibilidad con endpoints (`endpoints_compatible`) y modo conversacional según los tags del repositorio.
- Soporte de cuantización GGUF y ONNX INT8 para despliegue en CPU.

## Casos de uso

- Digitalización de censos y padrones históricos: `DigaLayoutNet` segmenta las regiones de página, `DigaRestoreNet` limpia escaneos degradados y `DigaCellNet` o `DigaVLM` extraen cada celda con cajas delimitadoras. La model card reporta un caso end-to-end en CPU pura (`censo-ejidal-mx-1935/p23/t01`) con 100 % de exactitud en celdas y cifras.
- Extracción de tablas en libros de archivo con estructura irregular: `DigaVLM` produce tablas con grounding (GFT) y estructura jerárquica, con la opción de arbitraje mediante zoom cuando la celda es ambigua.
- Procesamiento por lotes en servidores sin GPU: el preset `cpu` combina ONNX Runtime y `llama.cpp` con `Q4_K_M`, permitiendo desplegar la suite completa en máquinas sin CUDA y sin PyTorch.
- Digitalización de fondos documentales con fotografías de móvil: `DigaRestoreNet` corrige iluminación y artefactos antes de pasar la imagen a los módulos de layout y OCR.
- Análisis de layout y detección de líneas de texto a escala de página: `DigaLayoutNet` reporta 64,2 ms/página en GPU y 752 ms/página en ONNX CPU, adecuado para pipelines de digitalización masiva.
- Extracción de notas al pie y claves en superíndice en publicaciones históricas: `DigaCellNet` está entrenado específicamente para cifras, dittos y claves en superíndice con métricas reportadas sobre 10 000 recortes no vistos.
- Integración en pipelines de document AI existentes: los formatos ONNX, GGUF y safetensors permiten encajar la suite en orquestadores que ya usen ONNX Runtime o `llama.cpp` sin introducir PyTorch.

## Benchmarks y rendimiento

La model card reporta resultados sobre conjuntos de libros históricos no vistos, con particiones separadas por libro completo:

| Conjunto | Metrica | Resultado |
|---|---|---|
| 8-table unseen suite (4 libros, RTX A2000 12 GB) | Exactitud canónica de cifras | 90,83 % |
| 8-table unseen suite | F1 de fila | 98,98 % |
| 8-table unseen suite | Cajas fiables | 8/8 en 251,4 s (-17,0 % vs `Q6_K`) |
| 8-table unseen suite (4 workers) | Tiempo total / por página | 60,30 s / 15,07 s por página, 6,9 GB VRAM pico |
| Page blocks y table structure (36 ejemplos, 3 libros) | DSL válido | 100,0 % en ambas tareas |
| Page blocks | F1 de tipo / similitud de texto | 0,7839 / 0,7127 |
| Table structure | F1 de rol / header-span / cell-span | 0,8266 / 0,5517 / 0,8344, mediana 4,74 s |
| Layout y líneas de texto (752 páginas no vistas) | F1 tabla @0,50 / @0,75 | 0,8161 / 0,7807 |
| Layout y líneas de texto | AP de notas al pie | 0,5260 (2,7× sobre PP-DocLayoutV3) |
| Layout y líneas de texto | F1 líneas de texto @0,50 | 0,8005 |
| Layout y líneas de texto | Latencia | 64,2 ms/página GPU, 752 ms/página ONNX CPU |
| CPU pura end-to-end (`censo-ejidal-mx-1935/p23/t01`) | Exactitud celda y cifra | 100,0 % (144/144) |
| CPU pura end-to-end | Tiempo total | 87,9 s (0,82 s layout + 83,4 s VLM `Q4_K_M` + 3,25 s CellNet INT8) |
| `DigaCellNet v2b` (10 000 recortes limpios no vistos) | Exacto / cifras / dittos / F1 clave de nota | 74,82 % / 87,39 % / 82,60 % / 72,35 % |
| `DigaCellNet v2b` | Throughput | 254,6 celdas/s GPU, 21–44 celdas/s ONNX CPU INT8 |

## Requisitos de hardware

- VRAM pico reportada de 6,9 GB en la suite de 8 tablas con 4 workers sobre una RTX A2000 de 12 GB.
- `DigaVLM` con preset GPU (`HYBRID_Q4MLP` + `mmproj-q8_0`) y preset CPU (`Q4_K_M` + `mmproj-q8_0`).
- `DigaCellNet` en preset CPU con cuantización INT8 ONNX; en preset GPU sin cuantización.
- Cabe en GPU de consumo: la model card reporta ejecución en RTX A2000 de 12 GB; no se especifican otros modelos de consumo.
- Despliegue mediante `llama.cpp` para el VLM en GGUF y ONNX Runtime para los módulos de layout, restauración y OCR de celdas.
- Modo CPU pura sin PyTorch ni CUDA, con throughput de 21–44 celdas/s en `DigaCellNet` INT8 y 752 ms/página en `DigaLayoutNet`.
- Scripts de arranque incluidos: `tools/start_vlm_server.sh` (GPU por defecto) y `tools/start_vlm_server.sh --cpu`.
- Latencia reportada de `DigaVLM` en CPU pura: 83,4 s para una página en el caso `censo-ejidal-mx-1935/p23/t01`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lbm364dl/dig-a-models` | 28,66M + 19,44M + 52,41M + 4,69B | no disponible | Suite OCR histórica + VLM con grounding | MIT (revisar base) | Hugging Face, repo GitHub `dig-a` |
| `datalab-to/chandra-ocr-2` | 4,69B (base de `DigaVLM`) | no disponible | VLM OCR de documentos | no disponible en esta ficha | Hugging Face |
| PP-DocLayoutV3 | no disponible | no disponible | Detección de layout | no disponible | Referenciado en la model card como baseline |
| Qwen3.5-4B | 4,69B (base de `DigaVLM`) | no disponible | LLM/VLM generalista | no disponible en esta ficha | Hugging Face |

La model card solo compara explícitamente con PP-DocLayoutV3 en AP de notas al pie (2,7× superior) y con la variante `Q6_K` de `DigaVLM` en tiempo de ejecución (-17,0 % con `HYBRID_Q4MLP`).

## Limitaciones y advertencias

- Los pesos de `DigaVLM` derivan de `datalab-to/chandra-ocr-2` / Qwen3.5; aunque el paquete se publica bajo MIT, deben revisarse los términos del modelo base antes de un despliegue comercial.
- La model card no detalla sesgos conocidos ni tasas de alucinación.
- No se especifican idiomas soportados en la información disponible; la suite está orientada a documentos históricos, lo que puede limitar su generalización a otros dominios.
- La longitud de contexto de `DigaVLM` no está documentada.
- Las métricas reportadas corresponden a conjuntos propios separados por libro; la generalización a otros fondos documentales no está verificada externamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.
- El pipeline requiere descargar presets específicos (`cpu`, `gpu`, `all`) y verificar el estado con `dig-a models status` antes de arrancar el servidor VLM.
- La cuantización INT8 de `DigaCellNet` en CPU reduce el throughput a 21–44 celdas/s frente a 254,6 celdas/s en GPU, lo que puede ser limitante en digitalizaciones masivas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lbm364dl/dig-a-models
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Repositorio GitHub del proyecto: https://github.com/lbm364dl/dig-a
