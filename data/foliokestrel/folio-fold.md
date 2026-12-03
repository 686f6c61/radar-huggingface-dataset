# foliokestrel/folio-fold

## Resumen

Folio Fold es un modelo de vision por computador de dominio muy especifico desarrollado por el usuario foliokestrel (sin afiliacion corporativa publica). Su funcion es sugerir la linea de corte que separa las dos paginas enfrentadas de un libro abierto fotografiado o escaneado, devolviendo una recta que puede seguir un lomo inclinado. No es un modelo generativo ni un LLM: es un regresor de coordenadas que predice dos puntos (superior e inferior) expresados como fracciones del ancho de la imagen.

El modelo es extremadamente pequeno: 174.770 parametros totales y unos 703 KB en pesos ONNX, lo que permite inferencia en CPU, offline y en cualquier equipo sin GPU. Se distribuye bajo licencia Apache 2.0 con pesos en safetensors y ONNX, y esta pensado para integrarse en flujos de digitalizacion de libros, especialmente documentos historicos y fotografias de colecciones bibliotecarias.

Su relevancia es practica: automatiza el paso previo al recorte de paginas en proyectos de digitalizacion masiva, donde revisar manualmente cada escaneo es costoso. El autor publica ademas un benchmark propio (Folio Spread Bench) y herramientas de revision por lotes que permiten corregir las sugerencias antes de exportar las paginas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para regresion de linea de corte; pesos ONNX) |
| Parametros totales | 174.770 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX ya ligeros, 703 KB) |
| Idiomas soportados | no disponible (procesa imagenes, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de red, capas, funciones de activacion) ni el proceso de entrenamiento (numero de imagenes, composicion del dataset, tecnicas de aumento de datos o funcion de perdida). Solo se indica que el modelo esta empaquetado para onnxruntime y que se entrena/evalua contra el dataset foliokestrel/folio-spread-bench, publicado por el mismo autor.

La salida es una linea recta definida por dos coordenadas horizontales fraccionarias: `top_x` y `bottom_x`, medidas sobre el ancho de la imagen ya orientada por EXIF. En una altura fraccionaria `y`, la linea cruza en `(1-y)*top_x + y*bottom_x`. El resultado incluye tambien el ancho y alto mostrados en pixeles y `row_support`, una medida no calibrada de acuerdo entre filas. El modelo siempre propone una linea, incluso en paginas sueltas, fondos o lomos curvos, por lo que requiere revision humana.

## Capacidades

