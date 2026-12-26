# Kexia89/neural-llm

## Resumen

Neural LLM es un modelo experimental multimodal publicado por Kexia89 que acopla la generación de texto autorregresiva con la predicción de señales EEG sintéticas de 60 canales a 200 Hz. El modelo parte de una base lingüística de 46 millones de parámetros, Dalia-1-46M, y añade una cabeza de predicción que proyecta las representaciones internas del texto generado en ventanas temporales de señal electrofisiológica, token a token.

El problema que aborda es la exploración de cómo las representaciones lingüísticas de un modelo pueden expresarse en un espacio de señal temporal similar al EEG humano. La supervisión se obtiene de grabaciones de EEG reales alineadas con estímulos de lenguaje natural: participantes escuchando el primer capítulo de *Alice's Adventures in Wonderland*, del dataset de Brennan. Es relevante como experimento de investigación sobre interfaces cerebro-computadora y representaciones multimodales, no como herramienta de producción.

El estado del proyecto es exploratorio: el autor declara que no hay validación biológica, que las evaluaciones cuantitativas están planificadas y que toda señal generada en inferencia es sintética, no una reconstrucción de actividad cerebral ni una medición clínica. El repositorio ocupa 0,1 GB y la inferencia se ha demostrado en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo con cabeza EEG adicional; arquitectura base Dalia-1-46M (detalle interno no disponible) |
| Parametros totales | 46 millones (base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (fichero `./neural LLM.pt`) |

## Arquitectura y entrenamiento

El diagrama público del modelo muestra un flujo lineal: texto de entrada, tokenizador, modelo de lenguaje autorregresivo, representación latente, y desde ahí dos cabezas, una de lenguaje que produce el texto y otra EEG que produce una ventana de señal de 60 canales sincronizada con la visualización. La arquitectura base es Dalia-1-46M, con 46 millones de parámetros, y la inferencia usa PyTorch.

Los datos de entrenamiento humano son grabaciones EEG alineadas con eventos a nivel de palabra de participantes que escuchan *Alice's Adventures in Wonderland*, con canalización electrofisiológica y sincronización temporal derivada de ese experimento. El autor no publica el número de tokens, la composición exacta del dataset, el código de entrenamiento ni el de preprocesado; tampoco se menciona RLHF, DPO ni otras técnicas de alineación. La innovación técnica destacable es la proyección latente-a-señal: la cabeza EEG transforma representaciones internas del lenguaje en ventanas temporales de señal que se actualizan durante la generación, con una frecuencia de visualización de 200 Hz.

## Capacidades

- Generación de texto autorregresiva, token a token, mediante la base Dalia-1-46M.
- Generación simultánea de señales EEG sintéticas de 60 canales sincronizadas con cada token generado.
- Visualización interactiva en tiempo real de canales sintéticos seleccionados durante la inferencia.
- Ejecución en CPU verificada para el prototipo de inferencia.
- Condicionamiento de la señal generada por las representaciones internas del lenguaje, no por datos de entrada EEG.
- Capacidad multimodal limitada a texto de salida más señal eléctrica sintética; no se documentan visión, audio ni tool calling.

## Casos de uso

- Investigación exploratoria de representaciones lenguaje-EEG: el modelo permite comparar ventanas sintéticas con grabaciones reales alineadas a eventos de palabra para estudiar qué información temporal captura la representación latente.
- Docencia en neurociencia computacional: se pueden generar trazas conjuntas de texto y señal para ilustrar la relación entre eventos lingüísticos y dinámicas temporales sin necesidad de equipamiento de EEG.
- Prototipado de interfaces cerebro-computadora: sirve como banco de pruebas para pipelines de visualización y sincronización antes de conectar hardware real.
- Visualización de señal condicionada por token: útil para como demostración de cómo un estímulo lingüístico se traduce en patrones temporales multicanal de forma reproducible.
- Desarrollo de técnicas de proyección latente-a-serial: la cabeza EEG es un punto de partida para experimentar con otras asignaciones latentes a dominios de señal.
- Benchmarking interno de infraestructura: con 46 millones de parámetros y ejecución en CPU, es viable como carga de prueba para pipelines de inferencia ligeros en investigación.
- Comunicación científica responsable: el propio autor lo propone como vehículo para ilustrar las limitaciones de los modelos de señal sintética frente a mediciones biológicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica en su roadmap que la evaluación está pendiente: MSE y MAE de reconstrucción de EEG, correlación de Pearson con EEG reservado, similitud espectral, baselines de señal media y pares aleatorizados, generalización entre sujetos y perplejidad de lenguaje. Solo consta una prueba inicial de latencia en CPU, sin cifra publicada.

## Requisitos de hardware

- Inferencia en CPU: verificada por el autor para el prototipo de 46 millones de parámetros.
- VRAM estimada en GPU: no disponible en la documentación; por tamaño de base (46M parámetros), un peso en FP32 ronda los 180 MB, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el modelo no requiere GPU según la documentación.
- Cabe en GPU de consumo: presumiblemente sí, dado el tamaño, pero no está documentado por el autor.
- Opciones de despliegue: aplicación PyTorch propia (`python app.py`), con base compatible `Kexia89/Dalia-1-46M` y checkpoint `./neural LLM.pt`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor menciona una prueba inicial de latencia en CPU sin cifras.

## Comparativa con modelos similares

No disponible: la información proporcionada no identifica modelos comparables de doble salida texto-EEG ni benchmarks que permitan contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Las señales EEG generadas son completamente sintéticas: no son grabaciones, no reconstruyen pensamientos ni constituyen biomarcadores o mediciones clínicas.
- No existe validación biológica; el propio autor la califica como objetivo futuro de investigación.
- No se han publicado métricas de evaluación; el roadmap de MSE, MAE, correlación de Pearson, similitud espectral y generalización entre sujetos está en estado planificado.
- El código de entrenamiento, el preprocesado y los datos EEG brutos no se distribuyen con el lanzamiento.
- La licencia del modelo no está disponible, lo que impide asesorar sobre uso comercial o redistribución.
- Los idiomas soportados no están documentados; la base Dalia-1-46M no detalla composición multilingüe en la información disponible.
- La longitud de contexto no está especificada, lo que limita el diseño de aplicaciones con ventanas largas.
- El dataset fuente (EEG de escucha naturalista de *Alice in Wonderland*, Brennan) se rige aparte por CC BY 4.0 y sus condiciones deben respetarse en cualquier reutilización derivada.
- El estado experimental del proyecto y la ausencia de evaluación sistemática desaconsejan su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kexia89/neural-llm
- Modelo base compatible: https://huggingface.co/Kexia89/Dalia-1-46M
- Dataset EEG (artículo): https://doi.org/10.1371/journal.pone.0207741
- Dataset EEG (registro): https://doi.org/10.7302/746w-g237
- Registro BIDS en NEMAR: https://doi.org/10.82901/nemar.nm000180
