# JasonYANG170/Qwen3-VL-4B-EDA-Footprint-ONNX

## Resumen

Qwen3-VL-4B-EDA-Footprint-ONNX es una exportación a formato ONNX del modelo Qwen3-VL-4B-EDA-Footprint, un modelo multimodal de tipo imagen-texto a texto derivado del Qwen3-VL-4B-Instruct de Alibaba. Lo publica el usuario JasonYANG170 y está especializado en tareas de diseño electrónico asistido por ordenador (EDA), en concreto en la lectura de huellas de componentes y pads recomendados para PCB.

El modelo toma una imagen de una huella de montaje recomendada y extrae parámetros numéricos como el número de pads, el paso (pitch), la distancia entre filas, la anchura y la longitud. Para ello exporta tanto el codificador visual como el decodificador de lenguaje a ONNX Runtime, con grafos preparados para inferencia offline en CPU una vez descargado el repositorio completo.

Su relevancia radica en ser una demostración de destilación de tareas sobre un VLM base de 4.000 millones de parámetros y 8,9 GB de pesos en el repositorio, orientada a automatizar la digitalización de datasheets y dibujos técnicos de PCB, un cuello de botella habitual en flujos de ingeniería. La model card indica que la salida es una predicción única del modelo, sin validación geométrica ni exportación a CAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (Qwen3-VL) exportado a ONNX (codificador visual + decodificador de lenguaje) |
| Parametros totales | aproximadamente 4.000 millones (modelo base Qwen3-VL-4B) |
| Parametros activos | no aplica (no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa 8,9 GB) |
| Idiomas soportados | zh |
| Licencia | no disponible (el autor enlaza LICENSE-Qwen del modelo base) |
| Formato de pesos | ONNX (shards bajo `onnx/`), más scripts de inferencia; se requiere PyTorch/Transformers solo para preprocesado y tokenización |

## Arquitectura y entrenamiento

El modelo es un VLM basado en Qwen3-VL-4B-Instruct: codificador visual que procesa la imagen de entrada y decodificador de lenguaje que genera la respuesta estructurada. La versión aquí publicada es una conversión a ONNX Runtime de ambos componentes, incluida la adaptación de tarea (footprint/pad estimation). El repositorio contiene los pesos ONNX divididos en shards y un script `run_onnx.py` que ejecuta inferencia en CPU, usando PyTorch y Transformers únicamente para preparar las entradas y tokenizar.

El fine-tuning específico de EDA parte de `JasonYANG170/Qwen3-VL-4B-EDA-Footprint`, derivado a su vez de Qwen3-VL-4B-Instruct. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF, DPO o refuerzo. La card describe variantes de tarea (`direct`, `measured`, `scaled`, `scaled_measured`) que se seleccionan con `run_onnx.py` para aplicar distintos modos de lectura y escalado de la imagen.

## Capacidades

- Lectura de imágenes de huellas de componentes y pads recomendados para PCB.
- Extracción de números de pads, paso (pitch), distancia entre filas, anchura y longitud.
- Generación de texto en chino (zh) como idioma declarado.
- Pipeline `image-text-to-text` (entrada imagen + texto, salida texto).
- Ejecución offline tras descargar el repositorio, en CPU vía ONNX Runtime.
- Selección de modo de tarea mediante `--task` (`direct`, `measured`, `scaled`, `scaled_measured`).
- Listado de tareas disponibles con `python run_onnx.py --list-tasks`.
- No se declara soporte de tool calling, agentes, visión genérica más allá de la tarea, audio ni modo thinking.

## Casos de uso

- Digitalización de datasheets en bibliotecas EDA: a partir de la imagen de la huella recomendada se obtienen los parámetros geométricos como entrada preliminar para crear footprints, reduciendo la introducción manual.
- Automatización de catálogos de componentes: procesar lotes de capturas de datasheets para construir una base de datos de pasos, anchuras y longitudes de pads por referencia.
- Control de calidad de librerías existentes: comparar los valores extraídos del dibujo de huella con los almacenados en la librería para detectar discrepancias antes de fabricar.
- Asistente de ingeniería en entornos sin conexión: inferencia local en CPU con ONNX Runtime sobre estaciones de trabajo sin GPU, útil en entornos de diseño aislados.
- Generación de borradores de arquitectura de PCB: obtener dimensiones preliminares para decidir la colocación y el espaciado de componentes en fases tempranas.
- Extracción de datos para pipelines de verificación: usar la salida del modelo como dato previo para un paso posterior de validación geométrica o exportación a CAD (el modelo no lo hace por sí mismo).
- Prototipado de asistentes de ingeniería electrónica en chino: responder consultas sobre una imagen de huella en aplicaciones de soporte a diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 8,9 GB en ONNX, por lo que la inferencia requiere aproximadamente ese espacio en disco y un consumo de memoria similar o ligeramente superior; el script declarado se ejecuta en CPU.
- GPU recomendadas: no disponibles en la información; el modelo está diseñado para inferencia en CPU con ONNX Runtime.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime vía `run_onnx.py` (CPU); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno: Python 3.11–3.13, instalación de `requirements.txt`; PyTorch y Transformers solo para preprocesado y tokenización; se deben conservar todos los shards bajo `onnx/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-EDA-Footprint-ONNX | ~4B | no disponible | Huellas PCB (ONNX) | no disponible | Hugging Face (0 descargas) |
| Qwen3-VL-4B-EDA-Footprint | ~4B | no disponible | Huellas PCB | no disponible | Hugging Face |
| Qwen3-VL-4B-Instruct | ~4B | no disponible | VLM general | Qwen (enlace LICENSE-Qwen) | Hugging Face |

No hay modelos comparables adicionales documentados en la información disponible. La versión ONNX mantiene el tamaño del base (~4B) pero añade el requisito de shards ONNX y la ejecución vía ONNX Runtime.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado y declarado únicamente en chino, el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: la card advierte que la salida es una predicción única del modelo, sin verificación geométrica ni exportación a CAD; hay que comprobar la imagen original antes de usar los valores.
- Limitaciones de tarea: no se declara soporte general de visión, razonamiento multi-paso, agentes ni tool calling; el uso está restringido a la lectura de huellas de pads.
- Contexto: la longitud de contexto no está disponible.
- Licencia: no disponible de forma explícita para este repo; se enlaza la licencia Qwen del modelo base, por lo que conviene revisar `LICENSE-Qwen` antes de uso comercial.
- Producción: uso offline tras descarga; requiere conservar todos los shards de `onnx/`, instalar `requirements.txt` y un entorno Python 3.11–3.13. El autor advierte de verificar manualmente las predicciones.
- Repositorio recién publicado (27-12-2026) con 0 descargas y 0 likes, sin evidencia de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Footprint-ONNX
- Modelo de tarea original: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Footprint/tree/c752ae2edc3583d61689ba6872f4031d13bdcc72
- Base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Licencia base: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Footprint-ONNX/blob/main/LICENSE-Qwen
