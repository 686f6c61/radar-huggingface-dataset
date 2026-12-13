# MANKINDRESEARCH/AfriSigns-ViT-Base

## Resumen

AfriSigns-ViT-Base es un modelo de clasificación de imágenes desarrollado por MANKIND Research mediante ajuste fino de Google ViT-B/16 sobre el conjunto de datos Afri-Roadsigns. Clasifica recortes de señales de tráfico en 109 categorías distintas, con un enfoque específico en la señalética viaria africana, un dominio tradicionalmente infrarrepresentado en los corpus de visión por computador de uso general.

El modelo parte de `google/vit-base-patch16-224-in21k` y cuenta con 85.882.477 parámetros, lo que lo sitúa en la gama "base" de Vision Transformers. Se distribuye en formato safetensors a través de la librería transformers y es compatible con los endpoints de Hugging Face. Su relevancia radica en que aborda una tarea de nicho con datos geográficamente específicos y publica métricas de validación y test de forma transparente, incluyendo la advertencia sobre el desequilibrio entre accuracy y macro F1.

Es importante subrayar que se trata de un clasificador de recortes individuales de señales, no de un detector de escenas viarias: recibe una imagen de una señal y devuelve una categoría, sin localización ni lectura de texto. El autor advierte explícitamente que no debe emplearse para decisiones de conducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16×16, resolución de entrada 224×224 |
| Parámetros totales | 85.882.477 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224×224) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes; no procesa texto) |
| Licencia | no disponible (la model card remite a la licencia del dataset, CC BY-SA 4.0, pero no declara licencia propia para los pesos) |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Dataset de entrenamiento | mankindlabs/afri-roadsigns |
| Número de clases | 109 |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estándar de tipo base, con parches de 16×16 píxeles y entrada de 224×224, inicializado desde el checkpoint preentrenado `google/vit-base-patch16-224-in21k`. La cabeza de clasificación se ha reajustado a 109 categorías de señales de tráfico. No se documentan innovaciones arquitectónicas adicionales: se trata de un ajuste fino convencional de clasificación supervisada.

El entrenamiento utilizó las primeras 100.000 filas del dataset Afri-Roadsigns en una revisión concreta, con dos filtros: tamaño de señal de al menos 64 píxeles y un mínimo de 20 ejemplos de entrenamiento por clase retenida. La partición se realizó agrupando fotos por señal física mediante SHA-256 del `sign_id` módulo 10 (0 para test, 1 para validación, 2–9 para entrenamiento), lo que evita fugas entre splits de la misma señal. El conjunto de entrenamiento final contuvo 78.769 imágenes. Se ajustó durante tres épocas con batch efectivo de 128 y tasa de aprendizaje 2e-5, seleccionando el checkpoint por macro F1 de validación. No se menciona uso de RLHF, DPO ni aumentos de datos específicos.

## Capacidades

