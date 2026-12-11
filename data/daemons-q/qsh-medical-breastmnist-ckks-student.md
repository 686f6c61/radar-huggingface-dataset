# Daemons-Q/qsh-medical-breastmnist-ckks-student

## Resumen

El modelo `qsh-medical-breastmnist-ckks-student` es una red neuronal convolucional (CNN) extremadamente compacta, con tan solo 3.226 parámetros, desarrollada por el autor Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación cuánticamente segura. Se trata de un modelo estudiante destilado a partir de un profesor de 11.171.266 parámetros, diseñado específicamente para ser evaluado bajo cifrado homomórfico CKKS en el caso de uso `medical_fl` (federated learning médico). El modelo opera sobre imágenes de 14x14 píxeles del dataset BreastMNIST, una versión reducida del corpus de ecografías mamarias BUSI.

La relevancia del modelo no reside en su rendimiento predictivo, sino en su función como prueba de concepto de inferencia sobre datos cifrados en el navegador mediante ONNX Runtime Web. El modelo es lo suficientemente pequeño como para que su evaluación bajo CKKS sea computacionalmente viable, lo que permite demostrar un pipeline de clasificación médica preservando la privacidad sin que los datos abandonen el dominio del usuario. No obstante, el propio autor documenta que el modelo alcanza un AUC de 0,788 frente al baseline publicado de 0,901 para ResNet-18 en MedMNIST v2, y que en una fase anterior del entrenamiento el modelo colapsó a un predictor constante.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repositorio es de 0,0 GB. El modelo se distribuye en formato ONNX y safetensors, con una licencia declarada como CC-BY-4.0 atribuida por MedMNIST, aunque el autor señala explícitamente que los autores originales de BUSI no publican licencia alguna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (1 bloque convolucional 1->4 canales 3x3, avg-pool, cabeza densa) |
| Parametros totales | 3.226 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | cc-by-4.0-asserted-by-medmnist (el autor indica que BUSI no publica licencia) |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo es una CNN mínima compuesta por un único bloque convolucional que transforma 1 canal de entrada en 4 canales con kernels de 3x3, seguido de un average pooling y una cabeza densa. La entrada es de 14x14 píxeles, la mitad de la resolución nativa de BreastMNIST (28x28), una decisión de representación que el autor justifica por la viabilidad de la evaluación bajo CKKS. El modelo estudiante fue destilado a partir de un profesor de 11.171.266 parámetros, y su concordancia con el profesor se midió offline en texto plano, alcanzando un valor de 0,826923.

El entrenamiento se realizó sobre MedMNIST v2 BreastMNIST, un corpus de 780 imágenes de ecografía mamaria a 28x28 píxeles. El autor documenta que el dataset presenta problemas de contaminación: según Pawlowska et al. (2023), 155 imágenes son copias de otras dentro de la colección (19% de las 780), ocho imágenes de lesiones aparecen tanto en el conjunto benigno como en el maligno, y 70 imágenes muestran estructuras distintas a la mama. Una medición propia del autor sobre el archivo npz identifica exactamente un par duplicado a nivel de píxel entre train y test a 28x28: train[115] etiquetado como maligno y test[76] etiquetado como benigno. El autor indica que el modelo incorporó pérdida ponderada por clase y selección de modelo basada en AUC tras una fase inicial en la que el estudiante era un predictor constante.

## Capacidades

- Clasificación binaria de imágenes de ecografía mamaria (benigno/maligno) a 14x14 píxeles.
- Evaluación bajo cifrado homomórfico CKKS, lo que permite inferencia sobre datos cifrados.
- Ejecución en navegador mediante ONNX Runtime Web.
- Destilación de conocimiento desde un profesor de mayor tamaño (11,17M de parámetros) con una concordancia medida de 0,826923.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Demostración de inferencia con preservación de privacidad: el modelo puede evaluarse bajo CKKS en el navegador, permitiendo clasificar imágenes médicas sin que los datos se descifren en el servidor, lo que resulta adecuado para escenarios de cumplimiento normativo estricto.
- Prueba de concepto de federated learning médico: sirve como modelo estudiante en un pipeline de `medical_fl` donde la agregación de modelos se realiza sobre datos cifrados, demostrando la viabilidad técnica del flujo completo.
- Validación de arquitecturas destiladas para cifrado homomórfico: investigadores pueden usar este modelo como referencia para estudiar el equilibrio entre tamaño de parámetros (3.226) y viabilidad computacional bajo CKKS.
- Docencia y experimentación con MedMNIST: el modelo es lo suficientemente pequeño como para ejecutarse en entornos con recursos limitados, lo que facilita la reproducción de experimentos de clasificación binaria en BreastMNIST.
- Integración en aplicaciones web de demostración: gracias a ONNX Runtime Web, puede desplegarse en el navegador para mostrar el funcionamiento de un clasificador médico cifrado sin infraestructura de servidor dedicada.
- Evaluación de robustez ante contaminación de datos: el modelo y su documentación permiten estudiar el impacto de duplicados y etiquetas conflictivas en datasets médicos pequeños, como el par train[115]/test[76] identificado por el autor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| agreement (con el profesor) | 0,826923 |
| AUC | 0,788221 |
| disagreement_on_positives | 0,149123 |
| majority_class_rate | 0,730769 |
| metric_delta | 0,096154 |
| metric_delta_pp | 9,6154 pp |
| n_classes_predicted | 2 |
| n_eval | 156 |
| student_metric | 0,769231 |
| student_params | 3.226 |
| teacher_metric | 0,865385 |
| teacher_params | 11.171.266 |

