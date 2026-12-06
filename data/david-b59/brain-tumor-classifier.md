# david-b59/brain-tumor-classifier

## Resumen

El modelo `david-b59/brain-tumor-classifier` es un clasificador de imágenes de resonancia magnética (RM) cerebral desarrollado por el usuario david-b59 en el contexto de un máster en Machine Learning Engineering y posteriormente ampliado a título personal. Su función es asignar una única imagen 2D de RM a una de cuatro categorías: `glioma`, `meningioma`, `pituitary` (tumor hipofisario) o `notumor` (sin tumor), devolviendo además un mapa de activación Grad-CAM que indica las regiones de la imagen que influyeron en la predicción.

Técnicamente se trata de un ResNet-50 preentrenado en ImageNet (`IMAGENET1K_V1`) con la capa final sustituida por una lineal de 4 salidas, afinado mediante transfer learning en dos fases sobre el *Brain Tumor MRI Dataset* de Masoud Nickparvar. El modelo tiene 23.569.348 parámetros, acepta entradas de 224×224 píxeles RGB normalizadas con media y desviación típica de ImageNet, y se distribuye en `safetensors` y ONNX (94 MB en fp32, 24 MB en int8).

Es relevante ahora como ejemplo reproducible de pipeline de clasificación médica con transfer learning, limpieza de duplicados por SHA-256, exportación ONNX para navegador y Grad-CAM calculado sin gradientes. No obstante, el propio autor lo etiqueta explícitamente como demostración técnica y no como dispositivo médico: no ha recibido validación clínica y no debe emplearse para diagnóstico ni para decisiones de tratamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN, torchvision `IMAGENET1K_V1`) con cabeza lineal de 4 clases |
| Parámetros totales | 23.569.348 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224×3) |
| Tipos de cuantización | fp32 (safetensors y ONNX); int8 probado y descartado (pierde 1,07 puntos de accuracy) |
| Idiomas soportados | no aplica; la model card está redactada en francés (`fr`) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (PyTorch) y `model.onnx` (fp32, 94 MB); variante int8 de 24 MB probada y no publicada como principal |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar con bloques residuales y conexiones skip, preentrenada en ImageNet y adaptada al dominio médico mediante sustitución de la capa fully connected final por una lineal de 4 salidas. El entrenamiento se realizó en dos fases: una primera de 3 epochs con solo la nueva capa entrenable (lr 1e-3) y una segunda de 5 epochs descongelando el bloque `layer4` (lr 1e-4), manteniendo las capas de normalización congeladas en modo evaluación. Se aplicó augmentación ligera (volteo, rotación ±10°, variaciones de brillo y contraste), optimizador Adam con reducción de lr en meseta y selección del mejor checkpoint por pérdida de validación (epoch 7 de 8). Todo el entrenamiento se ejecutó en CPU en aproximadamente 2 h 44 min.

Los datos provienen del *Brain Tumor MRI Dataset* de Kaggle (7.200 imágenes, 4 clases, licencia CC BY 4.0). El autor eliminó 187 copias idénticas detectadas por huella SHA-256 para evitar fuga entre entrenamiento y validación, resultando en 4.614 imágenes de entrenamiento, 815 de validación (split estratificado de `Training`) y 1.584 de test (carpeta `Testing`, usada una sola vez). La innovación destacable no está en la arquitectura sino en la ingeniería del pipeline: exportación ONNX verificada contra PyTorch con discrepancia máxima de probabilidad del orden de 1e-6, y cálculo de Grad-CAM sin gradientes aprovechando que la última capa es lineal tras un pooling medio, lo que permite obtener mapas de 7×7 directamente desde la salida ONNX.

## Capacidades

- Clasificación de imágenes de RM cerebral en 4 clases: `glioma`, `meningioma`, `pituitary`, `notumor`.
- Salida de probabilidades por clase (vector de 4 dimensiones) además de la clase predicha.
- Generación de mapas de activación Grad-CAM de 7×7 por clase, upsampling posterior para visualización.
- Inferencia en navegador mediante ONNX Runtime Web a partir de `model.onnx`.
- Preprocesado integrado: redimensionado a 224×224, conversión a RGB y normalización ImageNet.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de audio o vídeo.
- No incorpora modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Docencia y demostración de transfer learning: el modelo sirve como ejemplo completo de fine-tuning de ResNet-50 con dos fases, augmentación y selección por validación, replicable en un portátil sin GPU en menos de 3 horas.
- Prototipado de interfaces web de triaje radiológico: la versión ONNX de 94 MB se ejecuta íntegramente en el navegador del clínico, sin enviar imágenes a un servidor, útil para demostraciones de concepto en entornos con restricciones de privacidad.
- Investigación sobre interpretabilidad: los mapas Grad-CAM permiten estudiar qué regiones activan las predicciones y documentar casos de sesgo (por ejemplo, activación en cráneo u órbita en lugar del tumor).
- Benchmark de pipelines de clasificación médica: sirve como línea base reproducible (94,4 % de accuracy en test sobre 1.584 imágenes) para comparar futuras arquitecturas o estrategias de aumento de datos.
- Filtrado preliminar en conjuntos de datos de investigación: puede usarse para etiquetar de forma automática grandes volúmenes de RM 2D y priorizar la revisión manual, siempre con supervisión experta y sin uso clínico.
- Análisis de robustez y duplicados: el código asociado permite auditar datasets médicos detectando copias exactas por SHA-256 antes de entrenar, práctica transferible a otros proyectos de imagen médica.
- Integración en pipelines de CI/CD de modelos: la verificación ONNX vs PyTorch con tolerancia de 1e-6 ejemplifica cómo añadir tests de equivalencia numérica entre formatos de exportación.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Conjunto | Accuracy |
|---|---|
| Validación (815 imágenes, usada para seleccionar el modelo) | 97,7 % |
| Test (1.584 imágenes, no vistas) | 94,4 % |