- Prediccion de la linea de pliegue entre dos paginas enfrentadas de un libro abierto.
- Manejo de lomos inclinados y no verticales (la recta puede seguir el angulo del encuadernado).
- Inferencia en CPU, offline, con pesos de 703 KB.
- Salida en JSON con coordenadas fraccionarias y metadatos (`top_x`, `bottom_x`, ancho, alto, `row_support`).
- Generacion de overlay PNG para inspeccion visual de la linea sugerida.
- Flujo de revision por lotes con pagina HTML local: aprobar corte, mantener pagina completa, omitir escaneo, marcar dos puntos manualmente y exportar paginas a resolucion completa.
- Ordenacion de revision por "evidencia de pliegue mas debil" para priorizar los casos dudosos.
- Exportacion con verificacion SHA-256 de cada fuente y metadatos en `pages.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Digitalizacion masiva de fondos bibliotecarios: procesar lotes de fotografias de libros abiertos y obtener una propuesta de corte por cada una, reduciendo el trabajo manual de segmentacion de paginas.
- Documentos historicos y libros de coro: el modelo maneja lomos inclinados, util en fotografias de manuscritos y libros antiguos donde el encuadernado no es vertical.
- Revision asistida por lotes: usar `folio-fold-batch prepare` para generar sugerencias, revisar en navegador local y exportar solo las paginas aprobadas, manteniendo todo el procesamiento en el equipo.
- Priorizacion de casos dudosos: con la ordenacion por evidencia de pliegue mas debil, un revisor puede concentrarse primero en los escaneos donde el modelo tiene menos confianza.
- Recorte de cubiertas y portadillas: la opcion "Keep whole page" permite conservar como una sola imagen las paginas que no deben dividirse.
- Integracion en pipelines de preservacion digital: la salida JSON con coordenadas permite encadenar el recorte con otras herramientas de correccion, OCR o generacion de PDF.
- Procesamiento offline en entornos restringidos: al ser un modelo de 703 KB en CPU, puede ejecutarse en estaciones de trabajo sin GPU o en entornos sin conexion.

## Benchmarks y rendimiento

La model card reporta dos ejemplos cualitativos con error medido como la mayor distancia horizontal de un punto de referencia a la linea, dividida por el ancho total de la fotografia:

| Ejemplo | Error reportado |
|---|---|
| Libro de himnos del siglo XVI | 0,19 % |
| Vitrina de exposicion | 28,55 % |

Ademas, sobre 48 fotografias de libros japoneses del Metropolitan Museum of Art, el autor indica que las primeras 12 inspecciones (ordenadas por evidencia de pliegue mas debil) encontraron 11 de los 18 cortes que fallaban un punto marcado por mas del 2 % del ancho de imagen; quedaron 7 fallos en los otros 36. Un corte central simple cumplio la tolerancia en 45 de esas 48 fotografias uniformemente encuadradas, frente a 30 de Folio Fold.

No se han publicado resultados completos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; inferencia en CPU.
- GPU recomendadas: no aplica; el modelo corre en CPU.
- Cabe en cualquier consumer GPU y en equipos sin GPU dedicada (pesos de 703 KB).
- Opciones de despliegue: onnxruntime (libreria oficial), paquete wheel `folio_fold` con CLI `folio-fold` y `folio-fold-batch`, y ejecucion desde el checkout con `python locate.py`, `python batch_review.py` y `python pdf_review.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que el modelo funciona offline tras la descarga.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Se trata de una herramienta de dominio muy especifico (deteccion de linea de pliegue en libros abiertos) sin alternativas identificadas en la model card. La unica referencia comparativa interna es el corte central simple (50 % del ancho), que segun el autor supero a Folio Fold en 45 de 48 fotografias uniformemente encuadradas del Metropolitan Museum of Art.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Folio Fold | 174.770 | no aplica | Apache 2.0 | Hugging Face, wheel, ONNX |
| Corte central simple (baseline) | no aplica | no aplica | no aplica | heuristico |
| Otros modelos de segmentacion de documentos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo siempre propone una linea, incluso en paginas sueltas, fondos sin libro o lomos curvos; no indica cuando no hay pliegue.
- Requiere revision humana: el autor recomienda comprobar el overlay antes de exportar.
- En el benchmark de 48 fotografias del Metropolitan Museum of Art, un corte central simple supero a Folio Fold (45 frente a 30 dentro de tolerancia), lo que sugiere que en encuadres uniformes la heuristica puede ser suficiente.
- `row_support` es una medida no calibrada; no debe interpretarse como probabilidad.
- Entrada esperada: una sola doble pagina vertical y orientada; no se documenta comportamiento con rotaciones, multiples libros o perspectivas extremas.
- No se detallan sesgos, composicion del dataset de entrenamiento ni evaluacion por tipo de documento, por lo que la generalizacion a otros fondos es incierta.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no procesa instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-fold
- Dataset de evaluacion: https://huggingface.co/datasets/foliokestrel/folio-spread-bench
- Editor de doble pagina (demo): https://foliokestrel-folio-straighten.static.hf.space/spread.html
- Wheel versionado: https://huggingface.co/foliokestrel/folio-fold/resolve/704067ff8be0c981aeb4e75e271c5508784303e3/wheels/folio_fold-0.4.1-py3-none-any.whl
- Ejemplo de revision offline: examples/center-review/README.md (en el repositorio del modelo)
- Imagen de ejemplo (libro de himnos): https://commons.wikimedia.org/wiki/File:PM_098270_E_Pastrana.jpg
- Imagen de ejemplo (vitrina): https://commons.wikimedia.org/wiki/File:Bibel_og_Kalk_K%C3%A5fjord.jpg
- Licencia de las imagenes de ejemplo: https://creativecommons.org/licenses/by-sa/4.0/
