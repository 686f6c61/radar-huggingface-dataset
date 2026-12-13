# Daemons-Q/qsh-medical-breastmnist-resnet50

## Resumen

El modelo `Daemons-Q/qsh-medical-breastmnist-resnet50` es un clasificador de imagenes ResNet-50 entrenado desde cero sobre BreastMNIST, el subconjunto de imagenes de ecografia mamaria de MedMNIST v2. Lo publica el autor Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostracion de orquestacion "quantum-safe" con cifrado homomorfico, aunque el propio autor aclara que este modelo concreto es una version en texto plano que no se evalua bajo cifrado en ninguna ruta de codigo. Su funcion es servir de referencia medible frente a la tabla de resultados publicada en MedMNIST v2.

El modelo tiene 23.558.978 parametros y opera sobre imagenes de 28x28 pixeles en un solo canal, con un stem modificado respecto al ResNet-50 estandar de torchvision. Se distribuye en formato ONNX y safetensors, con soporte declarado para onnxruntime-web, lo que apunta a inferencia en navegador. No es un modelo de lenguaje ni un modelo generativo: es un clasificador binario de imagenes medicas de baja resolucion.

Su relevancia es metodologica mas que de rendimiento: el autor lo entrena para comprobar si se mantiene el orden de la tabla de MedMNIST v2, donde ResNet-50 aparece por debajo de ResNet-18 en AUC sobre este corpus, y documenta de forma inusualmente detallada los problemas de licencia y contaminacion del dataset subyacente (BUSI). El resultado obtenido (AUC 0.799) queda por debajo tanto del baseline publicado (0.857) como del techo de AutoML (0.919).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 con stem de 7x7 stride-2 y max-pool (torchvision), adaptado a 1 canal y 28 px |
| Parametros totales | 23.558.978 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | other; license_name: cc-by-4.0-asserted-by-medmnist; enlace a CC BY 4.0 |
| Formato de pesos | ONNX y safetensors |
| Resolucion de entrada | 28x28, 1 canal |
| Tarea | Clasificacion binaria de imagenes (image-classification) |
| Tamano del repo | 0.5 GB |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 convencional de tipo convolucional con conexiones residuales, modificada para aceptar imagenes de un solo canal a 28x28 pixeles. El autor especifica que emplea el stem de torchvision (convolucion 7x7 con stride 2 seguida de max-pool), a diferencia del regimen usado en la tabla de MedMNIST v2, que emplea un stem 3x3 con stride 1 sin max-pool. El entrenamiento parte de inicializacion aleatoria, sin pesos preentrenados de ImageNet.

El regimen de entrenamiento se detalla: learning rate de 3e-4, un maximo de 60 epocas con parada temprana en la epoca 27, y un tiempo de reloj de 12,2 segundos. El dataset es MedMNIST v2 BreastMNIST, con 780 imagenes a 28x28 (546 de entrenamiento y 156 de test, segun los recuentos que cita el autor), derivado de BUSI (Al-Dhabyani et al., Data in Brief 28:104863, 2020). No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador de vision. El autor documenta explicitamente que el objetivo no era maximizar la metrica sino verificar un orden en la tabla de referencia, y que el resultado se reporta sea cual sea.

## Capacidades

- Clasificacion binaria de imagenes de ecografia mamaria a 28x28 pixeles y un canal.
- Salida de probabilidad por clase, apta para calculo de AUC y curvas ROC.
- Inferencia via ONNX Runtime, con soporte declarado para onnxruntime-web (ejecucion en navegador).
- Pesos en safetensors para carga en frameworks de Python.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision de alta resolucion, audio ni modalidades adicionales.
- No se documentan capacidades de segmentacion, deteccion ni explicabilidad integrada.

## Casos de uso

- Verificacion de ordenaciones en benchmarks: el modelo sirve para reproducir y contrastar la tabla de MedMNIST v2, comprobando si ResNet-50 queda por debajo de ResNet-18 en AUC bajo un regimen de entrenamiento distinto al del paper original.
- Docencia y practicas de vision medica: por su tamano reducido (23,5 M de parametros) y su dataset de 780 imagenes, es adecuado para ilustrar pipelines completos de clasificacion, desde la carga del npz hasta el calculo de AUC y F1 macro.
- Inferencia en navegador: al distribuirse en ONNX con soporte onnxruntime-web, puede integrarse en demos web que clasifiquen imagenes de 28x28 sin backend, util para prototipos de privacidad por diseno.
- Prueba de conceptos de orquestacion quantum-safe: forma parte del proyecto QSMPC-QKD-QHE-AI-Hybrid como modelo en texto plano de referencia contra el que comparar las variantes cifradas del mismo caso de uso.
- Analisis de contaminacion de datasets: el propio autor lo usa para medir duplicados pixel-exactos y casi duplicados entre splits (1 par exacto y 52 imagenes de test con casi duplicado a r >= 0.98), lo que lo convierte en una herramienta para auditar fugas de datos en benchmarks medicos.
- Baseline en experimentos de clasificacion medica de baja resolucion: sirve como punto de partida reproducible (12,2 s de entrenamiento) antes de probar arquitecturas mas profundas o preentrenadas.
- Evaluacion de robustez ante desbalance de clases: con macro F1 de 0.649 frente a accuracy de 0.782, es util para estudiar como las metricas agregadas ocultan el rendimiento en la clase minoritaria.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre BreastMNIST (28 px):

