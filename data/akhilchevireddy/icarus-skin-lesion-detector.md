# akhilchevireddy/Icarus-Skin-Lesion-Detector

## Resumen

Icarus Skin Lesion Detector es un modelo de clasificación de imágenes dermatológicas desarrollado por Akhil Chevireddy y Ethan Jauss, orientado al triaje de lesiones cutáneas. Recibe una fotografía de una lesión y devuelve la probabilidad de seis diagnósticos (melanoma, carcinoma basocelular, carcinoma escamoso, nevus, queratosis seborreica y queratosis actínica), además de una probabilidad global de malignidad y un nivel de riesgo en cuatro categorías.

Técnicamente es un ensemble de redes convolucionales (CNN) de torchvision combinadas con un clasificador de bosque aleatorio sobre características extraídas por un embedder, con procesamiento en dos resoluciones (224 y 384 píxeles) y agregación mediante vistas con volteos horizontales y verticales. El paquete de pesos ocupa 2,2 GB.

Su relevancia radica en el enfoque conservador del triaje: el modelo está calibrado para evitar diagnósticos de "no peligroso" ante cualquier duda de cáncer, lo que reduce los falsos negativos a menos de 1 entre 200 casos malignos en los conjuntos de prueba reportados. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de CNN (torchvision) + bosque aleatorio sobre embeddings; entrada en dos resoluciones (224 y 384 px) con agregación de vistas volteadas |
| Parametros totales | No disponible (peso del archivo `model/model.pt`: 2,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiquetas y documentación); el modelo procesa imágenes, no texto |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | PyTorch (`model/model.pt`), cargado con `torch.load`; incluye diccionarios de estado de varios detectores, embedder, bosque aleatorio y metadatos |

## Arquitectura y entrenamiento

El modelo es un ensemble heterogéneo: varios detectores CNN (construidos con `torchvision.models.get_model`, con la última capa del clasificador sustituida por una capa lineal de `n+1` salidas, donde las `n` primeras corresponden a diagnósticos y la última a la probabilidad de malignidad), un embedder CNN sin cabeza de clasificación y un bosque aleatorio de scikit-learn que opera sobre los embeddings. En inferencia se combinan las opiniones de cada componente mediante agregación de probabilidades. La entrada se preprocesa con redimensionado manteniendo proporción, recorte central, normalización con media y desviación estándar de ImageNet, y se evalúan cuatro vistas (original y volteos horizontal, vertical y ambos) cuya salida se promedia.

El entrenamiento utilizó 28.342 imágenes de entrenamiento y 6.883 de validación procedentes de HAM10000, PAD-UFES-20, ISIC Archive, Fitzpatrick17k y MED-NODE. Se empleó el optimizador AdamW, pérdida de entropía cruzada, tamaño de lote 32, tasa de aprendizaje 0,0001 con decaimiento y un máximo de 20 épocas con parada temprana tras 6 épocas sin mejora. El aumento de datos incluyó volteos, rotaciones, recortes y zoom aleatorios, pequeños cambios de color y desenfoque leve. No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Clasificación de imágenes dermatológicas en seis diagnósticos: melanoma (MEL), carcinoma basocelular (BCC), carcinoma escamoso (SCC), nevus (NEV), queratosis seborreica (SEK) y queratosis actínica (ACK).
- Estimación de probabilidad de malignidad como salida adicional del ensemble.
- Asignación de nivel de riesgo en cuatro categorías: "Not dangerous", "Unlikely it is dangerous, but get it checked by a doctor", "Likely dangerous, get it checked by a doctor" y "Highly likely cancer, see a doctor soon".
- Calibración orientada a minimizar falsos negativos: ante cualquier duda de cáncer se evita la categoría "Not dangerous".
- Procesamiento de imágenes en dos resoluciones (224 y 384 píxeles) con agregación por vistas volteadas para robustez ante orientación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Triaje preliminar en aplicaciones de salud móvil: el modelo puede clasificar una fotografía de una lesión cutánea y devolver un nivel de riesgo que oriente al usuario sobre la urgencia de acudir a un dermatólogo, gracias a su calibración conservadora que evita falsos negativos.
- Herramienta de apoyo en consultas de atención primaria: un médico no especialista puede obtener una segunda opinión sobre una lesión antes de decidir la derivación, aprovechando la salida de probabilidad de malignidad y el nivel de riesgo.
- Investigación en dermatología computacional: el ensemble y el bosque aleatorio sobre embeddings permiten reproducir experimentos de clasificación sobre HAM10000, ISIC o Fitzpatrick17k, con pesos y pipeline de preprocesado documentados.
- Evaluación de sesgo por tono de piel: al haberse entrenado con Fitzpatrick17k, el modelo puede emplearse en estudios comparativos de rendimiento entre distintos fototipos, con la advertencia de que las métricas reportadas varían entre conjuntos.
- Sistemas de tamizaje en campañas de prevención: integrado en una aplicación web o móvil, permite procesar lotes de imágenes capturadas en jornadas de concienciación y priorizar las lesiones con mayor probabilidad de malignidad para revisión médica.
- Docencia y formación médica: como ejemplo práctico de ensemble CNN más clasificador clásico, sirve para ilustrar pipelines de visión médica, aumento de datos y calibración orientada a sensibilidad en cáncer.
- Validación de pipelines de imagen médica: el código de carga, preprocesado y agregación de vistas publicado en la model card permite integrar el modelo en pruebas de regresión de sistemas de diagnóstico asistido.

