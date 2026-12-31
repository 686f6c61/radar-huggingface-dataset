# braindecode/mistr-replicated-bci2a

## Resumen

MiSTR (replicated on BCI Competition IV-2a) es un checkpoint de un modelo de aprendizaje profundo para decodificacion de senales EEG en tareas de imaginería motora, publicado por el proyecto Braindecode dentro del banco de evaluacion NeuralBench. No es un modelo de lenguaje: es una red neuronal supervisada de 294 596 parametros que clasifica ventanas de EEG de 3 segundos (250 Hz, inicio en 2,5 s) en las clases del dataset BCI Competition IV-2a (Tangermann2012Review).

El modelo se entrena desde cero (inicializacion aleatoria, sin pesos preentrenados) y se evalua con una particion cruzada entre sujetos (`SklearnSplit` por `subject`, 20 % validacion y 20 % test). El checkpoint subido corresponde a la semilla 34 de una ejecucion de tres semillas (33, 34, 35), y obtiene un `test/bal_acc` de 0,3516 y un AUROC de 0,6535.

Su relevancia es metodologica: sirve como referencia reproducible de una replicacion supervisada de la arquitectura MiSTR bajo el protocolo estandarizado de NeuralBench, cuyo articulo original (Interspeech 2025) se centra en decodificacion de habla con iEEG. El autor advierte de que los resultados no son comparables con configuraciones intra-sujeto del articulo y que los modelos entrenados desde cero sin pesos publicados suelen quedar cerca del azar en estos protocolos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiSTR (Multi-Scale Wavelet and Temporal-Attention Network); detalles de capas no disponibles |
| Parametros totales | 294 596 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 3,0 s a 250 Hz (inicio en 2,5 s) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de senales EEG, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 1,19 MB) y `config.yaml` |

## Arquitectura y entrenamiento

MiSTR es una red de atencion temporal con descomposicion wavelet multiescala, segun el articulo de referencia (Interspeech 2025) aplicado a decodificacion de habla con iEEG. En esta replicacion se adapta a EEG de imaginería motora del dataset BCI Competition IV-2a, con ventanas de 3,0 s muestreadas a 250 Hz y un total de 294 596 parametros entrenables. No se dispone de informacion detallada sobre el numero de capas, cabezas de atencion ni dimensiones internas en la informacion proporcionada.

El entrenamiento se realiza desde cero (sin pesos preentrenados), con hasta 50 epocas, parada temprana con paciencia 10 sobre `val/bal_acc` y una particion cruzada entre sujetos (validacion 0,2, test 0,2). Se ejecutaron tres semillas (33, 34 y 35) y se sube el mejor checkpoint, correspondiente a la semilla 34. El pipeline usa los commits `a70d83f546228b706e474f8d3342e82c2894f63e` de `neuralbench`/`neuraltrain` y `7b062b84f0b71730967f36e7dde620da3a297d75` de `braindecode`. No se indica el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificacion de senales EEG de imaginería motora en las clases del dataset BCI Competition IV-2a.
- Procesamiento de ventanas temporales de 3,0 s a 250 Hz con inicio fijo en 2,5 s.
- Extraccion de caracteristicas multiescala mediante descomposicion wavelet y atencion temporal.
- Evaluacion reproducible mediante NeuralBench con metricas de exactitud, exactitud balanceada, F1 macro y micro, AUROC, AUPRC y perdida.
- Entrenamiento y evaluacion con particiones cruzadas entre sujetos.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multimodales.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Replicacion de resultados academicos: sirve como checkpoint de referencia para verificar el protocolo de NeuralBench sobre BCI Competition IV-2a con la semilla 34 y comparar frente a las semillas 33 y 35.
- Desarrollo de interfaces cerebro-computadora basadas en imaginería motora: el modelo puede integrarse como clasificador de ventanas EEG de 3 s para distinguir clases deimaginería motora en tiempo casi real, aunque su exactitud balanceada de 0,3516 limita su uso en produccion.
- Linea base para investigacion en decodificacion EEG: permite medir cuanto mejora un modelo preentrenado o un ajuste intra-sujeto frente a un entrenamiento desde cero bajo el mismo pipeline de preprocesado.
- Validacion de pipelines de datos: el `config.yaml` y el checkpoint permiten comprobar que el preprocesado (frecuencia de muestreo, inicio y duracion de ventana, particion por sujeto) produce metricas consistentes con las publicadas.
- Estudio de generalizacion entre sujetos: la particion `SklearnSplit` por sujeto hace del modelo un caso de prueba para analizar la degradacion de rendimiento al transferir entre individuos.
- Docencia y formacion en neurotecnologia: el modelo, con menos de 300 000 parametros y 1,19 MB de checkpoint, es ligero enough para ejecutarse en cualquier equipo y mostrar el flujo completo de entrenamiento y evaluacion con Braindecode y NeuralBench.
- Auditoria de reproducibilidad: los hashes SHA256 del checkpoint y los commits fijados permiten reconstruir exactamente el experimento en un entorno de integracion continua.

