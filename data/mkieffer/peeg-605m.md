# mkieffer/pEEG-605M

## Resumen

pEEG-605M es un codificador de electroencefalografía (EEG) de 604,5 millones de parámetros desarrollado por el usuario mkieffer y publicado bajo el paraguas del proyecto eegfm. Su función es transformar una ventana de EEG de cuero cabelludo, con cualquier subconjunto de canales del sistema 10-20 (incluidas derivaciones bipolares nombradas como "A-B"), en un vector de características de 1664 dimensiones por canal más una característica agregada (pooled). El modelo no genera texto ni responde a instrucciones: es un extractor de características congeladas sobre el que se entrenan cabezas de tarea ligeras.

La arquitectura es un transformer de 18 capas y anchura 1664, preentrenado de forma autosupervisada mediante el método SALT: un estudiante aprende a predecir, para parches enmascarados, los latentes de un profesor congelado tipo masked autoencoder, optimizado con Muon. Durante el preentrenamiento se emplea un predictor de 6 bloques y 50 millones de parámetros que se descarta en inferencia, de ahí que el checkpoint de entrenamiento tenga 654,7 millones de parámetros frente a los 604,5 millones del codificador final.

El modelo se entrenó sobre dos fuentes clínicas, las mismas que el modelo clínico de 40k, pero eliminando a los 668 pacientes de TUH que aparecen en las particiones de validación o test de cualquiera de sus tareas de evaluación, lo que evita fuga de datos. Es relevante ahora porque forma parte de una familia de codificadores EEG de código abierto con linaje de destilación (pEEG-39M y pEEG-18M) y porque incluye un runtime WebAssembly que permite ejecutarlo en el navegador. La evaluación del checkpoint final está incompleta: faltan el ajuste fino en TUAB y cinco de las trece cabezas de predicción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (18 capas, anchura 1664), preentrenamiento autosupervisado SALT con profesor masked autoencoder congelado y predictor de 6 bloques |
| Parametros totales | 604,5 M (codificador de inferencia); 654,7 M en el checkpoint de entrenamiento (incluye 50,2 M del predictor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de EEG; el runtime acepta entradas de 1 a 64 canales y de 0,3 a 30 s en las pruebas) |
| Tipos de cuantizacion | Solo int8 (i8), con escalas float32 por fila de salida; no se ofrece el bundle en otros formatos |
| Idiomas soportados | no disponible (modelo de senal EEG, no linguistico) |
| Licencia | eegfm-responsible-use (license: other) |
| Formato de pesos | `.npz` (miembros almacenados con metadatos JSON), 626 MB; cabezas en `heads/<task>.json` |

## Arquitectura y entrenamiento

El codificador es un transformer de 18 capas con anchura 1664 que procesa ventanas de EEG multicanal y produce una representacion de 1664 dimensiones por canal, ademas de una representacion agregada. El preentrenamiento sigue el esquema SALT: un estudiante predice los latentes de un profesor masked autoencoder congelado sobre parches enmascarados, con optimizacion mediante Muon. El predictor de 6 bloques y 50,2 millones de parametros solo interviene en el preentrenamiento y se elimina en inferencia, por lo que el modelo desplegable es de 604,5 millones de parametros.

Los datos de preentrenamiento provienen de dos fuentes clinicas (las mismas que el modelo clinico de 40k) con un filtrado estricto: se eliminaron los 668 pacientes de TUH presentes en validacion o test de cualquiera de las tareas de evaluacion del proyecto, de modo que no hay solapamiento con los conjuntos de evaluacion. El entrenamiento consistio en una unica ejecucion (una semilla) de 20.000 pasos de 512 ventanas. El modelo es mas ancho y profundo que el codificador clinico de 40k (279 M de parametros, 14 capas de anchura 1280). No se documenta en la informacion disponible el numero total de tokens ni la composicion detallada del dataset, ni si hubo RLHF o DPO (no aplicable a un codificador de senal).

## Capacidades

