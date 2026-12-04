# mkieffer/pEEG-39M

## Resumen

pEEG-39M es un codificador de electroencefalografía (EEG) de scalp con 38,6 millones de parámetros, destilado del modelo docente pEEG-605M (604,5 millones de parámetros). Lo desarrolla el autor identificado como mkieffer y se distribuye bajo una licencia propia denominada "eegfm-responsible-use". El modelo transforma una ventana de EEG de cualquier subconjunto de canales del sistema 10-20 en un vector de características de 512 dimensiones por canal más una representación agregada, pensada para alimentar cabezas de predicción ligeras y congeladas.

La relevancia del modelo reside en su enfoque de eficiencia: emplea destilación con el mismo objetivo de preentrenamiento que el docente (SALT, basado en predecir latentes de un docente congelado sobre parches enmascarados, dentro de la familia JEPA), pero reduce el coste de inferencia hasta poder ejecutarse en un navegador mediante un runtime WebAssembly. El resultado, según la propia model card, es mixto: supera a un estudiante anterior de 39M en seis de ocho tareas tras ajuste fino, pero queda por debajo de su docente en varias cabezas lineales congeladas.

Se trata de un modelo de extracción de características para investigación en neurociencia, no de una herramienta diagnóstica. Su utilidad práctica está en servir como extractor de representaciones sobre el que entrenar clasificadores ligeros de tareas EEG (crisis epilépticas, estadios de sueño, demencias, imaginación motora) sin necesidad de infraestructura de GPU pesada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador tipo transformer con objetivo de preentrenamiento SALT (familia JEPA); destilado de pEEG-605M |
| Parámetros totales | 38,6M (codificador de inferencia); 52,6M en el checkpoint de entrenamiento (incluye predictor y cabezas descartados) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; acepta ventanas de 0,3 a 30 s según las pruebas del runtime |
| Tipos de cuantización | float16 (f16) e int8 (i8, cuantización por fila de salida con escalas float32) |
| Idiomas soportados | no disponible (modelo de señales EEG, no lingüístico) |
| Licencia | eegfm-responsible-use (licencia propia, "other") |
| Formato de pesos | .npz (bundles con miembros almacenados y metadatos JSON); cabezas en .json |

## Arquitectura y entrenamiento

El modelo es un codificador que procesa ventanas de EEG de scalp de cualquier subconjunto de canales del sistema 10-20 (las derivaciones bipolares se nombran como "A-B") y produce una característica de 512 dimensiones por canal más una característica agregada. Se entrenó mediante destilación desde el codificador pEEG-605M congelado, usando el mismo objetivo que el docente: SALT, en el que el estudiante predice los latentes del docente para parches enmascarados. La optimización empleó el optimizador Muon. Un predictor mapea los tokens del estudiante a los latentes de 1664 dimensiones del docente y se descarta tras el entrenamiento.

El entrenamiento consistió en 15.000 pasos de 256 ventanas sobre los mismos datos que el docente: TUH y CinC 2018, eliminando de los datos de preentrenamiento todos los pacientes de TUH que aparecen en las particiones de validación o test de las tareas de evaluación (668 pacientes). Proviene de una única ejecución de entrenamiento (una semilla). Existe un estudiante menor de 18,2M de parámetros destilado de la misma forma (mkieffer/pEEG-18M). El checkpoint de entrenamiento tiene 52,6M de parámetros; los 14,0M restantes corresponden al predictor y sus cabezas de salida, descartados en inferencia.

## Capacidades

- Extracción de características de ventanas de EEG de cualquier subconjunto de canales del sistema 10-20, incluidas derivaciones bipolares.
- Generación de una característica de 512 dimensiones por canal y una característica agregada, aptas para alimentar cabezas de clasificación ligeras.
- Inferencia en navegador mediante runtime WebAssembly, con pesos en float16 o int8.
- Cabezas lineales congeladas incluidas para 13 tareas EEG: detección de crisis (CHB-MIT, Siena, HMS), patrones de UCI (HMS de seis clases, descargas periódicas lateralizadas, delta rítmica lateralizada), normal/anormal y eventos (NMT), estadios de sueño (HMC), Alzheimer/demencia frontotemporal/sano (ADFTD) e imaginación motora (PhysioNet).
- Read-outs lineales de medidas cuantitativas de EEG en `clin/heads.json`: ratio alfa/delta logarítmico, ratios theta/beta y lento/rápido, asimetría izquierda-derecha por territorio vascular, índice de simetría cerebral y bandera de enlentecimiento focal.
- No soporta tool calling, agentes ni capacidades multilingües; es un extractor de características de señales, no un modelo generativo de texto.

## Casos de uso