## Benchmarks y rendimiento

Los datos publicados corresponden a la precisión para distinguir cáncer de no cáncer sobre conjuntos de prueba separados, no a métricas multiclase por diagnóstico:

| Conjunto de prueba | Precisión |
|---|---|
| Fitzpatrick17k | 98,3 % |
| PAD-UFES-20 | 85,2 % |
| HAM10000 | 83,1 % |
| MED-NODE | 82,4 % |
| ISIC fotos clínicas | 82,0 % |
| ISIC fotos dermatoscópicas | 80,9 % |

Precisión media reportada: 82,0 %. La model card indica que menos de 1 de cada 200 cánceres fue etiquetado como "Not dangerous" en cualquiera de los conjuntos de prueba. No se publican métricas de sensibilidad, especificidad, AUC, F1 ni exactitud por clase diagnóstica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 2,2 GB, por lo que se requiere al menos esa cantidad de memoria más el margen de activaciones para los detectores y el embedder cargados simultáneamente.
- GPU recomendadas: no se especifican modelos concretos; el código usa `cuda` si está disponible y `cpu` en caso contrario, por lo que funciona en cualquier GPU compatible con PyTorch.
- Cabida en GPU de consumo: probablemente sí en tarjetas con 8 GB o más de VRAM, dado el tamaño del paquete, aunque no hay confirmación oficial.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `torchvision`) y descarga vía `huggingface_hub`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, el modelo se posiciona frente a clasificadores dermatológicos entrenados sobre HAM10000 e ISIC, pero no hay datos comparativos oficiales en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Icarus Skin Lesion Detector | No disponible (2,2 GB de pesos) | No aplica | 80,9–98,3 % en detección cáncer/no cáncer según conjunto | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual; no es apta para productos sanitarios comerciales sin acuerdo adicional.
- No es un dispositivo médico: la model card no indica certificación regulatoria; los resultados deben interpretarse como apoyo, nunca como diagnóstico definitivo.
- Riesgo de alucinación o clasificación errónea: aunque la calibración reduce falsos negativos, la precisión media es del 82,0 % y baja hasta el 80,9 % en dermatoscopia ISIC, por lo que existen errores de clasificación.
- Variabilidad entre conjuntos: el rendimiento oscila entre el 98,3 % en Fitzpatrick17k y el 80,9 % en ISIC dermatoscópico, lo que sugiere sensibilidad a la distribución de las imágenes.
- Sesgos potenciales: el entrenamiento con múltiples conjuntos puede introducir sesgos por fototipo de piel, tipo de cámara y condiciones de iluminación; no se publican métricas desagregadas por subgrupo.
- Limitaciones de entrada: el pipeline espera imágenes RGB con preprocesado específico (redimensionado, recorte central, normalización ImageNet); imágenes fuera de ese formato pueden degradar el rendimiento.
- Documentación incompleta: no se detallan parámetros totales, métricas por clase, requisitos de VRAM ni latencias, lo que dificulta la planificación de producción.
- Sin soporte de texto ni multilingüe: el modelo solo procesa imágenes; las etiquetas y la documentación están en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhilchevireddy/Icarus-Skin-Lesion-Detector
- Notebook de Colab: https://colab.research.google.com/github/DaFloof/Icarus-Skin-Lesion-Detector/blob/main/Icarus_Colab.ipynb
- Repositorio GitHub: https://github.com/DaFloof/Icarus-Skin-Lesion-Detector
