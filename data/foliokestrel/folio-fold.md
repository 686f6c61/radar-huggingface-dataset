# foliokestrel/folio-fold

## Resumen

Folio Fold es un modelo de visión por computador de dominio muy específico: localiza la línea de plegado (el lomo) en fotografías o escaneos de libros abiertos por la mitad, para poder dividir la imagen en las dos páginas enfrentadas. Lo desarrolla el usuario foliokestrel y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje: es un regresor de coordenadas que devuelve dos valores, la posición horizontal del pliegue en el borde superior y en el inferior de la imagen, expresados como fracciones del ancho total.

Su relevancia está en el nicho: la digitalización de libros, especialmente fondos históricos y manuscritos, requiere separar cada doble página antes de procesarla, y el lomo suele aparecer inclinado o curvado. La propuesta de Folio Fold es una línea recta que puede seguir un lomo angulado, con un modelo de solo 174.770 parámetros (703 KB en ONNX) que funciona en CPU y sin conexión tras la descarga. El repositorio incluye además un revisor offline para lotes de escaneos y un editor de dobles páginas.

La arquitectura concreta no se detalla en la model card. El modelo se publica como ONNX para onnxruntime, con pesos también en safetensors, y se acompaña de un conjunto de evaluación propio, folio-spread-bench, y de ejemplos con tasas de error publicadas (0,19 % en un himnario del siglo XVI, 28,55 % en una fotografía de vitrina).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de regresión de coordenadas sobre imagen, distribuido en ONNX) |
| Parametros totales | 174.770 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; pesos ONNX de 703 KB y safetensors |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime) y safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el procedimiento de entrenamiento. Por el tamaño (174.770 parámetros) y la tarea, se trata de un modelo de visión muy compacto que predice dos coordenadas normalizadas (top_x y bottom_x) a partir de la imagen de una doble página. La salida se interpreta como una recta: en una altura fraccionaria y, la línea cruza en `(1-y)*top_x + y*bottom_x`. El resultado incluye también el ancho y alto mostrados en píxeles y `row_support`, una medida no calibrada de la concordancia entre filas.

El modelo se entrenó y evalúa contra el dataset folio-spread-bench, publicado por el mismo autor. No se especifican en la información disponible el número de imágenes de entrenamiento, la composición del dataset ni si hubo aumentos de datos o ajuste fino posterior. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Predicción de la línea de plegado en imágenes de dobles páginas de libros abiertos, con coordenadas superior e inferior normalizadas al ancho de la imagen.
- Seguimiento de lomos inclinados o angulados mediante una recta con pendiente, no solo una división vertical central.
- Funcionamiento en CPU y totalmente offline una vez descargado el modelo.
- Integración con un flujo de revisión por lotes: preparación de sugerencias, revisión en navegador local, corrección manual con dos puntos y exportación de páginas completas o divididas.
- Exportación de resultados en JSON (`fold-decisions.json`, `pages.json`) con rutas de página completa o de las mitades izquierda y derecha, más el desplazamiento horizontal de la página derecha para recolocarla en el lienzo original.
- Verificación de integridad de los escaneos mediante SHA-256 durante la exportación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Digitalización de fondos históricos: el modelo propone la línea de corte en escaneos de libros antiguos con lomo inclinado, como el ejemplo del himnario del siglo XVI con 0,19 % de error, y el revisor permite corregirla antes de exportar las dos páginas.
- Procesamiento por lotes de bibliotecas digitalizadas: `folio-fold-batch prepare` genera las sugerencias para una carpeta entera de escaneos y la revisión se hace en un navegador local, sin enviar imágenes a ningún servidor.
- Priorización de revisiones: la opción "Weakest fold evidence first" ordena los escaneos por menor `row_support`, de modo que el revisor empieza por los casos con menor apoyo del modelo; en 48 fotografías de libros japoneses del Metropolitan Museum of Art, las primeras 12 inspecciones localizaron 11 de los 18 cortes que fallaban más de un 2 % del ancho.
- Conservación de portadas y páginas únicas: la decisión "Keep whole page" conserva como un único PNG las cubiertas, portadillas o hojas sueltas que no deben dividirse.
- Edición y publicación de facsímiles: el editor de dobles páginas permite colocar dos puntos sobre el pliegue visible y exportar páginas a resolución completa, útil para ediciones digitales anotadas.
- Flujos documentales con requisitos de privacidad: al ejecutarse en CPU y offline, encaja en entornos donde las imágenes no pueden salir de la máquina, como archivos con material restringido.
- Preprocesado para OCR: separar las dos páginas antes de pasar cada una por un motor de OCR evita que el texto de páginas enfrentadas se mezcle en una sola imagen.