- Detección de crisis epilépticas en investigación: usar las cabezas incluidas (CHB-MIT, Siena, HMS) o entrenar un clasificador lineal sobre las características congeladas para distinguir crisis de fondo en registros de scalp o de UCI.
- Clasificación de patrones de UCI: la cabeza HMS de seis clases permite separar crisis, descargas periódicas lateralizadas y generalizadas, delta rítmica lateralizada y generalizada, y otros patrones en registros de cuidados intensivos.
- Estadificación del sueño: la cabeza HMC de cinco clases clasifica estadios de sueño a partir de ventanas EEG, útil en pipelines de análisis automático de polisomnografía.
- Cribado de demencias: la cabeza ADFTD distingue Alzheimer, demencia frontotemporal y sano por ventana, como herramienta de investigación en estudios de cohortes.
- Imaginación motora en interfaces cerebro-computador: la cabeza PhysioNet de cuatro clases sirve como base para prototipos de BCI basados en EEG.
- Extracción de medidas cuantitativas de EEG: usar `clin/heads.json` para obtener ratios de potencia, asimetrías por territorio vascular e índice de simetría cerebral sin diseñar el pipeline de features manualmente.
- Inferencia en el navegador o en dispositivos modestos: el runtime WebAssembly con pesos f16 (79,0 MB) o i8 (41,5 MB) permite procesar ventanas de 10 s y 19 canales en unos 236 ms en un portátil Apple M1 Max, adecuado para demos y herramientas clínicas ligeras.

## Benchmarks y rendimiento

Puntuaciones de las cabezas lineales congeladas en la partición de test de cada tarea, comparadas con el estudiante anterior de 39M y con el docente pEEG-605M (las celdas "–" indican que ese modelo no tiene la cabeza):

| Tarea | Métrica | pEEG-39M | Estudiante 39M anterior | Docente pEEG-605M |
|---|---|---|---|---|
| CHB-MIT crisis | AUROC / balanced accuracy | 1,000 / 0,993 | 1,000 / 0,993 | 1,000 / 0,994 |
| Siena crisis | AUROC / balanced accuracy | 0,973 / 0,883 | 0,964 / 0,902 | 0,974 / 0,894 |
| HMS crisis | AUROC / balanced accuracy | 0,882 / 0,794 | – | – |
| HMS seis clases | no disponible en la información | – | – | – |

El resto de las puntuaciones por tarea no aparece en la información proporcionada. La model card indica además que, frente al estudiante anterior de 39M, este modelo está por detrás en la partición de test de HMS y a la par en validación, por delante tras ajuste fino en seis de ocho tareas y por debajo en cinco de las nueve cabezas lineales congeladas que ambos comparten. Frente a su docente, queda por detrás en HMS y en cinco de las ocho cabezas compartidas, y a la par en las otras tres.

Acuerdo con PyTorch medido a través del runtime WebAssembly sobre 11 entradas sintéticas (1 a 64 canales, 0,3 a 30 s):

| Formato | Coseno mínimo frente a PyTorch f32 (agregado) | Diferencia máxima relativa con los mismos pesos |
|---|---|---|
| f16 | 0,9999994 | 3,0e-6 |
| i8 | 0,99981 | 4,5e-6 |

## Requisitos de hardware

- El codificador de inferencia ocupa 79,0 MB en float16 y 41,5 MB en int8, por lo que cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- Memoria WebAssembly: como máximo 160 MB con f16 y 124 MB con i8 sobre las entradas de prueba.
- Velocidad: 236 ms por ventana de 10 s y 19 canales con pesos f16 en un navegador de escritorio sobre un portátil Apple M1 Max con build multihilo y 8 hilos; equipos más lentos y teléfonos tardan más.
- Despliegue previsto mediante el runtime WebAssembly de la librería `eegfm`; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- No se proporcionan estimaciones de throughput para GPU dedicadas (A100, H100, RTX 4090); no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-39M (este modelo) | 38,6M (inferencia) | ventanas de 0,3 a 30 s | Ver tabla de benchmarks | eegfm-responsible-use | Hugging Face (mkieffer/pEEG-39M) |
| pEEG-18M | 18,2M | no disponible | no disponible en la información | eegfm-responsible-use | Hugging Face (mkieffer/pEEG-18M) |
| pEEG-605M (docente) | 604,5M | no disponible | Mejor en HMS y en cinco de ocho cabezas compartidas que este modelo | eegfm-responsible-use | Hugging Face (mkieffer/pEEG-605M) |
| Estudiante 39M anterior | 39M | no disponible | Por delante en test de HMS y en cinco de nueve cabezas compartidas | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor califica el resultado como mixto: el modelo queda por detrás de su docente en HMS y en cinco de las ocho cabezas lineales compartidas.
- Proviene de una única ejecución de entrenamiento (una semilla), por lo que no hay estimación de varianza entre semillas.
- Algunos conjuntos de test son muy pequeños (dos o tres pacientes con crisis en CHB-MIT y Siena, 30 ventanas en `nmt_event_side`), de modo que sus puntuaciones son aproximadas.
- Las cabezas incluidas son read-outs de investigación, no herramientas diagnósticas; no deben usarse para decisiones clínicas.
- La licencia "eegfm-responsible-use" es propia y restringe el uso; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo procesa señales EEG, no texto: no tiene capacidades lingüísticas, de tool calling ni de agentes.
- El rendimiento en navegador depende del hardware; en equipos lentos y teléfonos la latencia aumenta respecto a los 236 ms medidos.
- No se documentan sesgos demográficos ni de otro tipo, pero los datos de preentrenamiento (TUH y CinC 2018) condicionan la generalización a otras poblaciones y montajes.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-39M
- Modelo docente pEEG-605M: https://huggingface.co/mkieffer/pEEG-605M
- Estudiante menor pEEG-18M: https://huggingface.co/mkieffer/pEEG-18M
