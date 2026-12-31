# fastforks/pplcnet

## Resumen

PP-LCNet doc orientation es un clasificador de visión por computador que detecta la rotación de páginas de documento entre cuatro clases (0, 90, 180 y 270 grados). Deriva de PP-LCNet_x1_0_doc_ori de PaddleX/Baidu y forma parte del preprocesador de documentos de PaddleOCR 3, donde `ocr.scan` lo emplea para enderezar páginas antes del OCR. La arquitectura PP-LCNet x1.0 es una red convolucional ligera de clasificación de imágenes, con entrada fija de 224x224 píxeles.

El repositorio `fastforks/pplcnet` no aloja pesos: es una model card de integración que descarga los pesos originales de PaddlePaddle y los valida mediante SHA-256. El runner proporciona dos backends (`portable` y `kernels` CUDA propios) y un modo `auto` que elige según mediciones registradas. Con 42 descargas y estado experimental, es relevante para pipelines de digitalización documental que necesitan normalizar orientación de página con latencia baja (0,4-0,5 ms por imagen en GPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-LCNet x1.0 (red convolucional ligera de clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 224x224 RGB) |
| Tipos de cuantizacion | no disponible (fp32 en el código original; fp16 por defecto en los backends `portable` y `kernels`) |
| Idiomas soportados | no disponible (clasificación de imagen, sin componente de texto) |
| Licencia | Apache-2.0 (código y pesos); nota del autor: paquete de uso investigador, revisar antes de otros usos |
| Formato de pesos | PaddlePaddle (`inference.json` + `inference.pdiparams`), descargados del repositorio del autor |

## Arquitectura y entrenamiento

PP-LCNet es una red convolucional ligera diseñada para clasificación de imágenes con bajo coste computacional. En esta variante, la cabeza de clasificación se adapta a cuatro clases que representan el ángulo horario de rotación de la página (0, 90, 180 y 270 grados); para dejar la página en posición vertical hay que rotarla en sentido antihorario ese ángulo, como hace `rotate_image` de PaddleX. La salida son logits que corresponden a log-probabilidades, porque el programa Paddle exportado termina en una softmax y el runner devuelve su logaritmo.

El entrenamiento lo realiza PaddleX/Baidu (variante de 2025). La model card describe una mezcla de imágenes de documentos y certificados, pero no enumera los conjuntos de datos ni el número de tokens o muestras, ni detalla si hubo RLHF, DPO u otras etapas de ajuste. El preprocesado de fastforks redimensiona con antialiasing (el lado corto a 256) y recorta al centro a 224x224; el código original de PaddleX usa interpolación lineal de OpenCV sin antialiasing, lo que introduce pequeñas diferencias numéricas.

## Capacidades

- Clasificación de orientación de páginas de documento en cuatro clases (0, 90, 180 y 270 grados).
- Inferencia sobre una imagen RGB de entrada con tamaño fijo 224x224.
- Salida de logits (log-probabilidades) por clase, con API `result.top(5)` para obtener las k clases más probables.
- Dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels CUDA propios: `cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `dw_conv`, `torch_resize`), seleccionables con `mode="auto"`.
- Soporte de `torch.compile` y exportación a TensorRT mediante ONNX + engine build.
- Integración con el pipeline de PaddleOCR 3 (`ocr.scan`) como paso de normalización previo al reconocimiento de texto.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión generativa ni audio: es exclusivamente un clasificador de imagen.

## Casos de uso

- Digitalización de archivos y escáneres: cada página que entra al sistema se pasa por el clasificador para detectar si está girada 90, 180 o 270 grados y rotarla antes del OCR, evitando errores de reconocimiento por orientación incorrecta.
- Pipeline de PaddleOCR 3 en producción: el modelo es el componente nativo de `ocr.scan` para enderezar páginas; sustituirlo o acelerarlo con el backend `kernels` reduce el coste del preprocesado.
- Procesamiento masivo de expedientes y certificados: con 0,396 ms por imagen en RTX 5060 Ti (backend `kernels`, fp16), se pueden clasificar decenas de miles de páginas por hora en una sola GPU consumer.
- Ingesta de correo y fax entrante: detección automática de orientación de documentos escaneados en múltiples direcciones antes de almacenarlos o indexarlos.
- Sistemas de gestión documental (DMS/ECM): normalización de orientación como paso previo a la extracción de metadatos en flujos de captura.
- Aplicaciones móviles o de borde con GPU limitada: el modelo cabe en 0 GiB de memoria en fp16 y en 38 MiB de pico con el backend `kernels`, por lo que es viable en equipos con VRAM reducida.
- Validación de calidad en pipelines de OCR: detectar páginas que requieren rotación manual antes de enviarlas a un proceso de revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (accuracy) sobre conjuntos estándar en la información disponible. La única métrica de calidad reportada es la paridad con el código original: en CPU float32, diferencia máxima de 0,002 frente al original; en GPU float16, diferencia media de 0,008 y p99 de 0,015 sobre los logits.

Métricas de velocidad y memoria medidas en RTX 5060 Ti 16 GB (sm_120), clasificación sintética, entrada 224x224:

| Backend | Tiempo (ms) | Tiempo de carga (s) | Primera llamada (s) | Memoria pico allocada / reservada (MiB) |
|---|---|---|---|---|
| Original fp32 | 2,90 | 0,61 | 0,63 | 62 / 62 |
| Original (precisión de portable) | 3,21 | 0,61 | 0,63 | no disponible |
| Portable | 0,529 | 1,60 | 0,54 | 69 / 88 |
| Kernels | 0,396 | 1,58 | 0,03 | 38 / 68 |
| torch.compile | 1,51 | no disponible | 5,52 (cold) | 70 / 88 |
| TensorRT (fp16) | 0,269 | no disponible | 32,0 (ONNX + engine build) | 68 / 78 |

Aceleración del backend `kernels`: 7,3x frente al original fp32 y 1,3x frente a `portable`.

## Requisitos de hardware

- VRAM: en fp16 el pico medido es de 0 GiB asignado (0,1 GiB reservado) en RTX 5060 Ti 16 GB; el pico del allocator de PyTorch es de 38-69 MiB según backend.
- GPU recomendadas: cualquiera con soporte CUDA reciente; el backend `kernels` exige un kernel precompilado para la arquitectura de la GPU (se descarga de `fastforks/kernel-libs`) y un driver NVIDIA reciente.
- Cabe sobradamente en GPU consumer (RTX 5060 Ti y superiores o inferiores con CUDA).
- Opciones de despliegue: paquete `fastforks` (`pip install fastforks`), backends `portable` y `kernels`, `torch.compile` y TensorRT (vía ONNX). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia: 0,529 ms por imagen con `portable`, 0,396 ms con `kernels` y 0,269 ms con TensorRT fp16 en RTX 5060 Ti 16 GB. Throughput estimado: aproximadamente 1.900-3.700 imágenes por segundo por GPU según backend, aunque la información no publica una medición de throughput agregado.
- Si el kernel no está disponible para la arquitectura destino, `mode="kernels"` lanza `BackendUnavailableError` y no hace fallback silencioso; `mode="auto"` elige `kernels` solo si puede ejecutarse.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Licencia | Contexto / parámetros | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| PP-LCNet_x1_0_doc_ori (PaddleX/Baidu) | Clasificación de orientación documental (4 clases) | 224x224 | Apache-2.0 | Parámetros: no disponible | No disponible | Pesos en `PaddlePaddle/PP-LCNet_x1_0_doc_ori` |
| fastforks/pplcnet | Mismo modelo con runner `fastforks` | 224x224 | Apache-2.0 | Parámetros: no disponible | 0,396 ms (kernels, RTX 5060 Ti) | Repo solo de model card; descarga pesos de PaddlePaddle |
| Otros clasificadores de orientación documental | Clasificación de orientación | No disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para comparar con alternativas externas de la misma tarea. La comparativa natural es frente a la implementación original de PaddleX, de la que fastforks mejora la latencia (7,3x frente a fp32 original y 1,3x frente a `portable`) con paridad numérica verificada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la descarga depende de los enlaces de PaddlePaddle y de la verificación SHA-256; una caída o cambio de esos enlaces rompe la carga.
- Estado experimental: la model card lo etiqueta como tier experimental; no hay garantía de estabilidad de API ni de soporte a largo plazo.
- Salida en log-probabilidades: los logits devueltos son el logaritmo de la softmax; cualquier consumidor debe aplicar `exp` si necesita probabilidades.
- Diferencias de preprocesado: fastforks redimensiona con antialiasing y PaddleX usa interpolación lineal de OpenCV sin antialiasing, lo que puede cambiar las predicciones en imágenes de bajo contraste o con texto fino.
- Licencia: Apache-2.0 en código y pesos, pero la nota del autor advierte que es un paquete de uso investigador y recomienda revisar las condiciones antes de otros usos, incluido el comercial.
- Datos de entrenamiento no documentados: no se enumeran los conjuntos de documentos y certificados; no se puede evaluar el sesgo por dominio ni el rendimiento fuera de ese tipo de imágenes.
- Sin información sobre idiomas, sesgos sociales o riesgo de alucinación: al ser un clasificador de 4 clases, el error se manifiesta como clasificación errónea de orientación, no como texto inventado.
- No se han publicado métricas de accuracy sobre conjuntos de validación externos; no es posible estimar la tasa de error de rotación en producción.
- Requiere tamaño de entrada fijo 224x224 con recorte central: páginas muy alargadas o con contenido en bordes pueden perder información relevante para la clasificación.
- Dependencia de kernels precompilados por arquitectura de GPU en el backend `kernels`; sin kernel disponible hay que usar `portable` (mayor latencia).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/pplcnet
- Pesos originales (PaddlePaddle/PP-LCNet_x1_0_doc_ori): https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori
- Model card original con evidencia de licencia: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori/blob/d3b95a6dff5fe8a94f2748e12b61cb26818a0df8/README.md
- Código de fastforks: https://github.com/kleinicke/fastforks
- Definición de la variante y hashes completos (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/pplcnet/card.toml
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de PaddleOCR (commit `dab3fe353790`): https://github.com/PaddlePaddle/PaddleOCR
- Documentación de benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
