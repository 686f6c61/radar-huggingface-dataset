# finetunes/resnet18_scratch-seed_9-pets

## Resumen
`resnet18_scratch-seed_9-pets` es un clasificador de imágenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicialización aleatoria) sobre el conjunto de datos Oxford-IIIT Pet (37 clases de razas de mascotas). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) idénticas en arquitectura, datos e hiperparámetros y distintas únicamente en la semilla de entrenamiento, con el objetivo declarado de estudiar la multiplicidad predictiva.

El modelo tiene 11.205.093 parámetros y procesa entradas de 128×128 píxeles. Se distribuye en formato safetensors y es compatible con la librería `transformers` mediante el pipeline `image-classification`, con licencia Apache 2.0. Su relevancia es fundamentalmente metodológica: sirve como pieza de un estudio reproducible sobre variabilidad entre semillas, no como modelo de producción para clasificación de razas de mascotas.

Alcanza un 63,21 % de accuracy y un 63,08 % de macro F1 en el split de test, sin selección de modelo (se publica el checkpoint de la última época). Es un artículo de investigación reproducible que documenta versiones exactas de dependencias, hardware y código de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red convolucional residual, config de `microsoft/resnet-18`) |
| Parametros totales | 11.205.093 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 128×128 píxeles) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de imagen; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento
La arquitectura es ResNet-18, una red convolucional con conexiones residuales, instanciada a partir de la configuración de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) pero sin pesos preentrenados: la inicialización es aleatoria. La clasificación se realiza sobre las 37 clases de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando con el split `train` y evaluando con `test`.

El procedimiento de entrenamiento usa entradas de 128 píxeles. Como aumento de datos aplica `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal en entrenamiento, y redimensionado a 146 píxeles con recorte central en evaluación. Se entrenaron 60 épocas con tamaño de lote 64, optimizador AdamW con tasa de aprendizaje 0,001, `weight_decay` de 0,05 (excluido en sesgos y capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El entrenamiento duró 2,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de entrenamiento de esta ejecución es 9, y el repositorio incluye el código, la configuración y el `uv.lock` en la carpeta `training/`. Se activaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y pila de software.

## Capacidades
- Clasificación de imágenes en 37 clases de razas de mascotas (conjunto Oxford-IIIT Pet).
- Inferencia mediante el pipeline `image-classification` de `transformers`, sobre entradas de 128×128 píxeles.
- Exportación de artefactos auxiliares de evaluación: `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` (float16, entrada de la última capa lineal para esos mismos ejemplos), útiles para análisis de representaciones y multiplicidad predictiva.
- Reproducibilidad determinista documentada (semilla de entrenamiento 9, commits de arquitectura y dataset, versiones de dependencias y hardware).
- No dispone de soporte de tool calling, agentes, razonamiento multietapa, capacidades multilingües (no procesa texto), visión-generación, audio ni modo de razonamiento.

## Casos de uso
- Estudio de multiplicidad predictiva: la serie de 20 semillas permite medir cuánto varían las predicciones de una misma arquitectura con datos e hiperparámetros fijos; este checkpoint (semilla 9) se compara con los demás usando `eval_logits.npy` y `eval_embeddings.npy`.
- Análisis de desacuerdo en clasificación de razas de mascotas: comparando los logits de este modelo con los de otras semillas se identifican ejemplos de test donde las predicciones divergen, datos de partida para estimar incertidumbre epistémica.
- Línea base reproducible en experimentos académicos: el config, código y lockfile permiten reproducir exactamente la ejecución en el mismo hardware (RTX 5070 Ti, CUDA 13.2) y pila de software documentada.
- Extracción de características de bajo nivel: `eval_embeddings.npy` (salida de la penúltima capa, float16) sirve para entrenar clasificadores lineales o para estudios de separabilidad de clases sobre el conjunto de mascotas.
- Pruebas de sensibilidad a la semilla en pipelines de entrenamiento: al entrenar en 2,4 minutos, este modelo sirve para validar infraestructura de entrenamiento determinista antes de escalar a modelos mayores.
- Docencia y demostración de pipelines de `transformers`: el ejemplo de uso con `pipeline("image-classification", model=...)` y un repositorio con peso reducido (~44 MB en safetensors para 11,2 M parámetros) permiten mostrar inferencia de visión en entornos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test, timm/oxford-iiit-pet) | 0,6321 |
| Macro F1 (test, timm/oxford-iiit-pet) | 0,6308 |

Datos declarados por el autor en el model-index, sin verificación independiente (`verified: false`). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra del autor; con 11,2 M parámetros en float32 (~45 MB de pesos) la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: no aplica para inferencia (modelo muy pequeño); para entrenamiento se documenta una NVIDIA GeForce RTX 5070 Ti con 2,4 minutos por ejecución completa de 60 épocas.
- Cabe en GPU de consumo: sí; cualquier GPU comercial actual, incluida RTX 4090, RTX 3060 o GTX 1650, es sobrada; incluso puede ejecutarse en CPU con latencias mayores.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; el formato safetensors permite su carga directa; no se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Accuracy en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resnet18_scratch-seed_9-pets` (este) | 11,2 M | 128×128 px | 0,6321 (autor) | Apache 2.0 | Hugging Face, pipeline transformers |
| `microsoft/resnet-18` (referencia de arquitectura, pesos preentrenados) | 11,69 M (según arquitectura estándar) | 224×224 px típico | No disponible | No disponible en la información | Hugging Face |
| Otras semillas de la serie `finetunes` (semillas 0-19, `*-pets`) | 11,2 M | 128×128 px | No disponible en la información | Apache 2.0 | Hugging Face |
| Alternativas externas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación se limita a la arquitectura base y a las semillas de la misma serie, ya que no se han proporcionado datos de modelos externos comparables.

## Limitaciones y advertencias
- Sesgos: entrenado únicamente sobre Oxford-IIIT Pet (37 razas de mascotas); no es apto para clasificar imágenes de otras categorías ni razas fuera del conjunto, y sus sesgos de dominio no están documentados.
- Riesgo de alucinación: como clasificador de vision, produce siempre una de 37 etiquetas, aunque la probabilidad asociada puede ser baja; no se documenta calibración ni umbrales de confianza.
- Limitaciones de contexto o idioma: no procesa texto ni tiene capacidades multilingües; la entrada de imagen está fijada a 128×128 con preprocesado específico (redimensionado a 146 y recorte central), por lo que usar otro preprocesado degrada el rendimiento.
- Restricciones de licencia: Apache 2.0, permisivo para uso comercial con las condiciones habituales de atribución y distribución de avisos.
- Caveats de producción: la accuracy (63,21 %) y el F1 (63,08 %) son bajos para una tarea de clasificación de razas, y el checkpoint corresponde a la última época sin selección de modelo. Es un artefacto de investigación sobre multiplicidad predictiva, no un modelo afinado para máximo rendimiento. La exactitud bit a bit solo está garantizada en la misma GPU y pila de software documentadas (RTX 5070 Ti, CUDA 13.2, torch 2.16.0, Python 3.13.18). No hay verificación independiente de las métricas declaradas ni documentación de cuantizaciones.
- Reproducibilidad: depende de las versiones exactas fijadas en `uv.lock` y del hardware; otros entornos pueden producir resultados numéricamente distintos aunque estadísticamente equivalentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_9-pets
- Arquitectura base (configuración): https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento y configuración: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/resnet18_scratch-seed_9-pets/tree/main/training)
- Artefactos de evaluación: `eval_logits.npy` y `eval_embeddings.npy` (float16) en el repositorio del modelo
- Paper, blog o demo adicionales: no disponibles
