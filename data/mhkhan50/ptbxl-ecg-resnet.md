# MHkhan50/ptbxl-ecg-resnet

## Resumen

PTB-XL ECG ResNet es una red residual unidimensional compacta (aproximadamente 0,19 millones de parametros) desarrollada por MHkhan50 que clasifica electrocardiogramas de 12 derivaciones, 10 segundos de duracion y muestreados a 100 Hz en las cinco superclases diagnosticas del dataset PTB-XL: NORM (ECG normal), MI (infarto de miocardio), STTC (cambios ST/T), CD (trastorno de conduccion) y HYP (hipertrofia). El modelo resuelve el problema de la clasificacion multi-etiqueta de senales ECG con un coste computacional minimo, lo que permite ejecutarlo incluso en navegador mediante ONNX Runtime Web.

La relevancia actual del modelo radica en su enfoque de prediccion selectiva: a un umbral de confianza de 0,8 etiqueta el 84,5% de los registros y aparta el resto para revision experta, lo que lo convierte en una referencia util para investigacion sobre modelos ligeros en senales medicas. El checkpoint publicado corresponde a la semilla 23, seleccionada por menor perdida de validacion (0,2662), y alcanza un AUROC macro de 0,925 en el fold de test oficial. Se distribuye con licencia CC-BY-4.0 y esta marcado explicitamente como de uso exclusivamente investigador y no como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual 1D (ECGResNet) con canales (32, 64, 128) y dropout 0,2 |
| Parametros totales | Aproximadamente 0,19 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 12 derivaciones x 1000 muestras (10 s a 100 Hz) |
| Tipos de cuantizacion | No disponible (pesos en float32; exportacion ONNX opset 17) |
| Idiomas soportados | No disponible (modelo de senal, no de texto) |
| Licencia | CC-BY-4.0 (con restriccion de uso exclusivamente investigador) |
| Formato de pesos | PyTorch (.pt con `model_state_dict`, `model_name`, `config` y `labels`) y ONNX (`resnet_s23.onnx`) |

## Arquitectura y entrenamiento

El modelo es una red residual convolucional unidimensional con tres bloques de canales (32, 64, 128) y dropout de 0,2, disenada para procesar tensores de entrada de forma 1 x 12 x 1000 (12 derivaciones, 1000 muestras a 100 Hz). La salida son cinco logits, uno por superclase, sobre los que se aplica una sigmoide para obtener probabilidades independientes por etiqueta (clasificacion multi-etiqueta con perdida de entropia cruzada binaria). El orden de derivaciones, la normalizacion por derivacion (media y desviacion tipica en mV) y los umbrales por etiqueta estan definidos en `config.json`.

El entrenamiento se realizo sobre PTB-XL 1.0.3 (Wagner et al., 2020), con senales a 100 Hz y 21.388 registros con al menos una superclase diagnostica, usando los folds oficiales por paciente: folds 1-8 para entrenamiento (17.084 registros), fold 9 para validacion (2.146) y fold 10 para test (2.158), sin pacientes compartidos entre particiones. Se optimizo con AdamW (learning rate 1e-3, weight decay 1e-4, batch size 32), early stopping sobre perdida de validacion con paciencia 5 y un maximo de 40 epocas (esta semilla se detuvo en la epoca 14). Se entrenaron cinco semillas (17, 23, 31, 47, 59) y se publica la semilla 23 por tener la menor perdida de validacion, sin seleccion basada en resultados de test. Los umbrales por etiqueta se eligieron en el fold de validacion y se congelaron.

## Capacidades

- Clasificacion multi-etiqueta de ECG de 12 derivaciones en cinco superclases diagnosticas: NORM, MI, STTC, CD y HYP.
- Prediccion selectiva: regla de absteccion basada en confianza media por registro; con umbral 0,8 etiqueta el 84,5% de los registros y aparta el resto para revision experta.
- Salida con probabilidades calibradas por etiqueta (sigmoide sobre logits) y umbrales por clase definidos en `config.json`.
- Exportacion a ONNX (opset 17) con diferencias respecto a los logits de PyTorch de aproximadamente 1e-6 en las entradas de test, lo que permite inferencia en navegador con ONNX Runtime Web.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni vision: es un modelo especifico de senal.

## Casos de uso

