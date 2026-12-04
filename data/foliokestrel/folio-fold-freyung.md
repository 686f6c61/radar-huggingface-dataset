# foliokestrel/folio-fold-freyung

## Resumen

Folio Fold · Freyung registers es un modelo de visión por computador de dominio muy específico: detecta la línea de plegado (el corte entre dos páginas enfrentadas) en escaneos de libros y registros históricos encuadernados. Lo desarrolla el usuario foliokestrel como adaptación del modelo base foliokestrel/folio-fold, afinado con 26 escaneos de registros parroquiales de Freyung. No es un modelo de lenguaje: es un regresor geométrico que devuelve dos coordenadas (extremo superior e inferior de la línea de corte) expresadas como fracción del ancho de la imagen.

El modelo resuelve un problema concreto de digitalización masiva: separar automáticamente las dos páginas de una doble página escaneada para poder exportarlas como imágenes independientes. Su relevancia está en el tamaño (174.770 parámetros, 703 KB en ONNX) y en que se ejecuta íntegramente en CPU sin conexión, lo que permite procesar lotes grandes de escaneos en hardware modesto. La adaptación mejora de forma notable al modelo original en el dominio de registros encuadernados similares a los de Freyung, a costa de un ligero retroceso en escaneos recortados o inclinados.

La información disponible no incluye datos sobre arquitectura interna, longitud de contexto (no aplica, es un modelo de visión), idiomas ni pipeline de Hugging Face. El repositorio incluye además un revisor offline en HTML y scripts de exportación que convierten cada doble página aprobada en dos PNG independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión; grafo ONNX con entrada de imagen y salida de coordenadas) |
| Parametros totales | 174.770 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; los documentos de entrenamiento son registros históricos, presumiblemente en alemán) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (fold.onnx) y safetensors en el repositorio |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna del modelo base folio-fold ni de esta adaptación. Por el tamaño (174.770 parámetros) y la tarea (regresión de dos coordenadas a partir de una imagen), se trata de una red convolutional o un modelo visual muy compacto, no de un transformer generativo. La entrada es una imagen de escaneo y la salida son dos valores (`top_x`, `bottom_x`) que representan los extremos de la línea de corte como fracción del ancho de la imagen mostrada, en la parte superior e inferior de la imagen completa tras aplicar la orientación EXIF. Para una altura dada se interpola linealmente entre ambos extremos.

El ajuste se realizó sobre 26 escaneos nativos de registros históricos de Freyung, partiendo del modelo folio-fold. El autor incluye un control sintético que continúa el modelo original con el mismo número de actualizaciones sobre dobles páginas artificiales, lo que permite aislar el efecto del ajuste real frente al mero entrenamiento adicional. No se especifican el número de tokens (no aplica), la composición exacta del dataset ni si hubo técnicas de alineación tipo RLHF/DPO. El modelo produce una línea incluso en hojas sueltas y láminas ilustradas, donde la propuesta puede no tener sentido físico.

## Capacidades

- Detección de la línea de plegado entre dos páginas enfrentadas en escaneos de libros y registros encuadernados.
- Propuesta de líneas inclinadas (no solo verticales), a diferencia de localizadores de corte fijo.
- Salida de dos coordenadas normalizadas (`top_x`, `bottom_x`) más una métrica interna `row_support`, que mide la concordancia entre filas de la imagen y no tiene interpretación probabilística calibrada.
- Revisor offline incluido: permite inspeccionar la propuesta, mover cualquiera de los dos extremos, mantener una portada entera y exportar cada página aprobada a la resolución de entrada.
- Exportación a PNG izquierdo y derecho con transparencia en los bordes y registro de metadatos (nombre de fichero, digest y corte) en `pages.json`.
- Procesamiento por lotes de carpetas de escaneos de un solo fotograma mediante `batch_review.py`.
- Integración en Python mediante `FoldLocator`, reutilizando una única sesión ONNX.
- Ejecución en CPU sin conexión, sin dependencia de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Digitalización de archivos parroquiales: el modelo propone el corte entre páginas en registros encuadernados similares a los de Freyung, donde el ajuste eleva la tasa de acierto dentro de la banda anotada de 6/16 a 16/16 en parroquias retenidas. Se usaría en un pipeline por lotes que separa cada doble página en dos imágenes antes de la catalogación.
- Revisión humana asistida de escaneos: el revisor HTML incluido permite validar o corregir la propuesta, mover extremos y exportar las páginas aprobadas, lo que encaja en flujos de control de calidad donde un operador revisa lotes grandes.
- Preprocesado para OCR de libros históricos: separar las páginas antes de pasar el OCR evita que el texto de una página contamine el reconocimiento de la otra y permite alinear cada página por separado.
- Procesamiento masivo en hardware modesto: con 703 KB y ejecución en CPU, se puede desplegar en servidores sin GPU o incluso en portátiles para lotes de miles de escaneos.
- Conservación y difusión de patrimonio: generación de facsímiles digitales página a página con metadatos de trazabilidad (digest y coordenadas de corte) para archivos y bibliotecas.
- Investigación sobre localización de pliegues: el modelo y su benchmark (folio-spread-bench) sirven como línea base para comparar localizadores de corte en distintos tipos de encuadernación y condiciones de escaneo.
- Integración en herramientas de escritorio: la API `FoldLocator` permite incrustar la detección de corte en aplicaciones Python de gestión documental sin infraestructura adicional.

