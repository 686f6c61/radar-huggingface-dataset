# Lucasgitguy-co/forma3d-tiny-2

## Resumen

Forma3D Tiny 2 es un modelo de investigación de imagen a 3D desarrollado por Lucasgitguy-co, concebido como un ajuste fino (finetune) de Forma3D Tiny. Con tan solo 306.321 parámetros, es un prototipo de investigación orientado a la reconstrucción de nubes de Gaussianas 3D (gaussian splatting) a partir de renders ortográficos de objetos centrados sobre fondo negro. El modelo emplea una rejilla de 16 al cubo con anchura 64 y no incorpora condicionamiento por texto ni decodificador de malla nuevo.

La relevancia de este modelo es fundamentalmente metodológica: documenta un flujo de entrenamiento con supervisión mediante malla proxy (mesh-proxy-supervision) y publica métricas de validación reproducibles. El checkpoint seleccionado corresponde al paso 7800 de 8000 pasos completados, y la evaluación se realizó sobre datos proxy retenidos, con una mejora del error de test medio de 0,616513 a 0,570490 y del IoU de ocupación de vistas de 0,286327 a 0,327870.

Se trata de un modelo de escala experimental, no de un sistema de reconstrucción 3D de propósito general. Su utilidad principal reside en servir como base reproducible para investigación en representaciones gaussianas y en la validación de pipelines de supervisión geométrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de imagen a Gaussianas 3D; rejilla de 16 al cubo, anchura 64 (no se especifica el tipo exacto de capas) |
| Parametros totales | 306.321 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen a 3D, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | model.pt (PyTorch); salida en Gaussian PLY |

## Arquitectura y entrenamiento

Forma3D Tiny 2 es un finetune de Lucasgitguy-co/forma3d-tiny (revisión e80b8d895cc2e405894473abe4ce40b3472eaca7), con el optimizador reiniciado desde cero. La arquitectura se mantiene idéntica a la del modelo base: rejilla de 16 al cubo con anchura 64, sin condicionamiento por prompt de texto ni decodificador de malla adicional. La entrada son renders ortográficos de nubes de Gaussianas proxy derivadas de mallas, centradas y sobre fondo negro; el objetivo son muestras de superficie isotrópicas comprimidas a una Gaussiana por celda de rejilla ocupada.

El entrenamiento se realizó sin profesor 3D preentrenado y sin renderizado diferenciable, y no se reclama entrenamiento con fotografías naturales. Se excluyeron los identificadores de assets, los grupos de origen conocidos y los hashes de malla exactos de los 96 assets conocidos de la versión 1, aunque pueden persistir duplicados cercanos. El split de test del 15 por ciento por grupos de objetos no interviene en la selección del checkpoint; el 20 por ciento de los grupos de desarrollo aporta validación. Los conjuntos de datos empleados son allenai/objaverse (CC0) y scenario-labs/3d-collection (CC BY Scenario), con sus propios registros de atribución y licencia.

## Capacidades

- Generación de nubes de Gaussianas 3D en formato Gaussian PLY a partir de una imagen de entrada.
- Reconstrucción de ocupación de vistas mediante predicción de Gaussianas por celda de rejilla.
- Procesamiento de renders ortográficos de objetos centrados sobre fondo negro.
- Supervisión mediante malla proxy (mesh-proxy-supervision) para el entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa texto).
- Sin modo thinking, visión natural, audio ni condicionamiento por prompt.

## Casos de uso

- Investigación en gaussian splatting: el modelo sirve como referencia reproducible para estudiar la compresión de muestras de superficie a una Gaussiana por celda de rejilla, con métricas de validación publicadas en evaluation.json.
- Validación de pipelines de supervisión geométrica: permite comparar el efecto de la supervisión mediante malla proxy frente a otras estrategias, dado que no se empleó profesor 3D ni renderizado diferenciable.
- Prototipado de reconstrucción de objetos centrados: útil para generar representaciones gaussianas aproximadas de objetos aislados renderizados ortográficamente, como paso previo a sistemas de mayor escala.
- Benchmark de referencia para modelos de imagen a 3D de tamaño reducido: sus 306.321 parámetros y sus métricas de IoU de ocupación (0,327870) permiten establecer una línea base en experimentos académicos.
- Docencia y experimentación: el flujo de instalación con Python 3.11 y `uv pip install ".[data]"`, junto con los comandos `image3d generate` y `image3d preview`, facilita su uso en entornos de aprendizaje con dispositivos MPS.
- Estudio de exclusión de datos y fuga de información: el modelo documenta explícitamente la exclusión de assets conocidos y la posible persistencia de duplicados cercanos, lo que lo convierte en un caso de estudio sobre auditoría de datasets (data-audit.json, preparation.json).

