# GlucoseDao/kron-ppg-wrist-age

## Resumen

KronPPG wrist age es un modelo de regresión tabular en formato ONNX desarrollado por GlucoseDAO que estima la edad biológica del usuario a partir de la señal de fotopletismografía (PPG) verde de un smartwatch Samsung Galaxy Watch. El modelo está diseñado para ejecutarse en el propio teléfono móvil, procesando la señal en fragmentos de 5 segundos con estado recurrente persistente entre fragmentos, lo que permite el procesamiento en streaming de grabaciones continuas.

El modelo se compone de un codificador KronLSTM auto-supervisado (6 capas, anchura 256, 5,846,065 parámetros) entrenado con predicción del siguiente parche y contraste entre participantes, seguido de una cabeza de regresión ridge entrenada sobre la media de los embeddings por ventana de cada persona. Se distribuye en dos variantes ONNX (float32 e int8) junto con los pesos en safetensors para PyTorch.

Es relevante porque demuestra un caso de uso realista de IA en wearables con un modelo pequeño (8,3 MB en int8) que cabe en un móvil, aunque sus propios autores advierten que la estimación de edad es aproximada: el error absoluto medio es de 10,06 años en una cohorte de amplio rango de edad, frente a 9,63 años de simplemente adivinar la mediana, y tiende a leer a las personas unos 9 años más jóvenes de lo que son.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KronLSTM (encoder recurrente con patches de 5 muestras) + cabeza ridge |
| Parametros totales | 5.846.322 (5.846.065 en el encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de 30 s (6 fragmentos de 125 muestras a 25 Hz); estado recurrente persistente entre ventanas |
| Tipos de cuantizacion | float32 y int8 (proyecciones en int8; cabeza de edad, embedding de entrada y puertas recurrentes en float32) |
| Idiomas soportados | no disponible (modelo numérico sobre señal PPG, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (stream.onnx, stream.int8.onnx), safetensors y config.json para PyTorch |
| Tamano del repo | 0.1 GB (stream.onnx: 24,1 MB; stream.int8.onnx: 8,3 MB) |
| Pipeline | tabular-regression |
| Frecuencia de muestreo | 25 Hz |
| Entradas del grafo | samples (1, 125), valid (1, 25), pool_sum, pool_count, recurrent_state_i / conv_state_i por capa |
| Latencia por fragmento | 16,7 ms (float32) / 14,7 ms (int8) en un hilo de CPU |

## Arquitectura y entrenamiento

El encoder es un KronLSTM de 6 capas con anchura 256 que opera a 25 Hz sobre patches de 5 muestras. Se entrenó de forma auto-supervisada con predicción del siguiente parche y un contraste entre participantes durante 160.000 pasos, utilizando únicamente datos PPG con licencias abiertas: VitalDB, GalaxyPPG, Galaxy Watch Active 2, PPG-DaLiA, UTSA-PPG y WF-PPG. La cabeza de edad es una regresión ridge ajustada sobre la media de los embeddings de ventana de cada persona, con datos de galaxy_active2 (49 personas, 21-43 años), galaxyppg (23 personas, 20-29 años), ppg_dalia (15 personas, 21-55 años) y wf_ppg (27 personas, 20-32 años).

La innovación principal es el diseño streaming: el grafo ONNX procesa fragmentos de 125 muestras y mantiene estados recurrentes (`recurrent_state_i`, `conv_state_i`) y de pooling (`pool_sum`, `pool_count`) entre fragmentos. Al inicio de cada ventana aceptada de 30 s se reinician los estados recurrentes y convolucionales, pero se conserva el pooling acumulado; las ventanas rechazadas por la puerta de calidad (periodicidad < 0,35 o |x| > 20) se omiten sin modificar el estado. La receta de la app incluye negación de la señal PPG verde del SDK de Samsung, interpolación lineal de huecos de hasta 0,5 s, filtrado band-pass 0,5-8 Hz con Butterworth de segundo orden de fase cero, remuestreo a 25 Hz y escalado robusto por ventana (mediana e IQR/1,349).

## Capacidades

- Estimación de edad a partir de señal PPG verde de smartwatch en streaming continuo.
- Regresión tabular sobre embeddings recurrentes con estado persistente entre ventanas.
- Puerta de calidad integrada que rechaza ventanas aperiodicas o con valores atípicos.
- Ejecución en CPU de móvil con dos variantes de precisión (float32 e int8).
- Procesamiento por ventanas de 30 s con agregación mediante pooling acumulado.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni agentes.

## Casos de uso

- Estimación de edad en wearables: el modelo procesa la señal PPG verde del Galaxy Watch en fragmentos de 5 s y devuelve una estimación de edad tras la última ventana aceptada, ejecutándose íntegramente en el teléfono sin enviar datos a la nube.
- Monitorización de tendencias de envejecimiento fisiológico: al promediar muchas ventanas aceptadas a lo largo de días o semanas se obtiene una señal agregada de edad biológica que puede seguirse en el tiempo, siempre con calibración previa.
- Calibración personalizada en apps de salud: el modelo sirve como base que el desarrollador recalibra con unas decenas de usuarios Galaxy Watch de edad conocida para corregir el sesgo de -9 años observado.
- Investigación con cohortes de wearables: el pipeline streaming permite procesar grabaciones largas (12 s de CPU por hora de señal) en estudios con cientos de participantes sin infraestructura GPU.
- Detección de anomalías en la calidad de la señal: la puerta de periodicidad y el umbral |x| > 20 pueden reutilizarse para descartar segmentos corruptos en pipelines de PPG.
- Prototipado de biomarcadores en dispositivos de bajo consumo: el grafo int8 de 8,3 MB cabe en aplicaciones móviles y permite experimentar con nuevas cabezas de regresión sobre el encoder congelado.
- Integración en pipelines de investigación clínica: los pesos en safetensors y la API PyTorch de kron-fm facilitan el reentrenamiento de la cabeza ridge con datos propios.

## Benchmarks y rendimiento

Evaluación en dos cohortes no vistas por las cabezas, con error absoluto medio en años (menor es mejor) frente a adivinar la mediana de la cohorte. Error medio negativo indica que el modelo lee a las personas más jóvenes de lo que son.

| Cabeza entrenada con | Personas | MAE cohorte amplia | Mediana | Error medio | r | MAE cohorte wristband | Mediana | Error medio | r |
|---|---|---|---|---|---|---|---|---|---|
| Conjuntos wrist permisivos (liberada) | 114 | 10,06 | 9,63 | -9,01 | 0,66 | 14,61 | 13,75 | -12,42 | 0,55 |
| + VitalDB (dedo) | 5.994 | 10,45 | 9,63 | -8,02 | 0,41 | 16,49 | 13,75 | -13,59 | 0,49 |
| + VitalDB + BIDMC (dedo) | 6.046 | 10,36 | 9,63 | -7,99 | 0,42 | 16,43 | 13,75 | -13,3 | 0,48 |

La cohorte de amplio rango de edad es un conjunto de presión arterial sin manguito con PPG de dedo; la cohorte wristband es un estudio de sueño con otra pulsera. Ninguna es un Galaxy Watch. Tras eliminar el desplazamiento medio, el error de la variante liberada cae a 7,17 años.

Paridad de cuantización (fixtures sintéticos y GalaxyPPG P03): la variante int8 difiere de float32 en 0,13 años en la comprobación de exportación; en los fixtures, las edades por ventana difieren entre 0,05 y 0,19 años.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU. El grafo float32 ocupa 24,1 MB y el int8 8,3 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU de teléfono móvil.
- Cabe en GPU consumer: sí, aunque no es su objetivo; también cabe en CPU de móvil.
- Despliegue: ONNX Runtime (formato nativo del modelo) y PyTorch mediante kron-fm (`kron_ppg`) con safetensors.
- Latencia y throughput: 16,7 ms por fragmento en float32 y 14,7 ms en int8 sobre un hilo de CPU; aproximadamente 12,0 s de CPU por hora de señal.
- Estado recurrente: requiere gestionar los tensores de estado por capa según las formas de `stream.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KronPPG wrist age | 5,85 M | Ventanas de 30 s, streaming | MAE 10,06 años (cohorte amplia), r = 0,66 | AGPL-3.0 | ONNX y safetensors en Hugging Face |
| Modelos de edad cronológica por PPG (literatura) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Regresión ridge sobre características PPG clásicas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados de modelos equivalentes de estimación de edad por PPG en la información proporcionada.

## Limitaciones y advertencias

- El error absoluto medio (10,06 años) es ligeramente peor que adivinar la mediana de la cohorte (9,63 años); el modelo ordena personas por edad mejor de lo que las sitúa (r = 0,66).
- Sesgo sistemático: lee a las personas unos 9 años más jóvenes de media (-9,01 años en la cohorte amplia, -12,42 en la cohorte wristband).
- Los conjuntos de entrenamiento de muñeca cubren edades de 20 a 55 años, por lo que la cabeza conoce poco las muñecas mayores y las lee jóvenes.
- Todas las métricas provienen de dispositivos distintos del Galaxy Watch objetivo; la escala de cada dispositivo requiere su propia calibración con decenas de usuarios de edad conocida.
- La estimación de una persona varía con la calidad de la señal y el número de ventanas aceptadas; se recomienda promediar muchas.
- No es un dispositivo médico y no dice nada sobre la salud.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red, lo que puede restringir su integración en productos comerciales cerrados.
- Los datos de las cohortes de evaluación están bajo términos de solo investigación y no se distribuyen.
- La puerta de calidad rechaza ventanas con periodicidad < 0,35 o |x| > 20, lo que puede descartar señal válida en condiciones de movimiento.

## Enlaces

- Hugging Face: https://huggingface.co/GlucoseDao/kron-ppg-wrist-age
- Repositorio kron-fm: https://github.com/antonkulaga/kron-fm
- VitalDB (Lee et al. 2022, Sci Data 9:279, CC BY 4.0): https://doi.org/10.1038/s41597-022-01387-2
- GalaxyPPG (Zenodo 14635823, CC BY 4.0): https://zenodo.org/records/14635823
- Galaxy Watch Active 2 free-living (Baigutanova et al. 2025, Sci Data, CC BY 4.0): no disponible
