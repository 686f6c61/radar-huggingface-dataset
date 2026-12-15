# MHkhan50/ptbxl-ecg-resnet

## Resumen

`ptbxl-ecg-resnet` es una red residual convolucional unidimensional (1D ResNet) compacta de aproximadamente 0,19 millones de parametros, desarrollada por Muzammal Hussain (usuario MHkhan50) para clasificar registros de electrocardiograma de 12 derivaciones, 10 segundos y 100 Hz en las cinco superclases diagnosticas del dataset PTB-XL: NORM (ECG normal), MI (infarto de miocardio), STTC (cambios ST/T), CD (trastorno de conduccion) y HYP (hipertrofia). El modelo realiza clasificacion multi-etiqueta con activacion sigmoide por etiqueta y umbrales por clase calibrados sobre el pliegue de validacion.

El checkpoint publicado corresponde a la semilla 23 de un estudio de cinco semillas, seleccionada por tener la menor perdida de validacion (0,2662), no por resultados de test. Alcanza un AUROC macro de 0,925 en el pliegue de test oficial (fold 10, 2.158 registros), con un F1 macro de 0,745 a umbrales elegidos en validacion. La relevancia actual radica en que demuestra que redes convolucionales muy pequenas pueden igualar o superar a modelos mas grandes en clasificacion de senales ECG, con intervalos de confianza a nivel de paciente y prediccion selectiva (abstencion cuando la confianza es baja).

El modelo se distribuye con pesos en PyTorch y ONNX, codigo de definicion de la red, configuracion completa (orden de derivaciones, normalizacion, umbrales y metricas) y una demo ejecutable en el navegador mediante ONNX Runtime Web. Esta marcado explicitamente como uso exclusivamente de investigacion y no como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual convolucional 1D (ECGResNet), canales (32, 64, 128), dropout 0,2 |
| Parametros totales | Aproximadamente 0,19 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 12 derivaciones x 1000 muestras (10 s a 100 Hz) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch y exportacion ONNX opset 17) |
| Idiomas soportados | No disponible (modelo de senal, no de texto) |
| Licencia | CC BY 4.0 para los pesos (derivados de PTB-XL); codigo MIT |
| Formato de pesos | PyTorch (`resnet_s23_best.pt`, diccionario con `model_state_dict`, `model_name`, `config` y `labels`) y ONNX (`resnet_s23.onnx`, entrada `ecg` 1x12x1000, salida `logits`) |

## Arquitectura y entrenamiento

La red es un ResNet convolucional 1D con tres bloques de canales crecientes (32, 64 y 128) y dropout de 0,2, disenado para procesar directamente la senal de 12 derivaciones muestreada a 100 Hz durante 10 segundos. La salida son cinco logits, uno por superclase diagnostica, sobre los que se aplica una sigmoide para obtener probabilidades independientes por etiqueta. La normalizacion de entrada se realiza por derivacion con media y desviacion tipica calculadas sobre el pliegue de entrenamiento (valores en mV incluidos en `config.json`). Los umbrales de decision por etiqueta se eligieron sobre el pliegue de validacion y se congelaron antes de evaluar en test.

El entrenamiento utilizo PTB-XL 1.0.3 a 100 Hz, restringido a los 21.388 registros con al menos una superclase diagnostica, con los pliegues oficiales por paciente: pliegues 1-8 para entrenamiento (17.084 registros), pliegue 9 para validacion (2.146) y pliegue 10 para test (2.158), sin solapamiento de pacientes entre particiones. Se empleo AdamW con tasa de aprendizaje 1e-3, decaimiento de peso 1e-4, tamano de lote 32 y entropia cruzada binaria, con parada temprana sobre la perdida de validacion (paciencia 5, maximo 40 epocas; esta semilla se detuvo tras 14). El entrenamiento se ejecuto en una GPU T4 de Kaggle. El estudio compara cinco semillas y reporta intervalos de confianza a nivel de paciente mediante 1.000 remuestreos bootstrap, ademas de un mecanismo de prediccion selectiva que aparta los registros de baja confianza para revision experta.

## Capacidades

- Clasificacion multi-etiqueta de ECG de 12 derivaciones, 10 segundos y 100 Hz en cinco superclases PTB-XL (NORM, MI, STTC, CD, HYP).
- Salida de probabilidades independientes por etiqueta (sigmoide sobre logits) y aplicacion de umbrales por clase calibrados en validacion.
- Prediccion selectiva: calculo de una puntuacion de confianza (media de max(p, 1-p)); con umbral 0,8 etiqueta el 84,5% de los registros y aparta el resto para revision.
- Exportacion a ONNX (opset 17) con diferencia maxima de aproximadamente 1e-6 frente a los logits de PyTorch en entradas de test, lo que permite inferencia en navegador con ONNX Runtime Web.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de senal, no un modelo de lenguaje.
- No incluye etiquetas de ritmo ni diagnosticos finos; solo las cinco superclases del dataset.

## Casos de uso

