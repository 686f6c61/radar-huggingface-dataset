# Daemons-Q/qsh-medical-breastmnist-encoder-square-head

## Resumen

El modelo `qsh-medical-breastmnist-encoder-square-head` es un clasificador de imagenes medicas de mama publicado por el usuario Daemons-Q en Hugging Face. Se trata de un modelo dividido (split model) disenado para un caso de uso de aprendizaje federado medico (`medical_fl`) dentro de una demo de orquestacion cuantica-segura llamada QSMPC-QKD-QHE-AI-Hybrid. La parte del cliente es una pequena CNN encoder que se ejecuta en claro sobre la imagen local del usuario, mientras que la cabeza de clasificacion se evalua bajo cifrado homomorfico CKKS sobre los latentes cifrados del encoder.

El modelo es un destilado de un ResNet-18 profesor: el encoder se ajusto por coincidencia de funciones contra las caracteristicas agrupadas del profesor, y la cabeza se entreno con las etiquetas suaves del mismo. El resultado es una red de aproximadamente 1,18 millones de parametros que transporta la representacion de un profesor de 11,17 millones. El objetivo declarado es superar la linea base de ResNet-18 a 28 px en BreastMNIST (AUC 0,901) acercandose al techo publicado de AutoML Vision (AUC 0,919).

