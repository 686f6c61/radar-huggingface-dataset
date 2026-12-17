# gabrielkasmi/bdappv-models

## Resumen

`gabrielkasmi/bdappv-models` es un repositorio de modelos de vision por computador para la deteccion y segmentacion de instalaciones fotovoltaicas en cubiertas (rooftop PV) sobre imagenes aereas. Lo mantiene Gabriel Kasmi y se apoya en el dataset BDAPPV (Kasmi et al., 2023, *Scientific Data*), que combina ortofotos de dos proveedores: Google y el Institut National de l'Information Geographique et Forestiere (IGN) frances.

El repositorio no contiene un unico modelo, sino una coleccion organizada por proposito: baselines de clasificacion (InceptionV3) y segmentacion (DeepLabV3-ResNet101) entrenados por separado sobre cada proveedor de imagen, dos modelos de produccion usados por la herramienta DeepPVMapper sobre ortofotos IGN a 20 cm/px, un modelo comunitario SegFormer-B0 de 3,7 M de parametros, un DeepLabV3 para ortofotos historicas con GSD variable y ocho clasificadores ResNet-50 de investigacion sobre robustez frente a cambios de distribucion.

Su relevancia actual radica en que ofrece pesos abiertos y reproducibles para una tarea de teledeteccion con aplicaciones directas en inventariado de energia solar, y en que documenta de forma explicita la brecha de dominio entre proveedores de imagen: los modelos entrenados con Google caen de 0,884 a 0,561 de IoU al evaluarse sobre IGN. El tamano total del repositorio es de 2,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3-ResNet101 (segmentacion), InceptionV3 (clasificacion), SegFormer-B0 (comunitario, 3,7 M parametros), ResNet-50 (investigacion, 8 variantes) |
| Parametros totales | No disponible de forma agregada; SegFormer-B0 comunitario: 3,7 M |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pth` en precision completa) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 (con caveat: los checkpoints entrenados con el subconjunto Google derivan de imagenes CC-BY-NC 4.0) |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

Los baselines emplean dos familias de redes convolucionales. Para segmentacion se usa DeepLabV3 con backbone ResNet101, con salida de mascara binaria por pixel; para clasificacion se usa InceptionV3, que decide si un recorte contiene o no una instalacion fotovoltaica. Ambos se entrenan de forma independiente sobre el subconjunto Google y sobre el subconjunto IGN del dataset BDAPPV, y se inicializan a partir de los checkpoints de Mayer et al. (2022). El protocolo de entrenamiento, la reproduccion y los detalles de evaluacion estan en el directorio `train/` del repositorio.

El repositorio incluye ademas modelos de investigacion: ocho clasificadores ResNet-50 entrenados con distintos metodos de robustecimiento, publicados junto a Kasmi et al. (2025), orientados a estudiar la sensibilidad del mapeo fotovoltaico frente a cambios de distribucion (por ejemplo, distinto proveedor de imagen, resolucion o fecha de captura). Tambien se incluye un DeepLabV3 para ortofotos historicas IGN con GSD variable, aportado por Bertrand Grivelet (Sunsize), y un SegFormer-B0 comunitario de 3,7 M de parametros aportado por Ojas Kasana.

## Capacidades

- Segmentacion binaria de paneles fotovoltaicos en cubiertas sobre imagenes aereas (mascara por pixel).
- Clasificacion de recortes de imagen en "contiene instalacion PV" / "no contiene instalacion PV".
- Deteccion y mapeo a escala territorial cuando se combina con la herramienta DeepPVMapper sobre ortofotos IGN a 20 cm/px.
- Evaluacion cruzada entre proveedores de imagen (Google frente a IGN) para medir transferencia de dominio.
- Robustez frente a cambios de distribucion mediante las ocho variantes ResNet-50 de investigacion.
- Procesamiento de ortofotos historicas con resolucion variable (modelo DeepLabV3 historico).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Inventariado de energia solar a escala regional: usar los modelos de produccion de DeepPVMapper sobre ortofotos IGN a 20 cm/px para generar mapas de instalaciones fotovoltaicas en cubiertas, con IoU de 0,735 y F1 de 0,844 en el test IGN.
- Planificacion de red electrica: agregar las detecciones por municipio o seccion censal para estimar capacidad PV distribuida y priorizar refuerzos de red.
- Seguimiento temporal de adopcion: aplicar el DeepLabV3 historico sobre ortofotos IGN de distintas fechas y GSD para medir el crecimiento de instalaciones ano a ano.
- Benchmarking y fine-tuning academico: partir de los baselines oficiales (DeepLabV3-ResNet101 e InceptionV3) para comparar arquitecturas o tecnicas de aumento de datos sobre el split de test oficial de BDAPPV.
- Auditoria de calidad de datos geoespaciales: usar los clasificadores para filtrar falsos positivos en pipelines de teledeteccion antes de pasar a segmentacion, con precision de 0,952 y F1 de 0,949 en el test Google del clasificador entrenado con Google.
- Estudio de robustez y transferencia de dominio: emplear las ocho ResNet-50 de investigacion para cuantificar cuanto cae el rendimiento al cambiar de proveedor de imagen, de resolucion o de fecha, y disenar estrategias de adaptacion.
- Integracion en flujos de trabajo con presupuesto de computo reducido: el SegFormer-B0 comunitario (3,7 M de parametros) permite inferencia sobre grandes volumenes de teselas en GPU de gama media o incluso CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test oficial de BDAPPV:

| Archivo | Tarea | Arquitectura | Entrenado con | Test Google | Test IGN |
|---|---|---|---|---|---|
| `deeplab_google_best.pth` | Segmentacion (IoU / F1) | DeepLabV3-ResNet101 | Google | 0,884 / 0,937 | 0,561 / 0,709 |
| `deeplab_ign_best.pth` | Segmentacion (IoU / F1) | DeepLabV3-ResNet101 | IGN | 0,657 / 0,786 | 0,735 / 0,844 |
| `inception_google_best.pth` | Clasificacion (Acc. / F1) | InceptionV3 | Google | 0,952 / 0,949 | 0,592 / 0,306 |
| `inception_ign_best.pth` | Clasificacion (Acc. / F1) | InceptionV3 | IGN | 0,543 / 0,153 | 0,640 / 0,451 |

La caida de rendimiento al cruzar proveedores es el dato mas relevante: el clasificador entrenado con Google pasa de 0,952 de exactitud en Google a 0,543 en IGN, con un F1 que cae de 0,949 a 0,153. No se han publicado resultados de benchmarks para los modelos comunitarios, de produccion ni de investigacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, DeepLabV3-ResNet101 en precision completa suele requerir del orden de 1-2 GB de VRAM para lotes pequenos, e InceptionV3 menos de 1 GB; el SegFormer-B0 de 3,7 M de parametros es muy ligero y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM es suficiente para los modelos individuales; para procesar grandes volumenes de teselas en produccion se recomienda una RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; el SegFormer-B0 comunitario cabe incluso en CPU.
- Opciones de despliegue: los pesos son `.pth` de PyTorch y se cargan mediante el script `model.py` del repositorio con `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo). Para servir en produccion se usaria TorchServe, FastAPI con PyTorch o un pipeline propio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| BDAPPV baselines (este repo) | Segmentacion / clasificacion PV en cubiertas | DeepLabV3-ResNet101, InceptionV3 | No disponible | No aplica | IoU 0,884 (Google) / 0,735 (IGN) | CC-BY-4.0 con caveat NC en checkpoints Google | Hugging Face |
| SegFormer-B0 comunitario (mismo repo) | Segmentacion PV en IGN | SegFormer-B0 | 3,7 M | No aplica | No disponible | CC-BY-4.0 (codigo MIT) | Hugging Face |
| Checkpoints de Mayer et al. (2022) | Segmentacion PV | No disponible | No disponible | No aplica | No disponible | Segun su repositorio | Repositorio de Mayer et al. |

