# Intel/appearance-based-search

## Resumen

Appearance-Based Search es un paquete de inferencia publicado por Intel en Hugging Face que implementa un caso de uso de analitica metropolitana (Metro Analytics): localizar en video a todas las personas cuya apariencia visible coincide con un conjunto de atributos descritos textualmente, en lugar de comparar contra una foto de referencia. No es un modelo unico, sino un pipeline de dos etapas que combina dos redes de Open Model Zoo: `person-detection-retail-0013` para detectar personas y `person-attributes-recognition-crossroad-0230` para clasificar cada deteccion con ocho atributos binarios de apariencia (`is_male`, `has_bag`, `has_backpack`, `has_hat`, `has_longsleeves`, `has_longpants`, `has_longhair`, `has_coat_jacket`).

El paquete se distribuye con el formato de OpenVINO (XML + BIN) en precisiones FP32 y FP16, y esta pensado para ejecutarse en CPU, GPU o NPU de Intel mediante el runtime de OpenVINO y DLStreamer. La consulta de busqueda se expresa como un diccionario pequeno de atributos: se pone a `True` el atributo requerido, a `False` para exigir su ausencia y se omiten los atributos irrelevantes. Es relevante ahora porque permite busqueda por descripcion sobre archivos de video sin necesidad de un modelo generativo ni de infraestructura de GPU de gran tamano, y porque Intel lo integra en su stack de edge AI (OpenVINO GenAI y DLStreamer).