| Metrica | Valor |
|---|---|
| Accuracy | 0.7821 |
| AUC | 0.7988 |
| Mejor AUC de validacion | 0.9357 |
| Macro F1 | 0.6492 |
| Numero de parametros | 23.558.978 |
| Resolucion | 28 |
| Tiempo de reloj (entrenamiento) | 12,2 s |

Comparacion con referencias publicadas citadas por el autor:

| Modelo | AUC | Accuracy | Fuente |
|---|---|---|---|
| Este modelo (ResNet-50 @28px) | 0.7988 | 0.7821 | Medicion propia |
| ResNet-50 @28px (baseline) | 0.857 | 0.812 | MedMNIST v2, Yang et al. 2023 |
| ResNet-18 @28px | 0.901 | no disponible | MedMNIST v2, Yang et al. 2023 |
| Google AutoML Vision (techo) | 0.919 | no disponible | MedMNIST v2, Yang et al. 2023 |

El modelo no alcanza el baseline publicado de ResNet-50 ni el de ResNet-18. El autor atribuye la diferencia al regimen de entrenamiento distinto (stem, learning rate y numero de epocas), no a una conclusion sobre la profundidad de la red.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 23,5 M de parametros (unos 94 MB de pesos) mas activaciones de una imagen de 28x28, que son minimas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo es sobredimensionado para A100 o H100 y no las aprovecha.
- Cabe holgadamente en GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU con latencias de milisegundos.
- Opciones de despliegue: ONNX Runtime (incluido onnxruntime-web para navegador), carga de safetensors en PyTorch, y servidores de inferencia genericos compatibles con ONNX. No se documenta soporte especifico de vLLM, TGI ni llama.cpp, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican mediciones de inferencia; el unico dato temporal es el entrenamiento (12,2 s). Por el tamano, se espera latencia de un solo digito de milisegundos en GPU y de decenas de milisegundos en CPU, pero es una estimacion, no un dato medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AUC en BreastMNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ResNet-50 @28px) | 23,5 M | 28x28, 1 canal | 0.7988 | other (CC BY 4.0 atribuido a MedMNIST) | Hugging Face, ONNX y safetensors |
| ResNet-50 @28px (MedMNIST v2) | ~23,5 M | 28x28, 1 canal | 0.857 | no disponible en la informacion | Referencia bibliografica, no artefacto |
| ResNet-18 @28px (MedMNIST v2) | ~11,2 M | 28x28, 1 canal | 0.901 | no disponible en la informacion | Referencia bibliografica, no artefacto |
| Google AutoML Vision | no disponible | 28x28 | 0.919 | propietaria | Servicio cloud |

No se dispone de datos de otros modelos comparables publicados como artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento por debajo del baseline publicado: AUC 0.799 frente a 0.857 de ResNet-50 y 0.901 de ResNet-18 en la tabla de MedMNIST v2; no debe presentarse como un modelo de produccion clinica.
- Brecha entre accuracy (0.782) y macro F1 (0.649): el rendimiento en la clase minoritaria es notablemente peor que la metrica agregada sugiere.
- Contaminacion del dataset documentada: el autor cita a Pawlowska et al. (2023) sobre 155 imagenes duplicadas y 8 lesiones presentes en los conjuntos benigno y maligno, y mide al menos un par pixel-exacto entre train y test con etiquetas contradictorias (train[115] maligno, test[76] benigno), imposible de acertar.
- Fugas entre splits: 52 de las 156 imagenes de test tienen un casi duplicado a r >= 0.98 en train o validacion, segun la medicion del 30-11-2026.
- Ambiguedad de licencia del dato original: BUSI no publica licencia; la unica licencia declarada es la CC BY 4.0 de MedMNIST sobre su dataset derivado. El campo de licencia del modelo es "other" con esa atribucion, lo que exige revision legal antes de uso comercial.
- Sesgos no evaluados: no se documenta analisis de sesgo por subgrupo demografico, tipo de equipo de ecografia ni centro hospitalario.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos con consecuencias clinicas si se usa fuera de investigacion.
- Resolucion muy baja (28x28): pierde detalle espacial relevante para diagnostico; no es equiparable a modelos sobre imagenes a resolucion nativa.
- Ambito limitado: solo clasificacion binaria de ecografia mamaria; no generalize a otras modalidades ni a otras tareas.
- El modelo es texto plano: no ofrece ninguna garantia de privacidad pese a las etiquetas "privacy-preserving" y "quantum-safe" del repositorio, que describen el proyecto, no este artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-medical-breastmnist-resnet50
- Repositorio del proyecto QSMPC-QKD-QHE-AI-Hybrid: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- MedMNIST: https://medmnist.com/
- Paper MedMNIST v2 (Yang et al., Scientific Data 10:41, 2023): no disponible como enlace directo en la informacion
- Paper MedMNIST Classification Decathlon (Yang, Shi & Ni, IEEE ISBI 2021): no disponible como enlace directo en la informacion
- Dataset BUSI (Al-Dhabyani et al., Data in Brief 28:104863, 2020): no disponible como enlace directo en la informacion
- Carta sobre duplicados en BUSI (Pawlowska, Karwat & Zolek, Data in Brief 48:109247, 2023): PMC10293973
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Mediciones de casi duplicados del autor: docs/measurements/breastmnist-near-duplicates-2026-11-30.json (ruta dentro del repositorio del proyecto)
