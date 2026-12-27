# JasonYANG170/Qwen3-VL-4B-Component3D-ONNX

## Resumen

Qwen3-VL-4B-Component3D-ONNX es una adaptación especializada del modelo multimodal Qwen3-VL-4B-Instruct de Qwen, orientada a la extracción de dimensiones de encapsulados (footprints) de componentes electrónicos en milímetros a partir de dibujos mecánicos y tablas de dimensiones. La versión ha sido desarrollada y publicada por el usuario JasonYANG170 y distribuye el modelo en formato ONNX para su ejecución mediante ONNX Runtime, tanto el codificador visual como el decodificador de lenguaje.

El modelo resuelve un problema concreto de flujo de trabajo en diseño electrónico (EDA): dada una imagen que combine una ilustración mecánica del componente y su tabla de dimensiones, el modelo predice las medidas del footprint para tareas predefinidas etiquetadas como "quad" (encapsulados QFP de cuatro lados), "dual" (encapsulados de doble fila con patas tipo ala de gaviota) y "small" (encapsulados pequeños SOT o SC). El decodificador incluye el adaptador de tarea en el grafo ONNX, por lo que no se requiere entrenamiento adicional y se puede ejecutar inferencia offline.

El repositorio ocupa aproximadamente 8,9 GB y se distribuye bajo una licencia no especificada de forma explícita (se enlaza el archivo `LICENSE-Qwen` del modelo base). El autor declara únicamente chino (zh) como idioma. La salida es una predicción única del modelo, sin validación geométrica ni exportación a CAD, por lo que el autor recomienda verificar los resultados contra la imagen original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-VL multimodal (codificador visual + decodificador de lenguaje) exportada a ONNX |
| Parámetros totales | ~4B (heredados del modelo base Qwen3-VL-4B-Instruct; no disponible desglose en el repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (repo en formato ONNX sin detalle de cuantización; 8,9 GB de tamaño total) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible en la ficha; el autor enlaza `LICENSE-Qwen` del modelo base |
| Formato de pesos | ONNX (múltiples shards en el directorio `onnx/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del Qwen3-VL-4B-Instruct: un pipeline imagen-texto con codificador visual acoplado a un decodificador de lenguaje tipo transformer. La adaptación Component3D ajusta el modelo base al dominio de encapsulados electrónicos mediante un adaptador de tarea incluido en el grafo del decodificador. La exportación a ONNX cubre tanto el vision encoder como el language decoder, permitiendo inferencia sobre CPU con ONNX Runtime; PyTorch y Transformers se emplean únicamente para preprocesado de entrada y tokenización.

No se proporcionan en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset de ajuste, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas específicas de la adaptación. El autor tampoco publica detalles del proceso de destilación o cuantización empleado para generar los pesos ONNX.

## Capacidades

- Extracción de dimensiones de encapsulados en milímetros a partir de una imagen que combine dibujo mecánico y tabla de dimensiones.
- Clasificación por tarea de encapsulado mediante argumentos predefinidos: `quad` (QFP cuatro lados), `dual` (doble fila con patas en ala de gaviota) y `small` (SOT, SC y similares).
- Ejecución offline completa tras descargar el repositorio (grafo ONNX con adaptador de tarea incluido).
- Listado de tareas disponibles mediante `python run_onnx.py --list-tasks`.
- Inferencia por imagen única (single-image inference).
- Inferencia en CPU con ONNX Runtime.
- Capacidades conversacionales heredadas del modelo base Qwen3-VL (pipeline `image-text-to-text`).
- Idioma declarado: chino.

## Casos de uso

- Extracción automática de footprints para creación de librerías EDA: dado un dibujo mecánico de un QFP con su tabla de dimensiones, el modelo puede generar las medidas en milímetros listas para alimentar una herramienta de creación de footprint, eliminando la transcripción manual.
- Validación preliminar de bibliotecas de componentes: en un pipeline de revisión de librerías de PCB, el modelo puede comparar dimensiones conocidas con la imagen del componente para detectar discrepancias entre el datasheet y la librería existente.
- Catalogación de componentes en un ERP/MES de electrónica: al ingerir datasheets en lote, se pueden extraer las dimensiones mecánicas de encapsulados para enriquecer el maestro de materiales.
- Asistencia al ingeniero en prototipado rápido: al recibir un componente nuevo sin librería CAD, el ingeniero sube el recorte del dibujo y la tabla y obtiene una predicción inicial de footprint antes de crear la librería definitiva.
- Procesamiento offline en entornos sin conectividad o con restricciones de privacidad: al estar empaquetado en ONNX y ejecutarse en CPU, es viable en equipos de laboratorio o en entornos sin acceso a servicios en la nube.
- Automatización de documentación técnica: alimentar la salida del modelo en plantillas de documentación de componentes para generar secciones de dimensiones sin intervención manual.
- Integración en herramientas de inspección visual de PCB: la capacidad de inferencia por imagen puede emplearse como módulo de reconocimiento de encapsulados en pipelines de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repositorio total: 8,9 GB (incluye pesos ONNX en shards).
- VRAM estimada para inferencia: no disponible como dato publicado; el tamaño del repositorio sugiere que la ejecución completa en GPU puede requerir entre 8 y 12 GB de memoria en función de la precisión efectiva de los pesos ONNX.
- GPU recomendadas: no especificadas por el autor. Por tamaño de modelo (~4B), serían razonables GPUs de gama alta consumer (RTX 4090) o profesionales (A100, H100), aunque el autor solo documenta ejecución en CPU.
- Cabe en consumer GPU: probable, aunque no está declarado explícitamente; el script de referencia se ejecuta en CPU.
- Opciones de despliegue: ONNX Runtime (documentado); PyTorch/Transformers para preprocesado y tokenización; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la inferencia se realiza en CPU con ONNX Runtime y recomienda Python 3.11–3.13.
- Requisitos de software: descarga con `hf download`, instalación de `requirements.txt` y ejecución con `python run_onnx.py  --task <nombre>`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Dominio |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Component3D-ONNX | ~4B | No disponible | ONNX | No disponible (enlaza licencia del base) | Encapsulados electrónicos (EDA/PCB) |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | No disponible | Safetensors | Licencia Qwen (enlazada en el repo) | Multimodal generalista |
| JasonYANG170/Qwen3-VL-4B-Component3D | ~4B | No disponible | No disponible | No disponible | Encapsulados electrónicos (EDA/PCB), versión original en PyTorch/Transformers |

La comparativa con otros modelos de la misma categoría (extracción de dimensiones de encapsulados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La salida del modelo es una predicción única sin validación geométrica ni exportación a CAD; el autor recomienda verificar el resultado frente a la imagen original antes de usarlo en producción.
- La entrada debe combinar en una única imagen tanto el dibujo mecánico como la tabla de dimensiones; entradas separadas o mal recortadas pueden degradar la precisión.
- Las tareas están restringidas a las etiquetas predefinidas (`quad`, `dual`, `small`); no se documenta soporte para otros tipos de encapsulados.
- Idioma declarado únicamente chino; el rendimiento en otros idiomas no está documentado.
- Licencia no explícita en la ficha; el uso comercial está sujeto a los términos de la licencia Qwen enlazada en el repositorio. Se debe revisar antes de un uso en producción.
- Riesgo de alucinación de dimensiones no presentes en la imagen; la ausencia de validación geométrica agrava este riesgo.
- No hay benchmarks públicos, lo que impide cuantificar la precisión frente a baselines.
- Requiere entorno Python 3.11–3.13 y descarga previa completa del repositorio (~8,9 GB); no está pensado para despliegue ligero.
- Al ser un ajuste sobre un modelo generalista, el sesgo del modelo base puede transferirse a las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-Component3D-ONNX
- Modelo original Component3D (revisión fijada): https://huggingface.co/JasonYANG170/Qwen3-VL-4B-Component3D/tree/4df7f625d84dcb7eb0e4399a488dcabf84f17f52
- Qwen3-VL-4B-Instruct (base, revisión fijada): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Licencia Qwen del modelo base (relativa al repositorio): `./LICENSE-Qwen`
