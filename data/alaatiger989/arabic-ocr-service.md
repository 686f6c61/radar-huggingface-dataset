# alaatiger989/arabic-ocr-service

## Resumen

`arabic-ocr-service` es un servicio de OCR autocontenido para documentos en arabe e ingles publicado por Alaa Sayed (usuario `alaatiger989`) en Hugging Face. No es un modelo generativo de lenguaje, sino un paquete de despliegue completo que incluye la infraestructura necesaria (API FastAPI, interfaz web, cola de trabajos con Redis) y los tres modelos de PaddleOCR necesarios para el reconocimiento.

El motor subyacente es PaddleOCR 3 con la familia PP-OCRv5: un reconocedor para arabe y dos detectores de texto. Ademas del reconocimiento de texto, el sistema devuelve las coordenadas de cada linea en la pagina, aplica logica propia de enrutamiento y de orden de lectura, y expone todo mediante una API HTTP, una CLI y una interfaz web.

La relevancia practica esta en el despliegue: los tres modelos (unos 98 MB) vienen incluidos en el repositorio, por lo que no hay descargas en tiempo de construccion ni de ejecucion. El servicio corre en CPU o GPU, escala horizontalmente compartiendo Redis y un volumen de almacenamiento, y soporta archivos de hasta 2 GB y 5.000 paginas. Los datos de la model card sobre descargas y likes son cero, y el proyecto no publica metricas de benchmarks concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR PaddleOCR 3 (PP-OCRv5): un reconocedor arabe y dos detectores de texto, con logica propia de enrutamiento y orden de lectura |
| Parametros totales | No disponible (los modelos ocupan unos 98 MB en `models/`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; se limita a paginas individuales de hasta 5.000 paginas por archivo en modo cola) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`) e ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (modelos de PaddleOCR incluidos en `models/` dentro del repositorio) |

## Arquitectura y entrenamiento

El sistema no es una red neuronal unica sino una canalizacion OCR compuesta por tres modelos PaddleOCR de la version PP-OCRv5: un reconocedor especializado en escritura arabe y dos detectores de texto. Sobre esa base, el autor incorpora logica propia de enrutamiento (que decide que detector usar en cada caso) y de orden de lectura (que reconstruye la secuencia correcta de las lineas detectadas). El servicio expone el resultado como texto mas cajas de linea en la pagina.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni sobre innovaciones tecnicas adicionales mas alla de la mencionada logica de enrutamiento y orden de lectura. Tampoco se documenta el proceso de cuantizacion ni el formato exacto de los pesos de los detectores y el reconocedor.

## Capacidades

- Reconocimiento optico de texto (OCR) para documentos en arabe e ingles a partir de imagenes o PDF.
- Extraccion de texto y de la posicion (coordenadas) de cada linea detectada en la pagina.
- Deteccion de varias regiones de texto por pagina mediante dos detectores enrutados.
- Reconstruccion del orden de lectura de las lineas.
- Interfaz web en arabe e ingles para arrastrar archivos o carpetas completas, visualizar cada linea con su recuadro, buscar en el texto y exportar resultados.
- API HTTP con endpoint sincrono para documentos cortos.
- Cola de trabajos con Redis para documentos largos (hasta 2 GB y 5.000 paginas por archivo por defecto), con seguimiento del progreso mediante WebSocket.
- Autenticacion mediante claves API almacenadas unicamente como hashes SHA-256, una clave por cliente.
- Ejecucion en CPU, GPU o modo hibrido (`ocr.device: cpu | gpu | hybrid | auto`).
- Escalado horizontal: varias instancias pueden compartir un mismo Redis y un mismo volumen de almacenamiento.
- Procesamiento por linea de comandos (CLI).
- Despliegue en contenedor Docker (Docker Compose v2) o sin Docker (Python 3.11/3.12 y Redis 6+).
- Descarga de modelos diferida al inicio, una sola vez por proceso trabajador, sin descargas en build ni en runtime.
- Carga de archivos por streaming a disco.

No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general ni tool calling; su ambito es exclusivamente OCR y procesamiento de documentos.

## Casos de uso

- Digitalizacion de archivos administrativos arabes: el servicio procesa lotes de PDFs de hasta 5.000 paginas mediante la cola Redis y devuelve texto con coordenadas, lo que permite reconstruir tablas y campos sin OCR adicional. Adecuado por su soporte nativo de arabe y por la gestion asincrona de lotes largos.
- Extraccion de texto en pipelines de gestion documental: la API HTTP y la CLI permiten integrar la extraccion en flujos existentes, entregando texto mas cajas de linea como JSON consumible por sistemas de indexacion o busqueda.
- Atencion al cliente con documentos escaneados: un cliente envia una factura o formulario en arabe a traves de la interfaz web o de la API; el sistema devuelve el texto y las posiciones para que el backend localice y valide campos concretos.
- Indexacion y busqueda en corpus bilinguales arabe-ingles: la mayor parte de los documentos arabes modernos mezclan ambos idiomas, y el servicio soporta los dos en un mismo flujo, con resultados exportables para alimentar un motor de busqueda.
- Procesamiento en servidores sin GPU: el modo CPU (4 nucleos, 4 GB de RAM como minimo) permite desplegar OCR en entornos donde no hay acelerador disponible, aceptable para volumenes moderados por la carga de modelos (~0,5-1 GB por trabajador).
- Cumplimiento normativo y archivo de registros: el despliegue es completamente autoalojado y los modelos estan en el repositorio, por lo que no hay trafico saliente a servicios externos; encaja en escenarios con requisitos de confidencialidad.
- Prototipado rapido con interfaz web: para evaluacion humana de la calidad de reconocimiento en un conjunto de documentos, la UI permite arrastrar carpetas completas y revisar el resultado linea a linea con los recuadros superpuestos.
- Procesamiento mixto CPU/GPU: con `ocr.device: hybrid` se puede reservar la GPU para paginas complejas y derivar el resto a CPU, util en entornos con acelerador limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona una seccion de Benchmark y afirma que parte de la configuracion (motor, detectores, enrutamiento) se eligio en base a benchmarks, pero no incluye las tablas ni las cifras en los datos proporcionados.

## Requisitos de hardware

- CPU: minimo 4 nucleos x86-64; recomendable 8 o mas.
- RAM: minimo 4 GB; recomendable 8-16 GB, ya que cada trabajador OCR mantiene sus propios modelos en memoria (unos 0,5-1 GB por trabajador).
- Disco: minimo 3 GB para la imagen y los modelos, mas espacio para las subidas (hasta `limits.max_file_mb` por archivo en cola, retenido durante `redis.job_ttl_hours`).
- GPU opcional: NVIDIA con controlador CUDA 12.6, minimo 4 GB de VRAM; recomendable 8 GB o mas. Las GPU concretas (A100, H100, RTX 4090) no estan especificadas en la informacion disponible.
- Sistemas operativos: Linux nativo; Windows o macOS mediante Docker Desktop. En Windows sin Docker se recomienda WSL2 (Ubuntu). En macOS el servicio corre solo en CPU, ya que Docker no expone GPU.
- Software: Docker 24+ con Compose v2; en Linux con GPU, NVIDIA Container Toolkit. Sin Docker, Python 3.11 o 3.12 y Redis 6+.
- Opciones de despliegue: Docker Compose, Python directo con Redis, API FastAPI, CLI e interfaz web.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo / herramienta | Ambito | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| `arabic-ocr-service` (este) | OCR de documentos | `ar`, `en` | Apache-2.0 | Docker/API/CLI/Web UI, CPU o GPU | Incluye modelos PaddleOCR PP-OCRv5, cola Redis y claves API |
| PaddleOCR 3 (PP-OCRv5) | OCR de documentos | Multiidioma | Apache-2.0 | Libreria Python | Motor base; este servicio lo envuelve con enrutamiento, UI y cola |
| Tesseract OCR | OCR de documentos | Multiidioma (incluye `ara`) | Apache-2.0 | Binario/CLI/librerias | El soporte de arabe es menos preciso que PP-OCRv5 segun la documentacion habitual del motor, no verificado en esta ficha |
| Surya OCR | OCR y layout | Multiidioma | GPL-3.0 (revisar condiciones) | Python | Soporte de layout y deteccion; licencia distinta |

No se dispone de datos comparativos de rendimiento cuantitativos entre estas herramientas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta arabe e ingles; otros idiomas, incluido el castellano, no estan declarados como compatibles.
- No se publican metricas de calidad (CER/WER) ni resultados de benchmarks, por lo que la precision real sobre documentos fuera del dominio de prueba es desconocida.
- Los documentos que mezclan alfabetos distintos de `ar`/`en` o que contienen formulas, tablas complejas o caligrafia manuscrita pueden degradar la calidad del reconocimiento; no hay informacion sobre el tratamiento de estos casos.
- Al ser un pipeline OCR, la salida puede contener errores de reconocimiento en caracteres con formas similares, especialmente en arabe sin puntos diacriticos claros; no hay documentado un mecanismo de correccion posterior.
- El uso de GPU requiere CUDA 12.6 y NVIDIA Container Toolkit; en macOS no hay aceleracion por GPU.
- Docker Desktop para uso comercial en empresas grandes (mas de 250 empleados o mas de 10 millones de dolares de ingresos) requiere suscripcion de pago; en Linux, Docker Engine no tiene esa restriccion.
- El modelo no genera texto ni razona; cualquier tarea de extraccion estructural mas alla de texto y cajas de linea debe implementarse externamente.
- Los datos del repositorio indican cero descargas y cero likes a la fecha de creacion de la ficha (diciembre de 2026); se trata de un proyecto recien publicado, sin validacion comunitaria.
- No se especifica el formato de los pesos ni los tipos de cuantizacion, lo que limita la portabilidad a otros runs de inferencia (no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI).
- La licencia declarada del repositorio es Apache-2.0, pero la model card menciona una seccion de "Licences" con posibles condiciones adicionales de terceros no incluidas en la informacion disponible; conviene revisarla antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alaatiger989/arabic-ocr-service
- PaddleOCR (motor base): https://github.com/PaddlePaddle/PaddleOCR
- Documentacion de PaddleOCR 3 y PP-OCRv5: no disponible en la informacion proporcionada
- Paper de PP-OCRv5: no disponible en la informacion proporcionada
- Demos o interfaz web publica: no disponible (la interfaz web se sirve localmente en `/`)