## Benchmarks y rendimiento

| Metrica | Semilla subida (34) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,3516 | 0,3229 ± 0,0250 |
| `test/bal_acc` | 0,3516 | 0,3229 ± 0,0250 |
| `test/f1_score_macro` | 0,3242 | 0,2981 ± 0,0238 |
| `test/f1_score_micro` | 0,3516 | 0,3229 ± 0,0250 |
| `test/auroc` | 0,6535 | 0,6483 ± 0,0093 |
| `test/auprc` | 0,3693 | 0,3522 ± 0,0152 |
| `test/loss` | 1,4083 | 1,4116 ± 0,0400 |
| `val/bal_acc` | 0,4392 | 0,4392 ± 0,0139 |

Los resultados del articulo original corresponden a decodificacion de habla con iEEG (conjunto SingleWordDutch, Verwoert et al. 2022, 10 sujetos, configuracion intra-sujeto, tabla 1); la model card no incluye los valores numericos de esa tabla. El propio autor indica que estos resultados no son directamente comparables con la evaluacion cruzada entre sujetos de NeuralBench.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el checkpoint ocupa 1,19 MB y el modelo tiene 294 596 parametros, por lo que cabe en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3050 o superior) o incluso una CPU moderna es suficiente.
- Cabe en consumer GPU: si, en cualquier modelo actual y tambien en CPU.
- Opciones de despliegue: carga directa del checkpoint PyTorch Lightning con Braindecode y el entorno `neuralbench`/`neuraltrain` en los commits indicados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: 1,19 MB para `best.ckpt` mas el `config.yaml`; el repositorio figura con 0,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| braindecode/mistr-replicated-bci2a (semilla 34) | 294 596 | Ventana EEG de 3,0 s a 250 Hz | `test/bal_acc` 0,3516; AUROC 0,6535 | MIT | Hugging Face |
| MiSTR original (Interspeech 2025) | no disponible | iEEG, tarea de habla | Resultados intra-sujeto en el articulo (valores no disponibles) | no disponible | Articulo |
| Otras replicaciones NeuralBench de la misma ejecucion (`wave2b/mistr_bci2a`, semillas 33 y 35) | 294 596 | Ventana EEG de 3,0 s a 250 Hz | Incluidas en la media de 3 semillas (0,3229 ± 0,0250 de `test/bal_acc`) | MIT | No disponibles como repositorio independiente en la informacion proporcionada |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: la exactitud balanceada de test (0,3516) y la media de tres semillas (0,3229) son modestas para el dataset y el propio autor advierte de que los modelos entrenados desde cero sin pesos publicados suelen quedar cerca del azar.
- Diferencia entre validacion y test: `val/bal_acc` de 0,4392 frente a `test/bal_acc` de 0,3516, lo que sugiere sobreajuste o variabilidad entre particiones.
- Evaluacion cruzada entre sujetos: los resultados no son comparables con configuraciones intra-sujeto o dependientes del sujeto del articulo, por lo que no deben citarse como mejora del metodo original.
- Una sola semilla subida: el checkpoint corresponde a la mejor de tres semillas, lo que introduce un sesgo de seleccion si se usa como cifra de referencia.
- Dependencia de versiones: la reproducibilidad depende de los commits exactos de `braindecode` (`7b062b84...`) y de `neuralbench`/`neuraltrain` (`a70d83f5...`); cambios posteriores pueden alterar el preprocesado y las metricas.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos ni analisis por sujeto, aunque la variabilidad entre sujetos en EEG es alta.
- Licencia MIT: permite uso comercial con atribucion y sin garantia; no obstante, no se indica que el modelo este validado para uso clinico ni sanitario.
- Uso fuera de ambito: no es un modelo de lenguaje y no debe utilizarse para generacion de texto, agentes ni tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/mistr-replicated-bci2a
- Pull request de Braindecode con MiSTR: https://github.com/braindecode/braindecode/pull/2160
- Repositorio Braindecode: https://github.com/braindecode/braindecode
- Articulo MiSTR (Interspeech 2025): https://doi.org/10.21437/interspeech.2025-1334
- Dataset BCI Competition IV-2a (Tangermann2012Review): no disponible como enlace directo en la informacion proporcionada
- Dataset SingleWordDutch (Verwoert et al. 2022, OSF nrgx6): https://osf.io/nrgx6/
