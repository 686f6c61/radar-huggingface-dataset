# LibreYOLO/LibreDDRNets-imagenet

## Resumen

LibreDDRNets-imagenet es un espejo del checkpoint oficial DDRNet-23-slim entrenado sobre ImageNet-1K, publicado por el proyecto LibreYOLO para su uso como backbone en tareas de segmentación semántica. No se trata de un modelo nuevo: el archivo `DDRNet23s_imagenet.pth` se reproduce byte a byte desde el repositorio original de ydbongHIT/DDRNet (commit de0db317), con SHA-256 `f6d03fa29b80e2e648f89a7639eb0c6d6c088e8f70f2cba1b2872b314a5c54b6`, y se verifica en cada descarga desde el código de LibreYOLO.

DDRNet (Deep Dual-resolution Network) es una arquitectura de CNN diseñada para segmentación semántica en tiempo real, con dos ramas de resolución (alta y baja) que intercambian información mediante módulos DAPPM y fusiones bilaterales. Esta variante "slim" (DDRNet-23-slim) se entrena primero como clasificador en ImageNet-1K y después se usa como inicialización para el entrenamiento de segmentación, siguiendo la receta del paper original.

Su relevancia es práctica: permite a los usuarios de LibreYOLO obtener el backbone preentrenado con verificación de integridad criptográfica, evitando depender de enlaces de Google Drive del repositorio original. Al cargar el modelo, LibreYOLO conserva únicamente los tensores compartidos con la red de segmentación y deja DAPPM y las cabeceras de segmentación con inicialización aleatoria, tal como hace el flujo upstream. La licencia es MIT según la interpretación declarada por LibreYOLO, aunque los pesos se entrenaron con ImageNet-1K, cuyos términos son de uso no comercial para investigación y educación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDRNet-23-slim (CNN con dos ramas de resolución y módulos DAPPM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT (interpretación declarada por LibreYOLO; ver aviso) |
| Formato de pesos | `.pth` (PyTorch, checkpoint de clasificación) |

## Arquitectura y entrenamiento

DDRNet es una red neuronal convolucional con dos ramas paralelas de distinta resolución espacial que se comunican mediante fusiones bilaterales y el módulo DAPPM (Deep Aggregation Pyramid Pooling Module) en la rama de baja resolución. La variante slim reduce el número de canales y bloques respecto a la versión completa, orientándose a inferencia en tiempo real. El modelo aquí publicado es el checkpoint de clasificación de ImageNet-1K, es decir, la red con una cabecera de clasificación, no la red de segmentación final.

El entrenamiento se realizó sobre ImageNet-1K (1.000 clases) siguiendo la receta del repositorio original de DDRNet. El autor reporta un top-1 error del 29,8 %. No se dispone de información sobre número de tokens, composición exacta del dataset más allá de ImageNet-1K, ni sobre etapas de RLHF o DPO (no aplicables a un clasificador de imágenes). La innovación técnica relevante es el diseño dual-resolution con intercambio de información entre ramas, que permite mantener resolución alta con coste computacional contenido.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K.
- Extracción de características como backbone para segmentación semántica (uso previsto por LibreYOLO).
- Inicialización de entrenamiento de segmentación: conserva los tensores compartidos y deja DAPPM y cabeceras de segmentación con inicialización aleatoria.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (modelo de visión).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Segmentación semántica urbana: se usa como backbone preentrenado para inicializar `LibreDDRNet` y entrenar sobre Cityscapes, aprovechando las características de ImageNet para converger más rápido en escenas urbanas.
- Segmentación en tiempo real en dispositivos con recursos limitados: la variante slim está pensada para inferencia de baja latencia, adecuada para sistemas embebidos o GPUs de gama media.
- Clasificación de imágenes de propósito general: el checkpoint puede usarse directamente como clasificador de 1.000 clases para prototipos y evaluaciones rápidas.
- Investigación en arquitecturas de segmentación: sirve como punto de partida reproducible y verificado por SHA-256 para comparar recetas de entrenamiento.
- Pipelines de visión en producción con requisitos de integridad: la verificación criptográfica del checkpoint en cada descarga encaja en entornos con controles de cadena de suministro.
- Docencia y experimentación: permite reproducir el flujo upstream (clasificación en ImageNet y posterior fine-tuning de segmentación) sin depender de enlaces externos de Google Drive.
- Extracción de features para tareas downstream: las representaciones intermedias pueden alimentar detectores o clasificadores secundarios.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 error | 29,8 % | Reportado upstream para DDRNet-23-slim |

No se han publicado en la información disponible resultados adicionales (mIoU en Cityscapes, latencia, throughput) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser una CNN slim de clasificación, se espera un consumo moderado, pero no se confirma con datos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el diseño slim de DDRNet es plausible, pero no hay datos que lo verifiquen.
- Opciones de despliegue: la librería `libreyolo` (carga y entrenamiento); el checkpoint es un `.pth` de PyTorch, por lo que puede cargarse con PyTorch estándar si se conoce la definición de la red.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 error ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LibreDDRNets-imagenet (DDRNet-23-slim) | CNN dual-resolution | no disponible | no aplica | 29,8 % | MIT (interpretación) | Hugging Face (LibreYOLO) |
| DDRNet-23-slim original | CNN dual-resolution | no disponible | no aplica | 29,8 % | MIT (repo upstream) | GitHub y Google Drive (ydhongHIT) |
| Otras alternativas (p. ej. ResNet-18, MobileNetV2) | CNN | no disponible en esta ficha | no aplica | no disponible | varía | varía |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de clasificación, no un modelo de segmentación final: DAPPM y las cabeceras de segmentación se inicializan aleatoriamente al cargarlo.
- La licencia MIT se aplica sobre una base implícita según la interpretación declarada por LibreYOLO; el publicador original no confirma términos separados para los pesos.
- Los pesos se entrenaron con ImageNet-1K, cuyos términos de acceso son de uso no comercial para investigación y educación; esto puede restringir el uso comercial del modelo derivado.
- No hay información sobre sesgos del dataset más allá de los inherentes a ImageNet-1K.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero sí existe riesgo de errores de clasificación en clases poco representadas.
- Sin soporte multilingüe ni de contexto textual.
- No se han publicado benchmarks de segmentación ni métricas de latencia para este espejo concreto.
- El tamaño del repositorio aparece como 0.0 GB en la información de Hugging Face, lo que podría indicar un problema de empaquetado o de metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreDDRNets-imagenet
- Repositorio upstream DDRNet: https://github.com/ydhongHIT/DDRNet
- Checkpoint original (Google Drive): https://drive.google.com/file/d/1mg5tMX7TJ9ZVcAiGSB4PEihPtrJyalB4
- Commit upstream referenciado: de0db317c5af4b0946231f475cf74ca4f51b8ac2