## Benchmarks y rendimiento

Evaluación sobre datos proxy retenidos nuevos, con 36 grupos de test y 156 vistas. Ambos checkpoints se evaluaron sobre los mismos datos.

| Metrica | Forma3D Tiny (inicio) | Forma3D Tiny 2 (seleccionado) |
|---|---:|---:|
| Perdida media de test | 0,616513 | 0,570490 |
| IoU medio de ocupacion de vistas (umbral 0,5) | 0,286327 | 0,327870 |

Las métricas son promediadas por vista sobre renders proxy y no establecen fotorrealismo, calidad de imágenes de vistas noveles, calidad de malla, fidelidad de texturas, jugabilidad ni reconstrucción 3D de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 306.321 parámetros el modelo es extremadamente pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el ejemplo de uso emplea el dispositivo MPS (Apple Silicon).
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: ejecución directa con el paquete `image3d` (Python 3.11, `uv pip install ".[data]"`), con comandos `image3d generate` y `image3d preview`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El único punto de comparación documentado es su modelo base, Forma3D Tiny:

| Modelo | Parametros | Perdida media de test | IoU de ocupacion (0,5) | Licencia |
|---|---:|---:|---:|---|
| Forma3D Tiny | no disponible | 0,616513 | 0,286327 | Apache 2.0 |
| Forma3D Tiny 2 | 306.321 | 0,570490 | 0,327870 | Apache 2.0 |

## Limitaciones y advertencias

- Modelo de investigación (research-prototype) con 306.321 parámetros; no es un sistema de reconstrucción 3D de propósito general.
- Las métricas no establecen fotorrealismo, calidad de vistas noveles, calidad de malla, fidelidad de texturas ni jugabilidad.
- Entrenado exclusivamente con renders ortográficos de objetos centrados sobre fondo negro; las entradas deben coincidir con ese formato.
- Sin condicionamiento por prompt de texto ni decodificador de malla; la salida es únicamente Gaussian PLY.
- No se empleó profesor 3D preentrenado ni renderizado diferenciable, lo que limita la fidelidad geométrica alcanzable.
- Pueden persistir duplicados cercanos en los datos pese a la exclusión de assets conocidos.
- Riesgo de sesgos derivado de la composición de los datasets Objaverse y Scenario; no se documentan análisis de sesgo.
- Riesgo de alucinación geométrica no evaluado; las métricas se limitan a pérdida proxy e IoU de ocupación de vistas.
- Uso comercial permitido bajo Apache 2.0, con obligación de conservar NOTICE, THIRD_PARTY.md y ATTRIBUTIONS.json; los assets CC BY Scenario y CC0 Objaverse mantienen sus propios registros de atribución y licencia en DATASETS.md.
- El repositorio tiene un tamaño de 0,0 GB, por lo que la disponibilidad efectiva de los pesos debe verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-2
- Modelo base: https://huggingface.co/Lucasgitguy-co/forma3d-tiny
- Colección de modelos 3D: https://huggingface.co/collections/Lucasgitguy-co/3d-models-6aec32e4523500e7a7a8cabd
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Dataset allenai/objaverse: https://huggingface.co/datasets/allenai/objaverse
- Dataset scenario-labs/3d-collection: https://huggingface.co/datasets/scenario-labs/3d-collection
- Informe técnico (paper.md): docs/paper.md (ruta relativa dentro del repositorio)
- PDF del informe: docs/paper.pdf (ruta relativa dentro del repositorio)
- BibTeX: docs/citation.bib (ruta relativa dentro del repositorio)
- Índice de modelos: docs/MODEL_INDEX.md (ruta relativa dentro del repositorio)