## Benchmarks y rendimiento

El autor publica resultados de acierto (la línea permanece dentro de la banda anotada del pliegue en toda la altura evaluada) comparando el modelo original, un control sintético y la adaptación Freyung.

| Fuente y encuadre | Escaneos | Original | Control sintético | Freyung |
|---|---:|---:|---:|---:|
| Páginas de entrenamiento de Freyung, nativas | 26 | 15 | 16 | 26 |
| Parroquias retenidas, nativas | 16 | 6 | 9 | 16 |
| Otros archivos, nativas | 170 | 123 | 120 | 125 |
| Otros archivos, recorte desplazado | 170 | 133 | 135 | 123 |
| Otros archivos, recorte inclinado | 170 | 131 | 129 | 123 |

En los 170 escaneos nativos de otros archivos, los 125 aciertos incluyen 12 ganancias y 10 pérdidas respecto al original. El localizador de corte fijo de Zhnivo alcanza 159 en esos mismos escaneos nativos, aunque no propone líneas inclinadas. En la comprobación con líneas de escritura anotadas, la propuesta de Freyung cruza 749 de 30.280 líneas base PAGE (frente a 687 del original), con 224 líneas nuevas cruzadas y 162 despejadas; el número de escaneos con al menos un cruce baja de 100 a 93. En los 48 libros japoneses Met estudiados previamente, la adaptación queda dentro del 2 % del ancho en las tres alturas marcadas en 38 fotografías, frente a 30 del original.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU (703 KB de pesos ONNX).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo de consumo: sí, por tamaño y por ausencia de requisitos de aceleración.
- Opciones de despliegue: onnxruntime (librería declarada), con scripts `locate.py`, `infer.py` y `batch_review.py`; el revisor offline se abre en el navegador y funciona localmente.
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencias: se instalan desde `requirements.txt`; el modelo lee `config.json` para seleccionar los pesos ONNX, verificar el digest SHA-256 y conocer las formas de entrada y salida del grafo.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Acierto en 170 escaneos nativos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Fold · Freyung (este modelo) | 174.770 | Línea de corte inclinable, CPU | 125/170 | CC BY-SA 4.0 | Hugging Face |
| foliokestrel/folio-fold (original) | no disponible | Línea de corte inclinable, CPU | 123/170 | no disponible | Hugging Face |
| Zhnivo/spread-gutter-locator | no disponible | Localizador de corte fijo vertical | 159/170 | no disponible | Hugging Face |

El localizador de Zhnivo obtiene mejor tasa de acierto en escaneos nativos, pero no propone líneas inclinadas, lo que limita su uso en encuadernaciones con perspectiva. El modelo original de folio-fold rinde peor en registros similares a Freyung (6/16 frente a 16/16) pero es más robusto en recortes desplazados e inclinados (133 y 131 frente a 123 y 123).

## Limitaciones y advertencias

- El rendimiento cae en escaneos recortados de forma deliberada o inclinados: 123/170 frente a 133/170 del original en recorte desplazado y 131/170 en recorte inclinado.
- El ajuste está sesgado hacia registros encuadernados similares a los de Freyung; en otros archivos la mejora es marginal (125 frente a 123) y hay tanto ganancias como pérdidas por escaneo.
- El modelo siempre propone una línea, incluso en hojas sueltas y láminas ilustradas, donde la propuesta puede carecer de sentido; el revisor incluye la opción de mantener la página entera.
- `row_support` no es una probabilidad calibrada; no debe usarse como umbral de confianza sin validación propia.
- Los cruces de líneas de escritura son geométricos y no permiten estimar cuántos caracteres se perderían.
- Sesgos conocidos: no documentados; al entrenarse con registros históricos de una región concreta, puede heredar sesgos de ese corpus documental.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe el riesgo de proponer un corte plausible en imágenes sin pliegue real.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- No hay información sobre idiomas, pipeline de Hugging Face ni cuantizaciones alternativas; el repositorio figura con 0.0 GB de tamaño, por lo que los pesos deben descargarse con los patrones `--include` indicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-fold-freyung
- Modelo base: https://huggingface.co/foliokestrel/folio-fold
- Dataset de benchmark: https://huggingface.co/datasets/foliokestrel/folio-spread-bench
- Documentación de líneas de texto del benchmark: https://huggingface.co/datasets/foliokestrel/folio-spread-bench/blob/main/text-lines/README.md
- Localizador de Zhnivo: https://huggingface.co/Zhnivo/spread-gutter-locator