- Extraccion de caracteristicas de EEG: convierte ventanas de cuero cabelludo en vectores de 1664 dimensiones por canal mas un vector agregado.
- Flexibilidad de montaje: acepta cualquier subconjunto de canales del sistema 10-20, derivaciones bipolares ("A-B") y posiciones de electrodo explicitas.
- Flexibilidad temporal: las pruebas de conformidad cubren entradas de 1 a 64 canales y de 0,3 a 30 s.
- Cabezas de prediccion congeladas incluidas para ocho tareas: crisis vs. fondo en CHB-MIT y Siena, patrones de UCI en HMS (6 clases), descargas periodicas lateralizadas vs. generalizadas, delta ritmico lateralizado vs. generalizado, estadios de sueno en HMC, Alzheimer vs. demencia frontotemporal vs. sano en ADFTD y imagineria motora en PhysioNet.
- Encaje con cabezas lineales: las cabezas son regresiones logisticas sobre las caracteristicas agregadas (estandarizar con `mean` y `scale`, aplicar `coef` e `intercept`, y el `link` sigmoide o softmax).
- Ejecucion en navegador: runtime WebAssembly multihilo con un pico de memoria de unos 723 MB, por debajo del limite de 1 GiB del build de navegador.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un extractor de caracteristicas, no un modelo generativo.

## Casos de uso

- Deteccion de crisis epilepticas en senales de cuero cabelludo: usar el codificador congelado y la cabeza `chbmit` o `siena` para clasificar ventanas como crisis o fondo; adecuado porque las cabezas ya estan calibradas y las puntuaciones en test son altas (AUROC 1,000 en CHB-MIT y 0,974 en Siena).
- Monitorizacion de patrones en UCI neurologica: aplicar la cabeza `hms6` para distinguir seis patrones (crisis, LPD, GPD, LRDA, GRDA, otros) sobre ventanas de EEG de pacientes criticos, con la ventaja de que el modelo se entreno excluyendo pacientes de validacion y test.
- Clasificacion de estadios de sueno: emplear la cabeza `hmc` para etiquetar ventanas en cinco estadios de sueno, util en estudios de sueno o en dispositivos de seguimiento nocturno.
- Apoyo a la diferenciacion de demencias: usar la cabeza `adftd` para clasificar por ventana entre Alzheimer, demencia frontotemporal y sano, como herramienta de investigacion en cohortes con EEG.
- Interfaces cerebro-computador: usar la cabeza `physionet_mi` para clasificar imagineria motora en cuatro clases, como punto de partida para prototipos de BCI.
- Extraccion de caracteristicas para modelos posteriores: congelar el codificador y entrenar cabezas propias (regresion logistica o modelos mas complejos) sobre los vectores de 1664 dimensiones para tareas EEG no cubiertas.
- Despliegue en navegador o entornos sin GPU: ejecutar el bundle int8 mediante WebAssembly para demos interactivas o herramientas de analisis local, con un coste de unos 4,2 s por ventana de 10 s y 19 canales en CPU de servidor a 8 hilos.
- Destilacion y prototipado ligero: usar las variantes pEEG-39M y pEEG-18M, destiladas de este modelo, para entornos con menos recursos manteniendo el mismo preprocesamiento y las mismas cabezas.

## Benchmarks y rendimiento

Puntuaciones de las cabezas lineales congeladas en la particion de test de cada tarea, comparadas con el modelo clinico de 40k con la misma cabeza y el mismo protocolo:

| Tarea | Metrica | pEEG-605M | Modelo clinico 40k |
|---|---|---|---|
| CHB-MIT, crisis | AUROC / exactitud balanceada | 1,000 / 0,994 | 1,000 / 0,998 |
| Siena, crisis | AUROC / exactitud balanceada | 0,974 / 0,894 | 0,971 / 0,889 |
| HMS, crisis | AUROC / exactitud balanceada | no ajustada | 0,895 / 0,806 |
| HMS, seis patrones | exactitud balanceada / kappa / KL frente a votos de expertos | 0,653 / 0,529 / 0,715 | 0,637 / 0,517 / 0,800 |
| HMS, descargas periodicas, lado | AUROC / exactitud balanceada | 0,972 / 0,905 | 0,968 / 0,917 |
| HMS, delta ritmico, lado | AUROC / exactitud balanceada | 0,879 / 0,817 | 0,854 / 0,765 |
| NMT, normal vs. anormal | AUROC / exactitud balanceada | no ajustada | 0,774 / 0,701 |
| NMT, evento vs. fondo | AUROC / exactitud balanceada | no ajustada | 0,852 / 0,763 |
| NMT, lado del evento | AUROC / exactitud balanceada | no ajustada | 0,850 / 0,625 |
| NMT, tipo de evento | exactitud balanceada / kappa | no ajustada | 0,387 / 0,441 |
| HMC, estadio de sueno | exactitud balanceada / kappa | 0,783 / 0,720 | 0,793 / 0,730 |
| ADFTD, demencia | exactitud balanceada / kappa | 0,551 / 0,357 | 0,591 / 0,418 |
| PhysioNet, imagineria motora | exactitud balanceada / kappa | 0,461 / 0,282 | 0,477 / 0,303 |

