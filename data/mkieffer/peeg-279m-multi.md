# mkieffer/pEEG-279M-Multi

## Resumen

pEEG-279M-Multi es un codificador de electroencefalografía (EEG) de 279,2 millones de parámetros desarrollado por el autor mkieffer y publicado bajo la familia de modelos pEEG. Convierte una ventana de EEG de cuero cabelludo (cualquier subconjunto de canales del sistema 10-20, incluidas derivaciones bipolares) en un vector de características de 1280 dimensiones por canal, más una característica agrupada (pooled). El modelo está pensado como extractor de características congeladas que alimenta cabezas lineales ligeras para tareas de clasificación EEG concretas.

El modelo se preentrenó de forma autosupervisada con el objetivo SALT: un estudiante aprende a predecir, para parches enmascarados, los latentes de un profesor congelado basado en autoencoder enmascarado, optimizado con Muon. El preentrenamiento usó 24 fuentes de datos (TUH, CinC 2018 y 22 colecciones de investigación abiertas) durante 20.000 pasos de 512 ventanas, eliminando a los 668 pacientes de TUH que aparecen en las particiones de validación o test de las tareas de evaluación, lo que convierte a este modelo en una variante de solapamiento cero con los conjuntos de evaluación.

Es relevante porque combina un tamaño moderado (279M de parámetros en inferencia) con un runtime WebAssembly que permite ejecutar el codificador en el navegador, y porque incluye 13 cabezas de predicción lineales congeladas para tareas EEG abiertas. La evaluación del checkpoint final está incompleta: faltan resultados de ajuste fino en tareas públicas como imaginería motora, habla imaginada, FACED, Sleep-EDF y Mumtaz 2016.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador EEG) con preentrenamiento autosupervisado SALT (estudiante que predice latentes de un profesor MAE congelado) |
| Parametros totales | 279,2M en inferencia; 314,5M en el checkpoint de entrenamiento (35,3M corresponden al predictor, descartado en inferencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de EEG de 0,3 a 30 s (según pruebas del runtime); canales de 1 a 64; frecuencia de muestreo variable según tarea (no se especifica un único valor) |
| Tipos de cuantizacion | float16 (f16) e int8 (i8, cuantización por fila de salida con escalas float32) |
| Idiomas soportados | no disponible (modelo de señales EEG, no de texto) |
| Licencia | eegfm-responsible-use (licencia de uso responsable, archivo LICENSE) |
| Formato de pesos | .npz (bundles con miembros almacenados y meta JSON), leídos por runtime WebAssembly; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un codificador transformer que procesa ventanas de EEG de cuero cabelludo. El preentrenamiento sigue el objetivo SALT: un estudiante aprende a predecir, para parches enmascarados, los latentes de un profesor congelado basado en autoencoder enmascarado (MAE). La optimización usa Muon. Durante el preentrenamiento se emplea un predictor de 6 bloques y 35,3M de parámetros que se descarta en inferencia, de ahí la diferencia entre los 314,5M del checkpoint de entrenamiento y los 279,2M del codificador de inferencia.

El entrenamiento se realizó sobre 24 fuentes (TUH, CinC 2018 y 22 colecciones de investigación abiertas) durante 20.000 pasos de 512 ventanas, con una única semilla (una sola ejecución de preentrenamiento). Se eliminaron los 668 pacientes de TUH que aparecen en las particiones de validación o test de cualquiera de las tareas de evaluación, lo que da lugar a la variante de solapamiento cero. El modelo de comparación es un codificador anterior con la misma arquitectura, objetivo y 24 fuentes, entrenado 40.000 pasos pero sin eliminar a los pacientes de evaluación. El modelo mayor entrenado solo con las dos fuentes clínicas es pEEG-605M.

## Capacidades

- Extracción de características EEG: convierte ventanas de EEG en un vector de 1280 dimensiones por canal más una característica agrupada.
- Soporte de cualquier subconjunto de canales del sistema 10-20, incluidas derivaciones bipolares nombradas como "A-B" y posiciones de electrodo explícitas.
- Ventanas de 0,3 a 30 s y de 1 a 64 canales según las pruebas del runtime.
- 13 cabezas de predicción lineales congeladas para tareas EEG abiertas: crisis vs. fondo (CHB-MIT, Siena, HMS), patrones de UCI (HMS de 6 clases), descargas periódicas lateralizadas vs. generalizadas (HMS), normal vs. anómalo (NMT), evento vs. fondo (NMT), lado del evento (NMT), tipo de evento (NMT, 5 clases), fase de sueño (HMC, 5 clases), Alzheimer vs. demencia frontotemporal vs. sano (ADFTD, 3 clases) e imaginería motora (PhysioNet, 4 clases).
- Lecturas lineales de medidas EEG cuantitativas (clin/heads.json): ratio alfa/delta logarítmico, ratios theta/beta y lento/rápido, asimetría izquierda-derecha por territorio vascular, índice de simetría cerebral y bandera de enlentecimiento focal.
- Ejecución en navegador mediante runtime WebAssembly (f16 e i8), con hasta 700 MB (f16) y 426 MB (i8) de memoria en las pruebas.
- No dispone de generación de texto, tool calling, agentes ni capacidades multimodales de texto/visión/audio.

## Casos de uso

- Detección de crisis epilépticas en investigación: usar la cabeza `chbmit` o `siena` sobre las características congeladas del codificador para clasificar ventanas de EEG como crisis vs. fondo, con la ventaja de que el codificador no ha visto a los pacientes de test.
- Monitorización de patrones en UCI: aplicar las cabezas `hms6`, `hms_lat_pd` y `hms_lat_rda` para clasificar patrones de UCI (crisis, LPD, GPD, LRDA, GRDA, otro) y descargas periódicas lateralizadas vs. generalizadas en ventanas de EEG de cuidados intensivos.
- Clasificación de fase de sueño: usar la cabeza `hmc` (5 clases) sobre características congeladas para estadificación del sueño en investigación con el conjunto HMC.
- Detección de anomalías en registros EEG: aplicar `nmt_abnormal` y `nmt_event` para distinguir registros normales de anómalos y eventos de fondo en el conjunto NMT.
- Apoyo a la investigación en demencias: usar la cabeza `adftd` para clasificar Alzheimer vs. demencia frontotemporal vs. sano por ventana en estudios comparativos.
- Extracción de medidas EEG cuantitativas: emplear `clin/heads.json` para obtener ratios espectrales, asimetrías por territorio vascular e índice de simetría cerebral a partir de ventanas en montaje bipolar TCP de 20 canales.
- Ejecución en navegador o entornos sin GPU: desplegar el bundle i8 (292 MB) en el runtime WebAssembly para demos interactivas o preprocesado en cliente, con latencias de aproximadamente 1,2 s por ventana de 10 s y 19 canales en un portátil con Apple M1 Max.
- Investigación en imaginería motora: aplicar la cabeza `physionet_mi` (4 clases) sobre características congeladas para experimentos de interfaces cerebro-computador.

## Benchmarks y rendimiento

Resultados de las cabezas lineales congeladas sobre la partición de test retenida de cada tarea, comparados con el modelo de 24 fuentes y 40.000 pasos (misma tarea, particiones y sonda):

| Tarea | Métrica | Este modelo | Modelo 24 fuentes, 40k pasos |
|---|---|---|---|
| CHB-MIT crisis | AUROC / accuracy balanceada | 1,000 / 0,993 | 1,000 / 0,995 |
| Siena crisis | AUROC / accuracy balanceada | 0,946 / 0,872 | 0,946 / 0,837 |
| HMS crisis | AUROC / accuracy balanceada | 0,869 / 0,781 | 0,889 / 0,806 |
| HMS seis patrones | accuracy balanceada / kappa / KL a votos expertos | 0,628 / 0,503 / 0,794 | 0,629 / 0,515 / 0,802 |
| HMS descargas periódicas, lado | AUROC / accuracy balanceada | 0,971 / 0,904 | 0,957 / 0,878 |
| HMS delta rítmico, lado | AUROC / accuracy balanceada | 0,842 / 0,748 | 0,886 / 0,779 |
| NMT normal vs. anómalo | AUROC / accuracy balanceada | 0,799 / 0,694 | 0,803 / 0,691 |

La model card indica que la evaluación del checkpoint final está incompleta: están terminadas la tarea HMS, las 13 cabezas de predicción, TUEV con codificador congelado y el ajuste fino en TUAB y TUEV. El ajuste fino en las tareas públicas (imaginería motora, habla imaginada, FACED, Sleep-EDF, Mumtaz 2016) y el resto de tareas TUH no tienen resultados para el checkpoint final. No se han publicado resultados de benchmarks adicionales más allá de los indicados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los bundles ocupan 567 MB (f16) y 292 MB (i8) en disco.
- Memoria del runtime WebAssembly: hasta 700 MB con f16 y 426 MB con i8 en las pruebas realizadas, por debajo del límite de 1 GiB del build de navegador.
- GPU recomendadas: no disponible. El modelo está diseñado para ejecutarse en el runtime WebAssembly, no se documentan requisitos de GPU.
- Cabe en GPU de consumo: no disponible (no se documenta despliegue en GPU).
- Opciones de despliegue: runtime WebAssembly propio de la librería eegfm; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1,2 s por ventana de 10 s y 19 canales con pesos f16 en un navegador de escritorio en un portátil (Apple M1 Max, build multihilo, 8 hilos); máquinas más lentas y teléfonos tardan más. Throughput no disponible.
- Precisión frente a PyTorch: coseno mínimo de 0,9999994 (f16) y 0,99992 (i8) en la característica agrupada; diferencia relativa máxima de 3,5e-6 (f16) y 2,6e-6 (i8) con los mismos pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Fuentes de preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-279M-Multi | 279,2M (inferencia); 314,5M (entrenamiento) | Ventanas de 0,3 a 30 s, 1 a 64 canales | 24 fuentes, solapamiento cero con pacientes de test | eegfm-responsible-use | Hugging Face, runtime WebAssembly |
| pEEG-605M | no disponible | no disponible | Solo las dos fuentes clínicas | no disponible | Hugging Face |
| Modelo 24 fuentes, 40k pasos (comparación interna) | Misma arquitectura que pEEG-279M | no disponible | 24 fuentes, con pacientes de evaluación incluidos | no disponible | No publicado bajo el nombre pEEG |

No se dispone de datos de otros modelos EEG comparables en la información proporcionada.

## Limitaciones y advertencias

- Evaluación incompleta: faltan resultados del checkpoint final en ajuste fino de tareas públicas (imaginería motora, habla imaginada, FACED, Sleep-EDF, Mumtaz 2016) y en el resto de tareas TUH.
- Entrenado con una sola semilla y una sola ejecución de preentrenamiento, lo que limita la estimación de variabilidad.
- Algunos conjuntos de test son pequeños (dos o tres pacientes con crisis en CHB-MIT y Siena, 30 ventanas en `nmt_event_side`), por lo que las puntuaciones son aproximadas.
- Las cabezas y lecturas son herramientas de investigación, no dispositivos de diagnóstico; no deben usarse para decisiones clínicas.
- Licencia eegfm-responsible-use: es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial y las obligaciones de uso responsable.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- El modelo solo incluye la ruta de inferencia del codificador en los bundles .npz; el predictor de preentrenamiento no está disponible.
- El rendimiento depende de la ventana, el montaje y la frecuencia de muestreo esperados por cada cabeza; usar una ventana distinta a la indicada en cada archivo de cabeza puede degradar los resultados.
- El runtime WebAssembly tiene un límite de 1 GiB de memoria en el build de navegador; ventanas o configuraciones mayores pueden excederlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-279M-Multi
- Modelo pEEG-605M: https://huggingface.co/mkieffer/pEEG-605M
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/mkieffer/pEEG-279M-Multi/blob/main/LICENSE
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
