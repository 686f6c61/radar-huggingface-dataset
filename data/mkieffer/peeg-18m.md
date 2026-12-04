# mkieffer/pEEG-18M

## Resumen

pEEG-18M es un codificador de electroencefalografía (EEG) de 18,2 millones de parámetros desarrollado por mkieffer, destilado del modelo profesor pEEG-605M de 604,5 millones de parámetros. El modelo transforma una ventana de EEG de cuero cabelludo (cualquier subconjunto de canales del sistema 10-20, incluyendo derivaciones bipolares) en un vector de características de 384 dimensiones por canal más una característica agrupada. Su propósito es servir como extractor de representaciones congeladas que alimentan cabezas de tarea ligeras (regresión logística) para clasificación de señales EEG.

La relevancia del modelo reside en su enfoque de eficiencia: consigue un rendimiento cercano al de su profesor de 604,5M de parámetros con un coste computacional 33 veces menor, lo que permite ejecutarlo en navegador mediante un runtime WebAssembly. Se entrena con el objetivo SALT (predicción de latentes de un profesor congelado sobre parches enmascarados), una variante de la familia JEPA adaptada a señales fisiológicas. El modelo se distribuye en formato `.npz` con pesos en float16 o int8, junto con 13 cabezas lineales congeladas para tareas EEG abiertas y lecturas de medidas EEG cuantitativas.

El autor describe los resultados como "mixtos": frente a un estudiante anterior de 18M destilado de un checkpoint intermedio del profesor, este modelo mejora en algunas tareas (HMS, habla imaginada) pero retrocede en otras (imaginación motora, TUEV). Es un modelo de investigación, no una herramienta diagnóstica, y su licencia de uso responsable restringe aplicaciones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer con destilacion JEPA (objetivo SALT); predictor descartado en inferencia |
| Parametros totales | 18,2M (inferencia); 23,5M en checkpoint de entrenamiento (incluye predictor de 5,3M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de EEG de 0,3 a 30 s segun pruebas del runtime) |
| Tipos de cuantizacion | float16 (37,7 MB) e int8 con escalas float32 por fila (20,2 MB) |
| Idiomas soportados | No aplica (modelo de senales EEG, no de texto) |
| Licencia | eegfm-responsible-use (uso responsable, tipo "other") |
| Formato de pesos | `.npz` (miembros almacenados con metadatos JSON); no safetensors ni GGUF |

## Arquitectura y entrenamiento

pEEG-18M es un codificador transformer destilado del profesor pEEG-605M mediante el objetivo SALT: para parches enmascarados, el estudiante predice los latentes de un profesor congelado. Un predictor mapea los tokens del estudiante a los latentes de 1664 dimensiones del profesor y se descarta tras el entrenamiento. La optimización emplea el optimizador Muon. El estudiante se entrenó durante 15.000 pasos con lotes de 256 ventanas, partiendo de una única semilla.

Los datos de entrenamiento son los mismos que los del profesor: TUH (Temple University Hospital) y CinC 2018, con la eliminación de todos los pacientes de TUH que aparecen en las particiones de validación o test de las tareas de evaluación (668 pacientes). El modelo produce una característica de 384 dimensiones por canal más una característica agrupada. La innovación principal es la destilación de un modelo grande a uno pequeño manteniendo la utilidad de las representaciones para tareas downstream con cabezas lineales congeladas, junto con un runtime WebAssembly que permite inferencia en navegador con 119 ms por ventana de 10 s y 19 canales en un Apple M1 Max.

## Capacidades

- Extracción de características de EEG: convierte ventanas de EEG de cuero cabelludo en representaciones de 384 dimensiones por canal y una agrupada.
- Soporte de cualquier subconjunto de canales del sistema 10-20, incluyendo derivaciones bipolares (nombradas "A-B") y posiciones explícitas de electrodos.
- Clasificación de crisis epilépticas (CHB-MIT, Siena, HMS).
- Clasificación de patrones de UCI (crisis, LPD, GPD, LRDA, GRDA, otros) con la cabeza `hms6`.
- Detección de descargas periódicas lateralizadas frente a generalizadas y de delta rítmico lateralizado.
- Clasificación de normalidad/anormalidad de registros y detección de eventos (NMT).
- Clasificación de estadios de sueño (HMC, 5 clases).
- Diferenciación de Alzheimer, demencia frontotemporal y sano por ventana (ADFTD).
- Imaginación motora (PhysioNet, 4 clases).
- Lecturas de medidas EEG cuantitativas: ratio alfa/delta logarítmico, ratios theta/beta y lento/rápido, asimetría izquierda-derecha por territorio vascular, índice de simetría cerebral y flag de enlentecimiento focal.
- No soporta tool calling, agentes ni generación de texto (es un extractor de características, no un modelo generativo).

## Casos de uso

- Monitorización de crisis epilépticas en UCI: la cabeza `hms_seizure` y `hms6` permiten clasificar ventanas de EEG de pacientes críticos en seis patrones (crisis, LPD, GPD, LRDA, GRDA, otros) con un AUROC de 0,874 en la tarea binaria, adecuado para sistemas de alerta temprana.
- Detección de crisis en población pediátrica: la cabeza `chbmit` alcanza un AUROC de 1,000 y una precisión balanceada de 0,994 en CHB-MIT, lo que la hace útil para prototipos de vigilancia domiciliaria o en unidades de epilepsia infantil.
- Clasificación de estadios de sueño: la cabeza `hmc` sobre características congeladas permite segmentar registros nocturnos en cinco estadios sin reentrenar el codificador, útil en pipelines de polisomnografía automatizada.
- Detección de demencias: la cabeza `adftd` diferencia Alzheimer, demencia frontotemporal y sano por ventana, lo que permite construir herramientas de cribado en investigación clínica.
- Interfaz cerebro-computadora: la cabeza `physionet_mi` clasifica imaginación motora en cuatro clases, base para prototipos de BCI no invasiva.
- Extracción de biomarcadores EEG cuantitativos: `clin/heads.json` permite calcular ratios de potencia, asimetrías e índices de simetría directamente desde la ventana, útil para investigación en neurología sin necesidad de un pipeline de procesamiento manual.
- Inferencia en navegador o dispositivos de borde: el runtime WebAssembly con pesos int8 (20,2 MB, 95 MB de memoria) permite ejecutar el codificador en un portátil o teléfono para demos interactivas o aplicaciones de privacidad de datos (el EEG no sale del dispositivo).

