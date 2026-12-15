# isyuisuen/NaVa-UCR-10pct

## Resumen

NaVa-UCR-10pct es un repositorio de pesos publicados por el usuario isyuisuen que contiene clasificadores de series temporales entrenados con el metodo NaVa (Natural and Valid Perturbation), un enfoque de aprendizaje semi-supervisado. El paquete agrupa 106 conjuntos de datos del benchmark UCR, con un modelo por fold del protocolo de validacion cruzada de 5 pliegues, almacenados como ficheros PyTorch `state_dict` (`<dataset>/fold<k>.pt`, k = 0 a 4). Cada fichero corresponde a un backbone `nava.backbones.FCN` (fully convolutional network) con la configuracion especifica del dataset (por ejemplo, 2 clases para GunPoint).

El modelo resuelve el problema de clasificacion de series temporales cuando solo una fraccion pequena de las series de entrenamiento esta etiquetada (el 10% en esta variante), un escenario habitual en dominios como sensores industriales, monitorizacion biomedica o telemetria donde etiquetar es costoso. La relevancia actual reside en que permite reproducir resultados del benchmark UCR con un protocolo de evaluacion estandarizado y pesos listos para cargar en PyTorch, sin necesidad de reentrenar.

El repositorio ocupa aproximadamente 0,6 GB y se distribuye bajo licencia MIT. No incluye pipeline de Hugging Face ni informacion de idiomas, ya que no es un modelo de lenguaje sino un conjunto de clasificadores numericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCN (fully convolutional network) definida en `nava.backbones.FCN` |
| Parametros totales | no disponible (depende del dataset; el repo pesa 0,6 GB en total para 106 datasets x 5 folds) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de longitud fija por serie temporal, no aplica contexto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision nativa, sin cuantizacion publicada) |
| Idiomas soportados | no disponible (datos numericos, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pt`), un fichero por dataset y fold |

## Arquitectura y entrenamiento

La arquitectura es una FCN (fully convolutional network) implementada en el modulo `nava.backbones.FCN`, con parametros de entrada `in_channels` y `n_classes` adaptados a cada dataset del benchmark UCR. El entrenamiento sigue el metodo NaVa (Natural and Valid Perturbation), que combina perturbaciones naturales y validas sobre las series temporales para explotar datos no etiquetados en regimen semi-supervisado. En esta variante concreta, solo el 10% de las series de entrenamiento estan etiquetadas, y se entrena un modelo independiente por cada fold del protocolo de 5 pliegues sobre los 106 datasets UCR.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens o epocas, la composicion exacta de las perturbaciones, ni si se emplearon tecnicas adicionales como aumento de datos supervisado o regularizacion especifica. La innovacion tecnica destacable es el propio esquema NaVa de perturbacion para aprendizaje semi-supervisado en series temporales, junto con la publicacion de pesos por fold que facilita la reproducibilidad del benchmark.

## Capacidades

- Clasificacion de series temporales univariadas o multivariadas segun el dataset (el ejemplo de la model card usa `in_channels=1` para GunPoint).
- Aprendizaje semi-supervisado: los modelos estan entrenados con solo el 10% de las series etiquetadas por dataset.
- Evaluacion reproducible sobre 106 datasets del benchmark UCR con protocolo de 5 folds.
- Carga directa en PyTorch mediante `torch.load` y `load_state_dict` sobre `nava.backbones.FCN`.
- Inferencia en CPU o GPU (el ejemplo usa `map_location="cpu"`).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Clasificacion de senales de sensores industriales: se puede cargar el `state_dict` correspondiente al dataset o dominio mas cercano y adaptar la FCN para detectar patrones de fallo o estados operativos con pocas etiquetas disponibles, aprovechando el regimen semi-supervisado del 10%.
- Monitorizacion biomedica (ECG, EEG, acelerometria): los modelos entrenados sobre datasets UCR de series temporales sirven como punto de partida para clasificar segmentos con etiquetado escaso, reduciendo el coste de anotacion clinica.
- Reproduccion de resultados academicos: el repositorio permite ejecutar `python scripts/evaluate.py --dataset GunPoint` con los splits oficiales del code repository y comparar directamente con la literatura de clasificacion de series temporales.
- Benchmarking de metodos semi-supervisados: al publicar pesos por fold para 106 datasets, se puede usar como linea base frente a nuevos metodos de aprendizaje semi-supervisado en series temporales.
- Prototipado rapido en PyTorch: la carga de un `state_dict` con `weights_only=True` y `model.eval()` permite integrar el clasificador en pipelines de inferencia sin reentrenamiento.
- Deteccion de anomalias en telemetria: reutilizando un backbone FCN preentrenado sobre un dataset UCR afine, se puede construir un clasificador binario de comportamiento normal/anomalo con un conjunto etiquetado minimo.
- Docencia y experimentacion: el paquete es util para ilustrar el flujo completo de un benchmark semi-supervisado (splits, folds, carga de pesos y evaluacion) en cursos de machine learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; al tratarse de FCN pequenas sobre series temporales, la huella por modelo es muy reducida (el repositorio completo de 106 datasets x 5 folds ocupa 0,6 GB, lo que sugiere modelos del orden de megabytes cada uno).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien es viable la inferencia en CPU, como muestra el ejemplo de la model card con `map_location="cpu"`.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano reducido de cada FCN.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `load_state_dict`), integracion en scripts con `scripts/evaluate.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NaVa-UCR-10pct | FCN semi-supervisada para series temporales | no disponible (repo 0,6 GB para 106x5 modelos) | no aplica | no disponible | MIT | Hugging Face (isyuisuen/NaVa-UCR-10pct) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre los 106 datasets UCR, el comportamiento puede degradarse fuera de las distribuciones cubiertas por ese benchmark.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de clasificacion erronea cuando la serie de entrada se aleja de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; los modelos trabajan con series temporales numericas de longitud fija por dataset y no procesan texto.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion habitual de conservar el aviso de copyright y la licencia.
- Caveats para produccion: los pesos estan entrenados con solo el 10% de etiquetas, por lo que su rendimiento puede ser inferior al de modelos totalmente supervisados; cada fichero `fold<k>.pt` corresponde a un dataset y fold concretos, y hay que seleccionar el correcto; no se publican metricas de rendimiento en la model card, por lo que conviene validar antes de desplegar; el repositorio no incluye pipeline de Hugging Face ni informacion de idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/isyuisuen/NaVa-UCR-10pct
- Code repository de NaVa: no disponible como URL en la informacion proporcionada (la model card lo menciona como "NaVa code repository" sin enlace)
- Paper: no disponible
- Blog o demo: no disponible
