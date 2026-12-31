# braindecode/atdgnn-replicated-faced

## Resumen

ATDGNN (Replicated on FACED) es un checkpoint supervisado de replicacion del modelo ATDGNN, implementado en BrainDecode y entrenado con el framework NeuralBench sobre el conjunto de datos FACED (variante Chen2023Large) para la tarea de reconocimiento de emociones a partir de senales EEG. Lo publica la organizacion braindecode, que mantiene el ecosistema abierto de decodificacion de senales neuronales, y su proposito es servir como referencia reproducible de un entrenamiento desde cero con una particion predefinida de entrenamiento, validacion y prueba.

Este checkpoint no es un modelo de lenguaje: es una red neuronal supervisada para clasificacion de emociones sobre EEG, orientada a investigacion en interfaces cerebro-computador y benchmarking reproducible. Su relevancia actual es metodologica: forma parte de NeuralBench, una iniciativa para estandarizar preprocesado, particiones y metricas, de modo que los resultados puedan compararse entre arquitecturas y frente a modelos fundamentales del dominio.

El modelo tiene 4.226.913 parametros totales y trabaja con ventanas de 5 segundos a una frecuencia de muestreo de 200 Hz. El checkpoint publicado corresponde a la semilla 34 de una ejecucion de tres semillas. Los resultados son bajos: exactitud de 0,1378 en prueba y AUROC de 0,5240, cerca del azar, algo que la propia model card atribuye a las condiciones estandarizadas de evaluacion cruzada entre sujetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ATDGNN (red neuronal en grafo dinamico con atencion para EEG), implementada en BrainDecode |
| Parametros totales | 4.226.913 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de lenguaje; ventana de entrada de 5,0 s a 200 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de clasificacion sobre senales EEG) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 16,92 MB, SHA256 `ea2ef1c26b6dc72de7edc3317110aae2f1f54c40bb404e27d36a0168ce5347a0`), acompanado de `config.yaml` |

## Arquitectura y entrenamiento

