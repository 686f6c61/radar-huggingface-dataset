# Lucasgitguy-co/forma3d-tiny-3

## Resumen

Forma3D Tiny 3 es un prototipo de investigación de generación 3D a partir de una imagen (image-to-3D), publicado por el desarrollador independiente Lucasgitguy-co. El modelo toma una imagen de un objeto centrado sobre fondo negro y produce una nube de Gaussianas en formato PLY que aproxima la geometría del objeto. Es un fine-tune de Lucasgitguy-co/forma3d-tiny-2, entrenado sobre renders ortográficos sintéticos derivados de objetos del dataset Amazon Berkeley Objects (ABO).

La relevancia del modelo es fundamentalmente metodológica y no de producto: se trata de un experimento de escala mínima (306.321 parámetros, rejilla de 16 cúbica, anchura 64 y un máximo de 4.096 slots gaussianos) que documenta de forma transparente su receta de entrenamiento, sus splits y su evaluación sobre datos retenidos. Está pensado para reproducir y auditar el pipeline, no para reconstrucción fotorrealista.

No hay información sobre arquitectura de lenguaje, contexto, idiomas ni cuantización, porque no es un modelo de lenguaje. La licencia es Apache 2.0 y el repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere pesos de tamaño muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal específica para image-to-3D con representación de Gaussian splatting y supervisión mediante proxy de malla; no es un transformer de lenguaje |
| Parametros totales | 306.321 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a 3D, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (model.pt); salida en Gaussian PLY |
| Resolucion de rejilla | 16 cúbica, anchura 64, máximo 4.096 slots gaussianos |
| Entrada | imagen de objeto centrado sobre fondo negro, sin condicionamiento por prompt de texto |
| Dataset de entrenamiento | codepawl/abo-glb (ABO convertido a GLB), 512 objetos, 2.048 imágenes proxy |
| Repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El modelo mantiene la misma arquitectura que su predecesor forma3d-tiny-2: una red de 306.321 parámetros que opera sobre una rejilla cúbica de resolución 16 con anchura 64 y un presupuesto máximo de 4.096 Gaussianas. La representación de salida son Gaussianas isótropas colocadas en las celdas ocupadas de la rejilla, con colores de superficie muestreados. No emplea renderizado diferenciable ni renderizado PBR completo; la supervisión se realiza contra muestras de superficie de malla y se comprime a una Gaussiana por celda ocupada.

El entrenamiento partió del checkpoint de forma3d-tiny-2 en la revisión `1648582b07a0f7f9d482a8c0f4cf89e6ecd86972`, con un optimizador AdamW reiniciado desde cero y 6.000 pasos completados; el paso 6.000 se seleccionó únicamente por pérdida de validación. Los datos proceden de 512 objetos ABO (revisión `c7c8293fed3b7ab122ef5d7896521a187e0962d7`) y 2.048 imágenes proxy ortográficas sobre fondo negro, con splits agrupados por objeto e ID de Amazon: 348 de entrenamiento, 87 de validación y 77 de test. Los grupos se separan antes del split para evitar fugas por objetos o IDs compartidos, aunque el autor advierte que pueden quedar casi duplicados y que el solapamiento con datasets ancestros no se conoce por completo. El autor indica explícitamente que MeshAnythingV2, Idol Diffusers, SHARP, Pixal3D, Idol Turbo y Qwen3.5-4B-3D-Coder no se ejecutaron, fusionaron ni destilaron en esta receta.

## Capacidades

- Generación de geometría 3D aproximada a partir de una única imagen de objeto centrado sobre fondo negro.
- Salida en formato Gaussian PLY, no malla GLB texturizada.
- Representación compacta mediante hasta 4.096 Gaussianas isótropas sobre rejilla cúbica de resolución 16.
- Sin condicionamiento por prompt de texto: no acepta instrucciones ni descripciones.
- Sin capacidades de lenguaje, código, matemáticas, visión general, audio ni tool calling.
- Sin modo de razonamiento multi-paso ni soporte de agentes.
- Inferencia en dispositivo MPS (Apple Silicon) documentada en la model card, además de otras opciones de PyTorch.
- Herramientas de línea de comandos `image3d generate` y `image3d preview` para generar y previsualizar el PLY.

## Casos de uso

