# fffoivos/greek-ocr

## Resumen

Greek OCR (v0.11) es un reconocedor de texto a nivel de linea para griego impreso desarrollado por el usuario de Hugging Face fffoivos. Lee griego moderno (monotonico) y politonico, ademas de texto en latin y cirilico, lineas mixtas, numeros y elementos de pagina, mediante un codec CTC unificado en NFD de 278 clases (`v2.1+t0`). El modelo recibe una imagen recortada de una linea de texto y devuelve su transcripcion; solo necesita un segmentador de lineas por delante, que forma parte del propio toolkit, sin requerir un modelo de layout.

Se publican tres tamanos (`x1`, `x1.5` y `x2`) con 3,78 M, 8,40 M y 14,84 M de parametros respectivamente, entrenados durante 200k actualizaciones con un schedule plano + cosine decay. La version v0.11 amplia el codec de 266 a 278 clases y mejora respecto a v0.10 en 27/35 paneles de validacion (x1), 25/35 (x1.5) y 22/35 (x2), sin ningun panel peor. Es relevante porque cubre OCR historico griego politonico y actas parlamentarias escaneadas (1862-1967) con tasas de error muy bajas (CER de 0,387% a 0,554% en `eleni_validation`) en modelos de menos de 15 M de parametros, con licencia Apache 2.0 y plugin oficial para Docling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de lineas convolucional compacto con atencion global y cabeza CTC en NFD (`arch=compact`, `head=nfd`, `output_stride=4`) |
| Parametros totales | 3,78 M (`x1`) / 8,40 M (`x1.5`) / 14,84 M (`x2`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de linea, altura 48 px, `pad_margin=128`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego moderno (`el`), griego antiguo/politonico (`grc`); tambien latin y cirilico en lineas mixtas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15,1 MB / 33,6 MB / 59,4 MB por tamano); repo de 1,8 GB en total |

## Arquitectura y entrenamiento

La arquitectura es un reconocedor de lineas `compact` de tipo convolucional con atencion global y cabeza CTC, con `output_stride=4` y 278 clases de salida segun el codec `v2.1+t0` (SHA-256 `dd45e816b0f4bcb1c04df7b0427d432da37ea30d5ad828286bd9017083790730`). La entrada es una imagen de linea en escala de grises redimensionada a altura 48, normalizada con media 0,5 y desviacion estandar 0,5, y rellenada a la derecha con el propio fondo de la linea (`pad_margin=128`). La decodificacion es CTC voraz (greedy) y la prediccion se realiza en Unicode NFD. El pipeline es de dos etapas: un segmentador de lineas del toolkit corta la pagina y el reconocedor procesa cada linea; no se necesita modelo de layout.

Las tres variantes se entrenaron con 200k actualizaciones y schedule plano + cosine decay. `x1` usa margin padding (`M`) y LR `1,0x`; `x1.5` y `x2` usan pools reales sin tope (`EB`), aumentacion completa de escaneo y digital (`G`) y LR `0,5x`. Los datos provienen de `fffoivos/greek-ocr-lines` (v0.6: libros escaneados, griego moderno nacido digital, lineas mixtas/latin/cirilico, splits de evaluacion y lineas sinteticas) y `fffoivos/greek-ocr-eleni-lines` (actas parlamentarias historicas griegas escaneadas, 1862-1967, emparejadas con `parisaslanidis/eleni`). La model card no menciona RLHF ni DPO. Segun la model card, v0.11 requiere `fffoivos/greek-ocr-toolkit` `main` (commit `e1eb75881` o posterior); los usuarios fijados a la version de 266 clases pueden cargarla con `revision="v0.10"`.

## Capacidades

