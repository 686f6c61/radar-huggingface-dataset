# marconilabmak/hash24-plane-vit-base

## Resumen

HASH24 · plane · vit-base es un modelo de clasificación de imágenes por visión Transformer (ViT) desarrollado por marconilabmak para la clasificación de planos estándar en ecografía obstétrico-fetal. Se trata de un ajuste fino de `google/vit-base-patch16-224-in21k` sobre el split de entrenamiento del dataset HASH Kisenyi 2024, con 9 clases del etiquetado HASH (abdomen, brain, femur, thorax, cervix, other, spine, placenta y heart_rate).

El modelo resuelve una tarea concreta de salud materno-fetal: asignar a un fotograma 2-D en modo B de ecografía obstétrica la probabilidad de pertenecer a cada uno de los planos estándar. Su relevancia radica en que se ha evaluado no solo en el split interno de test, sino también en datasets externos nunca usados para entrenamiento ni selección (hash_2025 y fetal_planes_db), lo que permite estimar su generalización real.

Con 85.805.577 parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto y desplegable en GPU de gama media. La model card advierte explícitamente de que es de uso exclusivamente investigador y no un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224×224), fine-tuned desde `google/vit-base-patch16-224-in21k` |
| Parametros totales | 85.805.577 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de imagen; sin capacidades de texto) |
| Licencia | marconi-lab-restricted (campo `license: other` en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `google/vit-base-patch16-224-in21k` y se ajusta mediante fine-tuning supervisado sobre el dataset `marconilabmak/hash-kisenyi-2024-ultrasound-planes`, recogido en el Kisenyi Health Centre IV (Kampala, Uganda) en julio de 2024 con dispositivos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2. Los splits son a nivel de paciente (ningún paciente aparece en más de un split) y están estratificados por dispositivo.

El procedimiento de entrenamiento usa AdamW con learning rate 5e-05, weight decay 0,05, schedule coseno y warmup de 0,1; batch size 32; máximo de 50 épocas con early stopping (paciencia 8 sobre macro-F1 de validación); pérdida de entropía cruzada con pesos inversos a la frecuencia de clase; y aumentos de datos de rotación ±10°, random resized crop (escala 0,85–1), flip horizontal y brillo/contraste ±15%. Se ejecutaron 20 épocas con semilla 42 en una NVIDIA L4. El preprocesado de inferencia (recorte a contenido no negro con píxel > 10, conversión a escala de grises replicada en 3 canales, padding cuadrado y resize bilineal a 224×224, normalización con media y desviación 0,5) está incluido en el repositorio mediante `hash_preprocessing.py` y `preprocessing.json`.

## Capacidades

- Clasificación de imágenes de ecografía obstétrica en 9 clases del etiquetado HASH: abdomen, brain, femur, thorax, cervix, other, spine, placenta y heart_rate.
- Salida de probabilidades por clase (softmax sobre 9 logits), apta para umbralización y análisis de confianza.
- Evaluación publicada en vistas restringidas: core4 (abdomen/brain/femur/thorax) y native/native_open/native_restricted.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de la clasificación de imagen.

## Casos de uso

- Triaje de planos en investigación de ecografía point-of-care: el modelo asigna probabilidades sobre los 9 planos estándar a cada fotograma, permitiendo a investigadores del proyecto HASH filtrar y organizar grandes volúmenes de capturas antes de la revisión experta.
- Benchmarking de IA en salud materna: sirve como línea base reproducible (semilla 42, hiperparámetros documentados) para comparar futuros modelos de clasificación de planos en los mismos splits internos y externos.
- Auditoría de calidad de adquisición en estudios de campo: al clasificar fotogramas en planos estándar y "other", permite detectar capturas fuera de protocolo en datasets recogidos con dispositivos de bajo coste como Mindray DP-10 o Philips Lumify.
- Selección de subconjuntos para anotación: las probabilidades por clase permiten priorizar qué imágenes revisar manualmente (por ejemplo, clases minoritarias como heart_rate con 33 imágenes de entrenamiento) en flujos de etiquetado activo.
- Evaluación de generalización entre centros y dispositivos: los resultados en fetal_planes_db y hash_2025 permiten estudiar la degradación del rendimiento al cambiar de sitio o de equipo, un problema habitual en imagen médica.
- Docencia y prototipado en visión médica: por su tamaño (85,8 M de parámetros, 0,3 GB) y su integración directa con `transformers`, es adecuado para demostraciones de fine-tuning y evaluación con intervalos de confianza bootstrap a nivel de paciente.

## Benchmarks y rendimiento

Resultados publicados en la model card. Los valores son estimaciones puntuales con intervalos de confianza del 95 % obtenidos por bootstrap a nivel de paciente (1.000 remuestreos).

| Eval set | Scope | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 435 | 0,823 (0,787–0,863) | 0,804 (0,764–0,845) | 0,773 (0,729–0,817) | 0,966 (0,956–0,975) | 0,790 (0,747–0,836) |
| internal | internal | core4 | 278 | 0,971 (0,949–0,989) | 0,955 (0,922–0,984) | 0,961 (0,930–0,986) | 0,997 (0,993–1,000) | 0,958 (0,927–0,984) |
| hash_2025 | primary | native | 127 | 0,756 (0,675–0,832) | 0,796 (0,727–0,855) | 0,745 (0,653–0,816) | 0,968 (0,949–0,984) | 0,712 (0,625–0,800) |
| hash_2025 | primary | core4 | 72 | 0,875 (0,800–0,943) | 0,868 (0,788–0,934) | 0,829 (0,721–0,915) | 0,978 (0,953–0,996) | 0,810 (0,705–0,907) |
| fetal_planes_db | primary | native | 2395 | 0,758 (0,732–0,788) | 0,758 (0,737–0,778) | 0,706 (0,679–0,734) | 0,946 (0,938–0,953) | 0,689 (0,654–0,726) |
| fetal_planes_db | primary | core4 | 1313 | 0,953 (0,940–0,964) | 0,953 (0,940–0,965) | 0,931 (0,913–0,946) | 0,995 (no disponible en el extracto) | no disponible en el extracto |

Mejor validación sobre HASH 2024 validation: accuracy 0,833, balanced accuracy 0,822, macro-F1 0,804. La especificidad macro y la sensibilidad macro por conjunto están detalladas en la model card (por ejemplo, especificidad macro 0,978 en internal/native y 0,948 en fetal_planes_db/native).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos más activaciones; en fp16/bf16 alrededor de 0,17 GB de pesos. Con batch pequeño cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento), así como A100, H100, RTX 4090, RTX 3090 o T4 para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `AutoModelForImageClassification`, exportación a ONNX o TorchScript, y servidores de inferencia estándar compatibles con modelos de visión; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (orientados a LLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos de clasificación de planos ecográficos en la información disponible. Como referencia estructural, el modelo base del que deriva es:

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| HASH24 · plane · vit-base | 85.805.577 | Clasificación de 9 planos de ecografía fetal | marconi-lab-restricted | Hugging Face (`marconilabmak/hash24-plane-vit-base`) |
| google/vit-base-patch16-224-in21k | ~86 M | Clasificación de imágenes genérica (ImageNet-21k) | Apache 2.0 (según el modelo base original) | Hugging Face (`google/vit-base-patch16-224-in21k`) |

No se dispone de datos de otros clasificadores de planos fetales (por ejemplo, variantes de CNN o ViT entrenadas en fetal_planes_db) en la información proporcionada, por lo que no se incluye comparación de rendimiento.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explícitamente que no es un dispositivo médico, no ha sido validada prospectivamente y no debe usarse para decisiones clínicas.
- Licencia restrictiva `marconi-lab-restricted` (campo `license: other`): deben revisarse las condiciones antes de cualquier uso comercial o redistribución.
- Riesgo de alucinación/clasificación errónea: la accuracy nativa cae a 0,756 en hash_2025 y 0,758 en fetal_planes_db, frente a 0,823 en el test interno; el rendimiento se degrada al cambiar de centro o dispositivo.
- Clases muy desbalanceadas: heart_rate tiene solo 33 imágenes de entrenamiento y 14 de validación, y spine 49/16, lo que limita la fiabilidad en esas clases.
- Dominio restringido: solo fotogramas 2-D en modo B de ecografía obstétrica con el preprocesado documentado; imágenes de otros tipos, sitios o dispositivos pueden quedar fuera de distribución.
- Dependencia del preprocesado: es obligatorio aplicar `base_preprocess` y `to_tensor` con los parámetros de `preprocessing.json`; no hacerlo altera las predicciones.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe emplearse para tareas de generación o razonamiento.
- Sin validación prospectiva ni datos de latencia/throughput publicados, lo que dificulta estimar requisitos de producción en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-plane-vit-base
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Repositorio del modelo (incluye `hash_preprocessing.py` y `preprocessing.json`): https://huggingface.co/marconilabmak/hash24-plane-vit-base/tree/main