El repositorio tiene un tamano de 0.0 GB, 81 descargas y 1 like en el momento de la consulta, con licencia MIT. La model card advierte explicitamente de que el reconocimiento de atributos de apariencia procesa datos biometricamente adyacentes, por lo que el despliegue debe cumplir con normativa de privacidad aplicable (GDPR, BIPA, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de personas (`person-detection-retail-0013`) + clasificador de atributos (`person-attributes-recognition-crossroad-0230`); arquitectura interna de cada red no disponible en la informacion proporcionada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje); no disponible |
| Tipos de cuantizacion | FP32, FP16 |
| Idiomas soportados | Ingles (etiqueta `en` en la model card; el modelo no procesa lenguaje natural, las etiquetas de atributos estan en ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`) |
| Categoria | Person detection + appearance attribute search |
| Framework de origen | Caffe / PyTorch (Open Model Zoo) |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU, NPU |
| Clases detectadas | Personas (deteccion) + 8 atributos de apariencia: `is_male`, `has_bag`, `has_backpack`, `has_hat`, `has_longsleeves`, `has_longpants`, `has_longhair`, `has_coat_jacket` |
| Libreria | openvino |
| Pipeline tag | image-classification |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El sistema es un pipeline en cascada de vision por computador. La primera etapa, `person-detection-retail-0013`, localiza todas las personas presentes en el fotograma. La segunda, `person-attributes-recognition-crossroad-0230`, recibe cada recorte de persona detectada y emite ocho atributos binarios de apariencia en la capa de salida `"453"`, en el orden `is_male`, `has_bag`, `has_backpack`, `has_hat`, `has_longsleeves`, `has_longpants`, `has_longhair`, `has_coat_jacket`. Cada atributo se puntua, se umbraliza y se compara con la consulta del operador; solo se marcan con caja las personas que satisfacen todos los atributos solicitados.

Ambos modelos provienen de Open Model Zoo de Intel (frameworks de origen Caffe y PyTorch) y se exportan a OpenVINO IR en FP16 mediante el script `export_and_quantize.sh` incluido en el repositorio, que tambien descarga el video de ejemplo `test_video.mp4`. No se proporcionan en la informacion disponible datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni si hubo tecnicas de ajuste como RLHF o DPO; estos conceptos, ademas, no aplican a un modelo de vision de este tipo. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de personas en fotogramas de video o imagenes individuales mediante `person-detection-retail-0013`.
- Clasificacion de ocho atributos binarios de apariencia por persona detectada: genero (`is_male`), bolso (`has_bag`), mochila (`has_backpack`), sombrero (`has_hat`), manga larga (`has_longsleeves`), pantalon largo (`has_longpants`), pelo largo (`has_longhair`) y abrigo o chaqueta (`has_coat_jacket`).
- Busqueda por descripcion de atributos mediante un diccionario de consulta: `True` exige el atributo, `False` exige su ausencia y la omision lo ignora. Ejemplos de la model card: `{"has_longhair": True}`, `{"is_male": True, "has_hat": True}`, `{"has_backpack": True}`.
- Anotacion de resultados: el ejemplo guarda el fotograma con mas personas coincidentes y dibuja una caja verde sobre cada persona que cumple la consulta.
- Ejecucion en CPU, GPU o NPU de Intel cambiando la cadena `device` en el runtime de OpenVINO.
- Integracion con DLStreamer para pipelines de video en el edge.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, soporte de agentes ni capacidades de audio. No se mencionan capacidades multilingues porque el modelo no procesa lenguaje natural.

## Casos de uso

- Busqueda de sospechosos o personas de interes: escanear grabaciones archivadas buscando personas que coincidan con la descripcion de un testigo, por ejemplo "hombre con mochila y sombrero" mediante `{"is_male": True, "has_backpack": True, "has_hat": True}`. Es adecuado porque filtra grandes volumenes de video sin comparar contra una foto de referencia.
- Objetos perdidos: localizar a la persona que llevaba una bolsa o mochila concreta en un intervalo de grabacion, usando `{"has_bag": True}` o `{"has_backpack": True}`.
- Analitica de retail y transporte: contar compradores o pasajeros con rasgos de apariencia especificos a lo largo del tiempo (por ejemplo, `{"has_coat_jacket": True}` para estimar la proporcion de personas con abrigo segun la temporada).
- Triaje operativo: reducir un archivo grande de camaras a una lista corta de clips candidatos antes de la revision manual, gracias a la deteccion y clasificacion por fotograma.
- Vigilancia de aforo por atributos: combinar la deteccion de personas con el filtrado por atributos para obtener conteos segmentados en pasillos o andenes.
- Despliegue en edge sin GPU dedicada: ejecutar el pipeline en CPU o NPU de Intel con OpenVINO y DLStreamer en dispositivos de borde, lo que permite procesar video localmente sin enviar imagenes a la nube.
- Prototipado rapido de busqueda visual: usar el ejemplo `openvino_sample.py` y el video `test_video.mp4` para validar consultas de atributos antes de integrar el pipeline en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser modelos de vision pequenos en FP16, el consumo de memoria es reducido, pero no se documenta una cifra concreta.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para CPU, GPU y NPU mediante OpenVINO.
- Cabe en GPU de consumo: no se confirma en la informacion disponible; el soporte declarado es CPU, GPU y NPU, sin lista de tarjetas.
- Opciones de despliegue: runtime de OpenVINO (Python), DLStreamer para pipelines de video, y el script `openvino_sample.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.
- Requisitos de software: Python 3.11 o superior, entorno virtual con `--system-site-packages` para acceder a los paquetes de OpenVINO y DLStreamer instalados en el sistema; la validacion previa uso el stack de desarrollo RC1.
- Dependencias de ejemplo: OpenCV (`cv2`), NumPy y OpenVINO.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables de busqueda por atributos de apariencia con los que establecer una comparativa cuantitativa. La informacion disponible solo identifica los dos modelos base del pipeline (`person-detection-retail-0013` y `person-attributes-recognition-crossroad-0230`), ambos de Open Model Zoo, sin datos de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intel/appearance-based-search | No disponible | No aplica | No disponible | MIT | Hugging Face (OpenVINO) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El reconocimiento de atributos de apariencia procesa datos biometricamente adyacentes; la model card exige cumplir con normativa de privacidad aplicable (GDPR, BIPA, etc.) y disponer de politicas de consentimiento y retencion adecuadas.
- Solo se clasifican ocho atributos binarios de apariencia; no hay reconocimiento facial, reidentificacion por identidad ni atributos fuera de esa lista.
- La comparacion se basa en atributos umbralizados, por lo que la precision depende del umbral de confianza (`CONF_THR` en el ejemplo) y de la calidad de la deteccion previa.
- El modelo esta etiquetado solo para ingles (`en`), aunque no procesa lenguaje natural: las etiquetas de atributos y la documentacion estan en ingles.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica a un modelo de vision), pero no hay datos publicados de precision por atributo ni de robustez ante oclusiones, iluminacion adversa o angulos extremos.
- No se dispone de informacion sobre el dataset de entrenamiento de los modelos base, lo que limita la evaluacion de sesgos demograficos.
- La licencia MIT permite uso comercial, pero el cumplimiento normativo sobre datos biometricos es responsabilidad del despliegue.
- El stack de validacion es un RC1 de desarrollo; pueden existir cambios de API en versiones posteriores de OpenVINO GenAI y DLStreamer.
- El repositorio tiene un tamano de 0.0 GB y muy poca traccion (81 descargas, 1 like), lo que sugiere un ecosistema de soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/appearance-based-search
- `person-detection-retail-0013` (OpenVINO documentation): https://docs.openvino.ai/2024/omz_models_model_person_detection_retail_0013.html
- `person-attributes-recognition-crossroad-0230` (Open Model Zoo): https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/person-attributes-recognition-crossroad-0230/README.md
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/appearance-based-search/resolve/main/export_and_quantize.sh
