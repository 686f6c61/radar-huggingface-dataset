# braindecode/arjunvit-replicated-faced

## Resumen

ArjunViT es un modelo de Vision Transformer adaptado a senales EEG para reconocimiento de emociones, publicado por el proyecto braindecode dentro del banco de pruebas NeuralBench. El checkpoint aqui documentado es una replicacion supervisada del modelo descrito en el articulo "Introducing Attention Mechanism for EEG Signals: Emotion Recognition with Vision Transformers" (IEEE EMBC 2021) y ha sido entrenado sobre el conjunto de datos FACED (Chen2023Large), tarea de clasificacion de emociones.

El modelo es extremadamente pequeno: 145.225 parametros totales, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) con ventanas de 5,0 s a 128 Hz. En la evaluacion estandarizada de NeuralBench obtiene resultados cercanos al azar (exactitud de test del 12,52 % en la semilla subida, 0,5243 de AUROC), lo que refleja la dificultad del protocolo cross-subject y la ausencia de preentrenamiento.

Su relevancia es metodologica mas que practica: sirve como referencia reproducible de un pipeline de entrenamiento y evaluacion de modelos EEG, con configuracion completa, seed fijada y metricas trazables. No es un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) adaptado a senales EEG, segun el articulo IEEE EMBC 2021 |
| Parametros totales | 145.225 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de 5,0 s a 128 Hz; no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de senales EEG, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 0,60 MB) y `config.yaml` |

## Arquitectura y entrenamiento

ArjunViT aplica un mecanismo de atencion tipo Vision Transformer a senales EEG, tratandolas como una secuencia tipo imagen-parche. El checkpoint tiene 145.225 parametros y se entrena desde cero, sin cargar pesos preentrenados de ningun modelo upstream.

El entrenamiento se realizo con el framework NeuralBench sobre FACED (Chen2023Large), tarea de emociones, con la particion predefinida del estudio. La configuracion de ventana es `sfreq=128.0 Hz`, `start=0.0 s`, `duration=5.0 s`. La optimizacion se ejecuto hasta 60 epocas con parada temprana de paciencia 15 sobre `val/bal_acc`. Se lanzaron tres semillas (33, 34 y 35) y se subio el mejor checkpoint, correspondiente a la semilla 34. Las versiones de codigo fijadas son `neuralbench`/`neuraltrain` en el commit `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` en el commit `7b062b84f0b71730967f36e7dde620da3a297d75`. El SHA256 del checkpoint es `b58e26c21507e2fc828b2b0e088371e6f01e5d25e3386ccc3c8f30fe28cf2ece`.

## Capacidades

- Clasificacion de emociones a partir de senales EEG (tarea `emotion` de FACED).
- Procesamiento de ventanas de senal de 5,0 s muestreadas a 128 Hz.
- Inferencia determinista con un checkpoint reproducible y configuracion completa.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision natural, tool calling ni agentes.
- No dispone de capacidades multilingues ni de modo de razonamiento explicito.
- No es un modelo de proposito general: su unica funcion documentada es la clasificacion EEG de la tarea entrenada.

## Casos de uso

- Reproduccion de resultados academicos: sirve para verificar el pipeline de NeuralBench sobre FACED con una seed y un checkpoint concretos, comparando contra la media de tres semillas.
- Linea base (baseline) en investigacion EEG: al rendir cerca del azar en cross-subject, es un punto de partida para medir la mejora de modelos preentrenados o con mayor capacidad.
- Validacion de infraestructura de entrenamiento: con 145.225 parametros y 0,60 MB de checkpoint, permite probar pipelines de datos, splits y metricas en CPU con coste minimo.
- Docencia y formacion: ejemplo compacto de aplicacion de Vision Transformers a senales biomedicas para ilustrar adaptacion de arquitecturas de vision a dominios no visuales.
- Auditoria de protocolos de evaluacion: util para demostrar por que los resultados cross-subject no son comparables con configuraciones within-subject del articulo original.
- Pruebas de integracion con braindecode: validar carga de checkpoints PyTorch Lightning y configuraciones `exca` dentro del ecosistema braindecode.

## Benchmarks y rendimiento

Metricas de NeuralBench sobre FACED (Chen2023Large), tarea `emotion`:

| Metrica | Semilla subida (34) | Media +/- desv. (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,1252 | 0,1165 +/- 0,0108 |
| `test/bal_acc` | 0,1252 | 0,1165 +/- 0,0108 |
| `test/f1_score_macro` | 0,1236 | 0,1147 +/- 0,0106 |
| `test/f1_score_micro` | 0,1252 | 0,1165 +/- 0,0108 |
| `test/auroc` | 0,5243 | 0,5201 +/- 0,0043 |
| `test/auprc` | 0,1230 | 0,1218 +/- 0,0010 |
| `test/loss` | 2,6239 | 2,6222 +/- 0,0783 |
| `val/bal_acc` | 0,3531 | 0,3359 +/- 0,0192 |

No se han publicado en la informacion disponible resultados numericos de los benchmarks del articulo original (DEAP, 32 sujetos, 32 canales a 128 Hz); la model card solo menciona la comparacion entre ViT sobre EEG crudo y ViT sobre escalogramas CWT, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 0,60 MB y el modelo tiene 145.225 parametros.
- GPU recomendadas: ninguna en particular; el modelo es viable en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.).
- Cabe sobradamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga directa del checkpoint PyTorch Lightning con braindecode; no consta soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no hay metricas de referencia de otros modelos EEG en la misma tarea y protocolo NeuralBench).

| Modelo | Parametros | Contexto | Rendimiento (test/bal_acc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArjunViT (replicacion FACED) | 145.225 | Ventana de 5,0 s a 128 Hz | 0,1252 (seed 34); 0,1165 +/- 0,0108 (3 seeds) | MIT | Hugging Face (braindecode/arjunvit-replicated-faced) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento cercano al azar en test (exactitud 12,52 %, AUROC 0,5243): el modelo no es util para aplicaciones reales de reconocimiento de emociones.
- Entrenado desde cero y sin pesos preentrenados; la model card advierte que los modelos de fundacion entrenados asi suelen quedar cerca del azar.
- Los resultados de NeuralBench no son comparables con configuraciones within-subject o subject-dependent del articulo original, ni con los resultados del paper sobre DEAP.
- Riesgo de sobreajuste evidente: `val/bal_acc` de 0,3531 frente a `test/bal_acc` de 0,1252.
- Sin informacion sobre sesgos, composicion demografica del dataset ni generalizacion a otras poblaciones o equipos de EEG.
- La licencia MIT permite uso comercial, pero el modelo no ofrece ninguna garantia de utilidad practica.
- No es un modelo de lenguaje: no debe esperarse generacion de texto, soporte multilingue ni razonamiento.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB reportado, lo que refleja su caracter experimental y no validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/arjunvit-replicated-faced
- Articulo de referencia (IEEE EMBC 2021): https://doi.org/10.1109/EMBC46164.2021.9629837
- Repositorio braindecode (issue/PR #2002): https://github.com/braindecode/braindecode/issues/2002
- Dataset FACED (Chen2023Large): no disponible como enlace directo en la informacion proporcionada
- NeuralBench: no disponible como enlace directo en la informacion proporcionada
