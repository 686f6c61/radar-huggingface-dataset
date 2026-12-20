# khkstudios/Skin-Lesions-HAM10000

## Resumen

Skin-Lesions-HAM10000 es un proyecto de clasificacion binaria de imagenes dermatoscopicas (lesion benigna frente a maligna) desarrollado por el usuario khkstudios y publicado en Hugging Face. No es un modelo de lenguaje ni un modelo fundacional: se trata de un pipeline de vision por computador basado en redes convolucionales clasicas (ResNet18 y EfficientNet-B0/B3) ajustadas sobre el conjunto de datos HAM10000, con scripts de entrenamiento, evaluacion y visualizacion mediante Grad-CAM y mapas de activacion.

El repositorio incluye el codigo completo para descargar los datos, limpiar el dataset (eliminacion de imagenes corruptas, duplicados exactos y casi duplicados, y agrupacion por lesion para evitar fuga de datos entre train y test), entrenar el modelo y evaluarlo una sola vez sobre un conjunto de test y otro de holdout. El autor lo presenta explicitamente como un proyecto de investigacion y docencia, no como un dispositivo medico.

Su relevancia es limitada en terminos de innovacion tecnica, pero resulta util como referencia reproducible de buenas practicas en clasificacion medica de imagenes: separacion estricta de conjuntos, ajuste de umbral de decision, metricas balanceadas (ROC-AUC, balanced accuracy, sensibilidad, especificidad) y visualizacion interpretable de la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: ResNet18 (por defecto), EfficientNet-B0 y EfficientNet-B3 |
| Parametros totales | no disponible (depende de la arquitectura; ResNet18 ~11,7 M, EfficientNet-B0 ~5,3 M, EfficientNet-B3 ~12,2 M segun arquitecturas estandar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT para el codigo; las imagenes HAM10000 son CC BY-NC 4.0 |
| Formato de pesos | checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de clasificacion de imagenes con dos clases (benigno y maligno). El script `train.py` permite elegir entre ResNet18 (opcion por defecto), EfficientNet-B0 y EfficientNet-B3, con resolucion de entrada configurable (por ejemplo, 300 px para EfficientNet-B3 en su resolucion nativa). El entrenamiento se realiza en dos fases: primero se entrena la cabeza de clasificacion y despues se ajusta toda la red con una funcion de perdida ponderada por clase para compensar el desbalanceo del dataset.

El pipeline de datos descarga aproximadamente 3 GB de imagenes desde el dataset de Hugging Face `preetsojitra/skin-lesion-HM10000-binary-classificationt`, elimina imagenes corruptas, discrepancias entre etiqueta y diagnostico, duplicados exactos y casi duplicados, y divide el split de entrenamiento 75/25 agrupando por lesion para que una misma lesion no aparezca simultaneamente en train y test. El split de test original se reserva como holdout independiente. El autor no publica el numero exacto de tokens, epocas, hiperparametros ni composicion detallada del dataset en la informacion disponible.

Como innovacion destacable, el proyecto incorpora visualizacion interpretativa: durante el entrenamiento se generan figuras con el mapa de calor Grad-CAM de la imagen de entrada, los mapas de caracteristicas mas activos de cada etapa convolucional (con sus dimensiones canales x alto x ancho) y las probabilidades de salida. Tambien se puede activar una ventana en vivo (`--viz-live`) para observar cada lote atravesando las capas.

## Capacidades

- Clasificacion binaria de imagenes dermatoscopicas: benigno frente a maligno.
- No identifica el diagnostico concreto (melanoma, carcinoma basocelular, etc.); solo separa las dos clases.
- Evaluacion con metricas ROC-AUC, balanced accuracy, sensibilidad y especificidad.
- Ajuste de umbral de decision sobre el conjunto de validacion.
- Visualizacion interpretativa mediante Grad-CAM y mapas de activacion por etapa convolucional.
- Soporte de entrenamiento en CUDA, Apple MPS y CPU con seleccion automatica.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingues.

## Casos de uso

- Docencia en vision por computador medica: el repositorio sirve como ejemplo completo y reproducible de un pipeline de clasificacion de imagenes con separacion estricta de conjuntos, ajuste de umbral y metricas balanceadas, adecuado para cursos de aprendizaje profundo aplicado.
- Investigacion preliminar en clasificacion de lesiones cutaneas: permite experimentar con ResNet18 y EfficientNet-B0/B3 sobre HAM10000 y comparar arquitecturas bajo un protocolo controlado, aunque sin validez clinica.
- Estudio de interpretabilidad de redes convolucionales: las figuras de Grad-CAM y los mapas de activacion por etapa permiten analizar que filtros se especializan en lesiones a lo largo del entrenamiento.
- Prototipado de sistemas de triaje asistido (solo como prueba de concepto): el modelo puede integrarse en un flujo de investigacion para estudiar umbrales de sensibilidad y especificidad, siempre con supervision de un dermatologo y sin uso clinico real.
- Evaluacion de tecnicas de limpieza de datos medicos: el script `quality.py` documenta la eliminacion de duplicados y la agrupacion por lesion, util como referencia para otros proyectos con datos dermatoscopicos.
- Analisis comparativo de arquitecturas ligeras: al ser modelos de 5-12 millones de parametros, resulta util para medir el compromiso entre precision y coste computacional en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona que `evaluate.py` calcula ROC-AUC, balanced accuracy, sensibilidad y especificidad y los guarda en `models/final_benchmark.json`, pero no se incluyen valores numericos en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por el tamano de las arquitecturas (ResNet18 ~11,7 M de parametros, EfficientNet-B0 ~5,3 M, EfficientNet-B3 ~12,2 M), la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM.
- GPU recomendadas: no se especifican en la model card. El script selecciona automaticamente CUDA, Apple MPS o CPU, por lo que funciona en GPU NVIDIA, Apple Silicon y CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090). No se aportan mediciones concretas.
- Opciones de despliegue: el proyecto usa PyTorch y torchvision directamente mediante scripts de linea de comandos (`train.py`, `evaluate.py`, `visualize.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento ni comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el proyecto se situa en la linea de clasificadores de imagenes dermatoscopicas basados en CNN entrenados sobre HAM10000, pero no se dispone de cifras para comparar con alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skin-Lesions-HAM10000 (ResNet18 / EfficientNet) | ~5-12 M segun arquitectura | no aplica | no disponible | MIT (codigo); datos CC BY-NC 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo medico y no debe usarse para diagnosticar, cribar ni priorizar pacientes reales; el propio autor lo advierte explicitamente.
- Solo separa benigno de maligno; no nombra el diagnostico concreto (melanoma, carcinoma basocelular, etc.).
- HAM10000 contiene imagenes dermatoscopicas de pacientes mayoritariamente de piel clara de clinicas de Austria y Australia; se esperan peores resultados en fotos de movil, otros equipos de imagen y tonos de piel mas oscuros.
- La sensibilidad y la especificidad dependen del umbral de decision, ajustado sobre validacion; deben revisarse ambos valores en la salida de `evaluate.py` antes de confiar en uno solo.
- Sesgos conocidos: no se documentan sesgos adicionales en la informacion disponible, mas alla del sesgo de composicion del dataset HAM10000.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- Restricciones de licencia: el codigo es MIT, pero las imagenes HAM10000 son CC BY-NC 4.0, lo que restringe el uso comercial de los datos y de los pesos entrenados sobre ellos; debe revisarse los terminos del dataset antes de cualquier uso.
- Caveat para produccion: el proyecto esta orientado a investigacion y docencia; no se aportan garantias de robustez, calibracion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khkstudios/Skin-Lesions-HAM10000
- Dataset utilizado: https://huggingface.co/datasets/preetsojitra/skin-lesion-HM10000-binary-classificationt
- Paper original de HAM10000 (Tschandl et al., 2018, Scientific Data): doi 10.1038/sdata.2018.161