El autor compara estos resultados con el baseline publicado de ResNet-18 a 28 píxeles en MedMNIST v2 (AUC 0,901, ACC 0,863) y con el techo publicado de Google AutoML Vision (AUC 0,919). El modelo queda muy por debajo del baseline, y el autor atribuye la brecha a una decisión de representación (3.226 parámetros sobre entrada de 14x14) y no a una limitación criptográfica. Además, documenta que antes de añadir pérdida ponderada por clase y selección basada en AUC, el estudiante era un predictor constante con accuracy 0,730769 exactamente igual a la tasa de la clase mayoritaria y AUC 0,354, por debajo del azar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización, dado el tamaño de 3.226 parámetros y el formato ONNX.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, incluidos navegadores mediante ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime (CPU/GPU), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la evaluación bajo CKKS introduce una sobrecarga computacional no cuantificada en la documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-medical-breastmnist-ckks-student | 3.226 | 14x14 px | 0,788 | cc-by-4.0-asserted-by-medmnist | Hugging Face |
| ResNet-18 @28px (MedMNIST v2) | no disponible en la información | 28x28 px | 0,901 | no disponible | Referencia publicada |
| Google AutoML Vision (MedMNIST v2) | no disponible en la información | 28x28 px | 0,919 | no disponible | Referencia publicada |

No se dispone de información sobre otros modelos comparables de la misma categoría (CNN destiladas para CKKS) en la documentación proporcionada.

## Limitaciones y advertencias

- Rendimiento muy inferior al baseline publicado: AUC de 0,788 frente a 0,901 de ResNet-18 en MedMNIST v2.
- El modelo colapsó a un predictor constante en una fase anterior del entrenamiento; el autor advierte que una accuracy igual a la tasa de la clase mayoritaria es señal de que el modelo no ha aprendido.
- La entrada de 14x14 píxeles es una decisión de representación que limita la capacidad del modelo, no una restricción criptográfica.
- Contaminación del dataset: el autor documenta duplicados y etiquetas conflictivas en BreastMNIST, incluido un par train[115]/test[76] que el modelo no puede acertar.
- Licencia ambigua: MedMNIST se licencia como CC BY 4.0, pero el autor señala que los autores de BUSI no publican licencia alguna, y que la petición de cita no constituye una concesión de derechos.
- El modelo no es el profesor en texto plano; sus métricas deben leerse contra el profesor y no contra la literatura publicada.
- No dispone de capacidades de texto, razonamiento, código ni multilingües.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí riesgo de clasificación errónea en un dominio médico sensible.
- No se han publicado resultados de latencia o throughput bajo CKKS en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-medical-breastmnist-ckks-student
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- MedMNIST: https://medmnist.com/
- Paper MedMNIST v2: Yang et al., Scientific Data 10:41 (2023)
- Paper MedMNIST Classification Decathlon: Yang, Shi & Ni, IEEE ISBI 2021
- Paper BUSI: Al-Dhabyani et al., Data in Brief 28:104863 (2020)
- Paper sobre inferencia HE en radiografías de tórax: Kim et al., arXiv:2506.15258
- Carta al editor sobre contaminación de BUSI: Pawlowska, Karwat & Zolek, Data in Brief 48:109247 (2023), PMC10293973
- Documentación de verificación del proyecto: docs/deliverable-verification.md (en el repositorio)
- Investigación sobre colapso del estudiante: references/medical-student-collapse-investigation.md (en el repositorio)