## Benchmarks y rendimiento

Resultados de las cabezas lineales congeladas en sus particiones de test retenidas, comparados con el estudiante anterior de 18M (destilado del checkpoint de 10.000 pasos del profesor):

| Tarea | Metrica | pEEG-18M | Estudiante anterior 18M |
|---|---|---|---|
| CHB-MIT crisis | AUROC / precision balanceada | 1,000 / 0,994 | 1,000 / 0,994 |
| Siena crisis | AUROC / precision balanceada | 0,964 / 0,882 | 0,971 / 0,896 |
| HMS crisis | AUROC / precision balanceada | 0,874 / 0,788 | 0,877 / 0,777 |
| HMS seis patrones | precision balanceada / kappa / KL | 0,631 / 0,496 / 0,756 | 0,630 / 0,498 / 0,779 |
| HMS descargas periodicas, lado | AUROC / precision balanceada | 0,969 / 0,912 | 0,956 / 0,887 |
| HMS delta ritmico, lado | AUROC / precision balanceada | truncado en la informacion disponible | truncado en la informacion disponible |

El autor indica que, de las 13 cabezas lineales congeladas, el modelo supera al estudiante anterior en cinco, empata en tres y queda por debajo en cinco. Tambien esta por delante en la tarea HMS en ambas particiones y aproximadamente a la par tras fine-tuning (por delante en habla imaginada, por detras en imaginacion motora y TUEV).

Ajuste numerico con PyTorch (runtime WebAssembly, 11 entradas sinteticas de 1 a 64 canales, 0,3 a 30 s):

| Formato | Minimo coseno vs PyTorch f32 (agrupado) | Maxima diferencia relativa |
|---|---|---|
| f16 | 0,9999988 | 4,0e-6 |
| i8 | 0,99971 | 6,3e-6 |

## Requisitos de hardware

- VRAM estimada: minima; los pesos ocupan 37,7 MB (f16) o 20,2 MB (i8). La memoria del runtime WebAssembly medida es de 112 MB con f16 y 95 MB con i8.
- GPU recomendadas: no requiere GPU; el runtime WebAssembly se ejecuta en CPU. Para entrenamiento o fine-tuning del codificador seria necesaria una GPU, pero no se especifica en la informacion disponible.
- Cabe en cualquier GPU de consumo e incluso en CPU y navegador. No hay requisitos de VRAM significativos.
- Opciones de despliegue: runtime WebAssembly propio del proyecto (multihilo); el modelo se distribuye como `.npz` para ese runtime, no como safetensors ni GGUF. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 119 ms por ventana de 10 s y 19 canales con pesos f16 en un navegador de escritorio sobre un Apple M1 Max (build multihilo, 8 hilos). Maquinas mas lentas y telefonos tardan mas. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-18M | 18,2M | ventanas de EEG (0,3-30 s) | Ver benchmarks arriba | eegfm-responsible-use | Hugging Face (mkieffer/pEEG-18M) |
| pEEG-39M | 38,6M | ventanas de EEG | No disponible en esta ficha | eegfm-responsible-use | Hugging Face (mkieffer/pEEG-39M) |
| pEEG-605M (profesor) | 604,5M | ventanas de EEG | No disponible en esta ficha | eegfm-responsible-use | Hugging Face (mkieffer/pEEG-605M) |

No se dispone de datos de otros modelos EEG comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados son "mixtos" segun el propio autor: frente al estudiante anterior de 18M, retrocede en imaginacion motora y TUEV, y queda por debajo en cinco de las 13 cabezas lineales congeladas.
- Entrenado con una sola semilla; no hay estimacion de varianza entre ejecuciones.
- Algunos conjuntos de test son muy pequenos (dos o tres pacientes con crisis en CHB-MIT y Siena, 30 ventanas en `nmt_event_side`), por lo que las puntuaciones son aproximadas.
- Las cabezas son lecturas de investigacion, no herramientas diagnosticas; no deben usarse para decision clinica.
- Licencia `eegfm-responsible-use`: restringe el uso; es necesario revisar el archivo LICENSE para conocer las condiciones exactas de uso comercial.
- No es un modelo generativo ni de texto: no soporta tool calling, agentes ni razonamiento multi-paso.
- Depende de la disponibilidad de EEG en el sistema 10-20 o derivaciones bipolares con el formato esperado; fuera de ese esquema la utilidad no esta garantizada.
- El modelo solo se distribuye para el runtime WebAssembly del proyecto en formato `.npz`; no hay pesos en safetensors ni GGUF para otros frameworks.
- Riesgo de alucinacion no aplica (no genera texto), pero si riesgo de falsos positivos/negativos en la clasificacion de patrones EEG.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-18M
- Modelo profesor pEEG-605M: https://huggingface.co/mkieffer/pEEG-605M
- Estudiante pEEG-39M: https://huggingface.co/mkieffer/pEEG-39M
- Licencia: archivo LICENSE en el repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
