# histoforge/rat-seminiferous-tubule-staging

## Resumen

`histoforge/rat-seminiferous-tubule-staging` es un modelo de visión por computador especializado en histopatología de testículo de rata, orientado a la segmentación de instancias y la clasificación de túbulos seminíferos en secciones teñidas con PAS (ácido periódico de Schiff). Lo desarrolla el proyecto histoforge y se publica en Hugging Face con acceso restringido (gated), por lo que requiere aceptar condiciones antes de descargarlo.

El modelo se construye sobre el backbone `timm/vit_large_patch16_dinov3.lvd1689m` (ViT-L/16 de DINOv3) y lo adapta mediante una técnica denominada `dinov3-adapter-hovernet`, que combina un adaptador sobre el backbone con una cabeza tipo HoVer-Net para producir máscaras de instancia y etiquetas por túbulo. La pipeline declarada es `image-segmentation`, y el repositorio ocupa aproximadamente 1,3 GB.

Su relevancia radica en que automatiza una tarea de estadificación morfológica que normalmente requiere revisión manual de patólogo, y lo hace sobre un dominio muy concreto (histología testicular de roedor) donde los modelos generalistas rinden peor. No es un modelo de lenguaje: no tiene contexto textual, ni parámetros activos, ni soporte multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (DINOv3) como backbone con adaptador y cabeza HoVer-Net para segmentación de instancias y clasificación |
| Parametros totales | no disponible (el repo pesa 1,3 GB; el backbone ViT-L/16 de DINOv3 ronda los 300 M, pero el total exacto del conjunto no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no hay ventana de tokens textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | dinov3 (etiquetada como `license:other` en Hugging Face) |
| Formato de pesos | no disponible explícitamente; el repo contiene 1,3 GB de artefactos propios de la librería `histoforge` |

## Arquitectura y entrenamiento

El modelo parte de un Vision Transformer grande con parches de 16×16, `vit_large_patch16_dinov3.lvd1689m`, preentrenado con el método DINOv3 sobre el corpus LVD-1689M. Sobre ese backbone se aplica un adaptador (`dinov3-adapter-hovernet`) y una cabeza de segmentación de instancias inspirada en HoVer-Net, que habitualmente descompone la tarea en ramas de mapa horizontal/vertical, mapa de núcleos y clasificación por instancia. El resultado es un modelo que, dada una imagen de tejido teñido con PAS, devuelve máscaras de instancia de túbulos seminíferos y una clase de estadio por túbulo.

No se dispone de información sobre el número de imágenes de entrenamiento, la composición del dataset, el esquema de aumento de datos, ni si hubo ajuste fino supervisado completo del backbone o solo del adaptador y la cabeza. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo. La etiqueta `base_model:finetune` sugiere que el backbone fue ajustado, pero no se detalla el régimen de congelación.

## Capacidades

- Segmentación de instancias de túbulos seminíferos en imágenes histológicas de testículo de rata teñidas con PAS.
- Clasificación de cada túbulo segmentado en un estadio del ciclo seminífero (etiqueta por instancia).
- Procesamiento de imagen histopatológica de dominio específico (roedor, testículo, tinción PAS).
- Integración con la librería `histoforge` para inferencia y postprocesado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No se declaran capacidades de visión general fuera del dominio histológico entrenado.

## Casos de uso

- Estadificación automatizada de túbulos seminíferos en estudios de toxicología reproductiva: el modelo segmenta cada túbulo y asigna un estadio, lo que permite calcular la distribución de estadios por animal y detectar desplazamientos del ciclo seminífero tras la exposición a un compuesto.
- Cribado de fármacos en modelos roedores: en lugar de contar túbulos manualmente en decenas de portaobjetos, se procesa el lote completo con el modelo y se agregan las métricas por grupo experimental, reduciendo el tiempo de análisis y la variabilidad entre observadores.
- Control de calidad de tinciones PAS: comparar la distribución de estadios detectada por el modelo frente a la esperada en tejido sano ayuda a flagar secciones mal teñidas o mal escaneadas antes de entrar en el análisis biológico.
- Análisis de fenotipos de infertilidad en ratones knockout o ratas modificadas: el modelo cuantifica qué estadios del ciclo están sobrerrepresentados o ausentes, lo que orienta la búsqueda del mecanismo molecular afectado.
- Revisión asistida en patología veterinaria: el modelo actúa como segunda lectura sobre secciones de testículo, marcando túbulos con morfología atípica para que el patólogo los revise con prioridad.
- Generación de datasets etiquetados a escala: usar las máscaras e instancias predichas como preanotación para entrenar o validar otros modelos de segmentación histológica, con corrección humana posterior.
- Docencia y formación: visualizar de forma interactiva la segmentación y el estadio asignado a cada túbulo para explicar la organización del ciclo seminífero sobre secciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un ViT-L/16 en precisión FP16 ocupa del orden de 1,2-1,5 GB de pesos, a lo que hay que sumar las activaciones de la cabeza HoVer-Net y la imagen de entrada; con lotes pequeños es razonable esperar un rango de 4-8 GB, pero es una estimación, no un dato publicado.
- GPU recomendadas: no disponibles. Por tamaño del backbone, cabría en GPUs de consumo como RTX 3090 o RTX 4090, y en GPUs de datacenter como A100 o H100 para procesar lotes grandes de portaobjetos.
- Cabe en GPU de consumo: previsiblemente sí, en modelos con 8 GB o más de VRAM, aunque no está confirmado por el autor.
- Opciones de despliegue: la librería declarada es `histoforge`; no se documentan exportaciones a ONNX, TensorRT, TorchScript ni integraciones con servidores de inferencia estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| histoforge/rat-seminiferous-tubule-staging | Segmentación de instancias + clasificación | ViT-L/16 DINOv3 | Túbulos seminíferos de rata, PAS | dinov3 (`other`) | Gated en Hugging Face |
| HoVer-Net (original) | Segmentación de instancias | Encoder-decoder tipo ResNet/Preact-ResNet | Núcleos en histopatología general | Código abierto (revisar términos del repo original) | Público en GitHub |
| Modelos DINOv3 base (`vit_large_patch16_dinov3.lvd1689m`) | Backbone de representación | ViT-L/16 | Features visuales generales | dinov3 | Público en Hugging Face |
| Segmentadores histológicos genéricos (p. ej. CellViT) | Segmentación de núcleos | ViT + decodificador | Núcleos en múltiples tejidos | Variable según versión | Público |

La comparativa es cualitativa: no hay métricas publicadas para este modelo que permitan una comparación numérica con HoVer-Net, CellViT u otros segmentadores histológicos. La principal diferencia frente a esos modelos es la especialización en túbulos seminíferos de rata con tinción PAS y la salida conjunta de instancia y estadio.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo; no es de uso inmediato.
- Licencia `dinov3` etiquetada como `other`: hay que revisar los términos concretos de DINOv3 antes de cualquier uso comercial, y no se declara una licencia propia del modelo más allá de la heredada del backbone.
- Dominio muy estrecho: entrenado para testículo de rata teñido con PAS; no hay garantía de generalización a otras especies, otros tejidos u otras tinciones (HE, inmunohistoquímica).
- Riesgo de alucinación morfológica: como cualquier segmentador, puede producir máscaras plausibles pero incorrectas en secciones con artefactos de tinción, pliegues, desenfoque o mala calidad de escaneo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión (Dice, PQ, F1 por estadio) que permita establecer umbrales de aceptación en producción.
- Sin información sobre sesgos del dataset de entrenamiento: no se documenta la distribución de laboratorios, escáneres, cepas de rata ni condiciones de tinción.
- No es un modelo de lenguaje: no admite prompts textuales, ni tool calling, ni razonamiento multi-paso; la interfaz es exclusivamente de imagen a máscara/etiqueta.
- Dependencia de la librería `histoforge`: el formato de pesos y la inferencia están atados a esa librería, lo que complica el despliegue en stacks estándar.
- Sin datos de latencia ni throughput: no se puede planificar capacidad de cómputo para procesar lotes grandes sin hacer pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/histoforge/rat-seminiferous-tubule-staging
- Backbone DINOv3 ViT-L/16: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Repositorio de referencia de HoVer-Net: https://github.com/vqdang/hover_net
- Documentación de DINOv3 (Meta AI): no disponible en la información proporcionada
- Librería `histoforge`: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
