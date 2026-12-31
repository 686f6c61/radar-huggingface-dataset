# braindecode/myocrossuser-replicated-hyser

## Resumen

MyoCrossUser (Replicated on Hyser HD-sEMG, Jiang2021Hyser) es un checkpoint supervisado de un modelo de investigacion publicado por el proyecto BrainDecode dentro del framework NeuralBench. Se corresponde con la implementacion `MyoCrossUser` (issue `braindecode/braindecode#2024`) y se entrena desde cero sobre el conjunto de datos Hyser HD-sEMG (Jiang2021Hyser) para la tarea de clasificacion de gestos (`gesture`) en electromiografia de alta densidad (HD-sEMG).

El modelo resuelve un problema de control mioelectrico discreto entre usuarios (cross-subject): predecir la clase de gesto a partir de ventanas de 1,0 s de senal EMG muestreada a 2000 Hz, con un particionado por sujeto (validacion y test del 20% cada uno). Su relevancia radica sobre todo como referencia reproducible de un protocolo estandarizado de evaluacion, no como modelo de proposito general: es una red neuronal pequena, de apenas 333.202 parametros, que se publica junto al articulo arXiv:2610.37374 sobre arquitecturas profundas temporales para control mioelectrico discreto entre usuarios.

Las metricas obtenidas en la replicacion son practicamente equivalentes al azar (exactitud de test 0,0297 y AUROC 0,4996), lo que el propio autor atribuye al protocolo estandarizado de NeuralBench, donde los modelos entrenados desde cero y sin pesos preentrenados suelen quedar cerca del nivel de azar. Por tanto, el valor de esta ficha se centra en documentar fielmente el protocolo, los resultados y las limitaciones, no en presentar un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda temporal para EMG (MyoCrossUser, `braindecode/braindecode#2024`); detalles de capas no disponibles |
| Parametros totales | 333.202 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 1,0 s a 2000 Hz (start 0,0 s, duration 1,0 s) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en precision de entrenamiento (PyTorch Lightning) |
| Idiomas soportados | no disponible (modelo de senales EMG, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 1,35 MB) mas `config.yaml` |

## Arquitectura y entrenamiento

MyoCrossUser es una arquitectura de aprendizaje profundo temporal disenada para clasificacion de gestos a partir de senales EMG de alta densidad, evaluada aqui sobre Hyser HD-sEMG (Jiang2021Hyser) con el protocolo de NeuralBench. El checkpoint se entrena desde cero (inicializacion aleatoria, sin cargar pesos preentrenados de ningun modelo anterior) sobre un split entre sujetos (`SklearnSplit` por `subject`, con validacion y test del 20% respectivamente).

La optimizacion se realiza durante un maximo de 50 epocas con parada temprana de paciencia 15 sobre `val/bal_acc`. Se sube el mejor checkpoint de una ejecucion de tres semillas (33, 34 y 35), siendo la semilla 35 la publicada. Las ventanas de entrada tienen 1,0 s de duracion y una frecuencia de muestreo de 2000 Hz. El repositorio incluye los commits exactos de `neuralbench`/`neuraltrain` (`a70d83f...`) y `braindecode` (`7b062b...`) para garantizar la reproducibilidad, y el checkpoint `best.ckpt` se acompanha de su hash SHA256 (`aea6fb55...`).

## Capacidades

- Clasificacion de gestos a partir de ventanas de senal HD-sEMG de 1,0 s a 2000 Hz.
- Prediccion en regimen cross-subject (entrenamiento y evaluacion con sujetos distintos).
- Salida de probabilidades por clase (se reportan metricas como AUROC, AUPRC y F1 macro/micro).
- Integracion con el framework NeuralBench y con la libreria BrainDecode para pipelines de investigacion en interfaces cerebro-maquina / mioelectricas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No es multilingue: opera sobre senales numericas, no sobre lenguaje.

## Casos de uso

