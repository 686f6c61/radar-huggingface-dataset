# marconilabmak/hash24-brain-resnet50

## Resumen

HASH24 · brain · resnet50 es un clasificador de imagen médica desarrollado por marconilabmak (proyecto HASH) que identifica tres subplanos cerebrales fetales en ecografías obstétricas en modo B: trans-thalamic, trans-cerebellum y trans-ventricular. Se trata de un fine-tuning de `microsoft/resnet-50`, una CNN de 23,5 millones de parámetros, entrenado sobre el split de entrenamiento del dataset HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con equipos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2.

El modelo resuelve un problema de clasificación cerrada en tres clases sobre fotogramas de ecografía fetal, pensado como componente de benchmarking de IA para ecografía point-of-care en el proyecto HASH. Su relevancia radica en que publica una evaluación interna y externa con intervalos de confianza del 95 % obtenidos por bootstrap a nivel de paciente, lo que permite valorar de forma realista su capacidad de generalización a otros centros y dispositivos.

No es un modelo de propósito general: no genera texto, no soporta tool calling ni razonamiento multi-paso. Es un clasificador de imagen de dominio muy restringido, con una licencia restrictiva y una advertencia explícita de uso exclusivamente en investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales), fine-tuning de `microsoft/resnet-50` |
| Parámetros totales | 23.567.299 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica: clasificación de imagen) |
| Licencia | marconi-lab-restricted (`license: other`) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar de 50 capas con bloques residuales, adaptada a clasificación de imagen con tres clases de salida. La entrada es un fotograma 2D de ecografía en modo B, preprocesado en cuatro pasos: recorte al contenido no negro (píxel > 10), conversión a escala de grises replicada en tres canales, relleno a cuadrado con negro y redimensionado bilineal a 224×224, y normalización por canal con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225]. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para reproducir el pipeline en inferencia.

El entrenamiento se realizó con AdamW (lr 0,0003, weight decay 0,05, schedule coseno, warmup 0,1), batch size 32, pérdida de entropía cruzada con pesos inversos a la frecuencia de clase, y aumento de datos consistente en rotación ±10°, random resized crop (escala 0,85–1), flip horizontal y variación de brillo/contraste ±15 %. Se ejecutaron 26 épocas sobre un máximo de 50 con early stopping (paciencia 8 sobre macro-F1 de validación), semilla 42 y una NVIDIA L4. El dataset de entrenamiento contiene 113 imágenes trans-thalamic, 48 trans-cerebellum y 98 trans-ventricular; la validación, 32, 17 y 36 respectivamente, con splits a nivel de paciente estratificados por dispositivo. No se menciona RLHF, DPO ni ningún tipo de ajuste por preferencias.

## Capacidades

- Clasificación de imagen en tres clases: trans-thalamic, trans-cerebellum y trans-ventricular.
- Salida de probabilidades por clase mediante softmax sobre los logits.
- Procesamiento de fotogramas 2D de ecografía obstétrica en modo B.
- Preprocesado reproducible incluido en el repositorio (`hash_preprocessing.py`, `preprocessing.json`).
- Integración con la librería `transformers` mediante `AutoModelForImageClassification`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües.

## Casos de uso

- Benchmarking de IA en ecografía point-of-care: el modelo sirve como línea base reproducible dentro del proyecto HASH para comparar clasificadores de subplanos cerebrales fetales sobre el mismo split y las mismas métricas.
- Selección automática de fotogramas en un pipeline de captura: dado un flujo de fotogramas de una ecografía obstétrica, el clasificador puede etiquetar cada fotograma por subplano y filtrar los que corresponden a la vista buscada antes de pasarlos a un revisor humano.
- Control de calidad de adquisición en estudios retrospectivos: sobre un archivo de ecografías de un centro, permite estimar la distribución de subplanos capturados y detectar sesgos de adquisición por dispositivo.
- Investigación en generalización entre centros: las evaluaciones externas sobre `hash_2025` y `fetal_planes_db` permiten estudiar cómo degrada el rendimiento al cambiar de dispositivo y de población.
- Etiquetado asistido para curación de datasets: las probabilidades del modelo pueden usarse como preetiquetado para que un experto confirme o corrija, reduciendo el coste de anotación en nuevos conjuntos de ecografía fetal.
- Docencia y formación en imagen médica: el modelo y su pipeline de preprocesado sirven como ejemplo completo de fine-tuning de una CNN sobre datos clínicos con evaluación por bootstrap a nivel de paciente.
- Análisis de sensibilidad por clase en estudios de sesgo: las métricas por clase publicadas en `eval/` permiten analizar el comportamiento diferencial entre subplanos, relevante para investigar disparidades en datos de África subsahariana.

## Benchmarks y rendimiento