- Reconocimiento de texto impreso griego moderno (monotonico) y griego politonico/antiguo, con salida en NFD.
- Reconocimiento de texto en latin y cirilico, y de lineas mixtas que combinan alfabetos, numeros y elementos de pagina.
- OCR sobre libros escaneados, texto nacido digital y actas parlamentarias historicas.
- Complemento (plugin) de Docling: Docling aporta el layout de pagina y el plugin ejecuta el segmentador de lineas del toolkit y este reconocedor por linea.
- Decodificacion greedy CTC con codec unificado de 278 clases.
- Tres tamanos con distintos compromisos de precision y peso (`x1`, `x1.5`, `x2`).
- No dispone de tool calling, agentes, modo thinking, vision generativa ni audio segun la informacion disponible.

## Casos de uso

- Digitalizacion de libros griegos escaneados: el modelo `x2` alcanza CER de 1,062% en `scanned_v05/all`, adecuado para corpus de investigacion filologica donde se requiere baja tasa de error por caracter y peso minimo (59,4 MB de pesos).
- Procesamiento de actas parlamentarias historicas (1862-1967): con `x1.5` se obtiene CER de 0,387% en `eleni_validation` (0,270% en el subconjunto `inside`), lo que permite levantar texto de miles de paginas escaneadas con hardware modesto.
- Edicion de textos griegos antiguos politonicos: CER de 1,150% en `scanned_v05/polytonic` y 1,494% en `native/validation/polytonic` con `x2`, para transcripcion de ediciones criticas y corpus clasicos.
- Extraccion de texto en documentos nacidos digitales: CER de 0,694% (x2) y 0,671% (x1.5) en `b1_digital/all`, util para PDFs con capa de imagen o re-OCR en pipelines documentales.
- Integracion en pipelines de Docling: el plugin de OCR del toolkit procesa cada pagina con el segmentador de lineas y llamada al reconocedor, para flujos de ingestion documental con layout automatico.
- OCR de lineas mixtas con latin y cirilico: documentos griegos que incluyen citas en otros alfabetos o numeracion, sin necesitar modelos adicionales por alfabeto.
- Procesamiento en CPU o GPU consumer: con `x1` (3,78 M de parametros, 15,1 MB) se puede ejecutar batch de lineas en entornos sin GPU dedicada y aun superar a `v0.10 x2` en `scanned_v05/all`, `harvest_dev`, `seal04_dev`, Parlamento y nacido digital.
- Construccion de datasets de entrenamiento OCR: las lineas reconocidas con baja CER pueden servir como preetiquetado en proyectos de digitalizacion a gran escala.

## Benchmarks y rendimiento

CER en puntos porcentuales (1,00% = 0,0100; menor es mejor). Valores sobre paneles de validacion; cada celda muestra el checkpoint `seed 0` publicado (media de la receta sobre 2 semillas entre parentesis).

| Panel de validacion | `v0.10 x1` | `v0.11 x1` | `v0.10 x1.5` | `v0.11 x1.5` | `v0.10 x2` | `v0.11 x2` |
|---|---:|---:|---:|---:|---:|---:|
| Libros escaneados (`scanned_v05/all`) | 1,131% | 1,084% (1,091%) | 1,132% | 1,086% (1,087%) | 1,099% | 1,062% (1,074%) |
| Escaneado politonico (`scanned_v05/polytonic`) | 1,218% | 1,170% (1,180%) | 1,217% | 1,179% (1,180%) | 1,188% | 1,150% (1,165%) |
| Escaneado moderno (`scanned_v05/modern`) | 0,462% | 0,469% (0,465%) | 0,468% | 0,448% (0,447%) | 0,460% | 0,441% (0,444%) |
| `harvest_dev` (16.350 lineas) | 0,983% | 0,946% (0,948%) | 1,000% | 0,982% (0,977%) | 0,976% | 0,943% (0,954%) |
| `seal04_dev` (revisado a mano) | 0,871% | 0,688% (0,734%) | 0,772% | 0,772% (0,811%) | 0,850% | 0,730% (0,720%) |
| Politonico historico (`native/validation/polytonic`) | 1,603% | 1,539% (1,561%) | 1,581% | 1,502% (1,511%) | 1,534% | 1,494% (1,513%) |
| Parlamento escaneado (`eleni_validation`) | 3,693% | 0,554% (0,540%) | 4,490% | 0,387% (0,422%) | 4,348% | 0,474% (0,459%) |
| Parlamento interior (`eleni_validation/inside`) | 0,978% | 0,361% (0,357%) | 0,939% | 0,270% (0,293%) | 1,002% | 0,354% (0,332%) |
| Nacido digital (`b1_digital/all`) | 1,090% | 0,792% (0,798%) | 0,963% | 0,671% (0,698%) | 0,904% | 0,694% (0,668%) |

