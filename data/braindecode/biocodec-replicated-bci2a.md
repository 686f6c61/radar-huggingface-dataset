# braindecode/biocodec-replicated-bci2a

## Resumen

`biocodec-replicated-bci2a` es un checkpoint de replicación supervisada del modelo BioCodec, un codificador de señales neuronales publicado en el artículo "Neural Codecs as Biosignal Tokenizers" (arXiv:2510.09095). Lo mantiene el proyecto braindecode dentro de NeuralBench, un marco de evaluación estandarizado para modelos de interfaces cerebro-computador (BCI). El modelo se ha entrenado desde cero para la tarea de imaginería motora del conjunto BCI Competition IV-2a y se distribuye como checkpoint de PyTorch Lightning.

Su interés no está en el rendimiento predictivo, que es equivalente al azar (exactitud del 0,25 con cuatro clases), sino en su valor metodológico: documenta una replicación reproducible bajo un protocolo de validación cruzada entre sujetos, con configuración completa, semillas y trazas de entrenamiento. Con 3,7 millones de parámetros, sirve como referencia de línea base para comparar modelos de bioseriales y como punto de partida para experimentos de tokenización de EEG.

El modelo forma parte del ecosistema braindecode (basado en MNE-Python y PyTorch) y se publica con licencia MIT, lo que facilita su reutilización en investigación. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto idiomática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BioCodec (`BioCodecDownstream`), codificador de señales EEG con cuantización residual (RVQ) |
| Parametros totales | 3.748.358 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de entrada de 3,0 s a 250 Hz (750 muestras) con inicio en 2,5 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de bioseriales, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`best.ckpt`, 15,18 MB) y `config.yaml` |

## Arquitectura y entrenamiento

BioCodec es un codificador de bioseriales que convierte señales EEG en códigos discretos mediante cuantización vectorial residual (RVQ), siguiendo el enfoque de los codecs neuronales como tokenizadores de señales biomédicas del artículo de arXiv:2510.09095. La variante publicada aquí es `BioCodecDownstream`, la cabeza supervisada de clasificación de imaginería motora, con 3.748.358 parámetros totales.

El entrenamiento se realizó desde cero, sin cargar pesos preentrenados del modelo base (`biocodec-pretrained` es un espejo separado). Se usó el protocolo de NeuralBench sobre BCI Competition IV-2a (Tangermann et al., 2012), con partición cruzada entre sujetos (`SklearnSplit` por `subject`, validación 0,2 y test 0,2), frecuencia de muestreo de 250 Hz, inicio de ventana en 2,5 s y duración de 3,0 s. La optimización llegó a 60 épocas con parada temprana de paciencia 15 sobre `val/bal_acc`. El checkpoint subido corresponde a la semilla 35 de una ejecución de tres semillas (33, 34 y 35) en `wave2-cpu/biocodec_bci2a`. Los commits de referencia son `a70d83f` en neuralbench/neuraltrain y `7b062b8` en braindecode.

## Capacidades

- Clasificación de imaginería motora en EEG de cuatro clases a partir de ventanas de 3,0 s a 250 Hz.
- Aprendizaje supervisado de extremo a extremo sobre señales neuronales crudas, sin extracción manual de características.
- Tokenización de señales EEG en códigos discretos RVQ (propiedad heredada de la arquitectura BioCodec).
- Reproducción determinista: semilla, configuración y commit documentados permiten replicar la ejecución.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües por su naturaleza de modelo de bioseriales.

## Casos de uso

- Línea base en experimentos de BCI: el checkpoint permite fijar una referencia cuantitativa (0,25 de exactitud balanceada en cuatro clases) frente a la cual medir mejoras de nuevos modelos o de preentrenamiento.
- Validación de pipelines de datos EEG: al seguir un protocolo estandarizado (250 Hz, ventana de 2,5 s con 3,0 s de duración, partición cruzada por sujeto), sirve para verificar que la carga de BCI IV-2a y el preprocesado son correctos antes de entrenar modelos mayores.
- Estudio de la brecha entre entrenamiento desde cero y preentrenamiento: al carecer de pesos preentrenados, permite comparar directamente con `biocodec-pretrained` y cuantificar cuánto aporta el preentrenamiento en una tarea concreta.
- Investigación sobre tokenización de bioseriales: los códigos RVQ intermedios se pueden extraer para analizar la discretización de señales motoras y diseñar clasificadores aguas abajo.
- Reproducibilidad y auditoría: la configuración `exca` completa, el hash SHA-256 del checkpoint y los commits de las librerías permiten reproducir exactamente los resultados declarados.
- Docencia y formación en decodificación de EEG: un modelo de 3,7 millones de parámetros que cabe en memoria sin GPU dedicada es adecuado para prácticas sobre arquitecturas de codificación y métricas imbalanceadas.