No se dispone de datos de modelos comparables externos (por ejemplo, otros detectores de PV en teledeteccion) en la informacion proporcionada, por lo que la comparativa se limita a los propios modelos del repositorio y a los checkpoints base citados.

## Limitaciones y advertencias

- Fuerte sensibilidad al proveedor de imagen: los modelos entrenados con Google pierden mas de 30 puntos de IoU y mas de 60 puntos de F1 al evaluarse sobre IGN, y viceversa. No deben usarse fuera del dominio de entrenamiento sin reentrenamiento o adaptacion.
- Restriccion de licencia para uso comercial: los checkpoints entrenados con el subconjunto Google derivan de imagenes distribuidas bajo CC-BY-NC 4.0. Para uso comercial deben preferirse los checkpoints entrenados con IGN (imagenes CC-BY 4.0) o evaluarse caso por caso.
- Licencias de modelos base: los baselines se inicializan a partir de los checkpoints de Mayer et al. (2022), cuya licencia debe consultarse en su repositorio.
- Licencias de modelos comunitarios: cada modelo comunitario lleva su propia licencia (SegFormer-B0: CC-BY-4.0 con codigo MIT; DeepLabV3 historico: CC-BY-4.0).
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos en la deteccion: el F1 de 0,153 del clasificador Google sobre IGN ilustra que en dominios no vistos la tasa de error puede ser muy alta.
- Limitacion de resolucion: los modelos de produccion estan calibrados para ortofotos IGN a 20 cm/px; el modelo historico admite GSD variable pero su rendimiento en esos regimenes no se detalla en la informacion disponible.
- El repositorio no es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo ni multilingues, y no debe evaluarse con benchmarks de LLM.
- El numero de descargas es 0 y el repositorio tiene 3 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion externa mas alla de los articulos citados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gabrielkasmi/bdappv-models
- Dataset BDAPPV: https://huggingface.co/datasets/gabrielkasmi/bdappv
- Articulo del dataset (Kasmi et al., 2023, Scientific Data): https://doi.org/10.1038/s41597-023-01951-4
- Articulo de robustez (Kasmi et al., 2025): https://doi.org/10.1017/eds.2025.13
- Articulo de referencia (Kasmi et al., 2022, arXiv): https://arxiv.org/abs/2207.07466
- Checkpoints base (Mayer et al., 2022): https://doi.org/10.1016/j.apenergy.2021.118469
- Herramienta DeepPVMapper: https://github.com/gabrielkasmi/deeppvmapper
- Modelo comunitario SegFormer-B0: https://huggingface.co/gabrielkasmi/bdappv-models/blob/main/segformer-b0/README.md
- Modelo comunitario DeepLabV3 historico: https://huggingface.co/gabrielkasmi/bdappv-models/blob/main/deeplab-ign-historical/README.md
- Modelos de investigacion (robustez): https://huggingface.co/gabrielkasmi/bdappv-models/blob/main/robust-pv-mapping/README.md
- Modelos de produccion (DeepPVMapper): https://huggingface.co/gabrielkasmi/bdappv-models/blob/main/deeppvmapper/README.md
- Protocolo de entrenamiento y reproduccion: https://huggingface.co/gabrielkasmi/bdappv-models/blob/main/train/README.md