Métricas por clase en el conjunto de test:

| Clase | Precisión | Recuperación (recall) | F1 | Imágenes |
|---|---|---|---|---|
| glioma | 0,985 | 0,837 | 0,905 | 386 |
| meningioma | 0,917 | 0,942 | 0,929 | 398 |
| notumor | 0,901 | 1,000 | 0,948 | 400 |
| pituitary | 0,985 | 0,993 | 0,989 | 400 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 100-200 MB para el modelo más activaciones de una imagen de 224×224; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en int8: aproximadamente 30-50 MB, aunque la variante int8 no es la publicada como principal.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo es tan pequeño que la GPU no es un cuello de botella.
- Cabe en CPU: el autor entrenó el modelo completo en CPU en 2 h 44 min, por lo que la inferencia en CPU es viable en tiempo real para imágenes individuales.
- Despliegue: PyTorch nativo, ONNX Runtime (incluido ONNX Runtime Web para navegador), TorchServe o FastAPI con el módulo `brain_mri.predict` del repositorio del autor. No se documenta soporte para vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño (23,5 M de parámetros) se espera latencia de milisegundos por imagen en GPU moderna y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Accuracy en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| david-b59/brain-tumor-classifier | 23,5 M | 224×224×3 | 94,4 % (test propio, 1.584 imágenes) | MIT | Hugging Face, ONNX y safetensors |
| ResNet-50 ImageNet (torchvision) | 25,6 M | 224×224×3 | no aplica (no entrenado en RM) | BSD-3 | torchvision |
| Otros clasificadores de RM cerebral en Hugging Face | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de información sobre modelos comparables específicos de clasificación de tumores cerebrales con métricas publicadas en la documentación proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor declara explícitamente que no debe usarse para diagnóstico ni para decisiones de tratamiento, y carece de validación clínica.
- Los gliomas son la clase peor reconocida: el 16 % no se detectan, con 33 casos clasificados como meningioma y 29 como `notumor`. En total, 44 tumores (gliomas y meningiomas) se clasifican como ausencia de tumor, el error más grave en un contexto real.
- El modelo no siempre atiende a la lesión: los mapas Grad-CAM muestran activaciones en cráneo u órbita en varios errores, e incluso aciertos apoyados en el fondo de la imagen. El mapa es de 7×7 y constituye una ayuda de lectura, no una prueba.
- Confianza engañosa: algunas predicciones erróneas presentan probabilidades del 100 %.
- Brecha validación-test de 3,3 puntos (97,7 % frente a 94,4 %): la validación se usó para seleccionar el modelo y es optimista; la cifra de referencia es la de test.
- Solo se eliminaron duplicados idénticos por SHA-256; pueden persistir casi-duplicados (volteados, recortados) entre entrenamiento y test que inflen ligeramente la métrica.
- Una única fuente de datos, imágenes 2D ya extraídas, sin información de pacientes, equipos ni protocolos; no se ha evaluado en otros hospitales ni con otras distribuciones.
- El modelo solo procesa imágenes individuales: no hay contexto de serie, volumen 3D ni metadatos clínicos.
- Licencia MIT para código y pesos, pero los datos de origen son CC BY 4.0 y requieren atribución si se redistribuyen.
- Uso comercial permitido por la licencia MIT, aunque sin garantías y con la advertencia de no uso clínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/david-b59/brain-tumor-classifier
- Repositorio del autor (código, tests y aplicación web): https://github.com/david-b59/deep-learning-projects (carpeta `brain-tumor-classifier`)
- Dataset de origen: https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset
- Pesos base ResNet-50 de torchvision: https://pytorch.org/vision/stable/models/generated/torchvision.models.resnet50.html
