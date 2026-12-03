# dtu-pcas/parabolic-positional-encoding

## Resumen

Parabolic Positional Encoding (PaPE) es un metodo de codificacion posicional presentado en el articulo "Parabolic Positional Encoding: A Vision-Centric, Principled, Extrapolatable, and General Approach", aceptado como Spotlight en NeurIPS 2026 por el grupo DTU-PCAS de la Universidad Tecnica de Dinamarca. No es un modelo de lenguaje generativo, sino un conjunto de pesos entrenados que incorporan un esquema de codificacion posicional alternativo al de los transformers convencionales, disenado especificamente para tareas de vision por computador.

El repositorio publica checkpoints para cinco tareas y conjuntos de datos distintos: clasificacion de imagenes (ImageNet-1K), deteccion de objetos (COCO), clasificacion de video (UCF101, con tres folds de validacion cruzada), clasificacion de eventos (DvsGesture) y deteccion de eventos (GEN1). El interes tecnico reside en que PaPE propone una codificacion posicional con propiedades de extrapolacion, lo que permite generalizar a resoluciones o longitudes mayores que las vistas en entrenamiento, algo problematico en las codificaciones posicionales absolutas clasicas.

El modelo es relevante para investigadores que trabajan en mecanismos de atencion y en la transferencia de esquemas posicionales entre dominios (imagen, video, datos de eventos). La licencia es MIT y el repositorio ocupa 2.8 GB. No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificacion posicional parabolica (PaPE); clases `ImageClassifier`, `ImageDetector`, `VideoClassifier`, `EventClassifier`, `EventDetector` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`) con `config.json` asociado; no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que PaPE es un esquema de codificacion posicional "vision-centrico, principista, extrapolable y general" que se integra en arquitecturas transformer para tareas de vision. El repositorio incluye configuraciones (`pape.configs.Config`) y clases de red especificas por tarea, lo que sugiere una base transformer compartida con cabezas de clasificacion o deteccion adaptadas a cada modalidad: imagenes estaticas, video y datos de eventos (DvsGesture, GEN1).

Los conjuntos de datos empleados en el entrenamiento y evaluacion son ImageNet-1K, COCO, UCF101 (evaluado con validacion cruzada de tres folds), DvsGesture y GEN1. No se especifica en la informacion proporcionada el numero de tokens de entrenamiento, la composicion detallada de los datasets, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo de vision). Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal; la innovacion central declarada es la propia codificacion posicional parabolica y su capacidad de extrapolacion.

## Capacidades

- Clasificacion de imagenes (checkpoint ImageNet-1K).
- Deteccion de objetos en imagenes (checkpoint COCO).
- Clasificacion de video y reconocimiento de acciones (checkpoints UCF101, tres folds).
- Clasificacion de datos de eventos (checkpoint DvsGesture).
- Deteccion sobre datos de eventos (checkpoint GEN1).
- Codificacion posicional extrapolable a resoluciones o longitudes no vistas durante el entrenamiento (propiedad declarada en el titulo del articulo).
- Soporte multimodal en el sentido de cubrir imagen, video y datos de eventos, no de texto.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo generativo de proposito general.
- Capacidades multilingues: no aplicable (modelo de vision).

## Casos de uso

- Investigacion en mecanismos de atencion: PaPE sirve como banco de pruebas para comparar codificaciones posicionales alternativas frente a las absolutas o relativas en tareas de vision, cargando los checkpoints con `ImageClassifier` y la configuracion incluida.
- Clasificacion de imagenes a resolucion variable: la propiedad de extrapolacion permite evaluar el modelo en resoluciones superiores a las de entrenamiento sin reentrenar, util en pipelines de inspeccion industrial con camaras de distinta resolucion.
- Deteccion de objetos en produccion visual: el checkpoint COCO (`ImageDetector`) puede integrarse en sistemas de conteo o localizacion de objetos en imagenes, sustituyendo el backbone por uno con PaPE.
- Reconocimiento de acciones en video: los checkpoints UCF101 (`VideoClassifier`) permiten clasificar clips de video para analitica de vigilancia o monitorizacion de procesos, con evaluacion mediante validacion cruzada de tres folds.
- Procesamiento de camaras de eventos: los checkpoints DvsGesture y GEN1 (`EventClassifier`, `EventDetector`) estan pensados para sensores neuromorficos, utiles en robotica de baja latencia y vision de alta velocidad.
- Reproducibilidad de resultados academicos: los pesos publicados y el codigo del repositorio GitHub permiten reproducir las cifras del articulo NeurIPS 2026 en cada dataset.
- Transferencia de codificacion posicional a nuevos dominios: al ser un metodo "general", puede incorporarse en arquitecturas propias para probar si la mejora de extrapolacion se traslada a tareas no cubiertas por los checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (top-1, mAP, accuracy) para ninguno de los datasets, aunque remite al articulo de arXiv para los resultados completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (2.8 GB) incluye cinco conjuntos de checkpoints, por lo que cada checkpoint individual es sustancialmente menor, pero no se detalla el numero de parametros.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano real de cada checkpoint, que no se especifica.
- Opciones de despliegue: la carga se realiza con PyTorch nativo (`torch.load` sobre `model.pt` y `Config.from_dict` sobre `config.json`), usando el paquete `pape`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaPE (este) | Codificacion posicional + checkpoints de vision | no disponible | no disponible | MIT | Hugging Face + GitHub |
| ViT con codificacion posicional absoluta | Transformer de vision | no disponible | no disponible | variable | Amplia |
| Modelos con RoPE / ALiBi | Codificacion posicional relativa/extrapolable | no disponible | no disponible | variable | Amplia |

No se dispone en la informacion proporcionada de cifras de rendimiento de PaPE ni de alternativas comparables para establecer una comparacion cuantitativa. La comparacion cualitativa se limita a la propuesta metodologica: PaPE compite con codificaciones posicionales absolutas y relativas (RoPE, ALiBi) en el eje de extrapolacion, pero sin datos numericos publicados en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM.
- Ausencia de metricas en la model card: las cifras de rendimiento solo estan en el articulo de arXiv, lo que obliga a consultarlo antes de adoptar el modelo.
- Parametros y contexto no documentados: dificulta estimar costes de inferencia y requisitos de hardware sin inspeccionar los checkpoints.
- Dependencia del paquete `pape`: la carga requiere clases y configuraciones propias del repositorio GitHub; no es plug-and-play con `transformers`.
- Idiomas: no aplicable, pero implica que no cubre tareas linguisticas ni multilingues.
- Sesgos: no documentados; al entrenarse con ImageNet-1K, COCO, UCF101, DvsGesture y GEN1, hereda los sesgos de esos datasets (clases limitadas, dominios de captura especificos).
- Riesgo de sobreajuste a los dominios de entrenamiento: la extrapolacion declarada debe validarse empiricamente en cada caso de uso.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los datasets subyacentes si se redistribuyen derivados.
- Estado del repositorio: 0 descargas y 2 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dtu-pcas/parabolic-positional-encoding
- Articulo arXiv: https://arxiv.org/abs/2602.01418
- Pagina del proyecto: https://chrisohrstrom.github.io/parabolic-position-encoding/
- Repositorio GitHub: https://github.com/DTU-PAS/parabolic-position-encoding/