ATDGNN es, segun la referencia del articulo, una red de grafos dinamicos con atencion temporal y espacial aplicada a senales EEG multicanal. En esta implementacion se ejecuta desde la biblioteca BrainDecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`) bajo NeuralBench/`exca` (commit `a70d83f546228b706e474f8d3342e82c2894f63e`). El modelo se entrena desde cero con inicializacion aleatoria, sin cargar pesos preentrenados aguas arriba.

El protocolo de entrenamiento usa ventanas de 5,0 segundos con inicio en 0,0 s y frecuencia de muestreo de 200 Hz sobre FACED (Chen2023Large) en la tarea `emotion`, respetando la particion predefinida del estudio. La optimizacion se limita a un maximo de 25 epocas con parada temprana de paciencia 8 monitorizada sobre `val/bal_acc`. Se iniciaron tres semillas (33, 34 y 35) dentro de la ejecucion `wave2-hpu-fastback/atdgnn_faced_hpu`, y se publica la semilla 34 como mejor checkpoint.

## Capacidades

- Clasificacion de emociones a partir de registros EEG multicanal en ventanas de 5 segundos.
- Aprendizaje de representaciones espacio-temporales y de relaciones en grafo entre electrodos.
- Evaluacion estandarizada bajo NeuralBench con preprocesado comun y particiones cruzadas o predefinidas por estudio.
- Registro de metricas de clasificacion: exactitud, exactitud balanceada, F1 macro y micro, AUROC, AUPRC y perdida.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion reproducible en reconocimiento de emociones con EEG: sirve como linea base de referencia para comparar arquitecturas bajo el mismo preprocesado y las mismas particiones de NeuralBench.
- Validacion de pipelines de decodificacion cerebral: el checkpoint permite comprobar que un entorno de evaluacion (BrainDecode + NeuralBench) reproduce exactamente las metricas publicadas antes de lanzar experimentos nuevos.
- Desarrollo de interfaces cerebro-computador afectivas: el modelo puede integrarse como bloque de decision en un sistema que estime estados emocionales aproximados a partir de varios canales EEG en un estudio controlado.
- Auditoria de protocolos de evaluacion: sus bajos resultados (exactitud 0,1378, AUROC 0,5240) funcionan como caso control para detectar fugas de datos o particiones optimistas en investigaciones propias.
- Docencia y formacion en neurotecnologia: permite ilustrar el flujo completo desde la senal EEG hasta la metrica final con un modelo pequeno (4,2 M de parametros) y coste computacional bajo.
- Base para experimentos de ajuste fino: los pesos MIT y la configuracion completa pueden reutilizarse como punto de partida en una configuracion intra-sujeto, donde el articulo original reporta resultados mucho mas altos.
- Integracion en bancos de pruebas de modelos neuronales: util como entrada adicional en suites automatizadas que miden rendimiento de modelos de decodificacion sobre multiples tareas.

## Benchmarks y rendimiento

Resultados obtenidos con NeuralBench en FAaccD (Chen2023Large), tarea `emotion`, para la semilla publicada (34) frente a la media de tres semillas:

| Metrica | Semilla 34 | Media de 3 semillas ± desv. tipica |
|---|---:|---:|
| `test/acc` | 0,1378 | 0,1301 ± 0,0108 |
| `test/bal_acc` | 0,1378 | 0,1301 ± 0,0108 |
| `test/f1_score_macro` | 0,1342 | 0,1209 ± 0,0115 |
| `test/f1_score_micro` | 0,1378 | 0,1301 ± 0,0108 |
| `test/auroc` | 0,5240 | 0,5196 ± 0,0110 |
| `test/auprc` | 0,1288 | 0,1280 ± 0,0064 |
| `test/loss` | 4,4911 | 3,4810 ± 0,9492 |
| `val/bal_acc` | 0,1987 | 0,2024 ± 0,0077 |

El articulo de referencia (MEEG and AT-DGNN, IEEE BIBM 2024) incluye resultados en entorno intra-sujeto sobre MEEG (32 sujetos, emocion inducida por musica), pero las cifras concretas no figuran en la informacion disponible. No se han publicado comparativas directas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- Inferencia trivial en VRAM: 4,2 millones de parametros ocupan aproximadamente 17 MB en punto flotante de 32 bits y en torno a 4 MB en 8 bits, sin contar activaciones, que dependen de la longitud de la ventana y del numero de canales.
- Cualquier GPU consumer (RTX 3060, RTX 4090, incluso GPU integrada) es suficiente; tambien se puede ejecutar en CPU sin problema.
- El entrenamiento se realizo segun la model card en un entorno HPU (`wave2-hpu-fastback`), pero no se especifican requisitos minimos.
- El formato de pesos es un checkpoint de PyTorch Lightning, por lo que se carga con PyTorch y BrainDecode; no hay versiones GGUF ni ONNX publicadas, y vLLM, llama.cpp u Ollama no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | ATDGNN (esta ficha) | Modelos del propio BrainDecode para EEG | Modelos fundamentales de EEG bajo NeuralBench |
|---|---|---|---|
| Parametros | 4.226.913 | No disponible | No disponible |
| Tarea | Clasificacion de emocion en FACED | Decodificacion diversa (EEG) | Decodificacion diversa (EEG) |
| Ventana de entrada | 5,0 s a 200 Hz | Variable | Variable |
| Licencia | MIT | Habitualmente MIT en BrainDecode | No disponible |
| Rendimiento en FACED segun NeuralBench | Exactitud 0,1378; AUROC 0,5240 | No disponible | La model card indica que los modelos entrenados desde cero sin pesos publicados suelen quedar cerca del azar |

Alternativas concretas de la misma categoria (por ejemplo, otros modelos de BrainDecode evaluados en NeuralBench o modelos fundamentales de EEG) no figuran con datos en la informacion proporcionada, por lo que no se puede construir una comparativa numerica.

## Limitaciones y advertencias

- Rendimiento cercano al azar en la particion estandar de NeuralBench: exactitud 0,1378 y AUROC 0,5240 en prueba. No es adecuado para uso en produccion tal cual.
- Los resultados no son comparables con los del articulo original: NeuralBench emplea preprocesado estandarizado y particiones cruzadas entre sujetos (o las predefinidas del estudio), mientras que el articulo reporta configuraciones intra-sujeto.
- No se proporciona informacion sobre sesgos: la distribucion del conjunto FACED (sujetos, paises, condiciones de grabacion) condiciona la generalizacion.
- Riesgo de sobreajuste y de alta varianza entre semillas: la desviacion tipica de la perdida en prueba es de 0,9492 sobre una media de 3,4810.
- No existe soporte multilingue ni de texto; cualquier uso fuera de clasificacion de senales EEG exige reentrenamiento.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque las condiciones eticas y de consentimiento del corpus FACED original deben revisarse aparte.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB informado por Hugging Face, lo que sugiere que los archivos pueden no estar materializados en la plataforma; conviene verificar la descarga de `best.ckpt` antes de depender de el.
- En la model card aparecen entradas del articulo con valores vacios para los resultados intra-sujeto en MEEG; no se deben interpretar como cifras ausentes implicitas.
- Advertencia de integridad: el SHA256 de `best.ckpt` debe comprobarse tras la descarga y fijarse los commits de BrainDecode y NeuralBench indicados para garantizar reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/atdgnn-replicated-faced
- Pull request de ATDGNN en BrainDecode: https://github.com/braindecode/braindecode/pull/2152
- Articulo de referencia (IEEE BIBM 2024): MEEG and AT-DGNN: Improving EEG Emotion Recognition with Music Introducing and Graph-based Learning, DOI 10.1109/BIBM62325.2024.10821806
- Repositorio BrainDecode: https://github.com/braindecode/braindecode
