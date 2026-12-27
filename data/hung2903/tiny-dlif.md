# hung2903/tiny-dlif

## Resumen
Tiny dLIF es una red neuronal de impulsos (spiking neural network) recurrente de 256 neuronas de integración y disparo con dendritas (dLIF), disenada por el usuario de Hugging Face hung2903 para la deteccion de crisis epilépticas a partir de senales EEG. Opera sobre 16 canales bipolares muestreados a 200 Hz y produce una puntuacion de crisis por ventana de 10 segundos, con un consumo computacional muy reducido.

El modelo cuenta con 158.177 parametros segun la model card (los metadatos del Hub reportan 313.921 elementos en los tensor de pesos), de los cuales tres cuartas partes de los pesos sinapticos estan fijados a cero. Incluye exportaciones para ejecución en el borde (Executorch, ONNX, Cortex-M7) con cuantizacion INT8 dinamica.

Es relevante por su enfoque de eficiencia energetica para dispositivos portatiles, pero su uso es estrictamente de investigacion: no es un dispositivo medico, no esta validado clinicamente y presenta una sensibilidad baja (21-24 % de crisis detectadas a 5 falsas alarmas por dia en pacientes no vistos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos recurrente (dLIF, dendritic leaky integrate-and-fire), 256 neuronas |
| Parametros totales | 158.177 (metadatos Hub: 313.921) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 10 s con pasos de 100 ms (100 pasos por ventana) |
| Tipos de cuantizacion | FP32, INT8 dinamico (Executorch XNNPACK), INT8 parcial para Cortex-M7 (CMSIS-NN) |
| Idiomas soportados | Ingles (metadato; el modelo procesa senales, no texto) |
| Licencia | CC-BY-4.0 (etiqueta adicional research-only) |
| Formato de pesos | safetensors, ONNX, Executorch (.pte) |

## Arquitectura y entrenamiento
La arquitectura es una red de impulsos recurrente compuesta por 256 neuronas dLIF. Recibe por paso una matriz `frame` de forma [1, 16, 20] (16 canales, 20 muestras) y un vector de estado `state` [1, 1536], y devuelve una lectura (readout) y el siguiente estado. El logit de cada ventana de 10 s es la media de sus 100 lecturas. El preprocesado especificado es filtrado paso banda 0,3-75 Hz (Butterworth de segundo orden), notch a 60 Hz y escala de 100 microvoltios.

El entrenamiento se realizo sobre el dataset publico CHB-MIT (23 pacientes, 198 crisis, 973,6 h) con validacion leave-one-patient-out, dos semillas y un esquema de escalado de los logits sobre pacientes de calibracion. Los pesos liberados no corresponden a ninguna de las 23 redes evaluadas: proceden de la misma receta entrenada sobre 20 pacientes y escalada sobre chb01, chb02 y chb03. El codigo de entrenamiento no esta publicado, por lo que `model.safetensors` no puede cargarse desde el repositorio sin el; las exportaciones ONNX y .pte si funcionan de forma autonoma. El metodo sigue los trabajos de Zheng et al. (Nature Communications 2024) y Herbozo Contreras et al. (2025), con codigo escrito desde los articulos sin reutilizar el repositorio AGPL-3.0 de TinydLIF.

## Capacidades
- Clasificacion binaria de crisis epilépticas sobre ventanas de 10 s de EEG de 16 canales.
- Procesamiento incremental en streaming con estado recurrente de 1536 valores.
- Inferencia en el borde con Executorch (XNNPACK FP32 e INT8 dinamico) y objetivo Cortex-M7.
- Exportacion a ONNX para integracion en otros runtimes.
- Calibracion de probabilidades incluida (`calibration_params.json`: pendiente, offset, umbrales y numero de ventanas consecutivas para alarma).
- Puerta de electrodos (electrode gate) que anula la alarma si hay mas de 4 canales planos en una ventana.
- No soporta tool calling, agentes, generacion de texto, vision, audio ni capacidades multilingues.

## Casos de uso
- Investigacion preclinica en deteccion de crisis: evaluar arquitecturas de impulsos de bajo coste frente a transformers sobre CHB-MIT con la misma particion leave-one-patient-out.
- Prototipado en microcontroladores: desplegar `tiny_dlif_cortex_m7.pte` (arena de 15.552 bytes, tres capas densas en INT8) en placas con FPU como ejercicio de integracion de Executorch en el borde.
- Estudio de calibracion de modelos raros: usar la curva de calibracion y el slope (0,64-0,65) para investigar por que las puntuaciones son demasiado extremas en pacientes nuevos.
- Comparacion de cuantizacion: medir el impacto de INT8 dinamico (caida de AUROC medio de -0,0003) frente a FP32 en pipelines propios de adquisicion EEG.
- Banco de pruebas para filtrado de artefactos: validar la puerta de electrodos y el preprocesado (0,3-75 Hz, notch 60 Hz) en senales de laboratorio.
- Docencia en redes de impulsos: ejemplo completo y de tamano reducido de red recurrente dLIF con exportacion a multiples formatos.

## Benchmarks y rendimiento

CHB-MIT, leave-one-patient-out (23 pacientes, 198 crisis, 973,6 h):

| Metrica | Semilla 0 | Semilla 1 |
|---|---|---|
| AUROC medio por paciente | 0,840 | 0,837 |
| AUROC agrupado tras escalado | 0,795 (0,693-0,873) | 0,800 (0,703-0,869) |
| Average precision (prevalencia 0,34 %) | 0,040 (0,023-0,122) | 0,043 (0,020-0,148) |
| ECE tras escalado | 0,0024 (0,0008-0,0054) | 0,0025 (0,0012-0,0044) |
| Pendiente de calibracion | 0,64 | 0,65 |

| Umbral fijado para | Semilla | Crisis detectadas | Media por paciente | Falsas alarmas/24 h agrupadas | Mediana por paciente | Retardo mediano |
|---|---|---|---|---|---|---|
| 5 falsas alarmas/24 h | 0 | 41 de 198 (21 %) | 34 % | 6,3 | 1,3 | 28 s |
| 5 falsas alarmas/24 h | 1 | 48 de 198 (24 %) | 39 % | 6,2 | 1,8 | 30 s |
| 24 falsas alarmas/24 h | 0 | 73 de 198 (37 %) | 55 % | 30,6 | 12,0 | 19 s |
| 24 falsas alarmas/24 h | 1 | 84 de 198 (42 %) | 59 % | 32,9 | 11,0 | 23 s |

Comparacion con un transformer de 4,88 M de parametros en los mismos folds: AUROC medio por paciente de 0,881 frente a 0,840 (diferencia -0,041, IC 95 % -0,087 a 0,0003, una semilla cada uno; la regla predefinida no establece diferencia clara). En 8 o 9 de los 23 pacientes el modelo no detecta ninguna crisis.

Impacto de las exportaciones:

| Variante | Cambio en AUROC medio (IC 95 %) | Mayor caida en un paciente |
|---|---|---|
| INT8 dinamico | -0,0003 (-0,0012 a 0,0006) | 0,007 |
| Cortex-M7 | +0,0003 (-0,0021 a 0,0023) | 0,019 |

## Requisitos de hardware
- Inferencia en CPU de portatil: unos 40 ms por ventana de 10 s para las variantes FP32 e INT8 dinamico de Executorch.
- Memoria: el repositorio ocupa 0,0 GB; los ficheros exportados miden entre 177.700 y 649.988 bytes.
- Cortex-M7: arena planificada de 15.552 bytes; requiere FPU porque solo las tres capas densas usan INT8 (CMSIS-NN); el tiempo no esta medido y nunca se ha ejecutado en placa real.
- Cabe en cualquier GPU consumer, e incluso en microcontroladores; no se necesita GPU para inferencia.
- Despliegue: Executorch (.pte), ONNX Runtime, integracion personalizada en C (Cortex-M7); no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- La carga de `model.safetensors` requiere codigo no publicado; solo las exportaciones ONNX y .pte son autocontenidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny dLIF (este) | 158.177 (card) / 313.921 (Hub) | Ventana 10 s, 16 canales EEG a 200 Hz | AUROC medio 0,840; 21-24 % crisis a 5 FA/dia | CC-BY-4.0, research-only | HF: hung2903/tiny-dlif |
| Transformer de referencia (misma evaluacion) | 4,88 M | Mismos folds CHB-MIT | AUROC medio 0,881 | no disponible | no disponible |
| TinydLIF (repositorio de los autores del metodo) | no disponible | no disponible | no disponible | AGPL-3.0 | Repositorio AGPL-3.0 mencionado; no enlazado en la informacion |

## Limitaciones y advertencias
- Solo investigacion: no es dispositivo medico, no esta validada clinicamente y no puede usarse como alarma de crisis.
- Sensibilidad muy baja en pacientes no vistos: 21-24 % de crisis a 5 falsas alarmas por dia; en 8 o 9 de 23 pacientes no detecta ninguna.
- Sin validacion externa: un unico dataset publico (CHB-MIT), dos semillas.
- Los pesos liberados no son ninguna de las 23 redes evaluadas; no queda ningun paciente de CHB-MIT para probarlos.
- La calibracion tiene pendiente 0,64-0,65: las puntuaciones son demasiado extremas en pacientes nuevos; hay que reajustar con datos locales.
- Los ficheros INT8 no tienen medidas de falsas alarmas ni de calibracion.
- El programa Cortex-M7 nunca se ha ejecutado en hardware real; las puntuaciones se obtuvieron con kernels de referencia en PC.
- La puerta de electrodos solo se probo con otro modelo (transformer sin JEPA) y no con esta red.
- El codigo de entrenamiento no esta publicado, lo que impide reproducir el modelo o cargar `model.safetensors` de forma autonoma.
- La etiqueta research-only restringe el uso practico pese a la licencia CC-BY-4.0.
- No hay datos de sesgos demograficos ni de poblaciones fuera de CHB-MIT.

## Enlaces
- Hugging Face: https://huggingface.co/hung2903/tiny-dlif
- CHB-MIT (PhysioNet): doi 10.13026/C2K01R (ODC-By 1.0)
- Shoeb et al. 2004: doi 10.1016/j.yebeh.2004.05.005
- PhysioNet: doi 10.1038/s44360-026-00096-z
- Zheng et al., Nature Communications 2024, 15:277
- Herbozo Contreras et al. 2025: doi 10.1088/2634-4386/adc0b9