## Benchmarks y rendimiento

Resultados declarados en NeuralBench para BCI Competition IV-2a:

| Metrica | Semilla 35 (subida) | Media de 3 semillas ± desviacion |
|---|---:|---:|
| `test/acc` | 0,2500 | 0,2500 ± 0,0000 |
| `test/bal_acc` | 0,2500 | 0,2500 ± 0,0000 |
| `test/f1_score_macro` | 0,1000 | 0,1000 ± 0,0000 |
| `test/f1_score_micro` | 0,2500 | 0,2500 ± 0,0000 |
| `test/auroc` | 0,5000 | 0,5000 ± 0,0000 |
| `test/auprc` | 0,2500 | 0,2500 ± 0,0000 |
| `test/loss` | 1,3873 | 1,3911 ± 0,0037 |
| `val/bal_acc` | 0,2500 | 0,2500 ± 0,0000 |

Todas las métricas coinciden con el nivel de azar para cuatro clases equiprobables (exactitud 0,25, AUROC 0,50, F1 macro 0,10). La model card indica que las tablas del artículo (TUAB, TUEV y Sleep-EDF, tablas 2, 3 y 4) no se trasladan a esta ficha y no se ha publicado comparación directa con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 15,18 MB y el modelo tiene 3.748.358 parámetros, por lo que cabe holgadamente en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte CUDA (incluidas GTX 16xx, RTX 20xx, 30xx, 40xx, A100, H100) puede ejecutarlo.
- Cabe en GPU de consumo e incluso en CPU estándar o configuraciones de borde.
- Opciones de despliegue: carga mediante PyTorch Lightning/braindecode con el `config.yaml` y `best.ckpt` incluidos; formatos GGUF, vLLM, TGI o llama.cpp no son aplicables a un modelo de bioseriales de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `biocodec-replicated-bci2a` (este) | 3.748.358 | 3,0 s a 250 Hz | bal_acc 0,25 (nivel de azar) en BCI IV-2a | MIT | Hugging Face (braindecode) |
| `biocodec-pretrained` | no disponible | no disponible | no disponible en esta ficha; base preentrenada del mismo proyecto | MIT (según la ficha del propio repo, no disponible en esta información) | Hugging Face (braindecode/biocodec-pretrained) |
| Otras arquitecturas BCI de braindecode (p. ej. EEGNet, ShallowFBCSPNet) | no disponible | no disponible | no disponible | MIT (braindecode) | Repositorio braindecode |
| Modelos BCI de la literatura sobre BCI IV-2a | no disponible | no disponible | resultados habituales muy superiores al azar en configuraciones intra-sujeto | no disponible | no disponible |

En la información disponible no constan datos de rendimiento de los modelos comparables; la comparación detallada queda limitada al identificador de proyecto y a la documentación de braindecode y NeuralBench.

## Limitaciones y advertencias

- Rendimiento al nivel del azar: exactitud y exactitud balanceada de 0,25 con desviación 0,0000 en tres semillas; el F1 macro es 0,10, lo que sugiere todo el peso predictivo concentrado en una clase.
- La propia model card advierte de que los modelos base entrenados desde cero, sin pesos preentrenados liberados, suelen rendir cerca del azar bajo protocolos estandarizados.
- Los resultados de NeuralBench usan preprocesado estandarizado y particiones cruzadas entre sujetos (o definidas por estudio); no son comparables con configuraciones intra-sujeto o sujeto-dependientes del artículo original.
- Sesgos y alucinación: no aplica el concepto de alucinación por no ser un modelo generativo de lenguaje; no se documentan sesgos en la información disponible.
- Limitaciones multilingües: no aplicable; no procesa texto.
- La ventana de entrada está fijada a 3,0 s con inicio en 2,5 s y 250 Hz; entradas fuera de esa configuración requieren reentrenamiento o ajuste.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; no se declaran restricciones adicionales en la información disponible.
- Uso en producción clínica o BCI real: el modelo no es apto para decisiones médicas ni control de dispositivos debido a su rendimiento nulo; úsese exclusivamente con fines de investigación y como línea base.
- El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validación externa más allá de la documentación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/biocodec-replicated-bci2a
- Modelo base preentrenado: https://huggingface.co/braindecode/biocodec-pretrained
- Artículo (Neural Codecs as Biosignal Tokenizers): https://arxiv.org/abs/2510.09095
- Pull request de braindecode: https://github.com/braindecode/braindecode/pull/2075
- Repositorio braindecode: https://github.com/braindecode/braindecode
- Repositorio NeuralBench: no disponible en la información proporcionada (commit de referencia: a70d83f546228b706e474f8d3342e82c2894f63e)
- Conjunto de datos BCI Competition IV-2a (Tangermann et al., 2012): no disponible como URL en la información proporcionada
