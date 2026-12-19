# Fish-in-Quagmire/mask3d-spconv

## Resumen

Mask3D-spconv es una reimplementación desde cero del modelo Mask3D para segmentación de instancias 3D en nubes de puntos, desarrollada por el usuario Fish-in-Quagmire sobre la librería Pointcept y sustituyendo las operaciones de convolución dispersa originales por spconv. El modelo reproduce el pipeline de Mask3D original (cvg/Mask3D) y se distribuye como checkpoint de investigación con licencia MIT.

El modelo resuelve el problema de segmentación de instancias 3D: identificar y separar objetos individuales dentro de una escena de nube de puntos (por ejemplo, sillas, mesas o paredes en un escaneo interior). Es relevante porque valida que una implementación independiente con spconv puede igualar el rendimiento del Mask3D oficial, lo que facilita su integración en stacks basados en Pointcept y amplía las opciones de reproducción y auditoría del método.

No es un modelo de lenguaje: no genera texto ni procesa instrucciones. Es un modelo de visión 3D especializado, evaluado en los benchmarks ScanNet v2 val (312 escenas) y S3DIS (protocolo de seis folds). El repositorio ocupa 4,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segmentacion de instancias 3D sobre nubes de puntos (Mask3D reimplementado con spconv sobre Pointcept) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision 3D) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint de entrenamiento; repo de 4,6 GB) |

## Arquitectura y entrenamiento

Mask3D es un método de segmentación de instancias 3D basado en transformer sobre nubes de puntos: agrupa puntos en superpuntos, aplica atención sobre ellos y predice máscaras de instancia mediante consultas aprendidas. Esta reimplementación parte del framework Pointcept y reemplaza las operaciones de convolución dispersa del original por spconv, manteniendo el resto del pipeline (preprocesado, superpuntos y protocolo de evaluación).

El entrenamiento se ha realizado desde cero (protocolo from-scratch) en los datasets ScanNet v2 y S3DIS. La model card no detalla el número de tokens, la composición exacta de los datos ni si se empleó RLHF/DPO (no aplica en este dominio). Como innovación destacable, el autor incluye una validación de "zero-shot port" (checkpoint oficial con el tester del repositorio) que reproduce las métricas oficiales y demuestra que la cadena de datos, superpuntos y evaluación no introduce sesgo.

## Capacidades

- Segmentación de instancias 3D en nubes de puntos de escenas interiores (ScanNet v2, S3DIS).
- Predicción de máscaras de instancia por objeto con métricas AP, AP50 y AP25.
- Evaluación reproducible mediante protocolo unificado del repositorio.
- Integración con el ecosistema Pointcept y operaciones spconv.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión 2D, audio ni otras modalidades.

## Casos de uso

- Segmentación de escenas interiores en investigación: usar el checkpoint para reproducir resultados de Mask3D en ScanNet v2 val (312 escenas) y comparar variantes de preprocesado.
- Auditoría de implementaciones: el "zero-shot port" permite verificar que un pipeline propio reproduce las métricas oficiales antes de entrenar desde cero.
- Robótica de interiores: segmentar objetos individuales (mesas, sillas, estanterías) en nubes de puntos capturadas por sensores RGB-D para planificación de manipulación.
- Gemelos digitales y BIM: extraer instancias de mobiliario y elementos estructurales de escaneos de edificios para inventariado automático.
- Benchmarking de métodos 3D: emplear las métricas S3DIS de seis folds como línea base frente a nuevos modelos de segmentación de instancias.
- Pipelines de Pointcept: sustituir el backend de convolución dispersa por spconv en entornos donde sea preferible por rendimiento o compatibilidad.
- Docencia y reproducción científica: disponer de una implementación MIT independiente del método para estudiar su funcionamiento y extenderlo.

## Benchmarks y rendimiento

Resultados en ScanNet v2 val (312 escenas):

| Modelo | mAP | AP50 | AP25 |
|---|---:|---:|---:|
| Mask3D oficial | 0,5510 | 0,7370 | 0,8350 |
| Zero-shot port (ckpt oficial + tester del repo) | 0,5576 | 0,7482 | 0,8371 |
| Esta reproduccion | 0,5546 | 0,7426 | 0,8284 |

