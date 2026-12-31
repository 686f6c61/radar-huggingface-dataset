# braindecode/deepsleep2-replicated-pc18-arousal

## Resumen

DeepSleep2 replicado sobre PhysioNet 2018 Sleep Arousal (`Ghassemi2018You`) es un checkpoint supervisado de 740.551 parametros entrenado con NeuralBench dentro del proyecto Braindecode sobre la tarea `sleep_arousal_seg`. No es un modelo de lenguaje: es una red convolucional ligera para senales EEG, destinada a segmentar eventos de arousal durante el sueno a partir de ventanas de 128 segundos muestreadas a 128 Hz.

El modelo se ha entrenado desde cero, sin pesos preentrenados, con inicializacion aleatoria, hasta un maximo de 8 epocas y parada temprana con paciencia 3 sobre `val/auprc`. Se publica la semilla 35, la mejor de una ejecucion con tres semillas (33, 34 y 35), y su utilidad principal es la reproducibilidad experimental: un checkpoint con configuracion, commits y protocolo de evaluacion fijados.

Su relevancia practica es limitada por los resultados obtenidos: todas las metricas de calidad reportadas (`auprc` y `event_iou_f1`) son 0.0000 en validacion y test. La propia model card advierte de que los modelos entrenados desde cero sin pesos liberados suelen quedar cerca del azar en este protocolo. Sirve, por tanto, como linea base negativa y como referencia reproducible, no como detector de arousal listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda para segmentacion de senales EEG (arquitectura de DeepSleep2) |
| Parametros totales | 740.551 |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (ventana de entrada de 128 s a 128 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de senales, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 3,00 MB) |

## Arquitectura y entrenamiento

El modelo corresponde a la arquitectura DeepSleep2 descrita en el articulo "DeepSleep 2.0: Automated Sleep Arousal Segmentation via Deep Learning" (AI 3(1), 164-179, 2022). El checkpoint solo indica que la implementacion vive en `braindecode/braindecode#2006` y que el objeto de entrenamiento es la segmentacion de arousal (`sleep_arousal_seg`), por lo que no hay detalle en la informacion disponible sobre capas, numero de canales o funciones de activacion concretas.

El entrenamiento se realizo con NeuralBench y `neuraltrain` (commit `a70d83f546228b706e474f8d3342e82c2894f63e`), sobre `braindecode` en el commit `7b062b84f0b71730967f36e7dde620da3a297d75`. La configuracion de datos emplea una ventana de 128,0 s desde `start=0.0 s` a `sfreq=128.0 Hz`, con un split cruzado por sujeto (`SklearnSplit` por `subject`, val=0.2, test=0.2) y un filtro de subconjunto entre `Ghassemi2018You/tr03-0005` y `Ghassemi2018You/tr03-0216`. Se parte de inicializacion aleatoria, sin carga de pesos preentrenados upstream, y se optimiza hasta 8 epocas con paciencia 3 sobre `val/auprc`. No hubo RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Segmentacion de eventos de arousal sobre senales de sueno procedentes del conjunto PhysioNet 2018 Sleep Arousal (Ghassemi2018You).
- Procesado de ventanas de 128 s a una frecuencia de muestreo de 128 Hz.
- Evaluacion reproducible mediante NeuralBench, con particion cruzada por sujeto.
- Salida por segmento con metricas orientadas a eventos: `auprc` y `event_iou_f1`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni comportamiento de agente.
- No tiene capacidades multilingues: no procesa texto.

## Casos de uso

- Linea base negativa en experimentos de comparacion: permite fijar un punto de referencia con metrica 0.0000 en `auprc` y `event_iou_f1` frente a la que medir mejoras de nuevos modelos o de preentrenamientos.
- Reproduccion de resultados de NeuralBench: el checkpoint incluye `config.yaml` y los commits exactos de `braindecode` y `neuraltrain`, de modo que un equipo puede reejecutar la pipeline y comprobar la variabilidad entre semillas (33, 34 y 35).
- Estudio de variabilidad por semilla en entrenamiento desde cero: la ejecucion reporta media y desviacion tipica de tres semillas sobre `test/loss` (0,6655 ± 0,0837) y sobre el resto de metricas (0,0000 ± 0,0000).
- Pruebas de integracion de carga de checkpoints en Braindecode: un checkpoint de 3 MB con configuracion asociada sirve para validar rutas de carga, compatibilidad de versiones y pipelines de evaluacion sin consumir recursos de GPU.
- Sanity check de pipelines de sueno en entornos de investigacion: al ser un modelo pequeno y de licencia MIT, puede integrarse en tests automaticos de extremo a extremo sobre datos PhysioNet 2018 sin coste ni restricciones de uso.
- Prototipado de preprocesado EEG: la configuracion fija (`sfreq=128.0 Hz`, ventana de 128 s, split por sujeto y filtrado de subconjunto) sirve como plantilla para comparar decisiones de preprocesado manteniendo el resto de condiciones constante.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes:

