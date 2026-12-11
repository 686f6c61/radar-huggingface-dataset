# abdmak/mosquito-lowlight-detector

## Resumen

El modelo `abdmak/mosquito-lowlight-detector` es un sistema de deteccion de objetos publicado en Hugging Face por el usuario abdmak, orientado especificamente a la deteccion de mosquitos en condiciones de baja luminosidad. Se distribuye como un pipeline de deteccion de objetos basado en la libreria Ultralytics, con pesos en formato safetensors y un repositorio de 0,4 GB. Cuenta con 87.572.614 parametros totales y esta etiquetado con la licencia AGPL-3.0.

El sistema combina dos componentes: un detector YOLO11-L (`detector.pt`) y un clasificador de recortes basado en ConvNeXt-Base (`convnext_base.fb_in22k_ft_in1k_384`), junto con un `config.json` que coordina ambos. El modelo declara seis clases de deteccion y reporta metricas de validacion de mAP50-95 de 0,5869 y mAP50 de 0,7498. La propuesta es relevante para aplicaciones de vigilancia entomologica y monitorizacion de poblaciones de mosquitos, un ambito donde la deteccion automatica en imagenes nocturnas o con poca luz resulta especialmente dificil.

El modelo tiene un caracter marcadamente especializado: no es un modelo de lenguaje ni un modelo multimodal general, sino un detector de objetos de dominio concreto. Su utilidad practica depende de la disponibilidad de imagenes comparables a las del entrenamiento y de la integracion con el clasificador de recortes para refinar las detecciones. La informacion publicada es escasa: no se detallan los datos de entrenamiento, los idiomas ni los benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO11-L (Ultralytics) + clasificador de recortes ConvNeXt-Base (convnext_base.fb_in22k_ft_in1k_384) |
| Parametros totales | 87.572.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a deteccion de objetos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `detector.pt` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas. La primera etapa es un detector YOLO11-L de Ultralytics, que localiza objetos y asigna clases entre las seis declaradas. La segunda etapa es un clasificador de recortes basado en ConvNeXt-Base preentrenado en ImageNet-22k y afinado a 384 px (`convnext_base.fb_in22k_ft_in1k_384`), que refina la clasificacion de cada deteccion. El repositorio incluye `detector.pt`, `model.safetensors` y un `config.json` que define la coordinacion entre ambos componentes, ademas de un `inference.ipynb` para cargar y ejecutar el sistema.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens (no aplica) ni sobre si se emplearon tecnicas de RLHF o DPO (no aplica a deteccion de objetos). Tampoco se detallan innovaciones tecnicas adicionales mas alla del enfoque de dos etapas detector-clasificador. Las unicas metricas publicadas son las de validacion: mAP50-95 de 0,5869 y mAP50 de 0,7498.

## Capacidades

- Deteccion de objetos en imagenes de baja luminosidad, con seis clases definidas por el autor (las clases concretas no se detallan en la informacion disponible).
- Clasificacion de recortes de deteccion mediante ConvNeXt-Base para refinar la etiqueta de cada objeto detectado.
- Procesamiento de imagenes individuales a traves del pipeline de Ultralytics.
- Integracion con el ecosistema Ultralytics (carga de `detector.pt`, inferencia con la API habitual).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan capacidades de vision general, audio ni modos de razonamiento extendido.

## Casos de uso

- Monitorizacion entomologica nocturna: el modelo puede procesar trampas de luz o camaras con poca iluminacion para contar y localizar mosquitos, aprovechando su entrenamiento especifico en baja luminosidad y su clasificador de recortes para reducir falsos positivos.
- Vigilancia de salud publica: integrado en un pipeline de captura de imagenes en campo, permite estimar la densidad de mosquitos por zona y activar alertas tempranas en programas de control de vectores.
- Analisis de imagenes de trampas CDC o similares: el detector localiza especimenes y el clasificador ConvNeXt refina la categoria, lo que facilita el recuento automatizado frente a la revision manual.
- Investigacion ecologica: permite procesar grandes volumenes de imagenes nocturnas para estudiar patrones de actividad y distribucion espacial de mosquitos sin anotacion manual exhaustiva.
- Automatizacion de laboratorio: en experimentos con jaulas o placas de imagenes controladas, el modelo puede contar y localizar individuos de forma reproducible, reduciendo el sesgo del conteo manual.
- Prototipado de sistemas de alerta en edge: al ser un YOLO11-L con 87,5 M de parametros, puede desplegarse en GPUs de gama media o en dispositivos con aceleracion para inferencia en tiempo casi real, siempre que se valide su precision en el dominio concreto.
- Filtrado previo en pipelines de vision: usar el detector como primera etapa para recortar regiones de interes y enviar solo esos recortes a un clasificador o a un revisor humano, reduciendo coste computacional.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP50-95 (validacion) | 0,5869 |
| mAP50 (validacion) | 0,7498 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 87,5 M de parametros y pesos en fp32, el modelo ocupa aproximadamente 0,35 GB, por lo que la VRAM necesaria para inferencia es modesta (del orden de 1-2 GB incluyendo activaciones, estimacion orientativa).
- GPU recomendadas: no especificadas por el autor; por tamano, cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores, asi como en A100/H100 para lotes grandes.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPUs con 4 GB o mas de VRAM.
- Opciones de despliegue: Ultralytics (API Python), exportacion a ONNX/TensorRT via Ultralytics, y despliegue en servidores con GPU. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI (no aplicables a deteccion de objetos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abdmak/mosquito-lowlight-detector | 87,5 M | no aplica | mAP50-95 0,5869; mAP50 0,7498 | AGPL-3.0 | Hugging Face |
| YOLO11-L (Ultralytics, generico) | ~25 M (aprox., no confirmado en la informacion) | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| ConvNeXt-Base (clasificacion ImageNet) | ~88 M | no aplica | no disponible (top-1 ImageNet, no comparable) | no disponible | Hugging Face |

La comparativa con alternativas de deteccion especifica de mosquitos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un modelo entrenado con un dataset no descrito, puede presentar sesgos hacia las condiciones de captura, especies y entornos representados en sus datos.
- Riesgo de alucinacion: en deteccion de objetos se traduce en falsos positivos y falsos negativos; las metricas publicadas (mAP50 0,7498) indican un margen de error considerable en produccion.
- Limitaciones de contexto o idioma: no aplica contexto textual; no se documentan idiomas. La informacion sobre las seis clases es insuficiente para evaluar su cobertura taxonomica.
- Restricciones de licencia: AGPL-3.0 impone obligaciones de copyleft fuerte; el uso comercial en servicios en red puede requerir la publicacion del codigo fuente derivado. Es imprescindible revisar el cumplimiento antes de integrarlo en productos propietarios.
- Caveats para produccion: no hay informacion sobre el dataset de entrenamiento, la procedencia de las imagenes ni la validacion en dominios distintos; se recomienda validar el modelo en el entorno objetivo antes de desplegarlo. El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abdmak/mosquito-lowlight-detector
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
- ConvNeXt-Base (modelo base del clasificador): https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k_384
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