La relevancia del modelo es fundamentalmente demostrativa: ilustra como un cliente puede ejecutar inferencia local sin exponer sus datos, evaluando la parte sensible bajo cifrado. No obstante, su rendimiento medido (AUC 0,923 en 156 imagenes de evaluacion) lo situa en un rango competitivo para la tarea concreta de clasificacion binaria de ecografias mamarias a baja resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN dividida: encoder convolucional en claro + cabeza densa bajo CKKS |
| Parametros totales | 1.179.250 (student); el teacher ResNet-18 tiene 11.171.266 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 28x28) |
| Tipos de cuantizacion | no disponible (pesos ONNX y JSON; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | other / cc-by-4.0-asserted-by-medmnist (CC BY 4.0 segun MedMNIST) |
| Formato de pesos | ONNX (`encoder.onnx`, `model.onnx`) y JSON (`weights.json` para la cabeza) |

Detalle de la arquitectura del encoder: seis convoluciones 3x3 (64, 128 y 256 canales, con batch norm y ReLU), global average pool y capa densa a 128 dimensiones. La cabeza cifrada aplica estandarizacion, densa 128->16, x^2 y densa 16->2.

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional pequena pensada para inferencia dividida. La parte del cliente (`onnx/encoder.onnx`) procesa la imagen de 28x28 en claro y produce 128 latentes. La cabeza (`weights.json`) se evalua bajo el esquema de cifrado homomorfico CKKS sobre esos 128 latentes cifrados, de modo que el servidor no ve las caracteristicas en claro. El fichero `onnx/model.onnx` contiene ambas partes unidas en texto plano para volver a puntuar resultados.

El entrenamiento es de destilacion guiada por profesor: el encoder se ajusto por coincidencia de funciones contra las caracteristicas agrupadas del ResNet-18 del sistema, y la cabeza se entreno sobre las etiquetas suaves del profesor. Ademas de las 546 imagenes de entrenamiento de BreastMNIST, el encoder se ajusto sobre imagenes adicionales sin etiquetas de BUS-UCLM v3 y BUSI_WHU v3 (sin leer sus etiquetas), con conversion a escala de grises y redimensionado a 28x28, y filtrado de duplicados por correlacion de Pearson r = 0,98 respecto a validacion y test (no se elimino ninguna). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Clasificacion binaria de imagenes de ecografia mamaria a 28x28 (benigno/maligno).
- Inferencia dividida con evaluacion de la cabeza bajo cifrado homomorfico CKKS.
- Ejecucion del encoder en claro en el cliente, apta para entornos con restricciones de privacidad.
- Exportacion a ONNX y soporte de `onnxruntime-web` para ejecucion en navegador.
- Re-puntuacion en texto plano mediante el modelo unido (`model.onnx`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision de alta resolucion ni audio.

## Casos de uso

- Demostracion de aprendizaje federado medico con privacidad: el cliente ejecuta el encoder en local y solo comparte latentes cifrados, lo que permite ilustrar un flujo de entrenamiento o inferencia sin exponer imagenes de pacientes.
- Clasificacion de ecografias mamarias en entornos con requisitos de privacidad: el modelo puede puntuar imagenes de 28x28 en el dispositivo del usuario y enviar solo el resultado cifrado al servidor.
- Inferencia en navegador: gracias a `onnxruntime-web` y al encoder ONNX, puede desplegarse en una pagina web que procese la imagen localmente sin subirla.
- Evaluacion comparativa de tecnicas de cifrado homomorfico: sirve como banco de pruebas para medir el coste de evaluar una cabeza densa bajo CKKS frente a la version en claro.
- Investigacion en destilacion de conocimiento: el par profesor ResNet-18 / estudiante CNN permite estudiar la transferencia de representacion con una reduccion de parametros de aproximadamente 9,5x.
- Prototipado de pipelines de diagnostico asistido de baja resolucion: util para validar arquitecturas ligeras antes de escalar a resoluciones mayores o datasets mas amplios.
- Docencia y divulgacion: ejemplo reproducible de modelo dividido con licencia permisiva y pesos publicos para explicar privacidad y cifrado en IA medica.

## Benchmarks y rendimiento

Resultados medidos publicados en la model card (n_eval = 156):

| Metrica | Valor |
|---|---|
| agreement | 0,948718 |
| auc | 0,922932 |
| auc_judging | 0,917075 |
| disagreement_on_positives | 0,095238 |
| majority_class_rate | 0,730769 |
| n_classes_predicted | 2 |
| student_metric | 0,865385 |
| teacher_metric | 0,865385 |
| student_params | 1.179.250 |
| teacher_params | 11.171.266 |

Comparacion con lineas base publicadas:

| Modelo | AUC | ACC |
|---|---|---|
| Este modelo (student) | 0,923 | no disponible |
| ResNet-18 @28px, MedMNIST v2 (Yang et al., 2023) | 0,901 | 0,863 |
| Google AutoML Vision, MedMNIST v2 | 0,919 | no disponible |

El modelo supera la linea base de ResNet-18 y el techo de AutoML Vision en AUC sobre el conjunto de evaluacion, aunque con solo 156 imagenes y sin intervalos de confianza publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el encoder tiene 1,18 millones de parametros y entrada de 28x28, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (incluido `onnxruntime-web` para navegador), llama.cpp no aplica (no es modelo de lenguaje), vLLM y TGI no aplican. La cabeza cifrada requiere una implementacion de CKKS (no incluida en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste dominante en el flujo cifrado sera la evaluacion CKKS de la cabeza, no el encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (student) | 1.179.250 | 28x28 | 0,923 | CC BY 4.0 (segun MedMNIST) | Hugging Face, ONNX |
| ResNet-18 @28px (MedMNIST v2) | 11.171.266 | 28x28 | 0,901 | no disponible | referencia publicada |
| Google AutoML Vision (MedMNIST v2) | no disponible | 28x28 | 0,919 | propietaria | servicio comercial |

La comparativa se limita a las lineas base citadas en la model card; no se dispone de otros modelos comparables con pesos publicos en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy pequeno (156 imagenes), por lo que las metricas tienen alta varianza y no se publican intervalos de confianza.
- La tasa de clase mayoritaria es 0,731, lo que indica un desbalance notable; la exactitud puede enganar.
- Contaminacion del dataset: se detecto un par de imagenes identicas a nivel de pixel entre train (etiquetada como maligna) y test (etiquetada como benigna), lo que supone un 0,64% del test imposible de acertar. Un analisis mas laxo (RMSE <= 0,05) encuentra 216 pares casi duplicados, 120 cruzando fronteras de split y 6 cruzando y contradiciendo etiquetas.
- La licencia del dataset original (BUSI) no esta publicada por sus autores; la unica licencia declarada es la CC BY 4.0 que MedMNIST aplica a su version derivada. El uso comercial debe evaluarse con cautela.
- El modelo es especifico de la tarea y resolucion (28x28); no es un modelo general ni soporta otras modalidades.
- Riesgo de alucinacion no aplica en el sentido textual, pero si existe riesgo de falsos positivos y negativos en la clasificacion, con `disagreement_on_positives` de 0,095.
- No debe usarse como herramienta diagnostica clinica sin validacion externa y supervision medica.
- La cabeza cifrada requiere infraestructura CKKS adicional no incluida en el repositorio; el modelo unido en texto plano no ofrece las garantias de privacidad de la version dividida.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-medical-breastmnist-encoder-square-head
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Dataset MedMNIST: https://medmnist.com/
- Paper MedMNIST v2: Yang, Shi, Wei, Liu, Zhao, Ke, Pfister & Ni, Scientific Data 10:41 (2023)
- Paper MedMNIST Classification Decathlon: Yang, Shi & Ni, IEEE ISBI 2021
- Dataset BUSI: Al-Dhabyani, Gomaa, Khaled & Fahmy, Data in Brief 28:104863 (2020)
- Carta sobre contaminacion: Pawlowska, Karwat & Zolek, Data in Brief 48:109247 (2023), PMC10293973
- BUS-UCLM v3: doi:10.17632/7fvgj4jsp7.3
- BUSI_WHU v3: doi:10.17632/k6cpmwybk3.3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
