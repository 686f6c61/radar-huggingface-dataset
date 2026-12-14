# GlucoseDao/kron-ppg-wrist-age

## Resumen

KronPPG wrist age (GlucoPhone) es un modelo de regresion tabular en formato ONNX desarrollado por GlucoseDao que estima la edad biologica del usuario a partir de la senal de fotopletismografia (PPG) verde captada por un smartwatch. El modelo procesa la senal en streaming: cada grafo ONNX consume bloques de 5 segundos (6 fragmentos de 125 muestras a 25 Hz) y mantiene su estado recurrente entre ellos, lo que permite ejecutarlo en el propio telefono con un coste de CPU de aproximadamente 12 segundos por hora de senal.

El modelo combina un encoder KronLSTM de 6 capas y anchura 256 (5.846.065 parametros) entrenado de forma auto-supervisada mediante prediccion del siguiente parche con contraste por participante, sobre 160.000 pasos y datos PPG de licencia abierta (VitalDB, GalaxyPPG, Galaxy Watch Active 2, PPG-DaLiA, UTSA-PPG y WF-PPG). La cabeza de regresion de edad es una regresion ridge entrenada sobre la media de los embeddings por ventana de 114 personas de cuatro conjuntos de muneca.

Es relevante porque demuestra un pipeline completo de inferencia en dispositivo (on-device) con cuantizacion int8 que reduce el modelo a 8,3 MB manteniendo la edad dentro de 0,13 anos respecto a float32, aunque su precision es deliberadamente modesta: el error absoluto medio es de 10,06 anos frente a 9,63 de adivinar la mediana, con una correlacion de r = 0,66 y un sesgo de -9,01 anos (lee a las personas demasiado jovenes). No es un dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KronLSTM recurrente (6 capas, anchura 256, parches de 5 muestras a 25 Hz) con cabeza de regresion ridge |
| Parametros totales | 5.846.322 (encoder: 5.846.065) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 30 s (6 fragmentos de 125 muestras a 25 Hz); estado recurrente persistente entre ventanas |
| Tipos de cuantizacion | float32 e int8 (proyecciones int8; cabeza de edad, embedding de entrada y puertas recurrentes en float32) |
| Idiomas soportados | no disponible (modelo de senal, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (stream.onnx, stream.int8.onnx), safetensors y config.json para PyTorch |

## Arquitectura y entrenamiento

El encoder es un KronLSTM de 6 capas con anchura 256 que opera sobre senal PPG remuestreada a 25 Hz y dividida en parches de 5 muestras. Se entreno de forma auto-supervisada con la tarea de prediccion del siguiente parche y un contraste entre participantes, durante 160.000 pasos, usando exclusivamente conjuntos PPG de licencia abierta: VitalDB, GalaxyPPG, Galaxy Watch Active 2, PPG-DaLiA, UTSA-PPG y WF-PPG. La cabeza de edad es una regresion ridge ajustada sobre la media de los embeddings de ventana de cada persona, con 114 individuos de galaxy_active2 (49 personas, 21-43 anos), galaxyppg (23, 20-29), ppg_dalia (15, 21-55) y wf_ppg (27, 20-32).

La innovacion tecnica principal es el diseno en streaming: el grafo ONNX recibe `samples` (1, 125), `valid` (1, 25), `pool_sum`, `pool_count` y un par `recurrent_state_i` / `conv_state_i` por capa; cada salida `X_next` se realimenta como `X` en el siguiente fragmento. Al inicio de cada ventana aceptada de 30 s se ponen a cero los estados recurrentes y convolucionales, manteniendo `pool_sum` y `pool_count` entre ventanas; las ventanas rechazadas por la puerta de calidad (periodicidad < 0,35 o cualquier |x| > 20) se omiten sin modificar el estado. La receta de la app incluye negar el PPG verde del SDK de Samsung, filtro paso banda 0,5-8 Hz, remuestreo a 25 Hz, escalado robusto por ventana (mediana, IQR/1,349) y alimentacion en 6 fragmentos de 125 muestras.

## Capacidades

- Regresion tabular en streaming: estima la edad a partir de senal PPG verde de smartwatch, manteniendo estado entre fragmentos de 5 s.
- Procesamiento de senal con puerta de calidad integrada: descarta ventanas aperiódicas o con valores atipicos.
- Inferencia on-device en CPU: un fragmento mediano tarda 16,7 ms en un hilo de CPU (14,7 ms en int8).
- Acumulacion entre ventanas mediante `pool_sum` y `pool_count`, que permite promediar multiples ventanas aceptadas.
- Ejecucion en telefono mediante ONNX Runtime, con variante int8 de 8,3 MB.
- No dispone de generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Estimacion de edad de referencia en aplicaciones de bienestar con Galaxy Watch: el modelo consume el PPG verde del SDK de Samsung, aplica la receta de preprocesado y produce una edad tras acumular ventanas aceptadas de 30 s; es adecuado por su tamano (8,3 MB en int8) y su coste de CPU reducido.
- Calibracion personalizada en produccion: la model card indica que calibrar el modelo con unas decenas de usuarios de Galaxy Watch de edad conocida es lo que hace utilizable el numero, por lo que puede integrarse en un flujo de onboarding que ajuste un offset por dispositivo.
- Monitorizacion pasiva de tendencias de edad biologica a lo largo del tiempo: al promediar muchas ventanas aceptadas se reduce la variabilidad por calidad de senal, y el estado persistente entre ventanas encaja con un servicio en segundo plano del telefono.
- Filtrado y control de calidad de senales PPG en pipelines de investigacion: la puerta de calidad (periodicidad < 0,35, |x| > 20) y los fixtures de paridad permiten validar implementaciones propias antes de procesar cohortes.
- Prototipado de investigacion sobre envejecimiento y PPG: el encoder auto-supervisado y la cabeza ridge son reutilizables para experimentos con nuevas cohortes o nuevas cabezas de regresion.
- Verificacion de portabilidad entre plataformas: los fixtures de paridad (entrada cruda, veredictos de la puerta y salidas esperadas por ventana con tolerancias) permiten comprobar que una implementacion en otro runtime reproduce los resultados de fp32 e int8.

## Benchmarks y rendimiento

Evaluacion del error absoluto medio en anos sobre dos cohortes no vistas por las cabezas, comparado con adivinar la mediana de la cohorte. Error medio negativo significa que la cabeza lee a las personas demasiado jovenes.

| Cabeza entrenada con | Personas | MAE cohorte amplia de edad | Mediana | Error medio | r | MAE cohorte de pulsera | Mediana | Error medio | r |
|---|---|---|---|---|---|---|---|---|---|
| Conjuntos de muneca permisivos (liberada) | 114 | 10,06 | 9,63 | -9,01 | 0,66 | 14,61 | 13,75 | -12,42 | 0,55 |
| + VitalDB (dedo) | 5.994 | 10,45 | 9,63 | -8,02 | 0,41 | 16,49 | 13,75 | -13,59 | 0,49 |
| + VitalDB + BIDMC (dedo) | 6.046 | 10,36 | 9,63 | -7,99 | 0,42 | 16,43 | 13,75 | -13,3 | 0,48 |

La cohorte amplia de edad es un conjunto de presion arterial sin manguito con PPG de dedo; la cohorte de pulsera es un estudio de sueno con otra pulsera. Ninguna es un Galaxy Watch. Tras eliminar el desplazamiento medio, el error de la cabeza liberada baja a 7,17 anos.

Paridad int8 frente a float32 (fixtures):

| Fixture | Ventana | Puerta | Periodicidad | Pool count | Edad fp32 | Edad int8 |
|---|---|---|---|---|---|---|
| Sintetico (semilla 7) | 0 | aceptada | 0,9543 | 150 | 58,976 | 59,027 |
| Sintetico (semilla 7) | 1 | rechazada (aperiodica) | 0,1211 | 150 | 58,976 | 59,027 |
| Sintetico (semilla 7) | 2 | aceptada | 0,9346 | 300 | 57,926 | 58,018 |
| GalaxyPPG P03 | 0 | aceptada | 0,7492 | 150 | 23,125 | 23,051 |
| GalaxyPPG P03 | 1 | rechazada (aperiodica) | 0,1659 | 150 | 23,125 | 23,051 |
| GalaxyPPG P03 | 2 | aceptada | 0,9083 | 300 | 22,921 | 22,758 |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para CPU en telefono. El grafo float32 ocupa 24,1 MB y el int8 8,3 MB.
- GPU recomendadas: no disponible; no se menciona uso de GPU.
- Cabe en cualquier dispositivo con CPU moderna: un fragmento mediano tarda 16,7 ms en un hilo de CPU (14,7 ms en int8), unos 12,0 s de CPU por hora de senal.
- Opciones de despliegue: ONNX Runtime (libreria declarada: onnx); los pesos tambien estan en safetensors y config.json para PyTorch mediante `kron_ppg` de kron-fm.
- Latencia y throughput: 16,7 ms por fragmento de 125 muestras en fp32 y 14,7 ms en int8, en un hilo de CPU.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables de la misma categoria (regresion de edad a partir de PPG en streaming) en la informacion disponible.

## Limitaciones y advertencias

- Precision limitada: el MAE en la cohorte amplia de edad es 10,06 anos frente a 9,63 de adivinar la mediana; el modelo ordena mejor de lo que situa (r = 0,66) y lee a las personas unos 9 anos demasiado jovenes de media.
- Sesgo de edad: los conjuntos de entrenamiento de muneca cubren edades de 20 a 55 anos, por lo que la cabeza conoce poco las munecas mayores y las lee jovenes.
- Generalizacion entre dispositivos: todas las metricas provienen de dispositivos distintos del Galaxy Watch para el que esta pensado; la escala de cada dispositivo requiere su propia calibracion.
- Variabilidad por ventana: la estimacion de una persona se mueve con la calidad de la senal y el numero de ventanas aceptadas; conviene promediar muchas.
- No es un dispositivo medico y no dice nada sobre la salud.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; revisar implicaciones antes de uso comercial.
- Datos de evaluacion: las cohortes de evaluacion estan bajo terminos solo de investigacion y no se distribuyen; solo se publican los numeros.

## Enlaces

- Hugging Face: https://huggingface.co/GlucoseDao/kron-ppg-wrist-age
- Codigo (kron-fm, modulo kron_ppg): https://github.com/antonkulaga/kron-fm
- VitalDB: Lee et al. 2022, Sci Data 9:279 (CC BY 4.0)
- GalaxyPPG: Zenodo 14635823 (CC BY 4.0)
- Galaxy Watch Active 2 free-living: Baigutanova et al. 2025, Sci Data (CC BY 4.0)
- PPG-DaLiA: Reiss et al. 2019, Sensors 19:3079 (CC BY 4.0)
- UTSA-PPG: Xu et al. 2025, IEEE ICHI (MIT)
- WF-PPG: 2025, Sci Data, figshare 27011998 (CC BY 4.0)
- BIDMC: Pimentel et al. 2016, IEEE TBME 64:1914 (ODC-By 1.0)
