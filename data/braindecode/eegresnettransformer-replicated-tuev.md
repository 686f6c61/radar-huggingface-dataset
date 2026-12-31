# braindecode/eegresnettransformer-replicated-tuev

## Resumen

EEGResNetTransformer (Replicated on TUEV) es un checkpoint supervisado de un modelo de clasificacion de senales EEG desarrollado por el equipo de Braindecode dentro del marco NeuralBench. Se entrena sobre el conjunto TUEV (Harati2015Tuev) para la tarea `clinical_event`, orientada a la deteccion de eventos clinicos en registros electroencefalograficos. El modelo combina un extractor convolucional de tipo ResNet con un bloque transformer, y se entrena desde cero con inicializacion aleatoria, sin pesos preentrenados.

El checkpoint se publica como replicacion reproducible para el PR `braindecode/braindecode#2032` y se evalua bajo el protocolo estandarizado de NeuralBench, con splits predefinidos del estudio. El modelo tiene 12.365.734 parametros totales y opera con ventanas de 3 segundos a 120 Hz, con inicio en -1,0 s. Es relevante ahora porque documenta un resultado de referencia dentro de NeuralBench bajo condiciones controladas de preprocesado y particion por sujeto.

La ficha no debe confundirse con un modelo de lenguaje: no genera texto ni admite instrucciones en lenguaje natural. Es un modelo de clasificacion de senales biomedicas con licencia MIT, pensado para investigacion reproducible en EEG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet convolucional combinada con transformer (EEGResNetTransformer, braindecode) |
| Parametros totales | 12.365.734 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplicable; ventana de 3,0 s con inicio en -1,0 s a 120 Hz |
| Tipos de cuantizacion | no disponible; checkpoint en precision nativa de PyTorch Lightning |
| Idiomas soportados | no disponible (modelo de senales, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 49,57 MB, SHA256 `97f90acf6fe7e47531a328d4aa74e80a23da4ab17c4806e1fc2070eeb8a69f7f7`) |
| Tarea | Clasificacion de eventos clinicos (`clinical_event`) sobre EEG |
| Frecuencia de muestreo | 120,0 Hz |
| Semilla publicada | 33 (mejor checkpoint de la ejecucion con semillas 33, 34 y 35) |

## Arquitectura y entrenamiento

EEGResNetTransformer combina un extractor convolutional de tipo ResNet, que procesa la actividad EEG por canales y bandas de frecuencia, con un bloque transformer que modela dependencias temporales y espaciales entre electrodos. El modelo se describe en el PR `braindecode/braindecode#2032` y se entrenó desde cero en la tarea TUEV dentro de NeuralBench, sin cargar pesos preentrenados. El repositorio usa las versiones de `braindecode` (`7b062b84f0b71730967f36e7dde620da3a297d75`) y de `neuralbench`/`neuraltrain` (`a70d83f546228b706e474f8d3342e82c2894f63e`) como referencias de reproducibilidad.

El entrenamiento utilizo un split predefinido de entrenamiento, validacion y test, con ventanas de 3,0 s y frecuencia de muestreo de 120 Hz. Se optimizo hasta 50 epocas con parada temprana por paciencia de 15 epocas sobre la metrica `val/f1_score_macro`. El checkpoint subido corresponde a la semilla 33, que fue la mejor de un experimento con tres semillas (33, 34 y 35). La model card advierte de que los resultados de NeuralBench no son comparables con configuraciones dependientes del sujeto ni con configuraciones intrasujeto.

## Capacidades

- Clasificacion multiclase o multietiqueta de eventos clinicos en registros EEG a partir de ventanas de 3 segundos.
- Deteccion de patrones EEG bajo preprocesado estandarizado del protocolo NeuralBench.
- Modelo supervisado de investigacion, entrenado para la tarea TUEV (`clinical_event`).
- No es un modelo de lenguaje: no genera texto, no responde a instrucciones ni realiza razonamiento en lenguaje natural.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No tiene capacidades multimodales, de vision, audio ni de generacion de codigo.
- No se documentan capacidades multilingues ni aplicaciones fuera del dominio EEG.

## Casos de uso

