# Daemons-Q/qsh-medical-breastmnist-resnet18

## Resumen

`qsh-medical-breastmnist-resnet18` es una red neuronal convolucional ResNet-18 entrenada para clasificación binaria de imágenes médicas de ultrasonido de mama a resolución 28x28, sobre el conjunto de datos BreastMNIST (MedMNIST v2). Lo publica el usuario Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación con criptografía postcuántica y computación homomórfica. El modelo se distribuye en formato ONNX y safetensors y está pensado para ejecutarse en navegador mediante onnxruntime-web.

El modelo tiene 11.171.266 parámetros (aproximadamente 11,2 millones) y una resolución de entrada fija de 28 píxeles. Se trata de un modelo en texto claro: la model card indica explícitamente que ninguna ruta de código lo evalúa bajo cifrado, y que este modelo actúa como profesor de tres modelos derivados que sí se evalúan en contextos cifrados (un estudiante CNN evaluable con CKKS, un estudiante con activación cuadrada completamente cifrado y un codificador con cabeza cuadrada cifrada).

Su relevancia radica en que sirve como referencia reproducible y ligera para experimentos de privacidad en aprendizaje federado médico: mide su rendimiento frente a las líneas base publicadas de MedMNIST v2 y documenta de forma transparente los problemas de licencia y contaminación del conjunto de datos subyacente (BUSI). No está destinado a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con stem 7x7 stride-2 y max-pool) |
| Parametros totales | 11.180.866 (metadatos del Hub) / 11.171.266 (model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other / cc-by-4.0-asserted-by-medmnist (CC BY 4.0 reclamada por MedMNIST; los autores de BUSI no publican licencia) |
| Formato de pesos | ONNX y safetensors |
| Resolucion de entrada | 28x28 píxeles |
| Tarea | Clasificación binaria de imágenes (image-classification) |
| Librería | onnx (ejecutable con onnxruntime-web) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es una ResNet-18 adaptada a entradas de 28x28 píxeles. El régimen de entrenamiento no coincide con el de la línea base publicada de MedMNIST v2: utiliza el stem estándar de torchvision (convolución 7x7 con stride 2 seguida de max-pool), con parada temprana en la época 39 de un máximo de 60, con tasa de aprendizaje 3e-4. En cambio, los ResNet de 28 píxeles de MedMNIST v2 emplean un stem 3x3 stride-1 sin max-pool y 100 épocas a lr 1e-3. La model card califica esta comparación como "cercana, pero no equivalente".

El conjunto de entrenamiento es MedMNIST v2 BreastMNIST, derivado de BUSI (Al-Dhabyani et al., 2020): 780 imágenes de ultrasonido de mama a 28x28, la resolución más pequeña de MedMNIST. La model card documenta dos problemas upstream del propio MedMNIST: la ambigüedad de licencia (MedMNIST se licencia CC BY 4.0, pero BUSI no publica términos propios, solo una petición de cita) y la contaminación del dataset (Pawlowska et al., 2023, reportan 155 imágenes duplicadas y 8 lesiones presentes en conjuntos benigno y maligno). El autor midió sobre el npz real que existe exactamente un par de duplicados idénticos a nivel de píxel que cruza la frontera train/test con etiquetas contradictorias (train[115] etiquetado maligno, test[76] etiquetado benigno), lo que afecta a 1 de las 156 imágenes de test (0,64 %). Con un umbral RMSE ≤ 0,05 se encuentran 216 pares casi duplicados, 120 cruzando fronteras de split y 6 de ellos con etiquetas contradictorias. Un análisis posterior de correlación de Pearson (2026-11-30) encontró que 52 de las 156 imágenes de test tienen un casi duplicado con r ≥ 0,98 en train/val; excluyéndolas, los dos modelos publicados se mueven como máximo 0,0021 en AUC.

## Capacidades

- Clasificación binaria de imágenes de ultrasonido de mama (benigno vs. maligno) a resolución 28x28.
- Inferencia en navegador mediante onnxruntime-web, con el modelo en formato ONNX.
- Exportación en safetensors para flujos de trabajo con PyTorch o librerías compatibles.
- Actúa como modelo profesor para destilación hacia modelos evaluables bajo cifrado homomórfico (CKKS).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- **Investigación en privacidad médica federada**: el modelo sirve como referencia en texto claro para comparar el comportamiento de los tres modelos derivados evaluados bajo cifrado (CKKS y cabeza cuadrada cifrada), permitiendo medir la degradación de precisión introducida por el cifrado.
- **Demostración de orquestación postcuántica**: se integra en el proyecto QSMPC-QKD-QHE-AI-Hybrid como caso de uso `medical_fl`, de modo que el sistema completo pueda mostrar un flujo de extremo a extremo con QKD y computación homomórfica.
- **Clasificación de imágenes en el navegador**: al exportarse a ONNX y ejecutarse con onnxruntime-web, permite prototipos de clasificación de imágenes médicas directamente en cliente, sin enviar datos al servidor.
- **Línea base reproducible para experimentos de destilación**: al documentar el régimen de entrenamiento, la semilla y las métricas por ejecución, sirve como punto de partida para comparar técnicas de compresión o cuantización sobre modelos médicos pequeños.
- **Auditoría de conjuntos de datos**: el modelo y su model card documentan de forma explícita los problemas de licencia y contaminación de BreastMNIST, lo que lo convierte en material útil para estudiar cómo afectan los sesgos de dataset a las métricas finales.
- **Prototipos educativos de clasificación binaria**: su tamaño reducido (11,2 millones de parámetros, 0,4 GB de repo) y su resolución de 28x28 lo hacen adecuado para entornos de aprendizaje donde se necesita un modelo médico realista pero ligero.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| accuracy | 0,8654 |
| auc | 0,9147 |
| best_val_auc | 0,9557 |
| macro_f1 | 0,8249 |
| n_parameters | 11.171.266 |
| resolution | 28 |
| wall_clock_s | 8,4 |

La model card compara estos resultados con las líneas base publicadas de MedMNIST v2:

| Referencia | AUC | Notas |
|---|---|---|
| Este modelo (una ejecución, semilla 42) | 0,9147 | Una sola ejecución |
| Este modelo (media de 7 semillas) | 0,8761 ± 0,0218 | Rango 0,8517–0,9147; solo la ejecución de la semilla 42 supera 0,901 |
| ResNet-18 @28px, MedMNIST v2 (Yang et al., 2023) | 0,901 | Media de al menos 3 ensayos; ACC 0,863 |
| Google AutoML Vision, MedMNIST v2 | 0,919 | Techo publicado |

El autor advierte que la métrica objetivo es AUC y que la accuracy se reporta junto a ella porque una cifra agregada puede parecer saludable aunque la clase clínicamente relevante no lo esté.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo de 11,2 millones de parámetros, el peso en FP32 ocupa aproximadamente 45 MB; en FP16 unos 22 MB. La VRAM total depende del tamaño de lote y del runtime, pero es muy reducida.
- **GPU recomendadas**: no requiere GPU dedicada; puede ejecutarse en CPU sin problemas. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada.
- **¿Cabe en GPU consumer?**: sí, con enorme margen, en cualquier GPU consumer moderna e incluso en equipos sin GPU.
- **Opciones de despliegue**: onnxruntime-web (navegador), onnxruntime (CPU/GPU), PyTorch con safetensors, y cualquier runtime compatible con ONNX (OpenVINO, TensorRT, etc.).
- **Latencia y throughput estimados**: no disponible. La model card solo reporta `wall_clock_s` = 8,4 segundos, que corresponde al tiempo de entrenamiento, no a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-medical-breastmnist-resnet18 | 11,17 M | no aplica | 0,9147 (una ejecución) / 0,8761 (media 7 semillas) | CC BY 4.0 reclamada por MedMNIST | Hugging Face (ONNX + safetensors) |
| ResNet-18 @28px, MedMNIST v2 (Yang et al., 2023) | ~11,2 M | no aplica | 0,901 | CC BY 4.0 (MedMNIST) | Publicación científica, sin checkpoint público en la información disponible |
| Google AutoML Vision, MedMNIST v2 | no disponible | no aplica | 0,919 | no disponible | Servicio propietario |

La comparación con la línea base de ResNet-18 de MedMNIST v2 no es estrictamente equivalente por las diferencias de régimen de entrenamiento descritas en la sección de arquitectura. El techo publicado (AutoML Vision, 0,919) está muy cerca del mejor resultado de este modelo, pero la media sobre 7 semillas (0,8761) queda por debajo de la línea base de 0,901.

## Limitaciones y advertencias

- **No apto para uso clínico**: MedMNIST declara explícitamente que su dataset no está destinado a uso clínico, y la model card extiende esa advertencia al modelo.
- **Licencia ambigua**: MedMNIST se licencia CC BY 4.0, pero BUSI (origen de BreastMNIST) no publica términos propios, solo una petición de cita. El autor documenta que esta es una decisión consciente de mantener los repositorios públicos, pero la base legal es discutible.
- **Contaminación del dataset**: existen duplicados exactos y casi duplicados entre train y test, incluido un par con etiquetas contradictorias (train[115] maligno, test[76] benigno) que el modelo no puede acertar por construcción. El análisis de correlación de Pearson indica que 52 de las 156 imágenes de test tienen un casi duplicado con r ≥ 0,98 en train/val.
- **Varianza entre semillas**: la AUC varía entre 0,8517 y 0,9147 según la semilla (media 0,8761 ± 0,0218). El resultado de 0,9147 corresponde a una única ejecución y no debe presentarse como rendimiento esperado.
- **Comparación no equivalente con la línea base**: el régimen de entrenamiento (stem 7x7 con max-pool, 39 épocas, lr 3e-4) difiere del usado por MedMNIST v2 (stem 3x3 sin max-pool, 100 épocas, lr 1e-3).
- **Modelo en texto claro**: la model card indica que ninguna ruta de código lo evalúa bajo cifrado; las garantías de privacidad pertenecen a los modelos derivados, no a este.
- **Resolución muy baja**: 28x28 píxeles limita la información disponible en la imagen y puede afectar la capacidad de distinguir lesiones sutiles.
- **Alcance reducido**: solo clasificación binaria de un único tipo de imagen; no es un modelo multimodal ni de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-medical-breastmnist-resnet18
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- MedMNIST: https://medmnist.com/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Yang et al., MedMNIST v2, Scientific Data 10:41 (2023): https://doi.org/10.1038/s41597-022-01721-8
- Yang, Shi & Ni, MedMNIST Classification Decathlon, IEEE ISBI 2021
- Al-Dhabyani et al., Dataset of breast ultrasound images, Data in Brief 28:104863 (2020)
- Pawlowska, Karwat & Zolek, Letter to the Editor, Data in Brief 48:109247 (2023): PMC10293973
