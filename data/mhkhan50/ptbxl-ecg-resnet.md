# MHkhan50/ptbxl-ecg-resnet

## Resumen

ptbxl-ecg-resnet es una red residual unidimensional compacta (aproximadamente 0,19 millones de parámetros) desarrollada por MHkhan50 para clasificar electrocardiogramas (ECG) de 10 segundos y 12 derivaciones a 100 Hz en las cinco superclases diagnósticas de PTB-XL: NORM (ECG normal), MI (infarto de miocardio), STTC (cambios ST/T), CD (trastorno de conducción) e HYP (hipertrofia). El modelo resuelve un problema de clasificación multietiqueta sobre señal médica, con un mecanismo de predicción selectiva que permite abstenerse y derivar registros a revisión experta cuando la confianza es baja.

La relevancia del modelo radica en su extrema eficiencia: con menos de 200.000 parámetros alcanza un AUROC macro de 0,925 en el fold de test oficial de PTB-XL (2.158 registros), un resultado comparable al de redes mucho mayores. Es un ejemplo de ingeniería de modelos pequeños para dominios especializados, con evaluación rigurosa a cinco semillas, intervalos de confianza a nivel de paciente y exportación a ONNX que permite ejecución en navegador.

El modelo se distribuye con licencia CC-BY-4.0 y está etiquetado explícitamente como "research only, not a medical device": sus salidas son puntuaciones frente a las etiquetas de PTB-XL, no diagnósticos clínicos, y no deben usarse para atención al paciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual 1D (ECGResNet), canales (32, 64, 128), dropout 0.2 |
| Parametros totales | Aproximadamente 0,19 M (190.000) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 12 derivaciones x 1000 muestras (10 s a 100 Hz) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en float32 y exportación ONNX) |
| Idiomas soportados | No aplica (modelo de señal, no de texto) |
| Licencia | CC-BY-4.0 (con restricción de uso: solo investigación, no dispositivo médico) |
| Formato de pesos | PyTorch (`.pt`, diccionario con `model_state_dict`, `model_name`, `config`, `labels`) y ONNX (opset 17) |
| Entrada | Tensor 1 x 12 x 1000, normalizado por derivación (media y desviación típica de entrenamiento en mV) |
| Salida | 5 logits (aplicar sigmoid para obtener probabilidades por superclase) |
| Metrica principal | AUROC macro 0,925 en fold 10 (test oficial) |
| Semilla publicada | 23 (menor pérdida de validación: 0,2662) |

## Arquitectura y entrenamiento

El modelo es una red residual unidimensional (1D ResNet) con tres bloques de canales crecientes (32, 64, 128) y dropout de 0,2, diseñada específicamente para señales ECG de 12 derivaciones muestreadas a 100 Hz durante 10 segundos (1000 puntos por derivación). La salida son cinco logits independientes con función de pérdida de entropía cruzada binaria, lo que permite clasificación multietiqueta (un registro puede tener varias superclases simultáneamente).

El entrenamiento se realizó sobre PTB-XL 1.0.3 (Wagner et al., 2020, *Scientific Data* 7:154), usando los folds oficiales por paciente: folds 1-8 para entrenamiento (17.084 registros), fold 9 para validación (2.146) y fold 10 para test (2.158), sin pacientes compartidos entre particiones. Se entrenaron cinco semillas (17, 23, 31, 47, 59) con AdamW, tasa de aprendizaje 1e-3, weight decay 1e-4, batch 32 y parada temprana sobre pérdida de validación (paciencia 5, máximo 40 épocas; la semilla 23 se detuvo tras 14 épocas) en una GPU T4 de Kaggle. Los umbrales por etiqueta se seleccionaron en validación y se congelaron. La innovación destacable es la evaluación con predicción selectiva: a un umbral de confianza de 0,8 el modelo etiqueta el 84,5% de los registros y deja el resto para revisión experta.

## Capacidades

- Clasificación multietiqueta de ECG de 12 derivaciones en cinco superclases diagnósticas de PTB-XL (NORM, MI, STTC, CD, HYP).
- Predicción selectiva con regla de abstención: calcula una confianza media a partir de las probabilidades y puede derivar registros a revisión experta.
- Exportación a ONNX (opset 17) con diferencia máxima de aproximadamente 1e-6 frente a los logits de PyTorch, lo que permite inferencia en navegador con ONNX Runtime Web.
- Ejecución en CPU y GPU sin requisitos de memoria significativos, dado el tamaño de 0,19 M de parámetros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de señal, no un modelo de lenguaje.
- No realiza análisis de ritmo ni declaraciones diagnósticas finas: solo las cinco superclases del dataset.

## Casos de uso

