# foliokestrel/folio-fold

## Resumen

Folio Fold es un modelo de vision por computador desarrollado por el usuario foliokestrel, orientado a la digitalizacion de libros y documentos historicos. Su tarea es concreta: dada una fotografia o escaneo de un libro abierto, sugiere una linea recta que divide el pliego en las dos paginas enfrentadas, siguiendo la encuadernacion aunque este inclinada. El modelo devuelve los puntos extremos de esa linea como fracciones del ancho de la imagen y puede dibujar una superposicion para revision humana.

Es un modelo extremadamente ligero: el peso ONNX ocupa 703 KB y el repositorio completo 0,1 GB, con 174.770 parametros segun los metadatos del Hub. Se ejecuta en CPU y funciona sin conexion tras la descarga, lo que lo hace adecuado para flujos de digitalizacion masiva en entornos con recursos limitados. La relevancia actual radica en que automatiza un paso tedioso del procesamiento de patrimonio documental (localizar el pliegue) sin requerir GPU ni servicios en la nube, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de vision para regresion de puntos de pliegue) |
| Parametros totales | 174.770 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX de 703 KB) |
| Idiomas soportados | no disponible (procesamiento de imagen, independiente del idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (peso de 703 KB); repositorio con safetensors y ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se sabe que es un modelo de vision por computador empaquetado en formato ONNX y ejecutado con onnxruntime, con 174.770 parametros y un peso de 703 KB. La salida son dos coordenadas horizontales (`top_x` y `bottom_x`) expresadas como fracciones del ancho de la imagen orientada por EXIF, medidas desde el borde izquierdo en la parte superior e inferior de la imagen completa. La linea cruza a altura fraccional `y` en `(1-y)*top_x + y*bottom_x`. El resultado incluye tambien el ancho y alto mostrados en pixeles y `row_support`, una medida no calibrada de acuerdo entre filas.

El modelo se evalua con el dataset `foliokestrel/folio-spread-bench`. La metrica de error es la mayor distancia horizontal de un punto de referencia a la linea predicha, dividida por el ancho completo de la fotografia. En los ejemplos publicados, un libro de himnos del siglo XVI obtiene un 0,19 % de error y una vitrina de exposicion un 28,55 %. No se dispone de informacion sobre el numero de tokens de entrenamiento (no aplica), la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Prediccion de una linea de pliegue recta sobre fotografias o escaneos de libros abiertos, con capacidad de seguir encuadernaciones inclinadas.
- Salida en JSON con los puntos extremos (`top_x`, `bottom_x`), dimensiones mostradas y `row_support`.
- Generacion de imagenes PNG con superposicion de la linea sugerida para revision.
- Procesamiento por lotes de carpetas de escaneos mediante `folio-fold-batch prepare` y `folio-fold-batch export`.
- Revision offline en navegador local con la pagina incluida en el wheel (modelo, previsualizaciones y decisiones permanecen en el equipo).
- Soporte de imagenes PNG y TIFF en escala de grises de 16 bits sin signo en la version 0.5.1 (la prediccion usa los ocho bits altos de cada muestra).
- Importador TIFF de profundidad completa para dividir y guardar TIFF a la profundidad original.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para una tarea concreta.

## Casos de uso

- Digitalizacion masiva de fondos bibliotecarios: el modelo sugiere el pliegue de cada escaneo en una carpeta y el revisor aprueba o corrige en el navegador local antes de exportar las dos paginas como PNG, sin enviar imagenes a ningun servidor.
- Procesamiento de libros historicos con encuadernacion inclinada: la linea predicha puede seguir pliegues angulados (el ejemplo del libro de himnos del siglo XVI obtiene 0,19 % de error), algo que un corte vertical fijo no cubre.
- Revision priorizada por evidencia debil: la opcion "Weakest fold evidence first" ordena los escaneos por menor `row_support`, de modo que el revisor empieza por los casos dudosos; en 48 fotografias de libros japoneses del Metropolitan Museum of Art, las 12 primeras inspecciones encontraron 11 de los 18 cortes que erraban un punto marcado en mas de un 2 % del ancho.
- Exportacion parcial y reanudacion de revisiones: `Save decisions` descarga `fold-decisions.json` y `Load decisions` permite retomar el trabajo; `folio-fold-batch export` genera `whole.png` para paginas enteras y `left.png`/`right.png` para pliegos divididos, omitiendo los escaneos pendientes o descartados.
- Integracion en pipelines de patrimonio digital sin dependencias de red: al ejecutarse en CPU con onnxruntime y 703 KB de pesos, puede incorporarse a flujos automatizados en estaciones de trabajo modestas o entornos aislados.
- Revision de portadas, paginas de titulo y hojas sueltas: la opcion "Keep whole page" conserva la imagen como un solo PNG cuando no procede dividir, y "Skip scan" omite el escaneo.
- Uso interactivo sin Python: la pagina "Book spread editor" permite abrir una muestra y pulsar "Suggest fold" para obtener la linea y corregirla colocando dos puntos sobre el pliegue visible.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son ejemplos cualitativos con su error medido segun la metrica descrita (mayor distancia horizontal de un punto de referencia a la linea, dividida por el ancho de la fotografia):

| Ejemplo | Error |
|---|---|
| Libro de himnos del siglo XVI | 0,19 % |
| Vitrina de exposicion | 28,55 % |

Ademas, en 48 fotografias de libros japoneses del Metropolitan Museum of Art, un corte central simple cumplio la tolerancia en 45 de las fotografias uniformemente encuadradas, frente a 30 de Folio Fold. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y el peso ONNX ocupa 703 KB.
- GPU recomendadas: no disponible; no se menciona soporte de GPU en la model card.
- Cabe en cualquier equipo: al ejecutarse en CPU con 703 KB de pesos y un wheel que incluye pesos, pagina de revision offline y fuentes, funciona en maquinas sin GPU.
- Opciones de despliegue: onnxruntime (libreria declarada), wheel `folio_fold-0.5.1-py3-none-any.whl`, comandos `folio-fold`, `folio-fold-batch`, `python locate.py`, `python batch_review.py` y `python pdf_review.py` desde el checkout, y la pagina web "Book spread editor".
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card menciona como referencia un "corte central simple" (heuristica vertical al 50 % del ancho), que en 48 fotografias de libros japoneses del Metropolitan Museum of Art cumplio la tolerancia en 45 casos frente a 30 de Folio Fold; no se trata de un modelo comparable sino de una linea base.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Fold | 174.770 | no disponible | 0,19 % de error en libro de himnos; 28,55 % en vitrina; 30/48 en conjunto del Met | apache-2.0 | Hugging Face (327 descargas) |
| Corte central simple (linea base) | no aplica | no aplica | 45/48 en conjunto del Met | no aplica | heuristica incluida en la herramienta |

## Limitaciones y advertencias

- El modelo siempre propone una linea, incluso en paginas sueltas, fondos o encuadernaciones curvas; no detecta cuando no hay pliegue que dividir.
- Las entradas deben mostrar un pliego abierto y en posicion vertical; no se documenta comportamiento con imagenes rotadas o multiple pliegues.
- En el ejemplo de la vitrina de exposicion el error es del 28,55 %, lo que indica que el modelo puede fallar claramente en escenas no tipicas.
- En el conjunto de 48 fotografias del Met, Folio Fold obtuvo 30 aciertos frente a 45 de un corte central simple en fotografias uniformemente encuadradas, por lo que en fondos con encuadre homogeneo puede ser menos fiable que una heuristica.
- `row_support` es una medida no calibrada de acuerdo entre filas y no debe interpretarse como probabilidad.
- La version 0.5.1 de inferencia por imagen acepta PNG y TIFF en escala de grises de 16 bits sin signo, pero la prediccion y la superposicion usan los ocho bits altos de cada muestra; para conservar la profundidad completa hay que usar el importador TIFF especifico.
- La licencia Apache 2.0 permite uso comercial, pero las imagenes de ejemplo de la model card son obras de terceros bajo CC BY-SA 4.0 (PMRMaeyaert y 3s) y no se cubren por la licencia del modelo.
- El instalador del wheel verifica el SHA-256 del wheel fijado en `config.json`; conviene revisar esa revision antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-fold
- Dataset de evaluacion: https://huggingface.co/datasets/foliokestrel/folio-spread-bench
- Wheel versionado: https://huggingface.co/foliokestrel/folio-fold/resolve/e419a829e202c38261c522ca8005f467d8c10ef3/wheels/folio_fold-0.5.1-py3-none-any.whl
- Editor de pliegos (demo web): https://foliokestrel-folio-straighten.static.hf.space/spread.html
- Imagen de ejemplo (libro de himnos): https://commons.wikimedia.org/wiki/File:PM_098270_E_Pastrana.jpg
- Imagen de ejemplo (vitrina): https://commons.wikimedia.org/wiki/File:Bibel_og_Kalk_K%C3%A5fjord.jpg
- Licencia de las imagenes de ejemplo: https://creativecommons.org/licenses/by-sa/4.0/
