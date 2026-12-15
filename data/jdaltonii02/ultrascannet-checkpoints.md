# jdaltonII02/ultrascannet-checkpoints

## Resumen

UltraScanNet / MobileFCMViTv3 es un conjunto de checkpoints de investigación para clasificación de imágenes de ecografía mamaria, publicados por el usuario jdaltonII02 en Hugging Face. El repositorio agrupa todos los pesos entrenados bajo los protocolos pre-registrados v1 a v4 del proyecto, desarrollado en colaboración con la Universidad Carnegie Mellon (rama `dalton` del repositorio oficial en GitHub). El objetivo del proyecto es evaluar la utilidad de un módulo de agrupamiento difuso (FCM) y de diversas estrategias de generalización en un clasificador basado en Vision Transformer.

El repositorio tiene un carácter marcadamente metodológico y de ciencia reproducible: los hallazgos documentados son en gran parte negativos (el módulo FCM no aporta beneficio detectable, las mitigaciones de contexto y destilación en v4 no mejoran el rendimiento). Los modelos alcanzan AUC de 72-76 en hospitales no vistos (validación leave-one-site-out) y 83 en dos sitios externos nuevos. El tamaño total del repositorio es de 36,6 GB, con 218 ejecuciones repartidas entre los cuatro protocolos.

Se trata de artefactos de investigación, no de modelos clínicos. No se proporcionan parámetros, longitud de contexto ni idiomas porque no son magnitudes aplicables a un clasificador de imágenes de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con módulo FCM (MobileFCMViTv3); detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | other (sujeta a los términos de los datasets de entrenamiento) |
| Formato de pesos | `.pth.tar` (diccionario `torch.save`) |
| Tarea | Clasificación de imágenes de ecografía mamaria |
| Entrada | Imágenes de ecografía de mama |
| Salida | Clasificación binaria/multiclase (no especificado) |
| Librería | PyTorch |
| Tamaño del repositorio | 36,6 GB |
| Número de ejecuciones | 218 (v1: 50, v2: 45, v3: 48, v4: 75) |

## Arquitectura y entrenamiento

La arquitectura base es MobileFCMViTv3, una variante de Vision Transformer que incorpora un módulo de clustering difuso (FCM, Fuzzy C-Means). El proyecto evalúa experimentalmente si este módulo aporta beneficio, y los resultados publicados indican que no: los centros de cluster aprendidos colapsan y la compuerta los ignora en los protocolos v1, v2 (con inicialización corregida) y v3 (con máscara guiada).

Los datos de entrenamiento provienen de cuatro conjuntos públicos de ecografía mamaria: BUSI (Kaggle), BUS-UCLM (Mendeley), BUS-BRA (Zenodo, CC BY 4.0) y BrEaST (TCIA, CC BY 4.0), según el protocolo. BUS-CoT (BUDIAT, TUHD) se usó únicamente para evaluación en v4. Los protocolos incluyen validación cruzada, leave-one-site-out (v3) y evaluación en sitios externos nuevos (v4). No se documenta el número de tokens ni el uso de RLHF o DPO, ya que no aplica a este tipo de modelo. En v4 se probaron dos mitigaciones: supresión de contexto con el mapa de lesión del propio modelo (resultado perjudicial, Δ AUC −8,6) y destilación desde un profesor ConvNeXt-Base (sin beneficio detectable, Δ AUC −1,2).

## Capacidades

- Clasificación de imágenes de ecografía mamaria.
- Evaluación de generalización cross-site (leave-one-site-out y sitios externos).
- Análisis de sesgo por contexto fuera de la lesión (auditoría strategy-2).
- Reproducibilidad completa de protocolos pre-registrados con manifiestos y sumas SHA256.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de visión general más allá de la clasificación.

## Casos de uso

- Reproducción de experimentos académicos: el repositorio permite reproducir íntegramente los protocolos v1-v4 siguiendo `REPRODUCE.md` del repositorio de GitHub, con los manifiestos y sumas de verificación incluidos.
- Auditoría de resultados negativos: investigadores que estudien el impacto de módulos FCM en Vision Transformers pueden comparar sus resultados con estos checkpoints como línea base documentada.
- Análisis de generalización cross-hospital: los checkpoints de v3 (LOSO) permiten estudiar cómo se degrada el rendimiento al cambiar de sitio clínico, con AUC de referencia de 72-76.
- Estudio de sesgos de contexto: la auditoría strategy-2 incluida permite analizar en qué medida el modelo depende de información fuera de la lesión, útil para investigar atajos en modelos médicos.
- Validación de técnicas de destilación: los checkpoints de v4 con profesor ConvNeXt-Base sirven como referencia para comparar estrategias de destilación en clasificación médica.
- Docencia y formación en metodología reproducible: el conjunto de 218 ejecuciones con configuraciones completas (`cfg`) y logs es material didáctico para enseñar protocolos pre-registrados y análisis de resultados negativos.
- Benchmark de pipelines de evaluación: los archivos `best.txt`, predicciones por ejecución y logs permiten validar pipelines propios de evaluación contra resultados publicados.

