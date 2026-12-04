# LordVader09/brisc-resnet50-3seed-report

## Resumen

El repositorio `LordVader09/brisc-resnet50-3seed-report` no contiene un modelo generativo ni un modelo de lenguaje, sino un informe de evaluacion reproducible de tres entrenamientos independientes de una ResNet-50 aplicada a clasificacion de tumores cerebrales en imagenes de resonancia magnetica (MRI). Lo publica el usuario LordVader09 con licencia MIT y forma parte de una familia de repositorios que incluye los pesos de cada semilla por separado (seed42, seed123, seed2024).

El problema que aborda es la clasificacion multiclase de imagenes MRI cerebrales en cuatro categorias: glioma, meningioma, no_tumor y pituitary, sobre un conjunto de test de 1000 imagenes. El interes tecnico del artefacto reside en la evaluacion multi-semilla: tres entrenamientos con la misma particion train/val/test (semilla de split 42) y distinta semilla de entrenamiento (42, 123, 2024), reportando media y desviacion tipica muestral (ddof=1, n=3), ademas de un ensemble por promedio de probabilidades.

Es relevante ahora porque ejemplifica una buena practica poco habitual en repositorios pequenos de Hugging Face: no publicar un unico resultado sino la variabilidad entre semillas y el rendimiento de un ensemble, lo que permite juzgar la estabilidad del pipeline. No obstante, el repo tiene 0 GB de tamano, 0 descargas y 0 likes, y no incluye pesos, configuracion de entrenamiento ni detalles del dataset BRISC mas alla de lo descrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual, clasificacion de imagenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible en este repositorio (el informe referencia repos de pesos por semilla) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50, red neuronal convolucional residual con 50 capas, empleada como clasificador de imagenes MRI en cuatro clases. El informe no detalla el numero de parametros, la resolucion de entrada, el esquema de aumento de datos, el optimizador, la tasa de aprendizaje ni el numero de epocas; unicamente documenta las curvas de validacion por semilla (`val_curves_all_seeds.png`), lo que sugiere un seguimiento de la perdida y metricas de validacion a lo largo del entrenamiento.

El diseno experimental es el punto fuerte: se fija la particion train/val/test con semilla 42 y se varian solo las semillas de entrenamiento (42, 123, 2024). Se reportan metricas de test por semilla, media y desviacion tipica muestral, metricas por clase y un ensemble por promedio de probabilidades. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion, por tratarse de un clasificador supervisado. El conjunto de test consta de 1000 imagenes y las clases son glioma, meningioma, no_tumor y pituitary.

## Capacidades

- Clasificacion multiclase de imagenes MRI cerebrales en cuatro categorias: glioma, meningioma, no_tumor y pituitary.
- Salida de probabilidades por clase, lo que permite construir ensembles por promedio de probabilidades.
- Evaluacion multi-semilla con metricas de accuracy, precision macro, recall macro, F1 macro y AUC macro/micro.
- Analisis por clase con F1 y AUC, util para detectar clases problematicas (glioma y meningioma son las de menor F1).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera de la clasificacion de imagenes MRI.

## Casos de uso

- Evaluacion de estabilidad de un pipeline de clasificacion medica: el informe permite comprobar que la varianza entre semillas es baja (std de accuracy de 0,0012), lo que respalda la reproducibilidad del entrenamiento antes de llevarlo a produccion.
- Seleccion de umbrales y analisis de errores por clase: las metricas por clase (F1 de 0,9875 en glioma frente a 0,9976 en no_tumor) permiten identificar donde concentrar esfuerzos de mejora y ajuste de umbrales.
- Ensemble de modelos para triaje: el ensemble por promedio de probabilidades alcanza 0,9940 de accuracy y 0,9947 de F1 macro, por encima de cualquier semilla individual, y puede desplegarse como clasificador de segunda opinion en un flujo de revision radiologica.
- Docencia y reproduccion cientifica: sirve como plantilla de informe multi-semilla para cursos de aprendizaje profundo aplicado a imagen medica, con particiones fijas y metricas estandarizadas.
- Comparacion de tecnicas de aumento de datos o funciones de perdida: al mantener fija la particion y variar solo la semilla, el esquema es reutilizable para comparar variantes del pipeline con una linea base documentada.
- Auditoria de modelos publicados: permite verificar afirmaciones de rendimiento de los repos de pesos asociados (seed42, seed123, seed2024) contrastando las metricas reportadas con los ficheros crudos en `per_seed/`.
- Prototipado de clasificadores de imagen medica en entornos con recursos limitados: una ResNet-50 es una arquitectura compacta y bien soportada por frameworks como PyTorch o TensorFlow, adecuada para experimentacion rapida antes de escalar a arquitecturas mayores.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes (conjunto de test de 1000 imagenes, cuatro clases):

