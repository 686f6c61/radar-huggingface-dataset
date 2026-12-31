# braindecode/eegresnetattention-replicated-tuev

## Resumen

EEGResNetAttention (replicated-tuev) es un checkpoint de replicacion supervisada del modelo `EEGResNetAttention` de BrainDecode, un clasificador de senales EEG basado en una red ResNet con atencion. Lo publica el propio proyecto BrainDecode dentro de su iniciativa NeuralBench, que estandariza protocolos de entrenamiento y evaluacion para modelos de decoding neuronal open source.

El modelo se ha entrenado sobre el dataset TUEV (Harati2015Tuev) para la tarea `clinical_event`, que consiste en clasificar ventanas de 3 segundos de EEG a 120 Hz en tipos de eventos clinicos (por ejemplo, descargas epileptiformes). Con 4.992.422 parametros totales, es un modelo compacto orientado a senales biomedicas, no a texto ni a vision general, y se distribuye como checkpoint de PyTorch Lightning.

Su relevancia actual radica en que forma parte de un ecosistema reproducible de benchmarking de EEG: el checkpoint viene acompanado de configuracion completa, commits exactos y metricas de tres semillas, lo que facilita la comparacion justa entre arquitecturas de decoding neuronal sin requerir reentrenar. Es un ejemplo de modelo cientifico pequeno y bien documentado, mas que de un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con atencion (EEGResNetAttention) |
| Parametros totales | 4.992.422 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 3,0 s de EEG a 120 Hz con inicio en -1,0 s (entrada de senal, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senales EEG) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint PyTorch Lightning (`best.ckpt`, 20,06 MB) |

## Arquitectura y entrenamiento

EEGResNetAttention es una red neuronal convolucional de tipo ResNet con mecanismos de atencion, disenada para procesar epocas de EEG. Se inicializa desde el checkpoint preentrenado permisivo `model.safetensors` del autor (conversor `eegresnet_attention`) y se ajusta de forma supervisada sobre TUEV (Harati2015Tuev) en la tarea `clinical_event`. La entrada se estandariza como ventana de 3,0 s a una frecuencia de muestreo de 120 Hz con desplazamiento inicial de -1,0 s.

El entrenamiento usa hasta 50 epocas con parada temprana (paciencia de 15) sobre `val/f1_score_macro`, con divisiones train/val/test predefinidas por el estudio. El checkpoint subido corresponde a la semilla 34, seleccionada como mejor checkpoint de una ejecucion de tres semillas (33, 34, 35). Todo el protocolo, incluida la configuracion completa de NeuralBench/exca y los commits exactos de `braindecode` y `neuralbench`, se incluye en el repositorio para garantizar reproducibilidad.

## Capacidades

- Clasificacion de ventanas de senal EEG en eventos clinicos (`clinical_event`) sobre el dataset TUEV.
- Procesamiento de epocas de 3,0 s a 120 Hz con preprocesado estandarizado NeuralBench.
- Inicializacion desde un checkpoint preentrenado de EEG (fine-tuning transferido).
- Extraccion de representaciones intermedias al ser una red ResNet con atencion (utilizable como backbone, aunque no se documenta explicitamente).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: sus capacidades se limitan a la tarea de clasificacion de senal descrita.
- Capacidades multilingues: no disponibles (no aplica).

## Casos de uso

- Investigacion en deteccion de descargas epileptiformes interictales: el modelo clasifica ventanas de EEG de 3 s y sirve como baseline reproducible para comparar nuevas arquitecturas en TUEV.
- Screening asistido de eventos clinicos en registros EEG: puede pre-etiquetar segmentos candidatos para revision posterior por parte de un neurologo, reduciendo el tiempo de analisis.
- Benchmarking de modelos de decoding neuronal: al venir con configuracion y commits exactos, se usa como referencia en estudios comparativos de EEG.
- Desarrollo de pipelines de senal biomedical: como backbone fine-tuneable para otras tareas de clasificacion de EEG con ventanas similares.
- Validacion de transferencia entre datasets (vEpiSet u otros): el checkpoint preentrenado y este ajustado permiten estudiar el impacto del fine-tuning en generalizacion inter-sujeto.
- Docencia y prototipado en neurotecnologia: modelo ligero (5M parametros, 20 MB) ideal para demos y experimentos academicos sin infraestructura pesada.

## Benchmarks y rendimiento

Metricas publicadas en la model card de NeuralBench para TUEV (`clinical_event`):

| Metrica | Semilla subida (34) | Media 3 semillas +- desv. |
|---|---:|---:|
| `test/acc` | 0,7901 | 0,7790 ± 0,0171 |
| `test/f1_score_macro` | 0,4212 | 0,4376 ± 0,0237 |
| `test/f1_score_micro` | 0,5165 | 0,5215 ± 0,0189 |
| `test/exact_match` | 0,2979 | 0,2668 ± 0,0270 |
| `test/hamming` | 0,2099 | 0,2210 ± 0,0171 |
| `test/loss` | 1,5591 | 1,2485 ± 0,2895 |

Nota del autor: NeuralBench evalua con preprocesado estandarizado y splits inter-sujeto o predefinidos por el estudio; los resultados no son directamente comparables con configuraciones intra-sujeto del paper. No se publican en esta ficha resultados de MMLU, HumanEval u otros benchmarks de texto porque no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 4,99 M parametros en fp32 ocupa aproximadamente 20 MB de pesos, por lo que la inferencia cabe en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo, pero el cuello de botella sera el preprocesado de la senal, no el modelo.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch nativo y PyTorch Lightning (es el formato del checkpoint). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos similares en la informacion proporcionada. El propio autor menciona que el checkpoint preentrenado base es `braindecode/eegresnet-attention-pretrained`, pero no se publican metricas de terceros para comparar en esta ficha.

## Limitaciones y advertencias

- Los resultados corresponden a evaluacion inter-sujeto o por splits predefinidos por el estudio; no son directamente comparables con configuraciones intra-sujeto del paper.
- La variabilidad entre semillas es notable en `f1_score_macro` (0,4376 ± 0,0237) y `exact_match` (0,2668 ± 0,0270), por lo que el rendimiento puede fluctuar segun el entrenamiento.
- No esta documentado el comportamiento fuera de TUEV ni sobre otras frecuencias de muestreo distintas de 120 Hz.
- Es un modelo especifico de senales EEG: no tiene capacidades de lenguaje, vision ni agentes; no debe usarse como modelo generalista.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se han publicado condiciones adicionales ni clausulas de uso responsable.
- No se especifican sesgos conocidos ni riesgos de alucinacion en la informacion disponible, aunque en un contexto clinico cualquier prediccion debe ser validada por profesionales.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta: es un artefacto de investigacion sin validacion externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/eegresnetattention-replicated-tuev
- Checkpoint preentrenado base: https://huggingface.co/braindecode/eegresnet-attention-pretrained
- Paper de referencia (vEpiSet, Scientific Data 2025): https://doi.org/10.1038/s41597-025-04572-1
- Issue/PR de BrainDecode: `braindecode/braindecode#2032` (referenciado en la model card)
- Configuracion completa: `config.yaml` incluido en el repositorio del modelo
- Checkpoint: `best.ckpt` (20,06 MB, SHA256 `e20636d93b9de4a65022aa46a1a341a275cd16b178e493b3599469d0d7a9f4a9`)
