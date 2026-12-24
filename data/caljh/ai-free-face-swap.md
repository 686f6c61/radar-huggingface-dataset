# caljh/ai-free-face-swap

## Resumen

`caljh/ai-free-face-swap` no es un modelo generativo de lenguaje ni una red neuronal entrenada por el autor, sino un repositorio que empaqueta una herramienta CLI de intercambio de caras (face swap) para imagenes y video, construida sobre InsightFace y ONNX Runtime. El autor, caljh, publica un unico script Python (`swap.py`) que orquesta dos modelos ONNX de terceros: un detector SCRFD (`det_10g.onnx`) y el modelo de intercambio `inswapper_128.onnx`, junto con el reconocedor ArcFace (`w600k_r50.onnx`) del paquete `buffalo_l`.

El problema que resuelve es la friccion de montar un pipeline de face swap sin depender de notebooks de Colab ni de grafos complejos de ComfyUI: un fichero, dos modelos y un comando. El repositorio tiene 0 descargas y 0 likes, un tamano de 0.0 GB (no aloja los pesos) y fue creado el 24 de diciembre de 2026, por lo que se trata de un proyecto reciente y sin traccion publica verificable.

Es relevante como referencia tecnica de un pipeline de vision por computador clasico (deteccion, alineacion, embedding de identidad e intercambio) ejecutable en CPU, pero debe tratarse con cautela: el modelo de intercambio subyacente tiene licencia de solo investigacion no comercial, lo que condiciona cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision por computador: SCRFD (deteccion) + ArcFace (embedding de identidad) + inswapper (intercambio), ejecutado con ONNX Runtime |
| Parametros totales | No disponible (no se publican recuentos de parametros; los pesos se distribuyen como ficheros ONNX) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible (se usan pesos ONNX preconvertidos; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); la herramienta en si no procesa texto |
| Licencia | MIT para el repositorio; `inswapper_128.onnx` es de solo investigacion no comercial segun el aviso del autor |
| Formato de pesos | ONNX (`inswapper_128.onnx`, `det_10g.onnx`, `w600k_r50.onnx`); los pesos no se alojan en el repo |

Datos adicionales del repositorio: libreria `insightface`, pipeline `image-to-video`, tamano del repo 0.0 GB, 0 descargas, 0 likes.

## Arquitectura y entrenamiento

La herramienta no entrena ningun modelo propio. El pipeline documentado en la model card tiene cuatro etapas: deteccion de caras y landmarks de 5 puntos con SCRFD (`det_10g.onnx`), alineacion mediante warp a una plantilla canonica de 112x112, extraccion de un embedding de identidad de 512 dimensiones con ArcFace (`w600k_r50.onnx`) e intercambio con `inswapper_128.onnx`. El paquete de deteccion y reconocimiento es `buffalo_l` (aproximadamente 289 MB) y el modelo de intercambio pesa aproximadamente 529 MB.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, ya que no se trata de un modelo de lenguaje. En video, la deteccion se ejecuta por fotograma y el objetivo del intercambio se resuelve con la misma regla de orden izquierda-derecha en cada frame, lo que segun el autor mantiene estable la identidad a lo largo del clip. El script admite procesar solo cada N-esimo fotograma (`--every`) y reutilizar el resultado en los intermedios, asi como limitar el numero de fotogramas (`--max-frames`).

## Capacidades

- Intercambio de caras en imagenes fijas, con seleccion de la cara origen (`--source-face`) y de la cara objetivo (`--target-face`) por orden de izquierda a derecha.
- Intercambio de todas las caras detectadas en la imagen objetivo mediante `--all-faces`.
- Intercambio de caras en video fotograma a fotograma, con salida en `.mp4`.
- Control del tamano de entrada del detector (`--det-size`, por defecto 640; 320 es aproximadamente el doble de rapido en video).
- Ejecucion en CPU por defecto (`CPUExecutionProvider`) y en GPU mediante `CUDAExecutionProvider`.
- Verificacion de identidad mediante similitud coseno de ArcFace entre la cara origen y la cara resultante.
- Interfaz de linea de comandos en un unico fichero Python, sin dependencia de notebooks ni de grafos de nodos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni procesamiento de audio.

## Casos de uso

- Prototipado de efectos visuales (VFX): el pipeline permite sustituir la cara de un actor por otra en clips cortos para previsualizar un plano antes de pasar a produccion, con control de `--det-size` y `--every` para ajustar el equilibrio entre calidad y tiempo de proceso.
- Experimentos de preservacion de identidad en investigacion: la verificacion con similitud coseno de ArcFace (valores documentados de 0.820 a 0.893 tras el intercambio frente a valores negativos o cercanos a cero antes) sirve como metrica objetiva en estudios sobre consistencia de identidad.
- Anonimizacion visual en conjuntos de datos de investigacion: con `--all-faces` se pueden sustituir todas las caras detectadas en imagenes de un corpus antes de compartirlo, siempre que se cuente con consentimiento y se respete la licencia no comercial del modelo de intercambio.
- Generacion de material sintetico para pruebas de sistemas de reconocimiento facial: permite crear pares controlados de identidad para validar detectores y comparadores sin usar imagenes de personas reales.
- Procesado por lotes en entornos sin GPU: con un coste medido de unos 4,2 s por fotograma en una instancia de 2 vCPU y 1,9 GB de RAM, es viable procesar clips cortos o imagenes sueltas en servidores modestos.
- Integracion en pipelines de postproduccion audiovisual: al ser un script CLI con argumentos explicitos, puede invocarse desde un job de CI o desde un gestor de tareas para aplicar un intercambio de cara estandarizado a multiples clips.
- Demostraciones educativas de vision por computador: el codigo separa deteccion, alineacion, embedding e intercambio, lo que lo hace util para explicar cada etapa de un pipeline de reconocimiento facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no se trata de un modelo de lenguaje. El autor si publica mediciones de rendimiento y de similitud de identidad:

| Medicion | Resultado |
|---|---|
| Imagen fija 960x1696, `det-size 640`, CPU | ~27 s (arranque en frio ~50 s incluyendo carga de modelos) |
| Memoria pico (RSS) en imagen fija | ~1,6 GB |
| Video 378x600, `det-size 320`, CPU | 4,2 s por fotograma (24 fotogramas, ~100 s) |
| GPU con CUDA EP | Menos de un segundo por fotograma (estimacion del autor) |

Similitud coseno de ArcFace documentada en el ejemplo de video (origen frente a resultado):

| Fotograma | Antes | Despues |
|---|---|---|
| 0 | -0,071 | 0,822 |
| 12 | -0,082 | 0,846 |
| 23 | -0,058 | 0,828 |

Similitud coseno en los cuatro ejemplos de imagen fija: de -0,036 a 0,893; de 0,107 a 0,855; de 0,068 a 0,851; y de 0,068 a 0,820.

## Requisitos de hardware

- Memoria: aproximadamente 1,6 GB de RSS en pico para imagen fija en CPU; el autor indica que una instancia de 1,9 GB de RAM es suficiente.
- GPU: no se especifican modelos concretos; el autor indica que una GPU moderna con `CUDAExecutionProvider` reduce un fotograma a menos de un segundo. No hay datos de VRAM minima publicados.
- CPU: es suficiente para funcionar; regla practica del autor de aproximadamente 4 s por fotograma.
- Cabe en GPU de consumo: no disponible (no se documentan pruebas con RTX 4090, RTX 3090 u otras).
- Despliegue: script Python 3.10 o superior con ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ver la tabla de benchmarks; en CPU, 4,2 s por fotograma en video a 378x600 con `det-size 320`, y ~27 s por imagen fija de 960x1696 con `det-size 640`.

## Comparativa con modelos similares

| Herramienta | Enfoque | Interfaz | Licencia de los pesos | Disponibilidad |
|---|---|---|---|---|
| caljh/ai-free-face-swap | Script CLI sobre InsightFace + ONNX Runtime | Linea de comandos, un fichero Python | MIT en el repo; `inswapper_128.onnx` solo investigacion no comercial | Repo de 0 GB, 0 descargas, pesos descargados de terceros |
| InsightFace (upstream) | Biblioteca de reconocimiento y analisis facial | API Python | Licencia propia de InsightFace; modelos de intercambio restringidos | Proyecto ampliamente usado |
| ROOP / facefusion (derivados de InsightFace) | Aplicaciones de face swap con interfaz grafica o web | GUI y CLI | Restricciones no comerciales en los modelos subyacentes | Proyectos con comunidad activa |
| ComfyUI con nodos de face swap | Grafos de nodos en interfaz visual | GUI | Depende de los nodos y modelos | Ecosistema amplio |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: el repositorio es MIT, pero `inswapper_128.onnx` se distribuye para uso exclusivo de investigacion no comercial segun el aviso del propio autor. Cualquier despliegue comercial requiere revisar la licencia upstream de InsightFace.
- Riesgo legal y etico: el autor advierte explicitamente de que se requiere consentimiento de todas las personas implicadas y de que la publicacion de medios sinteticos de personas reales sin divulgacion puede ser ilegal en varias jurisdicciones (EU AI Act, leyes estatales de deepfakes en EE. UU., normativa china de sintesis profunda).
- Uso malintencionado: la herramienta puede emplearse para suplantacion, fraude o imagenes intimas no consentidas; el autor declina toda responsabilidad por mal uso.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero el pipeline puede producir artefactos visuales, fallos de deteccion en caras ocluidas, de perfil o con poca luz, e inestabilidad de identidad entre fotogramas si la deteccion falla.
- Limitaciones de contexto e idioma: no aplica contexto textual; la etiqueta de idioma es `en` y la documentacion esta en ingles.
- Dependencia de terceros: los pesos no se alojan en el repositorio y deben descargarse de hosts externos (releases de InsightFace y un repo de Hugging Face de terceros), lo que introduce un riesgo de disponibilidad y de integridad de los ficheros.
- Madurez del proyecto: 0 descargas y 0 likes en el momento de la consulta; sin evidencia de mantenimiento ni de pruebas por parte de la comunidad.
- Rendimiento en CPU: 4,2 s por fotograma en video limita su uso a clips cortos o a procesado por lotes no interactivo.

## Enlaces

- Hugging Face: https://huggingface.co/caljh/ai-free-face-swap
- Paquete `buffalo_l` (InsightFace v0.7): https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip
- Pesos `inswapper_128.onnx` (host de terceros): https://huggingface.co/ezioruan/inswapper_128.onnx/resolve/main/inswapper_128.onnx
- Ejemplo de video de entrada: https://huggingface.co/caljh/ai-free-face-swap/resolve/main/examples/demo-clip.mp4
- Ejemplo de video de salida: https://huggingface.co/caljh/ai-free-face-swap/resolve/main/examples/demo-result.mp4
