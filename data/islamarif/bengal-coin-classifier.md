# Islamarif/bengal-coin-classifier

## Resumen

Bengal coin classifier es un conjunto de clasificadores de imagen para monedas historicas de la antigua Bengala y del noreste de la India, publicado por el autor Islamarif en Hugging Face. No se trata de un modelo de lenguaje, sino de dos modelos de vision empaquetados en formato ONNX y pensados para ejecutarse en el navegador mediante ONNX Runtime Web, de modo que la fotografia del usuario nunca abandona su dispositivo. El repositorio contiene dos carpetas, `ancient-bengal/` y `ne-india/`, cada una con su propio `model.onnx`, su fichero `labels.json` con clases, preprocesado y resultados de test, y ejemplos.

El modelo resuelve un problema de clasificacion cerrada: dada una imagen de una moneda, asignarla a una de las clases numismaticas definidas en cada coleccion (Vanga Janapada, Gauda, Samatata y Harikela en el caso de Bengala antigua). Se entrena con el cuaderno libre de fugas del proyecto Bengal Numismatic Atlas y esta etiquetado con la libreria `timm`, lo que sugiere una arquitectura de vision tipo CNN o transformer de imagen, aunque la model card no especifica cual.

Su relevancia es acotada pero clara: es un modelo pequeno, de nicho, con licencia CC BY 4.0 y disenado para inferencia local en el navegador, lo que lo hace util para catalogacion numismatica, divulgacion de patrimonio cultural y aplicaciones web sin backend. No hay datos publicados sobre tamano de parametros, contexto (no aplica) ni benchmarks genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado `timm`; clasificador de imagenes, probable CNN o transformer de vision) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion de imagen) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en ONNX; se desconoce si hay cuantizacion int8) |
| Idiomas soportados | No aplica (clasificacion de imagen); metadatos en ingles |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx` por coleccion) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. El tag `timm` indica que el modelo se construyo con la libreria PyTorch Image Models, que agrupa CNN (ResNet, EfficientNet, etc.) y transformers de vision (ViT, DeiT, etc.); sin el `labels.json` o el grafo ONNX no es posible confirmar cual. Cada carpeta contiene un unico `model.onnx` que emite probabilidades de clase calibradas, con un parametro de temperatura registrado en `labels.json`.

El entrenamiento se realizo con el cuaderno "leak-free" del Bengal Numismatic Atlas. El punto metodologico destacable es la agrupacion de duplicados y casi duplicados, incluidas copias rotadas, antes de la division train/validation/test, de modo que las metricas de test no estan infladas por imagenes repetidas. Los datos proceden de dos articulos de Data in Brief (2026) y de sus conjuntos de imagenes en Mendeley Data, ambos con licencia CC BY 4.0. No se especifican numero de imagenes, resolucion de entrada, epocas, aumentos de datos ni si hubo ajuste fino desde un backbone preentrenado.

## Capacidades

- Clasificacion de imagenes de monedas historicas en clases numismaticas predefinidas.
- Dos colecciones independientes: monedas de la antigua Bengala (Vanga Janapada, Gauda, Samatata, Harikela) y monedas del noreste de la India.
- Salida de probabilidades de clase calibradas (temperatura incluida en `labels.json`).
- Inferencia en el navegador mediante ONNX Runtime Web, sin enviar la imagen a un servidor.
- Preprocesado documentado en `labels.json` (necesario para replicar la inferencia fuera del navegador).
- No soporta tool calling, agentes, texto, vision general, audio ni razonamiento multi-paso: es un clasificador cerrado.
- Capacidades multilingues: no aplica.

## Casos de uso

- Catalogacion numismatica asistida: un museo o coleccionista fotografia una moneda y obtiene la clase probable entre las definidas en el dataset, como primer filtro antes de la revision experta.
- Aplicacion web de divulgacion patrimonial: al ejecutarse con ONNX Runtime Web, permite que el visitante suba una foto y reciba la clasificacion sin que la imagen salga de su dispositivo, lo que simplifica el cumplimiento de privacidad.
- Herramienta de campo para arqueologia: clasificacion rapida en un portatil o dispositivo con navegador durante prospecciones, sin conexion a un backend.
- Etiquetado previo de grandes lotes de imagenes: usar el modelo como preetiquetador para reducir el trabajo manual antes de la validacion por especialistas.
- Educacion y difusion: demostraciones interactivas que explican las diferencias entre cecas y periodos (Vanga, Gauda, Samatata, Harikela) a partir de una imagen.
- Control de calidad de datasets: detectar imagenes mal etiquetadas o fuera de distribucion comparando la clase asignada con la etiqueta original.
- Integracion en pipelines de vision: al ser ONNX, puede insertarse en servicios con ONNX Runtime, sin dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que `labels.json` contiene "test results" por coleccion, pero no se incluyen cifras en el material proporcionado; habria que consultar esos ficheros en el repositorio para obtener exactitud, matriz de confusion u otras metricas.

## Requisitos de hardware

- VRAM estimada: no disponible; por el formato ONNX y el uso previsto en navegador, se trata de un modelo pequeno que probablemente quepa en CPU y en cualquier GPU consumer.
- GPU recomendadas: no disponibles; el diseno apunta a ejecucion en CPU o en GPU integrada via WebGPU/WebGL en el navegador.
- Cabe en GPU consumer: previsiblemente si, aunque no se confirma el tamano.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime en Python/C++/C#, y potencialmente conversion a otros runtimes ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de monedas de Bengala o del noreste de la India con los que establecer una comparacion de parametros, contexto, rendimiento y licencia. Como referencia generica de categoria (clasificadores de imagen en ONNX para navegador) podrian citarse modelos de `timm` exportados a ONNX, pero sin datos de este modelo no es posible una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de nicho: solo clasifica las clases definidas en cada dataset; una moneda de otra region o periodo probablemente se asignara erroneamente a una clase conocida.
- Sin datos publicos de arquitectura, parametros ni metricas en la model card; la evaluacion independiente requiere inspeccionar `labels.json` y el grafo ONNX.
- Riesgo de sesgo por el dataset: la distribucion de imagenes (iluminacion, angulo, estado de conservacion) condiciona el rendimiento real; no se documenta la diversidad de las fotos.
- No es un modelo generativo: no hay riesgo de alucinacion de texto, pero si de falsos positivos con alta confianza en imagenes fuera de distribucion.
- Licencia CC BY 4.0: permite uso comercial con atribucion; las imagenes de los datasets tambien son CC BY 4.0 y deben citarse segun los articulos indicados.
- Sin garantias de produccion: no se documentan versionado semantico, pruebas de robustez ni mantenimiento; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Fecha de creacion registrada como 2026-12-09, posterior a la redaccion de esta ficha; conviene verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Islamarif/bengal-coin-classifier
- Carpeta ancient-bengal: https://huggingface.co/Islamarif/bengal-coin-classifier/tree/main/ancient-bengal
- Carpeta ne-india: https://huggingface.co/Islamarif/bengal-coin-classifier/tree/main/ne-india
- Repositorio Bengal Numismatic Atlas: https://github.com/Ariful21m/bengal-numismatic-atlas
- Pagina de clasificacion (Bengala antigua): https://ariful21m.github.io/bengal-numismatic-atlas/classify.html#ancient-bengal
- Pagina de clasificacion (noreste de la India): https://ariful21m.github.io/bengal-numismatic-atlas/classify.html#ne-india
- Articulo Ancient Bengal (Data in Brief 68, 113117): doi:10.1016/j.dib.2026.113117
- Imagenes Ancient Bengal (Mendeley Data): doi:10.17632/hpcxjy2z4v.1
- Articulo North-Eastern Indian coins (Data in Brief 66, 112813): doi:10.1016/j.dib.2026.112813
- Imagenes North-Eastern Indian coins (Mendeley Data): doi:10.17632/275grzntd3.3