## Benchmarks y rendimiento

La model card publica dos ejemplos con error medido como la mayor distancia horizontal de tres puntos de referencia a la línea, dividida por el ancho total de la fotografía:

| Ejemplo | Error |
|---|---|
| Himnario del siglo XVI (PMRMaeyaert, CC BY-SA 4.0) | 0,19 % |
| Fotografía de vitrina (3s, CC BY-SA 4.0) | 28,55 % |

Además, en 48 fotografías de libros japoneses del Metropolitan Museum of Art, un corte central simple cumplió la tolerancia de 2 % del ancho en 45 casos, frente a 30 de Folio Fold. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, y esos benchmarks no aplican a un modelo de esta categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU y pesa 703 KB en ONNX.
- GPU recomendadas: no necesarias; cualquier CPU convencional es suficiente.
- Cabe en cualquier GPU consumer, aunque no es su objetivo; también funciona sin GPU.
- Opciones de despliegue: onnxruntime (librería declarada), con wheel de Python `folio_fold` que incluye los pesos, la página de revisión offline y sus fuentes; también se puede usar la demo web del editor de dobles páginas sin instalar Python.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el modelo es de tamaño mínimo y el coste dominante será la carga y el redimensionado de la imagen.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (localización de líneas de plegado en dobles páginas) en la documentación proporcionada. La model card sí compara el modelo con una heurística, el corte central simple, sobre 48 fotografías del Metropolitan Museum of Art:

| Enfoque | Cortes dentro de tolerancia (2 % del ancho) |
|---|---|
| Corte central simple | 45 de 48 |
| Folio Fold | 30 de 48 |

## Limitaciones y advertencias

- El modelo siempre propone una línea, incluso en páginas únicas, fondos sin libro o lomos curvados; no indica cuándo no hay pliegue.
- La entrada debe mostrar una única doble página en posición vertical; no se documenta el comportamiento con rotaciones, varias páginas o imágenes recortadas.
- En el conjunto de 48 fotografías uniformemente encuadradas, el corte central simple superó a Folio Fold (45 frente a 30 cortes dentro de tolerancia), por lo que el modelo no es universalmente mejor que una heurística trivial.
- `row_support` es una medida no calibrada de concordancia entre filas; sirve para ordenar revisiones, no como probabilidad.
- Las coordenadas se expresan como fracciones del ancho de la imagen orientada por EXIF y medidas sobre la imagen completa, no sobre la página; un uso incorrecto de la fórmula de interpolación produce cortes erróneos.
- No se documentan sesgos demográficos ni de otro tipo, pero el rendimiento puede degradarse en encuadres no uniformes, lomos muy curvados o iluminación adversa, como sugiere el 28,55 % de error del ejemplo de vitrina.
- Licencia Apache 2.0: permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso de cambios; conviene revisar los términos de las imágenes de ejemplo, que son CC BY-SA 4.0 y no forman parte del modelo.
- El instalador del wheel verifica el SHA-256 de la revisión fijada en `config.json`; en producción conviene fijar esa revisión y no depender de descargas no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-fold
- Dataset de evaluación: https://huggingface.co/datasets/foliokestrel/folio-spread-bench
- Wheel versionado: https://huggingface.co/foliokestrel/folio-fold/resolve/9b2e0ec946460d9f85f65c4dcdcc6fd83a67a24b/wheels/folio_fold-0.5.0-py3-none-any.whl
- Editor de dobles páginas (demo): https://foliokestrel-folio-straighten.static.hf.space/spread.html
- Ejemplo de revisión offline: examples/center-review/README.md (en el repositorio)
- Imagen de ejemplo, himnario: https://commons.wikimedia.org/wiki/File:PM_098270_E_Pastrana.jpg
- Imagen de ejemplo, vitrina: https://commons.wikimedia.org/wiki/File:Bibel_og_Kalk_K%C3%A5fjord.jpg
- Licencia de las imágenes de ejemplo: https://creativecommons.org/licenses/by-sa/4.0/