| Semilla | Accuracy | Precision macro | Recall macro | F1 macro | AUC macro | AUC micro |
|---|---|---|---|---|---|---|
| 42 | 0,9910 | 0,9920 | 0,9919 | 0,9920 | 0,9999 | 0,9999 |
| 123 | 0,9930 | 0,9931 | 0,9938 | 0,9934 | 0,9998 | 0,9998 |
| 2024 | 0,9910 | 0,9911 | 0,9920 | 0,9915 | 0,9999 | 0,9999 |
| Media ± std | 0,9917 ± 0,0012 | 0,9921 ± 0,0010 | 0,9926 ± 0,0010 | 0,9923 ± 0,0010 | 0,9999 ± 0,0001 | 0,9999 ± 0,0001 |
| Ensemble (promedio de probabilidades) | 0,9940 | 0,9946 | 0,9947 | 0,9947 | 0,9999 | 1,0000 |

Metricas por clase (media ± std entre semillas):

| Clase | F1 (media ± std) | AUC (media ± std) |
|---|---|---|
| glioma | 0,9875 ± 0,0041 | 0,9998 ± 0,0000 |
| meningioma | 0,9891 ± 0,0009 | 0,9997 ± 0,0002 |
| no_tumor | 0,9976 ± 0,0021 | 1,0000 ± 0,0000 |
| pituitary | 0,9950 ± 0,0000 | 0,9999 ± 0,0001 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; una ResNet-50 en FP32 ocupa del orden de cientos de MB, pero el informe no confirma el tamano exacto ni la resolucion de entrada.
- GPU recomendadas: no disponible; por la arquitectura, cualquier GPU con soporte CUDA es suficiente, pero no se documenta hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de una ResNet-50, aunque no se especifica en el repositorio.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este clasificador).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otras arquitecturas (VGG, EfficientNet, ViT, etc.) ni con otros clasificadores entrenados sobre el mismo dataset BRISC. Los unicos elementos comparables internamente son las tres semillas y el ensemble, ya recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- El repositorio es un informe de evaluacion, no un modelo desplegable: no contiene pesos, configuracion ni codigo de inferencia.
- No se documenta el dataset BRISC en detalle (procedencia, resolucion, numero de imagenes de entrenamiento, balance de clases), lo que limita la reproducibilidad.
- Las metricas extremadamente altas (accuracy de 0,9917 y AUC de 0,9999) sobre solo 1000 imagenes de test deben interpretarse con cautela: no se aportan intervalos de confianza ni analisis de fuga de datos entre particiones.
- No hay evaluacion externa en otros conjuntos de datos, por lo que no puede afirmarse generalizacion a poblaciones o centros hospitalarios distintos.
- La clase con peor rendimiento es glioma (F1 de 0,9875), la de mayor relevancia clinica; el informe no analiza los errores de confusion entre glioma y otras clases.
- No se declaran sesgos demograficos ni de adquisicion de imagen (equipo, protocolo, contraste), que son habituales en modelos de imagen medica.
- Riesgo de alucinacion no aplica al no ser un modelo generativo, pero si existe riesgo de falsos negativos y positivos en el uso clinico.
- La licencia MIT permite uso comercial, pero no se aporta ninguna garantia ni validacion regulatoria; un uso clinico real requeriria certificacion como dispositivo medico.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-01), sin historial de mantenimiento.

## Enlaces

- Repositorio del informe: https://huggingface.co/LordVader09/brisc-resnet50-3seed-report
- Pesos semilla 42: https://huggingface.co/LordVader09/brisc-resnet50-seed42
- Pesos semilla 123: https://huggingface.co/LordVader09/brisc-resnet50-seed123
- Pesos semilla 2024: https://huggingface.co/LordVader09/brisc-resnet50-seed2024
