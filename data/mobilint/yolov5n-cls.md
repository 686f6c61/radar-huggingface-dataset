# mobilint/YOLOv5n-cls

## Resumen

`mobilint/YOLOv5n-cls` es una version cuantizada y compilada del modelo de clasificacion de imagenes YOLOv5n-cls de Ultralytics, publicada por Mobilint para su plataforma de aceleracion `aries-rb`. No es un modelo de lenguaje: es un clasificador de imagenes de tamano nano (variante "n" de la familia YOLOv5) empaquetado en formato propietario MXQv7 y validado contra el conjunto de validacion completo de ImageNet (50.000 muestras).

El artefacto principal del repositorio es un unico fichero MXQ de 3.079.628 bytes (aproximadamente 3 MB) con hash SHA-256 `85a2414fc65ec43212decbd21d802a41d3ff9c5cebb91669074cfc1efed6f845`. El modelo declara soporte para cuatro modos de ejecucion en el core (`single`, `multi`, `global4` y `global8`) y una precision top-1 de 0,63606 sobre ImageNet en la release check 1.5.1.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de cuantizacion y despliegue en hardware de Mobilint, con metricas y hashes verificables, y como ejemplo de pipeline de clasificacion de imagenes de muy bajo coste computacional para entornos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificacion de imagenes derivada de YOLOv5n-cls (Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | cuantizacion integrada en el formato MXQv7; el detalle de precision (INT8, INT4, etc.) no esta disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas de ImageNet en ingles) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint, 3.079.628 bytes); el repo tambien aparece etiquetado con `onnx` |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv5n-cls, la variante mas pequena de la rama de clasificacion de YOLOv5 de Ultralytics: una red convolucional disenada para clasificar imagenes completas en lugar de detectar objetos. El modelo base es `Ultralytics/YOLOv5` y este repositorio contiene una version cuantizada (`base_model_relation: quantized`) compilada con el toolchain de Mobilint (hash `2ce0bc8a4676`) para su core `aries-rb`.

No se dispone de informacion sobre el numero de parametros, el dataset de preentrenamiento original, el numero de epocas ni si hubo tecnicas de regularizacion o aumento de datos. La unica evaluacion documentada es la release check 1.5.1 (run `20261205T091459Z-44d9accd`) sobre ImageNet, con protocolo `imagenet/imagenet-top1@1` y conjunto `imagenet/val/all-50000`. El campo `retention_percent` indica una retencion del 99,4496 % de la precision top-1 respecto al modelo de referencia, lo que sugiere una perdida minima por la cuantizacion.

## Capacidades

- Clasificacion de imagenes en clases de ImageNet (top-1 documentado de 0,63606 sobre 50.000 muestras).
- Inferencia en cuatro modos de core: `single`, `multi`, `global4` y `global8`, segun la configuracion de compilacion (`inference_scheme: all`).
- Ejecucion en el acelerador `aries-rb` de Mobilint mediante la libreria `mobilint`.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para clasificacion.
- No se documentan capacidades de deteccion, segmentacion ni vision-lenguaje.

## Casos de uso

- Clasificacion de imagenes en dispositivos embebidos: con un artefacto de unos 3 MB, el modelo cabe en memoria muy reducida y es adecuado para inferencia en el borde sobre el acelerador `aries-rb`, por ejemplo para etiquetar fotos en camaras o sensores con presupuesto de potencia limitado.
- Filtrado previo en pipelines de vision: usar el clasificador como primera etapa para descartar o etiquetar imagenes antes de pasar solo las relevantes a un modelo mayor de deteccion o segmentacion, reduciendo el coste computacional aguas abajo.
- Validacion de pipelines de cuantizacion: el repositorio incluye hashes, run_id, toolchain_hash y metricas de retencion, por lo que sirve como caso de prueba reproducible para verificar que una nueva version del toolchain de Mobilint no degrada la precision.
- Benchmarking de hardware: los cuatro modos de core (`single`, `multi`, `global4`, `global8`) permiten medir throughput y latencia del acelerador con una carga de clasificacion estandar y comparar configuraciones de compilacion.
- Clasificacion de imagenes en entornos con conectividad intermitente: al ser un modelo pequeno y autocontenido, puede desplegarse localmente para tareas de organizacion de imagenes o control de calidad visual sin depender de servicios en la nube.
- Docencia y prototipado de vision por computador: su tamano reducido y su formato de un solo fichero facilitan demostraciones de clasificacion de imagenes y de flujos de compilacion de modelos en cursos o laboratorios.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,63606 | ImageNet (50.000 muestras) | Release check 1.5.1, run `20261205T091459Z-44d9accd` |
| Retencion top-1 | 99,4496 % | ImageNet | Respecto al modelo de referencia |
| Tamano del artefacto | 3.079.628 bytes | no aplica | Formato MXQv7 |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto pesa aproximadamente 3 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican GPU de proposito general; el modelo esta compilado para el acelerador `aries-rb` de Mobilint.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es propietario y no se indica soporte en RTX 4090 u otras GPU convencionales.
- Opciones de despliegue: libreria `mobilint` sobre el core `aries-rb`, con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imagenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/YOLOv5n-cls | Clasificador de imagenes (MXQv7) | ~3 MB (artefacto) | Imagen (resolucion no disponible) | Top-1 0,63606 en ImageNet | GPL-3.0 | Hugging Face, requiere core `aries-rb` |
| Ultralytics/YOLOv5 (YOLOv5n-cls) | Clasificador de imagenes (PyTorch) | no disponible | Imagen | no disponible en la informacion | GPL-3.0 (modelo base) | GitHub de Ultralytics |
| Otros clasificadores nano tipo ResNet-18 / MobileNet | CNN de clasificacion | no disponible | Imagen | no disponible en la informacion | variable | amplia disponibilidad |

La comparativa se limita al modelo base declarado; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft en caso de distribucion de obras derivadas; conviene revisar el impacto antes de integrarlo en productos propietarios.
- Formato propietario MXQv7: no es portable a frameworks estandar sin el toolchain de Mobilint, y el modelo esta orientado al core `aries-rb`; no se documenta ejecucion en GPU generica.
- Precision top-1 de 0,63606: es una precision modesta, propia de un modelo nano; no es adecuada para tareas que requieran clasificacion fina o alta fiabilidad.
- Sesgos conocidos: no disponibles en la informacion; al entrenarse sobre ImageNet hereda los sesgos de clases y distribucion de ese conjunto.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de la distribucion de ImageNet.
- Limitaciones de idioma: no aplica; las etiquetas de salida corresponden a las clases de ImageNet en ingles.
- Documentacion incompleta: no se indican parametros, resolucion de entrada, precision numerica de la cuantizacion ni metricas de latencia, lo que dificulta evaluar su idoneidad en produccion sin pruebas propias.
- Repositorio con muy baja adopcion (19 descargas, 0 likes) y sin comunidad documentada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5n-cls
- Repositorio de modelos arXiv de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLOv5n_cls
- Codigo fuente del modelo base: https://github.com/ultralytics/yolov5
