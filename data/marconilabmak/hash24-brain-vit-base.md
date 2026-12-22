# marconilabmak/hash24-brain-vit-base

## Resumen

HASH24 · brain · vit-base es un modelo de clasificacion de imagenes por vision transformer (ViT) afinado para clasificar subplanos cerebrales fetales en ecografias obstetricas 2D en modo B. Lo desarrolla el proyecto HASH (marconilabmak) y parte del checkpoint `google/vit-base-patch16-224-in21k`, afinado sobre el split de entrenamiento del dataset HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con equipos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2.

El modelo resuelve una tarea de clasificacion de tres clases: trans-thalamic, trans-cerebellum y trans-ventricular, exclusivamente sobre imagenes de cerebro fetal. Su relevancia es metodologica: forma parte de un benchmark de IA para ecografia point-of-care en entornos de bajos recursos, con evaluacion interna y externa (HASH 2025 y fetal_planes_db) y con intervalos de confianza por bootstrap a nivel de paciente.

Es un modelo pequeno (85,8 millones de parametros, repo de 0,3 GB) y de uso exclusivamente investigador: no es un dispositivo medico y no ha sido validado prospectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolucion 224×224, preentrenado en ImageNet-21k) |
| Parametros totales | 85.800.963 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada 224×224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | other / marconi-lab-restricted |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un ViT-Base estandar con parches de 16×16 y entrada de 224×224, inicializado desde `google/vit-base-patch16-224-in21k` y adaptado a una cabeza de clasificacion de tres clases. El preprocesado de inferencia es parte integral del modelo: recorte al contenido no negro (pixel > 10), conversion a escala de grises replicada en tres canales, padding a cuadrado, redimensionado bilineal a 224×224 y normalizacion por canal con media 0,5 y desviacion 0,5. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para reproducir exactamente ese pipeline.

El afinado se hizo con AdamW (lr 5e-05, weight decay 0,05, schedule coseno, warmup 0,1), batch 32, hasta 50 epocas con early stopping (paciencia 8 sobre macro-F1 de validacion), entropia cruzada con pesos inversos a la frecuencia de clase, aumento de datos con rotacion ±10 grados, random resized crop (escala 0,85-1), flip horizontal y brillo/contraste ±15%, semilla 42 y 21 epocas ejecutadas en una NVIDIA L4. Los splits son a nivel de paciente y estratificados por dispositivo. El conjunto de entrenamiento tiene 113 imagenes trans-thalamic, 48 trans-cerebellum y 98 trans-ventricular; validacion con 32, 17 y 36 imagenes respectivamente. La seleccion de modelo uso solo el split de validacion de 2024.

## Capacidades

- Clasificacion de imagenes de ecografia fetal en modo B en tres subplanos cerebrales: trans-thalamic, trans-cerebellum y trans-ventricular.
- Salida de probabilidades por clase (softmax sobre los logits), apta para umbralizacion o analisis de confianza.
- Procesamiento de imagenes en escala de grises replicadas a tres canales, con pipeline de preprocesado propio incluido en el repositorio.
- Inferencia via `transformers` (`AutoModelForImageClassification`) y compatible con endpoints de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general fuera de ecografia ni capacidades multilingues.

## Casos de uso

- Benchmark de investigacion en IA para ecografia point-of-care: el modelo sirve como referencia reproducible (semilla 42, splits a nivel de paciente, pesos de clase) para comparar futuros clasificadores de subplanos cerebrales fetales en entornos de bajos recursos.
- Seleccion automatica de fotogramas en revision de barrido ecografico: dado un barrido de ecografia obstetrica, el modelo puntua cada fotograma con la probabilidad de cada subplano, lo que permite a un investigador priorizar los fotogramas candidatos a revision por un experto humano.
- Control de calidad de adquisicion en estudios de campo: al evaluar la distribucion de predicciones sobre un lote de imagenes de un centro, se detectan sesgos de adquisicion o clases infrarrepresentadas antes de entrenar modelos aguas abajo.
- Estudio de generalizacion entre dispositivos y centros: con evaluacion separada en HASH 2025 y fetal_planes_db, el modelo permite cuantificar la caida de rendimiento al cambiar de equipo (Mindray frente a Philips) o de sitio, un analisis habitual en validacion externa de IA medica.
- Docencia y formacion en clasificacion de planos fetales: como herramienta de apoyo en laboratorio para ilustrar la variabilidad entre subplanos y discutir curvas ROC, matrices de confusion y calibracion.
- Investigacion sobre calibracion y confianza en modelos medicos: el repositorio incluye diagramas de fiabilidad y evaluaciones con intervalos de confianza por bootstrap, utiles para estudiar cuando un clasificador de imagen medica debe abstenerse.

## Benchmarks y rendimiento

Resultados publicados en la model card. Los valores son estimaciones puntuales con intervalos de confianza del 95% obtenidos por bootstrap a nivel de paciente (1.000 remuestreos). Vista "native": mismo espacio de etiquetas que el modelo.