- Clasificación de imágenes de señales de tráfico en 109 categorías, a partir de recortes individuales.
- Salida de probabilidades por clase (top-k configurable en el pipeline de transformers).
- Procesamiento de imagen RGB con redimensionado interno a 224×224.
- Integración directa con la librería transformers y con endpoints compatibles de Hugging Face.
- No soporta tool calling ni function calling (es un modelo de clasificación, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de texto: no procesa lenguaje natural.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Inventario y catalogación de señalética: dado un archivo fotográfico de recortes de señales, el modelo permite etiquetar automáticamente cada imagen con una de las 109 categorías, facilitando la construcción de bases de datos de señalización viaria en proyectos de investigación.
- Análisis de cobertura y calidad de señalización: combinando las predicciones con metadatos geográficos de las fotos, se puede estudiar qué tipos de señal aparecen con más frecuencia en distintas zonas, siempre que se asuma la advertencia del autor sobre regiones no vistas.
- Preetiquetado para anotación humana: en pipelines de etiquetado, el modelo puede proponer una categoría inicial que un anotador revise, reduciendo el coste de anotación de grandes corpus de señales.
- Investigación en visión por computador aplicada a África: sirve como baseline reproducible para experimentos sobre señalética africana, dado que publica particiones por señal física y métricas de validación y test.
- Filtrado y limpieza de datasets: para descartar o agrupar imágenes que no corresponden a señales o para separar categorías mayoritarias antes de un análisis más fino.
- Docencia y demostraciones de ajuste fino de ViT: por su tamaño contenido (85,9 M de parámetros) y su pipeline sencillo, es adecuado para ilustrar el flujo completo de fine-tuning de un transformer de visión sobre un dataset de dominio específico.

## Benchmarks y rendimiento

| Split | Imágenes | Accuracy | Macro F1 |
|---|---:|---:|---:|
| Validación | 9.843 | 90,66 % | 0,4097 |
| Test | 9.784 | 90,73 % | 0,4232 |

El autor advierte que la accuracy pondera cada imagen por igual, mientras que la macro F1 da el mismo peso a cada clase. La brecha entre ambas métricas refleja un fuerte desequilibrio de clases: las señales de dirección general constituían 46.081 de las primeras 100.000 muestras. Por tanto, no debe asumirse un 90 % de acierto para cada tipo de señal. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 350 MB en fp32 para los pesos (85,9 M de parámetros), más el espacio de activaciones de una imagen de 224×224, que es mínimo; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, que funciona también en CPU con latencias aceptables para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en placas integradas para inferencia puntual.
- Opciones de despliegue: pipeline de transformers, endpoints de Hugging Face (el modelo es endpoints_compatible), exportación a ONNX u otros runtimes de inferencia; no se documentan integraciones específicas con vLLM, llama.cpp u Ollama, que están orientadas a modelos generativos de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y moderado en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Clases | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| AfriSigns-ViT-Base | 85,9 M | Clasificación de señales | 109 | no disponible | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | Clasificación de imágenes general (ImageNet-21k) | 21.843 | no disponible en la información | Hugging Face |
| CLIP ViT-B/32 | ~88 M | Clasificación zero-shot imagen-texto | abierta (vocabulario) | no disponible en la información | Hugging Face |

La comparación directa es limitada: no se dispone de otros clasificadores de señalética africana publicados en la información proporcionada. Frente al ViT base original, AfriSigns-ViT-Base sustituye la cabeza de 21.843 clases de ImageNet por una de 109 clases específicas de señales, a costa de perder generalidad. Frente a enfoques zero-shot como CLIP, ofrece etiquetas fijas y un rendimiento medido en su dominio, pero no puede clasificar categorías fuera de las 109 entrenadas.

## Limitaciones y advertencias

- El modelo clasifica recortes de señales, no escenas: no localiza señales en una foto y puede devolver una etiqueta aunque no haya ninguna señal presente.
- No lee el texto impreso en la señal ni estima su ubicación.
- Fuerte desequilibrio de clases: la accuracy global del ~90 % convive con una macro F1 de ~0,41–0,42, lo que indica un rendimiento muy desigual entre categorías; las clases minoritarias probablemente rinden mucho peor.
- Las filas del dataset estaban ordenadas por calidad, por lo que la muestra puede sobrerrepresentar imágenes más nítidas y el rendimiento en condiciones reales podría ser inferior.
- La partición retiene identificadores de señal, no regiones ni países: el rendimiento en regiones no vistas no está medido.
- Riesgo de alucinación de etiqueta: al ser un clasificador cerrado, siempre asigna una de las 109 clases, sin opción de "desconocido".
- Licencia de los pesos no declarada explícitamente; la referencia a CC BY-SA 4.0 corresponde al dataset, no a los pesos. Antes de un uso comercial debe aclararse la licencia con el autor.
- No debe emplearse para decisiones de conducción ni en sistemas de seguridad vial crítica, según advierte el propio autor.
- No se documentan sesgos demográficos ni geográficos más allá de la advertencia sobre regiones no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MANKINDRESEARCH/AfriSigns-ViT-Base
- Organización del autor: https://huggingface.co/mankindlabs
- Dataset Afri-Roadsigns: https://huggingface.co/datasets/mankindlabs/afri-roadsigns
- Revisión del dataset usada en entrenamiento: https://huggingface.co/datasets/mankindlabs/afri-roadsigns/tree/97620a8d94e1c4b0cb7d77a15e5955d13c750b1b
- Modelo base Google ViT-B/16: https://huggingface.co/google/vit-base-patch16-224-in21k