- Reproduccion de experimentos academicos en control mioelectrico discreto: el checkpoint sirve como referencia fija para validar pipelines de NeuralBench y comparar nuevas arquitecturas bajo el mismo protocolo cross-subject.
- Punto de partida para ajuste fino en datasets EMG propios: al ser un modelo pequeno (333 mil parametros) y con licencia MIT, se puede reentrenar o adaptar rapidamente a otro conjunto de gestos o a otro hardware de captura.
- Estudio de protocolos cross-subject: los resultados casi aleatorios permiten ilustrar como de dificil es generalizar entre usuarios y motivar tecnicas de adaptacion de dominio o preentrenamiento.
- Integracion en pipelines de investigacion con BrainDecode: la configuracion (`config.yaml`) y el checkpoint permiten cargar el modelo directamente en scripts de entrenamiento/evaluacion existentes.
- Benchmark de referencia en articulos cientificos: al publicar metricas con semilla y desviacion tipica, se puede citar como baseline reproducible en trabajos sobre electromiografia.
- Docencia y formacion en MLOps cientifico: ejemplo completo de trazabilidad (commits, hash SHA256, configuracion y metricas multi-semilla) para ensenhar buenas practicas de reproducibilidad.
- Prototipado de interfaces mioelectricas en laboratorio: aunque no es apto para produccion, puede utilizarse como bloque inicial para experimentos con protesis o dispositivos de control gestual en entornos controlados.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto Hyser HD-sEMG (tarea `gesture`, split cross-subject):

| Metrica | Semilla publicada (35) | Media ± std (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,0297 | 0,0297 ± 0,0000 (n=3) |
| `test/bal_acc` | 0,0294 | 0,0294 ± 0,0000 (n=3) |
| `test/f1_score_macro` | 0,0017 | 0,0017 ± 0,0000 (n=3) |
| `test/f1_score_micro` | 0,0297 | 0,0297 ± 0,0000 (n=3) |
| `test/auroc` | 0,4996 | 0,4925 ± 0,0108 (n=3) |
| `test/auprc` | 0,0363 | 0,0337 ± 0,0028 (n=3) |
| `test/loss` | 3,5300 | 3,5321 ± 0,0020 (n=3) |
| `val/bal_acc` | 0,0294 | 0,0294 ± 0,0000 (n=3) |

Los valores de la columna "Paper Benchmarks" para EMG-EPN-612 y MyoDisCo no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con 333.202 parametros, incluso en precision completa; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren GPU dedicadas para inferencia; puede ejecutarse en CPU sin problema. Para entrenamiento, cualquier GPU consumer (por ejemplo RTX 3060 o superior) es suficiente.
- Cabe en cualquier GPU consumer (GTX/RTX de gama baja incluida) y en CPU.
- Opciones de despliegue: PyTorch Lightning (formato nativo del checkpoint `best.ckpt`) y la libreria BrainDecode con su configuracion `config.yaml`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, aunque por tamano del modelo seran muy reducidos.

## Comparativa con modelos similares

No se dispone de resultados numericos de comparativas en la informacion proporcionada. Los modelos de referencia del articulo (mismo protocolo EMG-EPN-612 y MyoDisCo) aparecen citados sin valores.

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MyoCrossUser (este checkpoint) | 333.202 | Ventana 1,0 s a 2000 Hz | `test/acc` 0,0297; AUROC 0,4996 | MIT | Hugging Face (`braindecode/myocrossuser-replicated-hyser`) |
| Otros modelos NeuralBench sobre Hyser | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de papers EMG-EPN-612 y MyoDisCo | no disponible | 50 ms win / 25 ms step (Myo 8-ch) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento practicamente al nivel de azar: `test/acc` de 0,0297 y AUROC de 0,4996, lo que indica que el modelo no generaliza entre usuarios en el protocolo NeuralBench; no es apto para uso en produccion.
- El autor advierte explicitamente que NeuralBench utiliza preprocesamiento estandarizado y splits por sujeto, y que los resultados no son comparables con configuraciones within-subject o dependientes del sujeto del articulo original.
- Los modelos entrenados desde cero sin pesos preentrenados publicados suelen quedar cerca del azar en este protocolo.
- No hay informacion sobre sesgos ni sobre idiomas, porque opera con senales EMG y no con texto.
- Riesgo de sobreajuste o de comportamiento inestable fuera del dataset Hyser HD-sEMG; no hay garantia de transferencia a otros datasets EMG ni a otros dispositivos de captura.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia alguna de idoneidad ni soporte.
- Requiere reproducir exactamente los commits de NeuralBench/BrainDecode indicados para que los resultados sean comparables.
- No es un modelo de lenguaje ni multimodal: no debe emplearse en tareas de generacion de texto, razonamiento o vision.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/myocrossuser-replicated-hyser
- Articulo: https://doi.org/10.48550/arXiv.2610.37374 (arXiv:2610.37374)
- Issue de referencia: `braindecode/braindecode#2024` (repositorio BrainDecode)
- Proyecto BrainDecode: https://github.com/braindecode/braindecode
- Framework NeuralBench / neuraltrain (commits indicados en la model card): `a70d83f546228b706e474f8d3342e82c2894f63e`