| Metrica | Semilla subida (35) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/auprc` | 0,0000 | 0,0000 ± 0,0000 (n=3) |
| `test/event_iou_f1` | 0,0000 | 0,0000 ± 0,0000 (n=3) |
| `test/loss` | 0,5742 | 0,6655 ± 0,0837 (n=3) |
| `val/auprc` | 0,0000 | 0,0000 ± 0,0000 (n=3) |

La model card menciona referencias al paper (PhysioNet 2018 Challenge, split subject-disjoint, Model 2 con Z-score y channel swap y Model 1 con Z-score solo), pero las celdas de resultados aparecen vacias en la informacion disponible, por lo que no se recogen cifras del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 740.551 parametros y un checkpoint de 3,00 MB en `best.ckpt`, la huella en memoria es minima.
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente. En caso de usar GPU, cualquiera de gama baja (GTX 1050, T4) resulta sobrada.
- Cabe en GPU de consumo masivo: si, en todas las RTX y GTX actuales, y tambien en CPU y en entornos sin acelerador.
- Opciones de despliegue: carga via PyTorch Lightning y `braindecode` segun los commits referenciados (`braindecode` `7b062b84f0b71730967f36e7dde620da3a297d75`, `neuraltrain` `a70d83f546228b706e474f8d3342e82c2894f63e`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / ventana | Licencia | Resultado reportado |
|---|---|---|---|---|---|
| DeepSleep2 replicado (esta ficha) | 740.551 | `sleep_arousal_seg` (PhysioNet 2018) | 128 s a 128 Hz | MIT | `test/auprc` 0,0000; `test/event_iou_f1` 0,0000 |
| DeepSleep2 upstream (`rfonod/deepsleep2`) | no disponible | Arousal sobre PhysioNet 2018 | no disponible | MIT | no disponible en la informacion facilitada |
| Alternativas de la misma categoria | no disponible | Segmentacion de arousal | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento nulo en las metricas reportadas: `test/auprc`, `val/auprc` y `test/event_iou_f1` son 0,0000 con desviacion 0,0000 en las tres semillas. No es apto para uso en produccion ni para cribado clinico.
- La model card advierte explicitamente de que los modelos entrenados desde cero sin pesos liberados suelen quedar cerca del azar bajo el protocolo estandarizado de NeuralBench.
- Los resultados no son comparables con evaluaciones dentrosujeto o dependientes del sujeto del articulo: NeuralBench aplica preprocesado estandarizado y splits cruzados por sujeto.
- Entrenamiento desde cero con solo 8 epocas maximas y sin pesos preentrenados, lo que limita la convergencia.
- Subconjunto de sujetos filtrado (`tr03-0005` a `tr03-0216`), por lo que la generalizacion fuera de ese rango no esta cubierta.
- No aplica sesgo linguistico ni alucinacion generativa, al no ser un modelo de texto; el riesgo principal es simplemente la ausencia de utilidad predictiva.
- Licencia MIT: permite uso comercial, copia y modificacion sin restricciones adicionales, conservando el aviso de copyright.
- No se publican requisitos de preprocesado fuera de la configuracion `config.yaml`; la reproducibilidad depende de fijar los commits indicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/deepsleep2-replicated-pc18-arousal
- Pesos upstream de DeepSleep2: https://huggingface.co/rfonod/deepsleep2
- Pull request de Braindecode con DeepSleep2: https://github.com/braindecode/braindecode/pull/2006
- Articulo: DeepSleep 2.0: Automated Sleep Arousal Segmentation via Deep Learning, AI 3(1), 164-179 (2022): https://doi.org/10.3390/ai3010010
- Repositorio Braindecode (commit referenciado `7b062b84f0b71730967f36e7dde620da3a297d75`): https://github.com/braindecode/braindecode