## Benchmarks y rendimiento

| Protocolo | Métrica | Resultado |
|---|---|---|
| v3 (leave-one-site-out) | AUC en hospitales no vistos | 72-76 |
| v4 (dos sitios externos nuevos) | AUC | 83 |
| v4 (supresión de contexto) | Δ AUC | −8,6 [−13,3, −3,9] |
| v4 (destilación ConvNeXt-Base) | Δ AUC | −1,2 [−4,0, +0,9] |
| v1-v3 (módulo FCM) | Beneficio | no detectable |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño exacto de MobileFCMViTv3, no especificado).
- GPU recomendadas: no disponible; al ser un Vision Transformer, se espera que quepa en GPUs consumer de gama media-alta, pero no se documenta.
- Compatibilidad con GPU consumer: probablemente sí (arquitectura tipo ViT), pero no confirmado en la información disponible.
- Opciones de despliegue: carga directa con `torch.load(path, map_location='cpu', weights_only=False)` y código del repositorio (`protocol/v3/train_v3.py`, `protocol/v4/train_v4.py`, `mobilefcmvitv3/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UltraScanNet / MobileFCMViTv3 | ViT + FCM para ecografía mamaria | no disponible | no aplica | AUC 72-83 | other | Hugging Face |
| ConvNeXt-Base (profesor en v4) | CNN para clasificación de imágenes | no disponible en la ficha | no aplica | usado como profesor en destilación | no disponible | no disponible |
| Otros clasificadores de ecografía mamaria | CNN/ViT | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas de la misma categoría. El único modelo comparable mencionado en la documentación es ConvNeXt-Base, empleado como profesor de destilación en v4, sin resultados numéricos propios publicados en la información disponible.

## Limitaciones y advertencias

- No son modelos clínicos: la model card advierte explícitamente que son artefactos de investigación y no deben usarse en práctica clínica.
- Licencia restrictiva: no se concede licencia más allá de los términos de los datasets de entrenamiento (BUSI, BUS-UCLM, BUS-BRA, BrEaST); es necesario revisar cada uno antes de cualquier reutilización.
- Riesgo de sobreajuste al sitio: los modelos dependen parcialmente de contexto específico del sitio fuera de la lesión (auditoría strategy-2), lo que limita su generalización.
- Rendimiento moderado en generalización: AUC de 72-76 en hospitales no vistos, insuficiente para aplicaciones clínicas.
- Módulo FCM sin beneficio demostrado: los centros de cluster colapsan y la compuerta los ignora.
- Mitigaciones v4 contraproducentes o neutras: la supresión de contexto empeora el AUC (−8,6) y la destilación no aporta mejora detectable.
- Carga insegura: los checkpoints requieren `weights_only=False`, que puede ejecutar código arbitrario; solo deben cargarse archivos de confianza.
- Sin soporte multilingüe ni de texto: es un clasificador de imágenes, no un modelo de lenguaje.
- Sin datos de parámetros, VRAM ni latencia: dificulta planificar el despliegue.
- Repositorio de gran tamaño (36,6 GB): requiere espacio de almacenamiento considerable para su descarga completa.

## Enlaces

- Hugging Face: https://huggingface.co/jdaltonII02/ultrascannet-checkpoints
- Repositorio GitHub oficial (rama `dalton`): https://github.com/DeepCoaches-CMU/MobileFcmViTv3_Official
- Dataset BUSI (Kaggle): no disponible como enlace directo en la información proporcionada
- Dataset BUS-UCLM (Mendeley): https://data.mendeley.com/datasets/7fvgj4jsp7
- Dataset BUS-BRA (Zenodo): https://doi.org/10.5281/zenodo.8231412
- Dataset BrEaST (TCIA): no disponible como enlace directo en la información proporcionada
- Dataset BUS-CoT (BUDIAT, TUHD): no disponible como enlace directo en la información proporcionada