Resultados primarios (split de test interno y splits de test externos):

| Conjunto | Ambito | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|
| internal | interno | 105 | 0,667 (0,587-0,741) | 0,613 (0,529-0,703) | 0,628 (0,531-0,716) | 0,613 (0,529-0,703) | 0,814 (0,770-0,856) | 0,783 (0,713-0,848) | 0,455 (0,321-0,582) |
| hash_2025 | primario | 31 | 0,516 (0,355-0,677) | 0,529 (0,451-0,600) | 0,392 (0,278-0,488) | 0,529 (0,451-0,600) | 0,790 (0,728-0,864) | 0,872 (0,741-0,971) | 0,289 (0,134-0,459) |
| fetal_planes_db | primario | 595 | 0,555 (0,512-0,596) | 0,478 (0,434-0,521) | 0,487 (0,438-0,532) | 0,478 (0,434-0,521) | 0,730 (0,706-0,752) | 0,671 (0,637-0,705) | 0,213 (0,142-0,281) |

Resultados secundarios (conjuntos externos completos, todos los splits):

| Conjunto | Ambito | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|
| hash_2025 | secundario | 166 | 0,590 (0,518-0,667) | 0,576 (0,509-0,644) | 0,572 (0,491-0,649) | 0,576 (0,509-0,644) | 0,792 (0,759-0,826) | 0,782 (0,729-0,839) | 0,372 (0,269-0,480) |
| fetal_planes_db | secundario | 2893 | 0,560 (0,540-0,579) | 0,477 (0,458-0,497) | 0,486 (0,465-0,508) | 0,477 (0,458-0,497) | 0,728 (0,717-0,739) | 0,690 (0,674-0,705) | 0,211 (0,178-0,246) |

Mejor resultado en validacion HASH 2024: accuracy 0,694, balanced accuracy 0,672, macro-F1 0,675. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 350 MB en fp32 (85,8 millones de parametros a 4 bytes) mas el coste de activaciones de un ViT-Base a 224×224, del orden de 1-2 GB en total con batch pequeno.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en NVIDIA L4, pero el modelo cabe sobradamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (libreria nativa), endpoints de Hugging Face (tag `endpoints_compatible`), exportacion a ONNX o TorchScript para servidores de inferencia; no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas en la informacion disponible. Como referencias de la misma categoria (clasificacion de imagenes medicas con ViT-Base afinado):

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marconilabmak/hash24-brain-vit-base | 85,8 M | 224×224 | Subplanos cerebrales fetales (3 clases) | marconi-lab-restricted | Hugging Face |
| google/vit-base-patch16-224-in21k | 86,6 M | 224×224 | Clasificacion generica ImageNet-21k | Apache 2.0 | Hugging Face |
| Modelos ViT-Base afinados en fetal_planes_db | no disponible | 224×224 | Clasificacion de planos fetales | no disponible | no disponible |

La comparativa cuantitativa con alternativas de la misma tarea no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo medico, no ha sido validado prospectivamente y no debe usarse para decisiones clinicas.
- Rendimiento moderado: accuracy de 0,667 en test interno y de 0,516-0,555 en los conjuntos externos primarios; kappa de 0,455 en interno y de 0,213-0,289 en externos, lo que indica acuerdo bajo con la etiqueta de referencia.
- Caida clara de generalizacion fuera del dominio: el macro-F1 baja de 0,628 (interno) a 0,392 (hash_2025) y 0,487 (fetal_planes_db).
- Tamano de muestra limitado: solo 259 imagenes de entrenamiento y 85 de validacion, con 48 imagenes en la clase trans-cerebellum, lo que aumenta la varianza de las estimaciones.
- Sesgo de dominio: entrenado con datos de un unico centro (Kisenyi Health Centre IV, Kampala) y tres dispositivos concretos (Mindray DC-N3, Mindray DP-10, Philips Lumify C5-2); no hay garantia fuera de ese contexto.
- Entrada restringida: solo imagenes 2D en modo B de cerebro fetal; cualquier otro tipo de imagen o plano queda fuera del alcance.
- Riesgo de alucinacion/clasificacion erronea: al ser un clasificador, puede asignar alta confianza a clases incorrectas; se recomienda revision humana en el bucle.
- Licencia restrictiva `marconi-lab-restricted` (etiqueta `other`): las condiciones exactas de uso comercial no estan detalladas en la informacion disponible; hay que consultar al autor antes de cualquier uso fuera de investigacion.
- No se han publicado datos de calibracion ni de rendimiento en poblaciones distintas de las evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-brain-vit-base
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Evaluaciones detalladas: carpeta `eval/` del repositorio del modelo (incluye `summary.csv`, matrices de confusion, curvas ROC y diagramas de fiabilidad)
- Scripts de preprocesado: `hash_preprocessing.py` y `preprocessing.json` en el repositorio del modelo