Resultados S3DIS, protocolo from-scratch de seis folds (AP/AP50/AP25):

| Area | Oficial | Zero-shot port | Esta reproduccion | Delta vs port |
|---|---|---|---|---|
| Area 1 | 0,7410/0,8510/0,8960 | 0,6916/0,7848/0,8325 | 0,6908/0,8026/0,8530 | -0,0008/+0,0178/+0,0205 |
| Area 2 | 0,4490/0,5710/0,6790 | 0,4215/0,5506/0,6498 | 0,4118/0,5372/0,6020 | -0,0097/-0,0134/-0,0478 |
| Area 3 | 0,7440/0,8440/0,8810 | 0,7395/0,8386/0,8863 | 0,7843/0,8825/0,9190 | +0,0448/+0,0439/+0,0327 |
| Area 4 | 0,6380/0,7470/0,8110 | 0,6198/0,7267/0,7962 | 0,6380/0,7485/0,8061 | +0,0182/+0,0218/+0,0099 |
| Area 5 | 0,5660/0,6840/0,7520 | 0,5548/0,6706/0,7571 | 0,5562/0,6840/0,7578 | +0,0014/+0,0134/+0,0007 |
| Area 6 | 0,7330/0,8340/0,8780 | 0,6905/0,7912/0,8464 | 0,6877/0,7784/0,8259 | -0,0028/-0,0128/-0,0205 |
| Macro seis folds | 0,6452/0,7552/0,8162 | 0,6196/0,7271/0,7947 | 0,6281/0,7389/0,7940 | +0,0085/+0,0118/-0,0008 |

La reproducción queda prácticamente a la par del Mask3D oficial (mAP 0,5546 frente a 0,5510 en ScanNet v2 val) y supera al zero-shot port en la macro de S3DIS (+0,0085 mAP), con mejoras notables en Area 3 y Area 4 y caídas en Area 2 y Area 6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo ocupa 4,6 GB (checkpoint y artefactos de entrenamiento), por lo que se requiere al menos una GPU con capacidad suficiente para cargar el modelo completo.
- GPU recomendadas: no disponible. Por el tamaño del repo y el tipo de tarea (nubes de puntos 3D), se recomienda una GPU con >= 8-16 GB de VRAM, aunque el autor no especifica modelos concretos.
- Cabe en GPU consumer: no confirmado; el tamaño de 4,6 GB sugiere que sí es viable en GPUs consumer modernas, pero no hay datos publicados.
- Opciones de despliegue: integración con Pointcept y spconv; no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | mAP ScanNet v2 val | Macro S3DIS | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Mask3D oficial (cvg/Mask3D) | 0,5510 | 0,6452 | según repositorio oficial | GitHub oficial |
| Esta reproduccion (mask3d-spconv) | 0,5546 | 0,6281 | MIT | Hugging Face |
| Zero-shot port (ckpt oficial + tester del repo) | 0,5576 | 0,6196 | según checkpoint oficial | Repo del autor |

La comparativa se limita al ecosistema Mask3D; no se dispone de datos de otros métodos de segmentación de instancias 3D en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con ScanNet y S3DIS, el modelo está sesgado hacia escenas interiores y categorías de esos datasets.
- Riesgo de alucinación: no aplica en el sentido de texto, pero puede producir máscaras de instancia espurias en escenas fuera de dominio.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje. Su alcance es visión 3D en nubes de puntos.
- Restricciones de licencia: el código y pesos del repo se publican bajo MIT, pero los pesos convertidos del Mask3D oficial y los datasets ScanNet y S3DIS se rigen por sus licencias originales, que pueden restringir el uso comercial.
- Caveats para producción: el autor advierte que las métricas "oficial" y "zero-shot port" se remidieron con el protocolo unificado del repo y pueden diferir de las publicadas por preprocessing o gridsample. El modelo no ha sido validado para despliegue en producción y no se documentan requisitos de hardware ni latencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin soporte comunitario demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/Fish-in-Quagmire/mask3d-spconv
- Repositorio oficial Mask3D: https://github.com/cvg/Mask3D
- Framework Pointcept: https://github.com/Pointcept/Pointcept