- Investigacion academica sobre clasificacion de senales ECG: el modelo sirve como linea base reproducible (codigo, configuracion, semillas y folds documentados) para comparar arquitecturas convolutionales ligeras en PTB-XL.
- Estudio de prediccion selectiva en ambito clinico: su regla de absteccion permite analizar el compromiso entre cobertura (84,5% a umbral 0,8) y fiabilidad, util para disenar sistemas de derivacion a revision humana.
- Demostraciones educativas en navegador: la exportacion ONNX permite ejecutar la inferencia en cliente (Space de demostracion con ONNX Runtime Web) sin servidor, ideal para ensenar conceptos de ECG y clasificacion multi-etiqueta.
- Preprocesado en pipelines de investigacion de senales: integrar el modelo en flujos que procesan registros PTB-XL o senales compatibles para obtener puntuaciones preliminares de las cinco superclases.
- Analisis de robustez mediante oclusion temporal: el autor incluye ejemplos que miden cuanto cae la puntuacion al anular ventanas de 0,5 s en las doce derivaciones, util para estudiar que segmentos son determinantes en cada prediccion.
- Despliegue en entornos con recursos muy limitados: con aproximadamente 0,19 M de parametros, es viable ejecutarlo en CPU o dispositivos embebidos para experimentos de clasificacion de ECG en tiempo casi real.
- Generacion de conjuntos etiquetados asistidos en investigacion: usar los umbrales por etiqueta y la confianza para preetiquetar registros y priorizar la revision manual de los casos mas inciertos.

## Benchmarks y rendimiento

Resultados en el fold de test oficial (fold 10, 2.158 registros):

| Metrica | NORM | MI | STTC | CD | HYP | Macro |
|---|---|---|---|---|---|---|
| AUROC | 0,941 | 0,927 | 0,931 | 0,920 | 0,904 | 0,925 |

Macro F1 con umbrales elegidos en validacion: 0,745. Con umbral de confianza 0,8 el modelo etiqueta el 84,5% de los registros y aparta el resto.

Comparacion contextual del repositorio (ensembles por semilla con 1.000 remuestreos bootstrap a nivel de paciente): 1D ResNet 0,932 [0,924; 0,939] frente a 1D CNN 0,923 [0,915; 0,930]; diferencia +0,009 [+0,007; +0,011].

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 por el tamano del modelo (aproximadamente 0,19 M de parametros) y la entrada fija de 12 x 1000.
- GPU recomendadas: no requiere GPU; el autor entreno con una Kaggle T4, pero la inferencia es viable en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650, etc.) e incluso en CPUs de portatil.
- Opciones de despliegue: PyTorch (`torch.load(..., weights_only=True)`), ONNX Runtime (incluido ONNX Runtime Web para navegador); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de senal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUROC macro en PTB-XL (fold 10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTB-XL ECG ResNet (semilla 23) | Aproximadamente 0,19 M | ECG 12 x 1000 (10 s a 100 Hz) | 0,925 | CC-BY-4.0 (solo investigacion) | Hugging Face y GitHub |
| 1D ResNet (ensembles del mismo repositorio) | No disponible | ECG 12 x 1000 | 0,932 [0,924; 0,939] | No disponible | Repositorio del autor |
| 1D CNN (ensembles del mismo repositorio) | No disponible | ECG 12 x 1000 | 0,923 [0,915; 0,930] | No disponible | Repositorio del autor |

## Limitaciones y advertencias

- Uso exclusivamente investigador: el modelo no es un dispositivo medico y sus salidas no constituyen diagnosticos, triaje ni recomendaciones de tratamiento; no debe usarse en atencion al paciente.
- Un unico dataset publico de un solo centro aleman (grabaciones de 1989-1996) y sin validacion externa; el rendimiento en otros dispositivos y poblaciones es desconocido.
- Riesgo de falsos negativos relevante en infarto: de los 550 registros del fold 10 con etiqueta MI, 107 caen por debajo del umbral de MI, 64 de ellos se clasifican como NORM y solo 16 de los 107 se apartan por la regla de confianza; una puntuacion baja no descarta infarto.
- Alta confianza en errores: el ejemplo documentado de infarto no detectado recibe NORM 0,98 y MI 0,002, lo que evidencia que la confianza del modelo no garantiza correccion.
- La semilla publicada se eligio por perdida de validacion, no por resultados de test, aunque su AUROC de test coincide con la media de las cinco semillas (0,925 frente a 0,925 +/- 0,003).
- Las etiquetas de salida son puntuaciones frente a etiquetas de PTB-XL, no interpretaciones clinicas; los umbrales estan congelados a partir del fold de validacion.
- Restricciones de licencia: CC-BY-4.0 exige atribucion; ademas, la model card impone la restriccion de uso exclusivamente investigador, que prevalece sobre el uso comercial.
- La salida del archivo ONNX son logits: es necesario aplicar sigmoide antes de comparar con los umbrales.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/ptbxl-ecg-resnet
- Demo en navegador: https://huggingface.co/spaces/MHkhan50/ecg-superclass-check
- Codigo y evaluacion: https://github.com/MHKhan50/ptbxl-ecg-superclass-benchmark
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24467013
- Software, notebooks y resultados (Zenodo): https://doi.org/10.5281/zenodo.24407647
- Dataset PTB-XL: Wagner et al., 2020, Scientific Data 7:154 (100 Hz, PTB-XL 1.0.3)