- Investigacion academica en clasificacion de ECG: el modelo sirve como linea base reproducible y ligera (0,19 M de parametros) para comparar arquitecturas sobre PTB-XL con particiones oficiales por paciente y metricas AUROC/F1.
- Revision asistida con prediccion selectiva: integrar el modelo en un flujo donde los registros con confianza inferior a 0,8 se derivan a revision por un experto, reduciendo la carga de revision manual sin automatizar el diagnostico.
- Demo educativa en navegador: la exportacion ONNX y la demo en Hugging Face Spaces permiten mostrar en tiempo real como una red convolucional 1D puntua una senal ECG, util en docencia de procesado de senales medicas.
- Prototipado de pipelines de senal medica: usar el checkpoint como componente de un pipeline de investigacion que cargue registros WFDB, normalice por derivacion y obtenga probabilidades por superclase para analisis estadistico posterior.
- Estudio de calibracion y umbrales: el `config.json` incluye umbrales por etiqueta y la regla de abstencion, lo que facilita experimentos sobre compromiso entre cobertura y precision en clasificacion multi-etiqueta.
- Benchmark de eficiencia computacional: su tamano minimo permite ejecutar inferencia en CPU o en dispositivos con recursos limitados dentro de entornos de investigacion, comparando coste frente a modelos mas grandes.
- Analisis de sesgo y generalizacion: al estar entrenado con un unico dataset de un centro aleman (1989-1996), puede usarse como caso de estudio de degradacion fuera de dominio y necesidad de validacion externa.

## Benchmarks y rendimiento

Resultados en el pliegue de test oficial de PTB-XL (fold 10, 2.158 registros), semilla 23:

| Metrica | NORM | MI | STTC | CD | HYP | Macro |
|---|---|---|---|---|---|---|
| AUROC | 0,941 | 0,927 | 0,931 | 0,920 | 0,904 | 0,925 |

- F1 macro a umbrales elegidos en validacion: 0,745.
- Con umbral de confianza 0,8, el modelo etiqueta el 84,5% de los registros y aparta el resto.
- Comparativa interna del repositorio (ensembles de semillas, 1.000 remuestreos bootstrap a nivel de paciente): 1D ResNet 0,932 [0,924; 0,939] frente a 1D CNN 0,923 [0,915; 0,930]; diferencia +0,009 [+0,007; +0,011].
- Precision media (average precision) de HYP: 0,68, la etiqueta mas debil.
- Perdida de validacion del checkpoint publicado: 0,2662.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB; con 0,19 M de parametros los pesos ocupan menos de 1 MB en punto flotante de 32 bits, y el cuello de botella es el tamano de la entrada (12 x 1000 muestras).
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) o incluso CPU es suficiente. El entrenamiento original se realizo en una T4 de Kaggle.
- Cabe en cualquier GPU consumer y en CPU; tambien en navegador mediante ONNX Runtime Web.
- Opciones de despliegue: PyTorch (`torch.load(..., weights_only=True)`), ONNX Runtime (incluido ONNX Runtime Web para navegador) y cualquier runtime compatible con ONNX opset 17. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos en CPU y sub-milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AUROC macro (PTB-XL, test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptbxl-ecg-resnet (semilla 23) | ~0,19 M | 12 x 1000, 100 Hz | 0,925 | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face, ONNX, demo web |
| 1D ResNet (ensemble de semillas, mismo estudio) | ~0,19 M por semilla | 12 x 1000, 100 Hz | 0,932 [0,924; 0,939] | CC BY 4.0 / MIT | Repositorio del autor |
| 1D CNN (ensemble de semillas, mismo estudio) | No disponible | 12 x 1000, 100 Hz | 0,923 [0,915; 0,930] | CC BY 4.0 / MIT | Repositorio del autor |
| Modelos de referencia de PTB-XL (p. ej. Strodthoff et al.) | No disponible en la informacion proporcionada | 12 x 1000, 100 Hz | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo estudio; no se han proporcionado datos de otros modelos publicos de clasificacion de ECG para PTB-XL en la informacion disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: no es un dispositivo medico; las salidas son puntuaciones frente a etiquetas de PTB-XL, no diagnosticos, triaje ni recomendaciones de tratamiento, y no deben usarse para atencion al paciente.
- Un unico dataset publico de un unico centro aleman (grabaciones de 1989-1996), sin validacion externa; el rendimiento en otros dispositivos, poblaciones o condiciones de registro es desconocido.
- Solo etiquetas de superclase: no hay etiquetas de ritmo ni diagnosticos finos; las etiquetas son las del dataset y no fueron releidas por cardiologos para este trabajo.
- Entrada estricta de 100 Hz, 10 segundos y 12 derivaciones: derivaciones ausentes o intercambiadas y unidades distintas cambian silenciosamente la salida.
- HYP es la etiqueta mas debil (average precision 0,68).
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero existe riesgo de falsos positivos y negativos en las puntuaciones por clase; la prediccion selectiva mitiga parcialmente este riesgo al apartar registros de baja confianza.
- Sesgos conocidos: no se documentan sesgos especificos mas alla de la limitacion de dominio unico (pais, epoca y equipo de registro).
- Restricciones de licencia: pesos bajo CC BY 4.0 (derivados de PTB-XL), codigo bajo MIT; el uso comercial de los pesos esta permitido por la licencia CC BY 4.0 con atribucion, pero el aviso de "research use only" y la ausencia de validacion externa desaconsejan su uso en produccion clinica.
- Caveat para produccion: no existe validacion regulatoria ni externa; cualquier uso fuera de investigacion requeriria validacion prospectiva y cumplimiento normativo de dispositivos medicos.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/ptbxl-ecg-resnet
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/MHkhan50/ecg-superclass-check
- Codigo, entrenamiento y evaluacion: https://github.com/MHKhan50/ptbxl-ecg-superclass-benchmark
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24467013
- Software (codigo, notebooks, resultados, Zenodo): https://doi.org/10.5281/zenodo.24407647
- Dataset PTB-XL (Wagner et al., 2020): https://doi.org/10.1038/s41597-020-0495-6