- Investigacion reproducible en EEG: sirve como checkpoint de referencia para reproducir los resultados de `EEGResNetTransformer` en TUEV dentro de NeuralBench, con semilla y configuracion publicadas.
- Comparacion de arquitecturas para eventos clinicos: permite contrastar el rendimiento de una variante ResNet+transformer frente a otras arquitecturas de clasificacion EEG bajo el mismo protocolo de validacion.
- Analisis de eventos epileptiformes en datos EEG: se usaria el modelo para clasificar ventanas EEG de 3 segundos y detectar patrones asociados a eventos clinicos, siempre bajo el protocolo de preprocesado de NeuralBench.
- Benchmark interno de modelos biomedicos: integrable en una canalizacion de evaluacion automatizada que cargue `best.ckpt` y `config.yaml` para regenerar las metricas de test.
- Estudio de sensibilidad a semillas: las semillas 33, 34 y 35 documentan la variabilidad de resultados (f1 macro 0,4097 ± 0,0053), util para estimar la incertidumbre del modelo en experimentos futuros.
- Base para ajuste fino en tareas EEG relacionadas: el checkpoint puede servir como inicializacion para nuevas tareas de clasificacion EEG, aunque los resultados actuales se obtuvieron entrenando desde cero.

## Benchmarks y rendimiento

| Metrica | Semilla 33 (checkpoint subido) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,8122 | 0,7886 ± 0,0213 (n=3) |
| `test/f1_score_macro` | 0,4091 | 0,4097 ± 0,0053 (n=3) |
| `test/f1_score_micro` | 0,4918 | 0,4840 ± 0,0070 (n=3) |
| `test/exact_match` | 0,3403 | 0,2990 ± 0,0386 (n=3) |
| `test/hamming` | 0,1878 | 0,2114 ± 0,0213 (n=3) |
| `test/loss` | 3,5050 | 2,5046 ± 0,8757 (n=3) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 12.365.734 parametros el checkpoint pesa 49,57 MB, por lo que el consumo de memoria es bajo y puede inferirse en CPU o GPU de baja gama.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente por el tamano del modelo.
- Cabe en GPU consumer: si, por el numero de parametros y el tamano del checkpoint.
- Opciones de despliegue: PyTorch Lightning para carga del checkpoint `best.ckpt` y reproduccion con la configuracion `config.yaml` de `exca`/NeuralBench. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| EEGResNetTransformer (TUEV) | 12.365.734 | Clasificacion `clinical_event` en TUEV | MIT | Checkpoint en Hugging Face |
| Otras arquitecturas EEG de NeuralBench | no disponible | Clasificacion EEG | no disponible | no disponible |
| Modelos comparables publicados | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar este checkpoint con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion: no genera texto ni interpreta instrucciones en lenguaje natural.
- Riesgo de sobreajuste al protocolo: los resultados dependen del preprocesado estandarizado y del split predefinido de NeuralBench; no son comparables con configuraciones dependientes del sujeto.
- F1 macro bajo (0,4091) frente a accuracy alto (0,8122): indica desequilibrio de clases y rendimiento limitado en clases minoritarias.
- Variabilidad entre semillas: `test/loss` varia de 2,5046 ± 0,8757 y `test/exact_match` de 0,2990 ± 0,0386, por lo que el resultado de una unica ejecucion no es concluyente.
- El modelo se entreno desde cero sin pesos preentrenados, lo que limita su rendimiento en comparacion con modelos fundacionales de EEG.
- No se documentan sesgos especificos ni limitaciones de idioma (no aplicable a senales).
- Licencia MIT: permite uso comercial, pero conviene citar el origen y la version del protocolo.
- No se documenta validacion clinica ni uso diagnostico; su uso en entornos medicos requiere validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/eegresnettransformer-replicated-tuev
- Paper de referencia: https://doi.org/10.1038/s41597-025-04572-1
- PR de Braindecode: `braindecode/braindecode#2032` (sin URL explicita en la informacion proporcionada)
- Repositorios referenciados: Braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`), NeuralBench/NeuralTrain (commit `a70d83f546228b706e474f8d3342e82c2894f63e`)