- Investigación en clasificación de ECG: el modelo sirve como línea base reproducible y ligera para comparar arquitecturas (1D ResNet frente a 1D CNN) con intervalos de confianza a nivel de paciente y evaluación a cinco semillas.
- Docencia y prototipado en bioingeniería: al tener menos de 200.000 parámetros y exportación ONNX, permite demostrar el ciclo completo de entrenamiento, validación y despliegue en navegador sin infraestructura GPU.
- Filtrado previo en estudios retrospectivos: integrado en pipelines de análisis de cohortes PTB-XL, puede priorizar registros con alta confianza para anotación automática y derivar los de baja confianza (15,5% a umbral 0,8) a revisión.
- Evaluación de predicción selectiva: el mecanismo de abstención lo convierte en un caso de estudio para investigar el compromiso entre cobertura y precisión en clasificación médica.
- Benchmark de eficiencia de modelos pequeños: útil para comparar el rendimiento de redes compactas frente a modelos mayores en tareas de señal, con métricas publicadas (AUROC macro 0,925, F1 macro 0,745).
- Demostración interactiva en web: la Space asociada ejecuta el modelo en el navegador mediante ONNX Runtime Web, útil para divulgación técnica y validación visual de registros de ejemplo.
- Análisis de sensibilidad temporal: el repositorio incluye herramientas para ocluir ventanas de 0,5 s en las doce derivaciones y observar la caída de puntuación, aplicable a estudios de interpretabilidad.

## Benchmarks y rendimiento

Resultados en el fold de test oficial (fold 10, 2.158 registros):

| Metrica | NORM | MI | STTC | CD | HYP | Macro |
|---|---|---|---|---|---|---|
| AUROC | 0,941 | 0,927 | 0,931 | 0,920 | 0,904 | 0,925 |

- F1 macro con umbrales elegidos en validación: 0,745.
- A umbral de confianza 0,8, el modelo etiqueta el 84,5% de los registros y deja el resto sin etiquetar.
- Comparativa del repositorio (ensembles de semillas con 1.000 remuestreos bootstrap a nivel de paciente): 1D ResNet 0,932 [0,924; 0,939] frente a 1D CNN 0,923 [0,915; 0,930]; diferencia +0,009 [+0,007; +0,011].
- El AUROC macro de test de la semilla 23 (0,925) coincide con la media de las cinco semillas (0,925 ± 0,003).
- HYP es la etiqueta más débil (0,904 de AUROC).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en float32 (0,19 M de parámetros), más el coste del tensor de entrada (12 x 1000 en float32, aproximadamente 48 KB). Cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: ninguna en particular; el entrenamiento se realizó en una T4 de Kaggle y la inferencia funciona en CPU, GPU de consumo o incluso en navegador vía ONNX Runtime Web.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU sin problemas.
- Opciones de despliegue: PyTorch (`torch.load(..., weights_only=True)`), ONNX Runtime (incluido ONNX Runtime Web para navegador) y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del modelo (0,19 M de parámetros) y la entrada fija de 12 x 1000, la inferencia es del orden de milisegundos en CPU moderna, aunque no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AUROC macro (PTB-XL fold 10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptbxl-ecg-resnet (este) | ~0,19 M | 12 x 1000 (10 s, 100 Hz) | 0,925 (semilla 23); 0,932 ensemble [0,924; 0,939] | CC-BY-4.0 (solo investigación) | Hugging Face + ONNX + demo web |
| 1D CNN del mismo repositorio | No disponible | 12 x 1000 | 0,923 [0,915; 0,930] | No disponible | Repositorio del autor |
| Modelos mayores de ECG en PTB-XL | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa con datos publicados es frente a la 1D CNN del mismo estudio, con una diferencia de +0,009 de AUROC a favor de la ResNet. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Un solo dataset público de un único centro alemán (grabaciones de 1989-1996), sin validación externa; el rendimiento en otros dispositivos, poblaciones o condiciones de registro es desconocido.
- Solo etiquetas de superclase: no hay ritmo ni declaraciones diagnósticas finas, y las etiquetas son las del dataset, no revisadas por cardiólogos para este trabajo.
- Entrada restringida a 100 Hz, 10 segundos y 12 derivaciones; derivaciones ausentes o intercambiadas y unidades distintas cambian silenciosamente la salida.
- HYP es la etiqueta más débil (AUROC 0,904).
- Riesgo de falsos negativos en infarto: de los 550 registros del fold 10 con etiqueta MI, 107 caen por debajo del umbral de MI, 64 se clasifican como NORM y solo 16 de los 107 se derivan a revisión por la regla de confianza. Una puntuación baja no descarta un infarto.
- Restricción de uso: solo investigación, no es un dispositivo médico; las salidas no son diagnósticos, triaje ni consejo de tratamiento y no deben usarse para atención al paciente.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la etiqueta "research-only" del autor restringe el uso clínico o de producción sanitaria.
- Sesgos conocidos: no disponibles de forma explícita; el entrenamiento en un único centro y período histórico implica riesgo de sesgo poblacional y de equipamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/ptbxl-ecg-resnet
- Demo en navegador (Space): https://huggingface.co/spaces/MHkhan50/ecg-superclass-check
- Repositorio de código, entrenamiento y evaluación: https://github.com/MHKhan50/ptbxl-ecg-superclass-benchmark
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24467013
- Software y resultados (Zenodo): https://doi.org/10.5281/zenodo.24407647
- Dataset PTB-XL (referencia): Wagner et al., 2020, *Scientific Data* 7:154
