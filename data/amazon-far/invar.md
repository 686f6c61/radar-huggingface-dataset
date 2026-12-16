# Amazon-FAR/invar

## Resumen

INVAR (Randomization-Invariant Visual Representations for Zero-Shot Sim-to-Real) es un codificador visual desarrollado por Amazon FAR, orientado a robotica y aprendizaje de politicas de control. Se basa en un backbone ViT-S+/16 de DINOv3 (`vit_small_plus_patch16_dinov3`) con 384 dimensiones de caracteristica y aproximadamente 28,7 millones de parametros, y se distribuye como un checkpoint de 114,8 MB en formato PyTorch (`.pth`).

El modelo resuelve un problema concreto del entrenamiento de politicas roboticas: la brecha de dominio entre simulacion y mundo real (sim-to-real). La propuesta clave es desacoplar la invarianza visual del aprendizaje de la politica: la invarianza se aprende una sola vez en el codificador y se reutiliza en cualquier politica entrenada en simulacion limpia, sin necesidad de randomizacion visual especifica por tarea. Segun la model card, sustituir DINOv3 por INVAR como codificador visual al entrenar politicas en simulacion produce el doble de tasa de exito en el mundo real.

Su relevancia actual radica en que reduce el coste de aplicar tecnicas de domain randomization a cada nueva tarea robotica: al ser un encoder de proposito general para extraccion de caracteristicas visuales, puede integrarse como componente reutilizable en pipelines de robot learning existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-S+/16 derivado de DINOv3 (`vit_small_plus_patch16_dinov3`) |
| Parametros totales | Aproximadamente 28,7 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; imagenes con altura y anchura multiplos de 16; entrenado con 224 x 416) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma de la model card; el modelo procesa imagenes, no texto) |
| Licencia | DINOv3 License (campo `license: other`, `license_name: dinov3-license`); el codigo original de INVAR es MIT |
| Formato de pesos | PyTorch (`.pth`, 114,8 MB) con diccionario de estado del backbone y metadatos (`step`, `model`, `patch`) |

## Arquitectura y entrenamiento

INVAR es un codificador visual basado en un Vision Transformer de la familia DINOv3, en concreto la variante small-plus con parches de 16 x 16 (`vit_small_plus_patch16_dinov3`). Produce caracteristicas de 384 dimensiones y devuelve tokens espaciales de parche ademas del token CLS. La carga se realiza con `timm.create_model` usando `num_classes=0` y `dynamic_img_size=True`, y el estado se carga de forma estricta desde la clave `backbone` del checkpoint.

La innovacion tecnica declarada es el desacoplamiento entre invarianza visual y aprendizaje de politica: la invarianza se aprende una vez en el codificador y se reutiliza en politicas entrenadas enteramente en simulacion limpia, sin randomizacion de dominio visual especifica de tarea. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a un encoder visual). Tampoco se detallan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de caracteristicas visuales a partir de imagenes RGB: entrada en rango `[0, 1]` normalizada con media `(0.485, 0.456, 0.406)` y desviacion tipica `(0.229, 0.224, 0.225)`.
- Generacion de tokens espaciales de parche mediante `forward_features(images)`, con token CLS en primera posicion y tokens de registro que deben excluirse usando `encoder.num_prefix_tokens`.
- Soporte de resoluciones dinamicas: altura y anchura deben ser multiplos de 16; el entrenamiento uso imagenes de 224 x 416.
- Invarianza a randomizacion visual, pensada para transferencia zero-shot de simulacion a mundo real.
- Uso como encoder congelado (`eval()` y `requires_grad_(False)`) para entrenar politicas downstream.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni procesamiento de audio o lenguaje natural.

## Casos de uso

- Entrenamiento de politicas de manipulacion robotica en simulacion: se sustituye el encoder DINOv3 por INVAR al entrenar la politica en simulacion limpia y se evalua directamente en el robot real, aprovechando la invarianza aprendida para reducir la brecha sim-to-real sin randomizacion visual por tarea.
- Transferencia zero-shot a entornos reales: el encoder congelado se usa como extractor de caracteristicas para politicas ya entrenadas, de modo que el despliegue en el mundo real no requiere reentrenamiento del backbone.
- Reutilizacion entre tareas: al desacoplar la invarianza del aprendizaje de politica, el mismo checkpoint de INVAR sirve para multiples tareas roboticas, evitando reentrenar un encoder especifico por cada una.
- Extraccion de caracteristicas para vision robotica: el modelo devuelve tokens espaciales de parche utiles para tareas densas como segmentacion, estimacion de pose o deteccion de objetos en escenas de robot.
- Integracion en pipelines de robot learning existentes: al seguir la interfaz de `timm` y cargarse con `timm.create_model`, puede insertarse en codigo que ya use DINOv3 como encoder visual sin cambios de API.
- Evaluacion comparativa de encoders visuales: sirve como referencia para medir el efecto de la invarianza visual en tasas de exito sim-to-real frente a DINOv3 en el mismo pipeline de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara cualitativamente que sustituir DINOv3 por INVAR produce el doble de tasa de exito en el mundo real (2x real world success rates), sin cifras detalladas ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 28,7 millones de parametros y un checkpoint de 114,8 MB, el modelo es pequeno y cabe holgadamente en GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 4090) es suficiente, y tambien GPU de datacenter (A100, H100) para entrenamiento de politicas a mayor escala.
- Cabe en GPU consumer: si, por el tamano del backbone (ViT-S+/16 de 28,7 M de parametros).
- Opciones de despliegue: PyTorch con `timm` (carga via `torch.load` con `weights_only=True` y `timm.create_model`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder visual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| INVAR (Amazon FAR) | Aprox. 28,7 M (ViT-S+/16) | Imagenes con dimensiones multiplos de 16; entrenado a 224 x 416 | 2x tasa de exito sim-to-real frente a DINOv3 (segun model card) | DINOv3 License (codigo INVAR MIT) | Hugging Face `Amazon-FAR/invar` |
| DINOv3 ViT-S+/16 | Aprox. 28,7 M (mismo backbone) | Igual que INVAR (misma arquitectura base) | Referencia base; INVAR declara el doble de exito real al sustituirlo | DINOv3 License | Disponible como modelo base de DINOv3 |
| Otros encoders visuales para robotica | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a DINOv3, del que INVAR deriva y frente al cual se evalua en la model card; no se proporcionan datos de otros encoders comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de DINOv3, hereda las caracteristicas y posibles sesgos de los datos de preentrenamiento de DINOv3, no detallados aqui.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es la extraccion de caracteristicas poco fiables en dominios visuales muy alejados de los datos de entrenamiento, no cuantificado.
- Limitaciones de contexto o idioma: el modelo procesa imagenes, no texto; la etiqueta de idioma es `en` pero no implica capacidades linguisticas. Las imagenes deben tener altura y anchura multiplos de 16.
- Restricciones de licencia: los pesos derivados de DINOv3 estan sujetos a la DINOv3 License incluida en el repositorio (`LICENSE.md`), con campo `license: other`; el codigo original de INVAR es MIT. Es necesario revisar la DINOv3 License antes de uso comercial.
- Caveats para produccion: el checkpoint solo aporta caracteristicas visuales; los pesos de politica downstream, los assets del robot y los datasets de entrenamiento son separados y no se incluyen. No se publican benchmarks cuantitativos ni datos de latencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un lanzamiento reciente con validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/invar
- Web del proyecto: https://xinyunsunshine.github.io/INVAR/
- Codigo: https://github.com/amazon-far/invar
- Paper (arXiv): https://arxiv.org/abs/2612.23888
