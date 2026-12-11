# Jingong/MoME

## Resumen

MoME (Momentary Machine unlearning via Modular Experts, según la nomenclatura del paper) es un conjunto de pesos para modelos de re-identificación (ReID) de personas y vehículos, desarrollado por Jingong Chen y colaboradores. No es un modelo de lenguaje: es un backbone ViT-B/16 de visión entrenado para extracción de características y recuperación de imágenes (image retrieval), cuyo objetivo técnico es el *machine unlearning* a nivel de identidad. El problema que resuelve es concreto: cómo eliminar el conocimiento aprendido sobre un conjunto de identidades (una solicitud de borrado de datos) sin destruir la capacidad de recuperación del modelo.

La innovación central es la separación de parámetros en dos grupos: un núcleo (core) que preserva la capacidad de retrieval y unos parámetros parásitos inicializados a cero que concentran el conocimiento del conjunto completo, entrenados bajo aislamiento de gradiente para que el núcleo nunca reciba gradiente del conjunto a olvidar. Un único checkpoint se lee de dos formas: con la rama desactivada satisface la solicitud de borrado; con la rama activada restaura el modelo entrenado con todos los datos.

Es relevante para investigadores en privacidad y cumplimiento normativo (RGPD, derecho al olvido) aplicado a sistemas de vigilancia y recuperación biométrica, así como para quienes estudian ataques de inferencia de pertenencia (membership inference) en modelos de recuperación visual. El repositorio ocupa 3 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Vision Transformer base, patch 16) con receta TransReID, entrada 256 × 128 |
| Parametros totales | no disponible (ViT-B/16, aproximadamente 86 M en el backbone, sin confirmar en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 256 × 128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de un ViT-B/16 inicializado desde el ViT de ImageNet que emplea la receta TransReID, con resolución de entrada 256 × 128, típica en re-identificación. Sobre ese backbone, MoME introduce una separación estructural: los parámetros del núcleo, que sostienen la capacidad de retrieval, y unos parámetros parásitos inicializados a cero que absorben el conocimiento del conjunto completo de datos. El entrenamiento se realiza bajo aislamiento de gradiente, de modo que el núcleo no recibe nunca el gradiente procedente del conjunto a olvidar. El resultado es un único checkpoint con dos modos de lectura controlados mediante `set_parasitic_mode(model, True/False)`.

Los experimentos documentados cubren Market-1501 (personas) y VeRi-776 (vehículos). La solicitud de borrado es a nivel de identidad: con semilla de partición 42 se eliminan la mitad de las identidades, conservando cuatro imágenes por identidad retenida. Los pesos publicados corresponden a una única partición, no a la media de cinco particiones que reportan las tablas del paper. El payload completo de VeRi-776 no se distribuye como fichero: se obtiene entrenando treinta épocas desde `veri/mome_core.pth` y `veri/original.pth` con `scripts/full_fit.py`. No se detalla en la información disponible el volumen de tokens ni la composición exacta de los datasets, más allá de las bases de ReID citadas.

## Capacidades

- Extracción de características visuales para recuperación de imágenes (image retrieval) en dominios de personas y vehículos.
- Re-identificación de personas (Market-1501) y de vehículos (VeRi-776).
- Conmutación entre dos estados de conocimiento: modo core (borrado aplicado) y modo full (conocimiento completo restaurado).
- Soporte de *machine unlearning* a nivel de identidad con preservación de la capacidad de retrieval.
- Evaluación de privacidad frente a ataques de inferencia de pertenencia (membership inference).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Cumplimiento del derecho al olvido en sistemas de videovigilancia: ante una solicitud de supresión de datos de una persona, se activa el modo core para que el modelo deje de reconocerla sin reentrenar desde cero ni degradar el resto del sistema.
- Auditoría de privacidad en pipelines de ReID: el par de checkpoints core/full permite medir cuánta información de una identidad persiste y evaluar la eficacia real del borrado mediante ataques de membership inference.
- Investigación en machine unlearning: sirve como referencia reproducible para comparar técnicas de desaprendizaje en tareas de recuperación, con métricas mAP y R-1 ya publicadas.
- Recuperación de vehículos en sistemas de tráfico: el checkpoint de VeRi-776 permite búsqueda por similitud visual de vehículos en bases de imágenes, con la opción de eliminar identidades concretas por requerimiento legal.
- Gestión de datasets con datos retirados: cuando un proveedor revoca el uso de un subconjunto de identidades, el modo core evita reentrenar el modelo completo y mantiene el rendimiento sobre las identidades retenidas.
- Despliegue de demostraciones de borrado selectivo: la API de conmutación (`set_parasitic_mode`) facilita integrar el modelo en entornos de investigación o pruebas de concepto sobre privacidad en visión por computador.

## Benchmarks y rendimiento

Resultados publicados en la model card para una única partición (semilla 42, mitad de identidades eliminadas):

| Fichero | Dataset | mAP | R-1 |
|---|---|---|---|
| `market/mome_core.pth` (modo core) | Market-1501 | 74,3 | 88,2 |
| `market/mome_full.pth` (payload consolidado) | Market-1501 | 88,7 | 95,2 |
| `market/retrain_s42.pth` (referencia reentrenada) | Market-1501 | 70,5 | 86,9 |
| `market/original.pth` (sin borrado) | Market-1501 | 88,0 | 94,8 |
| `veri/mome_core.pth` (modo core) | VeRi-776 | 42,8 | 69,6 |
| `veri/original.pth` (sin borrado) | VeRi-776 | 82,3 | 97,1 |

El modo core supera a la referencia reentrenada en Market-1501 (74,3 frente a 70,5 de mAP) y el modo full recupera prácticamente el rendimiento del modelo original. No se han publicado en la información disponible resultados comparativos con otros métodos de unlearning más allá de la referencia reentrenada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del backbone ViT-B/16 y la resolución 256 × 128, es un modelo ligero que cabe holgadamente en GPUs de consumo, aunque no se confirma cifra concreta.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en FP32; para entrenamiento y fine-tuning se recomienda A100 o H100 por el coste del aislamiento de gradiente y los datasets de ReID.
- Cabe en GPU de consumo (RTX 3060, 4070, 4090) para inferencia; el repositorio pesa 3 GB por incluir varios checkpoints.
- Opciones de despliegue: PyTorch nativo con los scripts del repositorio (`eval_partition.py`, `scripts/full_fit.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto/entrada | mAP Market-1501 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MoME (core) | ReID con unlearning | ViT-B/16 | 256 × 128 | 74,3 | MIT | Hugging Face |
| MoME (full) | ReID con unlearning | ViT-B/16 | 256 × 128 | 88,7 | MIT | Hugging Face |
| Reentrenado de referencia | ReID tras borrado | ViT-B/16 | 256 × 128 | 70,5 | MIT (script) | Repositorio |
| TransReID (base) | ReID | ViT-B/16 | 256 × 128 | no disponible en la informacion | no disponible | GitHub |

No se dispone en la información proporcionada de comparativas con otros métodos de machine unlearning (por ejemplo, fine-tuning, SISA o scrub) ni con modelos de ReID de referencia como CLIP-ReID u OSNet.

## Limitaciones y advertencias

- Los pesos publicados corresponden a una única partición (semilla 42), no a la media de cinco particiones del paper; los números pueden no ser representativos de todos los escenarios de borrado.
- El payload completo de VeRi-776 no se distribuye como fichero: requiere ejecutar el script de entrenamiento, con el coste computacional asociado.
- El borrado es a nivel de identidad y depende de la definición del conjunto a olvidar; no hay garantía formal de eliminación total de la información, solo empírica.
- Riesgo de que la rama parásita conserve información residual accesible si no se controla correctamente el modo de lectura; el modo full restaura deliberadamente el conocimiento borrado, lo que exige control de acceso en producción.
- Modelo puramente visual: no procesa lenguaje, no tiene capacidades multilingües ni de razonamiento simbólico.
- Los datasets de entrenamiento (Market-1501, VeRi-776) no se redistribuyen y mantienen sus propias licencias, que pueden restringir el uso comercial de los pesos derivados.
- No se documentan sesgos demográficos ni evaluaciones de equidad; en ReID de personas esto es un riesgo relevante para despliegues reales.
- Licencia MIT para el código y los pesos, pero sin garantías de idoneidad para uso en vigilancia; verificar el cumplimiento normativo local antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jingong/MoME
- Paper: https://arxiv.org/abs/2610.36858
- Código: https://github.com/Jingong-Chen/MoME