Eleccion segun la model card: `x2` es el mas preciso en libros escaneados (1,062%), `harvest_dev` (0,943%) y nacido digital (0,694%); `x1.5` es casi la mitad de tamano y el mejor en actas parlamentarias (0,387%); `x1` es la opcion mas rapida y ligera (15,1 MB, 3,78 M parametros) superando a `v0.10 x2` en `scanned_v05/all`, `harvest_dev`, `seal04_dev`, Parlamento y nacido digital. Los conjuntos de test reservados (`harvest_test` y `seal04_test`) no se han tocado para v0.11 y siguen sellados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos (15,1 MB, 33,6 MB y 59,4 MB) la huella es muy reducida y cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, modelos de cualquier familia actual (RTX, A100, H100) no presentan restriccion.
- Cabe en GPU consumer: si, en todas las disponibles en el mercado, dado el tamano de parametros.
- Opciones de despliegue: toolkit oficial `fffoivos/greek-ocr-toolkit` (entrenamiento, exportacion y plugin de Docling), con modelo en safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de reconocedor de lineas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la informacion proporcionada. La unica comparativa oficial es entre las propias versiones `v0.10` y `v0.11` y entre los tres tamanos, detallada en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo opera a nivel de linea: requiere un segmentador de lineas previo; no realiza deteccion de layout por si mismo (la model card indica que Docling no tiene segmentador de lineas propio y que el plugin del toolkit cubre esa funcion).
- El codec cambio de 266 a 278 clases en v0.11; versiones antiguas del toolkit no son compatibles y hay que usar `main` (commit `e1eb75881` o posterior) o fijar `revision="v0.10"`.
- Los conjuntos de test reservados (`harvest_test`, `seal04_test`) siguen sellados hasta despues de la siguiente campana de arquitectura (`T18`); las cifras publicadas son solo de validacion.
- Cambio de notacion: los resultados se reportan en CER porcentual (1,00% = 0,0100) y en NFD; hay que normalizar la salida si el consumidor espera NFC.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- No se detallan restricciones adicionales de licencia: Apache 2.0 permite uso comercial con atribucion, pero no hay informacion sobre exclusiones, datos de terceros o responsabilidades en la model card.
- Los casos de uso dependen de la calidad del segmentador de lineas; errores de segmentacion degradaran la transcripcion aunque el reconocedor sea preciso.

## Enlaces

- Repositorio del modelo: https://huggingface.co/fffoivos/greek-ocr
- Coleccion Greek OCR: https://huggingface.co/collections/fffoivos/greek-ocr-6ae31daecc6287d823a870ba
- Dataset `fffoivos/greek-ocr-lines`: https://huggingface.co/datasets/fffoivos/greek-ocr-lines
- Dataset `fffoivos/greek-ocr-eleni-lines`: https://huggingface.co/datasets/fffoivos/greek-ocr-eleni-lines
- Dataset `parisaslanidis/eleni`: https://huggingface.co/datasets/parisaslanidis/eleni
- Toolkit (codigo, entrenamiento, exportacion, plugin Docling): https://github.com/fffoivos/greek-ocr-toolkit
- Docling: https://github.com/docling-project/docling