Conformidad del bundle int8 con PyTorch f32, medida a traves del runtime WebAssembly sobre 11 entradas sinteticas: coseno minimo de 0,99992 en la caracteristica agregada y diferencia relativa maxima de 2,7e-6. La evaluacion del checkpoint final esta incompleta: el ajuste fino en las tareas publicas, TUAB y las cinco cabezas restantes no tienen resultados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el bundle int8 ocupa 626 MB en disco y el runtime WebAssembly alcanza un pico de unos 723 MB de memoria, lo que da una idea del orden de magnitud en CPU.
- GPU recomendadas: no se documentan en la informacion disponible; el modelo se distribuye unicamente como bundle int8 para el runtime WebAssembly, no como pesos PyTorch o safetensors.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; el autor solo describe ejecucion en CPU de servidor (AMD EPYC, Zen 3) y en navegador.
- Opciones de despliegue: runtime WebAssembly multihilo (build de navegador con limite de 1 GiB); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un codificador de senal sin generacion autoregresiva.
- Latencia y throughput: unos 4,2 s por ventana de 10 s y 19 canales con el build WebAssembly multihilo a 8 hilos en CPU de servidor; en un portatil sera mas lento y no es apto para telefonos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pEEG-605M | 604,5 M (654,7 M en entrenamiento) | Ventanas de EEG de 1 a 64 canales y 0,3 a 30 s (pruebas) | Ver tabla de benchmarks (8 cabezas) | eegfm-responsible-use | Bundle int8 `.npz` en Hugging Face |
| pEEG-39M | 38,6 M | Misma familia y mismo preprocesamiento | no disponible | eegfm-responsible-use (presumible, no confirmado) | Destilado de pEEG-605M en Hugging Face |
| pEEG-18M | 18,2 M | Misma familia y mismo preprocesamiento | no disponible | eegfm-responsible-use (presumible, no confirmado) | Destilado de pEEG-605M en Hugging Face |
| pEEG-279M-Multi | 279 M | Preentrenado en 24 fuentes, sin solapamiento | no disponible | no disponible | Hugging Face |
| Modelo clinico 40k | 279 M (14 capas, anchura 1280) | Mismas dos fuentes clinicas, 40.000 pasos | Ver tabla de benchmarks | no disponible | Referenciado en la model card |

## Limitaciones y advertencias

- La evaluacion del checkpoint final esta incompleta: faltan el ajuste fino en las tareas publicas, TUAB y cinco de las trece cabezas de prediccion, por lo que el rendimiento global no esta caracterizado.
- Las cabezas incluidas son lecturas de investigacion, no herramientas diagnosticas; no deben usarse para decision clinica.
- Algunos conjuntos de test son muy pequenos (dos o tres pacientes con crisis en CHB-MIT y Siena), por lo que sus puntuaciones son aproximadas.
- El modelo se entreno con una sola semilla y una unica ejecucion, lo que limita la estimacion de variabilidad.
- El rendimiento en ADFTD (exactitud balanceada 0,551, kappa 0,357) y en imagineria motora (0,461 / 0,282) es bajo y proximo a niveles poco utiles para aplicaciones reales.
- La licencia eegfm-responsible-use es de tipo "other": las condiciones exactas para uso comercial no se detallan en la informacion disponible y deben consultarse en el fichero LICENSE del repositorio.
- Solo se distribuye el bundle int8 para el runtime WebAssembly; no hay pesos en safetensors ni GGUF, lo que limita la integracion con frameworks habituales de PyTorch.
- El modelo no es apto para telefonos y el build de navegador esta limitado a 1 GiB de memoria.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica a un codificador de senal), pero la procedencia clinica de los datos (TUH y otras fuentes) puede introducir sesgos de poblacion y de montaje de electrodos.
- El nombre antiguo del modelo (eegfm-encoder-v29-xxl-655m-clean) contaba el predictor de entrenamiento; usar el nombre actual para evitar confusiones en la contabilidad de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-605M
- Modelo destilado pEEG-39M: https://huggingface.co/mkieffer/pEEG-39M
- Modelo destilado pEEG-18M: https://huggingface.co/mkieffer/pEEG-18M
- Codificador multi-fuente pEEG-279M-Multi: https://huggingface.co/mkieffer/pEEG-279M-Multi
- Licencia (fichero LICENSE del repositorio): https://huggingface.co/mkieffer/pEEG-605M/blob/main/LICENSE
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
