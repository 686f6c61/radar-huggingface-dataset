# braindecode/chromoformer-replicated-shin2017-ma

## Resumen

ChromoFormer (replicated-shin2017-ma) es un checkpoint supervisado del modelo ChromoFormer, implementado en Braindecode (PR #2068) y entrenado con el framework NeuralBench sobre el conjunto de datos de fNIRS Shin 2017 Open fNIRS para la tarea de aritmetica mental. Lo publica el proyecto Braindecode en Hugging Face y su proposito es servir como referencia reproducible de un decodificador de senales fNIRS en una tarea concreta de clasificacion binaria.

El modelo resuelve la tarea `mental_arithmetic` a partir de ventanas de 10 segundos de senal fNIRS muestreada a 5,0 Hz, con una division cross-subject (SklearnSplit por sujeto, val=0,2 y test=0,2). Con solo 250.258 parametros totales, es un modelo de muy baja capacidad pensado para validar la arquitectura y el protocolo de evaluacion estandarizado de NeuralBench, no para despliegues de produccion.

Su relevancia actual es metodologica: forma parte de una campana de replicacion de arquitecturas (replicated checkpoints) dentro de NeuralBench, con semillas 33, 34 y 35, y proporciona metricas medias y desviaciones tipicas que permiten comparar de forma homogenea frente a otros modelos evaluados bajo el mismo protocolo cross-subject.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ChromoFormer, dual-stream decoder para fNIRS (preprint en preparacion, PR #462 de facebookresearch/neuroai) |
| Parametros totales | 250.258 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventana de 10,0 s de senal a 5,0 Hz (50 muestras temporales por ventana) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precision estandar) |
| Idiomas soportados | no aplica (modelo de senales, no de lenguaje; idiomas no disponibles) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch Lightning (`best.ckpt`, 1,03 MB), mas `config.yaml` |
| Tarea | Clasificacion `mental_arithmetic` (Shin2017OpenFnirs) |
| Split | Cross-subject, SklearnSplit por `subject`, val=0,2, test=0,2 |
| Inicializacion | Desde cero (random initialization, sin pesos preentrenados) |

## Arquitectura y entrenamiento

ChromoFormer se describe en la model card como un decodificador dual-stream para fNIRS, asociado a un preprint en preparacion y al PR #462 de facebookresearch/neuroai ("Nervation-ChromoFormer"). El checkpoint integra la implementacion de Braindecode en el commit `7b062b84f0b71730967f36e7dde620da3a297d75` y se entrena con NeuralBench/neuraltrain en el commit `a70d83f546228b706e474f8d3342e82c2894f63e`. La arquitectura completa (numero de capas, dimensiones de los streams, mecanismo de atencion o fusion) no se detalla en la informacion disponible.

El entrenamiento parte de inicializacion aleatoria, sin cargar pesos preentrenados de un modelo upstream. Se optimiza hasta 100 epocas con early stopping con paciencia 20 sobre `val/bal_acc`. El checkpoint subido corresponde a la semilla 33, la mejor de una ejecucion de tres semillas (33, 34 y 35) en el experimento `wave2a/chromoformer_ma`. Las ventanas de entrada tienen `sfreq=5.0 Hz`, `start=0.0 s` y `duration=10.0 s`.

## Capacidades

- Clasificacion binaria de la tarea de aritmetica mental a partir de registros fNIRS (dataset Shin2017OpenFnirs).
- Procesamiento de senales fNIRS en ventanas de 10 segundos muestreadas a 5,0 Hz.
- Evaluacion estandarizada cross-subject bajo el protocolo de NeuralBench (preprocesado comun y splits por sujeto).
- Reproducibilidad de un punto concreto de una campana de replicacion (semillas 33, 34, 35).
- Generacion de texto: no disponible, el modelo es un clasificador de senales, no un modelo de lenguaje.
- Razonamiento, codigo, matematicas o vision: no disponible; la tarea de "aritmetica mental" es una etiqueta del dataset de fNIRS, no una capacidad de generacion simbolica.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Modo thinking: no disponible.

## Casos de uso

- Replicacion academica de referencia: sirve para reproducir el resultado reportado en el PR de NeuralBench con la semilla 33 (acc de test 0,6278) y contrastarlo con las medias de tres semillas (0,6157 ± 0,0163), verificando que el protocolo de preprocesado y split produce cifras consistentes.
- Linea base para nuevas arquitecturas de fNIRS: al tener un checkpoint compacto de 250.258 parametros y una configuracion completa (`config.yaml`), permite comparar rapidamente un nuevo decodificador contra un punto de referencia conocido bajo el mismo split cross-subject.
- Validacion de pipelines de decodificacion BCI: el modelo permite comprobar de extremo a extremo el flujo de carga de datos Shin2017OpenFnirs, extraccion de ventanas de 10 s y evaluacion de metricas, antes de invertir en modelos mayores.
- Estudio de variabilidad entre semillas: las metricas de tres semillas (por ejemplo, `test/auroc` 0,6474 ± 0,0091) sirven para dimensionar la incertidumbre esperada en estudios comparativos de NeuroAI.
- Deteccion de fugas y errores de particion: usar el checkpoint y el `SklearnSplit` por sujeto como test de regresion para asegurar que los pipelines nuevos no mezclan sujetos entre entrenamiento y test.
- Integracion en benchmarks de senales neuronales: el checkpoint puede registrarse como entrada de NeuralBench para la tarea `mental_arithmetic` y ejecutarse junto al resto de tareas publicas del benchmark.
- Docencia y prototipado: con 1,03 MB de checkpoint y una configuracion explicita, es adecuado para cursos o laboratorios sobre clasificacion de senales fNIRS sin requerir infraestructura de GPU.

## Benchmarks y rendimiento

Metricas reportadas en la model card para la tarea Shin2017OpenFnirs `mental_arithmetic`, con ventana de 10 s a 5,0 Hz:

| Metrica | Semilla subida (33) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| test/acc | 0,6278 | 0,6157 ± 0,0163 |
| test/bal_acc | 0,6278 | 0,6157 ± 0,0163 |
| test/f1_score_macro | 0,6264 | 0,6144 ± 0,0159 |
| test/f1_score_micro | 0,6278 | 0,6157 ± 0,0163 |
| test/auroc | 0,6487 | 0,6474 ± 0,0091 |
| test/auprc | 0,6274 | 0,6275 ± 0,0154 |
| test/loss | 0,6928 | 0,6980 ± 0,0357 |
| val/bal_acc | 0,6472 | 0,6463 ± 0,0070 |

No se han publicado resultados de benchmarks de comparacion con otros modelos en la informacion disponible. La model card enumera los apartados NeuralBench-fNIRS (16 tareas publicas), NeuralBench action_observation y NeuralBench age_group, pero sus campos de resultados estan vacios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 250.258 parametros el checkpoint de 1,03 MB ocupa del orden de megabytes en GPU junto con el grafo de computacion, por lo que cabe con holgura en cualquier GPU con al menos 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU de datacenter (A100, H100) o de consumo (RTX 4090, RTX 3090, RTX 3060) sirve; el cuello de botella sera la carga de datos fNIRS, no la capacidad de computo.
- Cabe en GPU de consumo: si, practicamente en todas (incluso en iGPU con soporte PyTorch), dado el tamano reducido del modelo y de las ventanas (50 muestras a 5,0 Hz).
- Opciones de despliegue: checkpoint PyTorch Lightning cargable con PyTorch; no se reportan exportaciones a GGUF, ONNX o TensorRT, ni conversion a llama.cpp, Ollama, vLLM o TGI (herramientas orientadas a modelos de lenguaje y no aplicables a este clasificador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de metricas de modelos comparables en la informacion proporcionada. Los campos de benchmarks del PR #462 (NeuralBench-fNIRS, action_observation, age_group) aparecen sin valores, por lo que no es posible construir una tabla numerica fiable frente a alternativas del mismo benchmark.

| Aspecto | ChromoFormer (este checkpoint) | Alternativas de la misma categoria |
|---|---|---|
| Parametros | 250.258 | no disponible |
| Contexto / ventana | 10,0 s a 5,0 Hz | no disponible |
| test/acc | 0,6278 (semilla 33) | no disponible |
| Licencia | MIT | no disponible |
| Disponibilidad | Braindecode en Hugging Face | no disponible |

## Limitaciones y advertencias

- Inicializacion desde cero sin pesos preentrenados: la propia model card advierte que los modelos de fundacion entrenados desde cero y sin pesos publicados suelen rendir cerca del azar en tareas de NeuralBench; las cifras reportadas deben interpretarse en ese contexto.
- Comparabilidad: NeuralBench evalua con preprocesado estandarizado y splits cross-subject (o predefinidos por estudio); los resultados no son directamente comparables con configuraciones within-subject o subject-dependent de los articulos originales.
- Sesgos: no disponible; no se documentan sesgos especificos ni analisis de subpoblaciones.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de sobreinterpretar las predicciones de un clasificador con 250.258 parametros y exactitud en torno al 0,62-0,63 en test.
- Limitaciones de dominio e idioma: el modelo solo cubre la tarea `mental_arithmetic` del dataset Shin2017OpenFnirs; no hay informacion sobre generalizacion a otros datasets fNIRS, a otros dispositivos o a otras frecuencias de muestreo distintas de 5,0 Hz.
- Licencia: MIT, permisiva para uso comercial; conviene citar la procedencia del dataset (Shin 2017 Open fNIRS) y del protocolo NeuralBench, y revisar las condiciones del preprint en preparacion del PR #462 de facebookresearch/neuroai.
- Caveats para produccion: el repo tiene 0 descargas y 0 "likes", el pipeline no esta declarado y el tamano del repo figura como 0,0 GB pese a que la model card describe un `best.ckpt` de 1,03 MB; no debe tratarse como un artefacto listo para produccion clinica sin validacion adicional.
- Dependencias de version: el checkpoint se asocia a commits concretos de neuralbench/neuraltrain y de braindecode; cambios incompatibles en esos repositorios pueden romper la carga o la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/chromoformer-replicated-shin2017-ma
- PR de Braindecode: https://github.com/braindecode/braindecode/pull/2068 (referencia `braindecode/braindecode#2068`)
- Preprint en preparacion (referencia PR #462 de NeuroAI): https://github.com/facebookresearch/neuroai/pull/462
- Repositorio Braindecode: no disponible URL directa en la informacion (commit `7b062b84f0b71730967f36e7dde620da3a297d75`)
- Framework NeuralBench (commit `a70d83f546228b706e474f8d3342e82c2894f63e`): no disponible URL directa en la informacion
