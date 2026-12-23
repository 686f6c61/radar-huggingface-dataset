# frhag/spyrocloud

## Resumen

Spyrocloud es un modelo de estimación de pose de objetos en 3D desarrollado por frhag (fhagelskjaer), orientado a la predicción de distribuciones de pose mediante histogramas sobre nubes de puntos. Se publica como un repositorio de 0,3 GB en Hugging Face, con etiquetas que indican su naturaleza: objeto, pose, distribución, histograma, point cloud y 3D, y está entrenado o evaluado sobre el conjunto de datos bop-benchmark/itodd.

El modelo parte de un backbone PointBERT preentrenado (ULIP-2-PointBERT-8k-xyz-pc-slip_vit_b-objaverse-pretrained) y propone una representación de la incertidumbre en la estimación de pose mediante histogramas, lo que lo diferencia de los enfoques que devuelven una única pose determinista. Es relevante porque la estimación de pose con incertidumbre calibrada es clave en robótica, manipulación y realidad aumentada, donde una pose puntual sin medida de confianza puede llevar a fallos de agarre o de alineación.

La información disponible es escasa: no se especifican parámetros, licencia ni idiomas, y el repositorio no incluye pipeline declarado. La ficha se completa con los datos presentes en la model card y los enlaces asociados, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone PointBERT (ULIP-2-PointBERT-8k-xyz-pc-slip_vit_b-objaverse-pretrained) con cabeza de predicción de distribución de pose mediante histogramas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de nube de puntos, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo 3D, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo ocupa 0,3 GB; la model card referencia un checkpoint .pt de ULIP-2 como base) |

## Arquitectura y entrenamiento

Spyrocloud se construye sobre un backbone PointBERT preentrenado con el pipeline ULIP-2 (PointBERT-8k-xyz-pc-slip_vit_b-objaverse), un modelo de representación de nubes de puntos entrenado sobre Objaverse. Sobre esa representación, el modelo añade una cabeza que modela la distribución de pose como un histograma, en lugar de regresar una pose única. Esta formulación permite capturar la multimodalidad y la incertidumbre de la pose estimada, algo especialmente útil cuando la nube de puntos es parcial, ruidosa o ambigua.

El conjunto de datos asociado es bop-benchmark/itodd (BOP Benchmark, tarea ITODD), un benchmark estándar de estimación de pose de objetos en 6D. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de ajuste fino supervisado o refuerzo. Tampoco se han publicado detalles sobre innovaciones adicionales como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Estimación de pose de objetos en 3D a partir de nubes de puntos.
- Predicción de distribuciones de pose mediante histogramas, con medida de incertidumbre asociada.
- Representación de nubes de puntos 3D mediante el backbone PointBERT preentrenado con ULIP-2.
- Evaluación sobre el benchmark BOP (tarea ITODD).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso, por ser un modelo de visión 3D y no un modelo de lenguaje.
- No se ha documentado capacidad multilingüe ni modo de razonamiento (thinking mode).
- No se han documentado capacidades de visión 2D, audio o generación de texto.

## Casos de uso

- Robótica de manipulación: el modelo estima la pose de objetos en escenas de almacén o laboratorio y devuelve una distribución en lugar de una pose única, lo que permite al planificador de agarre ponderar la incertidumbre y evitar agarres fallidos cuando la nube de puntos es parcial.
- Realidad aumentada: al superponer objetos virtuales sobre escenas reales, la distribución de pose permite renderizar con una medida de confianza y activar correcciones o avisos cuando la incertidumbre supera un umbral.
- Control de calidad industrial: en líneas de montaje, la estimación de pose con histograma permite detectar piezas mal orientadas o mal colocadas comparando la distribución predicha con la pose esperada.
- Automatización de picking en logística: el modelo se integraría en un pipeline de percepción que recibe nubes de puntos de cámaras de profundidad y devuelve poses candidatas para el brazo robótico, con la incertidumbre como criterio de selección.
- Benchmarking de percepción 3D: el modelo sirve como referencia reproducible sobre BOP ITODD para comparar métodos de estimación de pose con incertidumbre frente a enfoques deterministas.
- Investigación en aprendizaje de representaciones 3D: al partir de un backbone ULIP-2/PointBERT, el modelo puede reutilizarse como punto de partida para experimentos de estimación de pose con histogramas en otros conjuntos de BOP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,3 GB, lo que sugiere que el checkpoint cabe holgadamente en GPUs de consumo, pero no se ha publicado el desglose de memoria.
- GPU recomendadas: no disponible. Por el tamaño del repo, es plausible que funcione en GPUs de gama media (RTX 3060 o superior), pero no hay datos confirmados.
- ¿Cabe en consumer GPU?: no confirmado; el tamaño del repositorio (0,3 GB) es compatible con GPUs de consumo, pero no se especifica.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el código asociado está en el repositorio de GitHub del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas. La model card no incluye métricas propias ni de modelos de referencia, y no se han encontrado en la información proporcionada comparaciones con otros métodos de estimación de pose con incertidumbre (por ejemplo, enfoques basados en PointNet, PointTransformer o métodos de BOP). Cualquier comparación sería especulativa y no se incluye.

## Limitaciones y advertencias

- No se ha publicado la licencia, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse con el autor antes de cualquier despliegue en producción.
- No se especifican sesgos conocidos; al ser un modelo 3D entrenado sobre BOP ITODD, su rendimiento puede degradarse fuera de la distribución de objetos y sensores de ese benchmark.
- Riesgo de alucinación en el sentido de poses plausibles pero incorrectas: la salida es una distribución, y sin una calibración documentada no se garantiza que la incertidumbre refleje errores reales.
- Limitaciones de contexto o idioma: no aplican en el sentido lingüístico, pero el modelo está restringido a nubes de puntos y a la tarea de estimación de pose; no procesa texto ni imágenes 2D.
- No hay información sobre el número de parámetros ni sobre requisitos de hardware, lo que dificulta planificar el despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación (2026-12-22) y el arXiv asociado (2612.21799) deben verificarse, ya que el identificador no sigue el formato habitual de arXiv.

## Enlaces

- Hugging Face: https://huggingface.co/frhag/spyrocloud
- Código: https://github.com/fhagelskjaer/spyrocloud
- Paper: https://arxiv.org/abs/2612.21799
- Documentación: https://posehistogram.github.io/
- Modelo base (ULIP-2-PointBERT): https://huggingface.co/datasets/SFXX/ulip/blob/main/ULIP-2/pretrained_models/ULIP-2-PointBERT-8k-xyz-pc-slip_vit_b-objaverse-pretrained.pt
- Dataset: bop-benchmark/itodd (referenciado en la model card; no se proporciona URL directa)