- Investigación reproducible en image-to-3D: sirve como baseline de muy bajo coste computacional para comparar recetas de Gaussian splatting con supervisión de malla, gracias a que el autor publica splits, hashes y manifiestos.
- Docencia y prototipado de pipelines 3D: el modelo permite montar un flujo completo imagen a PLY en un portátil Apple Silicon con `pip install .` y un único comando, sin necesidad de GPU dedicada.
- Pruebas de integración de formatos: útil para validar visores de Gaussian PLY, conversores o herramientas de previsualización antes de invertir en modelos mayores.
- Generación de borradores geométricos de objetos catalogados: a partir de fotografías de producto sobre fondo negro se obtiene una aproximación volumétrica útil como punto de partida para modelado manual.
- Auditoría de metodología de evaluación: el repositorio incluye `evaluation.json`, `preparation.json` y manifiestos de split, lo que permite reproducir la comparación entre v2 y v3 sobre las mismas vistas retenidas.
- Fine-tuning controlado: la carpeta `training/` documenta cómo reentrenar o ajustar el modelo, lo que lo hace adecuado como banco de pruebas para estudiar el efecto de cambios en datos o hiperparámetros a escala diminuta.
- Validación de calibración: la carpeta `calibration/` y la herramienta lvw-calibrate permiten estudiar la calibración del modelo antes de integrarlo en un pipeline mayor.

## Benchmarks y rendimiento

Los únicos datos publicados comparan el checkpoint inicial (v2) con el seleccionado (v3) sobre las mismas vistas proxy retenidas de ABO.

| Metrica | v2 inicial | v3 seleccionado |
|---|---:|---:|
| Pérdida media en test | 0.690551 | 0.544487 |
| IoU medio de ocupación por vista, umbral 0.5 | 0.286866 | 0.339860 |

El autor advierte que estas métricas no demuestran reconstrucción sobre fotografía natural, fotorrealismo, calidad de malla ni calidad de renderizado en vistas noveles, y que no se proporcionan intervalos de confianza ni afirmaciones de generalización amplia.

## Requisitos de hardware

- VRAM estimada: no disponible; con 306.321 parámetros el modelo es extremadamente ligero y cabe con holgura en cualquier GPU consumer, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; la model card documenta ejecución en MPS (Apple Silicon). Por tamaño, cualquier GPU con soporte PyTorch debería ser suficiente.
- GPU consumer: sí, previsiblemente cualquier RTX o Apple Silicon reciente; sin cifras oficiales de latencia.
- Opciones de despliegue: instalación del repositorio con `pip install .` y uso de los comandos `image3d generate` y `image3d preview`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forma3D Tiny 3 | 306.321 | no aplica | image-to-3D (Gaussian PLY) | Apache 2.0 | Hugging Face, 83 descargas |
| Forma3D Tiny 2 (ancestro) | misma arquitectura | no aplica | image-to-3D (Gaussian PLY) | Apache 2.0 | Hugging Face |
| MeshAnythingV2 | no disponible | no disponible | generación de malla | no disponible | mencionado por el autor, no usado en la receta |
| SHARP | no disponible | no disponible | reconstrucción 3D | no disponible | mencionado por el autor, no usado en la receta |
| Pixal3D | no disponible | no disponible | generación 3D | no disponible | mencionado por el autor, no usado en la receta |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor lo etiqueta como prototipo y advierte que las métricas no establecen fotorrealismo ni calidad de malla.
- Dominio de entrada restringido: solo objetos centrados sobre fondo negro; no se ha entrenado con fotografías naturales.
- Sin condicionamiento por texto: no acepta prompts ni instrucciones.
- Salida en Gaussian PLY, no en malla GLB texturizada, lo que limita su uso directo en pipelines de renderizado tradicional.
- Posibles casi duplicados en los datos y solapamiento desconocido con datasets ancestros, lo que puede inflar las métricas de validación y test.
- Sin intervalos de confianza ni análisis de generalización; el IoU de ocupación a umbral 0.5 es 0.339860, una cifra baja en términos absolutos.
- Riesgo de alucinación geométrica: al ser un modelo generativo, puede producir geometría plausible pero incorrecta en objetos fuera de la distribución de ABO.
- Sesgos de dominio: el dataset ABO está compuesto por objetos de catálogo de Amazon, con la distribución de categorías, materiales y colores que ello implica.
- Licencia Apache 2.0 para pesos y código, pero los datos ABO son CC BY 4.0 y requieren mantener NOTICE, THIRD_PARTY.md y ATTRIBUTIONS.json; los assets crudos no se incluyen en el repositorio.
- Repositorio de 0.0 GB y 0 likes: ecosistema mínimo, sin garantías de mantenimiento ni soporte de la comunidad.
- Sin datos de cuantización, latencia ni requisitos de hardware publicados, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-3
- Modelo base: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-2
- Colección de modelos 3D: https://huggingface.co/collections/Lucasgitguy-co/3d-models-6aec32e4523500e7a7a8cabd
- Dataset ABO GLB: https://huggingface.co/datasets/codepawl/abo-glb
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Informe técnico: docs/paper.md (referenciado en la model card, no se proporciona URL absoluta)
- PDF del informe: docs/paper.pdf (referenciado en la model card, no se proporciona URL absoluta)
- BibTeX: docs/citation.bib (referenciado en la model card, no se proporciona URL absoluta)
- Índice de modelos: docs/MODEL_INDEX.md (referenciado en la model card, no se proporciona URL absoluta)