Resultados publicados en la model card. Los valores son estimaciones puntuales con intervalos de confianza del 95 % por bootstrap a nivel de paciente (1.000 remuestreos).

Validación interna (HASH 2024 validation): accuracy 0,659, balanced accuracy 0,627, macro-F1 0,637.

Resultados primarios (split de test interno y splits de test externos):

| Conjunto | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 105 | 0,505 (0,431–0,570) | 0,496 (0,414–0,576) | 0,495 (0,401–0,573) | 0,496 (0,414–0,576) | 0,735 (0,694–0,772) | 0,723 (0,651–0,788) | 0,218 (0,096–0,326) |
| hash_2025 | primary | native | 31 | 0,548 (0,387–0,706) | 0,513 (0,378–0,623) | 0,403 (0,289–0,494) | 0,513 (0,378–0,623) | 0,792 (0,718–0,869) | 0,817 (0,693–0,921) | 0,301 (0,115–0,478) |
| fetal_planes_db | primary | native | 595 | 0,375 (0,336–0,416) | 0,416 (0,376–0,461) | 0,378 (0,339–0,418) | 0,416 (0,376–0,461) | 0,686 (0,665–0,707) | 0,606 (0,570–0,642) | 0,076 (0,022–0,132) |

Resultados secundarios (conjuntos externos completos, todos los splits):

| Conjunto | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| hash_2025 | secondary | native | 166 | 0,512 (0,442–0,584) | 0,463 (0,396–0,533) | 0,454 (0,373–0,535) | 0,463 (0,396–0,533) | 0,739 (0,703–0,776) | 0,732 (0,669–0,791) | 0,217 (0,111–0,329) |
| fetal_planes_db | secondary | native | 2893 | 0,409 (0,390–0,428) | 0,452 (0,431–0,472) | 0,411 (0,392–0,431) | 0,452 (0,431–0,472) | 0,699 (0,688–0,709) | 0,639 (0,622–0,655) | 0,117 (0,089–0,143) |

Las matrices de confusión, curvas ROC, diagramas de fiabilidad e informes por clase están en el directorio `eval/` del repositorio; la tabla completa en `summary.csv` y los detalles de la ejecución en `run_info.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 23,5 millones de parámetros en fp32 el peso ocupa aproximadamente 94 MB, y el tamaño total del repositorio es de 0,1 GB, por lo que la inferencia cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4; para inferencia no se especifica GPU concreta.
- Cabe en GPU consumer: sí, por tamaño de pesos; no se detallan modelos concretos.
- Opciones de despliegue: librería `transformers` con `AutoModelForImageClassification`; el tag `endpoints_compatible` indica compatibilidad con los endpoints gestionados de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El modelo se presenta como una línea base del proyecto HASH y la model card no incluye comparaciones con otros clasificadores de subplanos cerebrales fetales.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marconilabmak/hash24-brain-resnet50 | 23,5 M | no disponible | macro-F1 0,495 en test interno; 0,378 en fetal_planes_db | marconi-lab-restricted | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente en investigación: la model card indica explícitamente que no es un dispositivo médico, no ha sido validada de forma prospectiva y no debe usarse para decisiones clínicas.
- Rendimiento bajo en test interno: accuracy 0,505 y macro-F1 0,495, con kappa de Cohen de 0,218, lo que indica una concordancia débil con la etiqueta de referencia.
- Degradación fuerte en datos externos: sobre `fetal_planes_db` la accuracy cae al 0,375 (primario) y al 0,409 (secundario completo), con kappa de 0,076 y 0,117 respectivamente.
- Dataset de entrenamiento muy pequeño y desbalanceado: 259 imágenes de entrenamiento en total, con la clase trans-cerebellum representada por solo 48 imágenes.
- Dominio restringido: solo fotogramas 2D de ecografía obstétrica en modo B de un único centro (Kisenyi Health Centre IV, Kampala) y tres dispositivos concretos; no se garantiza su comportamiento en otros equipos, protocolos o poblaciones.
- Riesgo de alucinación de clase: al ser un clasificador cerrado de tres clases, siempre asigna una de las tres etiquetas con probabilidades, incluso ante imágenes fuera de dominio.
- Restricciones de licencia: la licencia `marconi-lab-restricted` (`license: other`) no detalla en la información disponible los términos de uso comercial; debe consultarse el texto completo antes de cualquier uso más allá de la investigación.
- Sesgos: la model card incluye una sección de limitaciones y sesgos, pero su contenido no está disponible en la información proporcionada.
- Requiere aplicar exactamente el preprocesado documentado (recorte, escala de grises, relleno cuadrado, redimensionado a 224×224 y normalización con media y desviación concretas); desviarse de él invalida las métricas publicadas.
- No debe usarse sin un experto humano en el bucle, según la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-brain-resnet50
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/microsoft/resnet-50
