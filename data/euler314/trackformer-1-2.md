# euler314/trackformer-1.2

## Resumen

TrackFormer 1.2 es un modelo de prediccion meteorologica de codigo abierto desarrollado por el usuario euler314, orientado especificamente a la evolucion de campos de presion y viento en el Pacifico Occidental y al pronostico de trayectoria y presion central de ciclones tropicales (tifones) hasta +120 horas. El modelo evoluciona cada seis horas un estado atmosferico de cuenca inicializado con nueve analisis historicos y lee la posicion y presion central del ciclon directamente de un nucleo de presion movil que se desplaza junto con el campo.

El modelo esta disenado para ejecutarse en un ordenador domestico, lo que lo diferencia de sistemas de prediccion meteorologica de gran escala que requieren infraestructura HPC. Se distribuye en PyTorch con licencia MIT (incluyendo uso comercial) y un tamano de repositorio de 3,5 GB. La documentacion incluye un manual de entrenamiento y reproducibilidad de 106 paginas, codigo de entrenamiento original, evaluaciones guardadas y utilidades de exportacion.

Su relevancia actual radica en que ofrece una alternativa reproducible y abierta a modelos cerrados de prediccion ciclonica como WeatherNext Cyclones Mini de DeepMind, con resultados comparables en error de trayectoria a +6/+120 h en su conjunto de evaluacion, aunque con limitaciones metodologicas reconocidas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para series temporales geoespaciales con nucleo de presion movil (detalles completos en el PDF de entrenamiento) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 9 analisis historicos de -48 h a 0 h, con pasos de 6 h; rollout hasta +120 h |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | en, zh (documentacion y etiquetas) |
| Licencia | MIT (incluye uso comercial, modificacion y redistribucion) |
| Formato de pesos | PyTorch (`weights.pt`) |

## Arquitectura y entrenamiento

TrackFormer 1.2 es un modelo transformer disenado para forecasting meteorologico geoespacial. Nueve analisis historicos de -48 h a 0 h inicializan un estado de cuenca y un nucleo de presion movil. Durante el rollout de seis horas, ambos evolucionan de forma acoplada: la posicion y la presion central reportadas se leen del mismo nucleo, garantizando coherencia fisica entre el campo de presion y la trayectoria del ciclon. Las matrices exportadas conservan las coordenadas correspondientes y las mascaras de soporte.

El entrenamiento utiliza ventanas de datos con particiones temporales definidas: ajuste en 2000-2021 (13.949 ventanas), validacion en 2022-2023 (1.041 ventanas) y test original en 2024-2025 (1.195 ventanas), con subconjuntos de presion nativa de 800/100/100 ventanas. Los campos futuros y las observaciones se usan unicamente como objetivos. El checkpoint seleccionado en el informe es la epoca 4; la epoca 2 tiene la perdida de validacion minima guardada. El autor documenta 4.384 actualizaciones de optimizador, compatibles con batch efectivo 16 bajo el sampler de cuatro epocas publicado, aunque la receta archivada usa batch 10. El PDF distingue esta inferencia de la ausencia del argv/runtime original y del ID de snapshot bruto de IBTrACS, y no reclama un reentrenamiento completo bit a bit.

La inferencia puede ejecutarse con un solo miembro o con una media de 50 miembros con perturbaciones en la entrada historica. El SHA-256 de los pesos de inferencia es `db49f36e85a3766defc4c172746897a1f783705d1ce8e6f9dfb8e87ae1d902cb`.

## Capacidades

- Prediccion de campos de presion y viento en el Pacifico Occidental con pasos de 6 horas hasta +120 h.
- Prediccion de trayectoria de ciclones tropicales (posicion) y presion central derivadas del nucleo de presion movil.
- Generacion de mapas de presion exportables (por ejemplo, `pressure_120h.png` con `--map-lead 120`).
- Ejecucion en CPU, CUDA o MPS (Apple Silicon) mediante el script `predict.py`.
- Soporte de inferencia por conjuntos: media de 50 miembros con perturbaciones de entrada.
- Reproducibilidad completa: codigo de entrenamiento, hashes de assets, evaluaciones y utilidades de publicacion incluidos.
- Capacidades multilingues limitadas a documentacion en ingles y chino; no es un modelo de lenguaje generativo.
- No dispone de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento, al no ser un LLM.

## Casos de uso

- Investigacion meteorologica reproducible: el modelo permite reproducir experimentos de prediccion ciclonica con datos y codigo publicos, util para validar tecnicas de forecasting geoespacial sin depender de infraestructura HPC.
- Prediccion operativa de tifones en el Pacifico Occidental: con un paquete de entrada causal preparado segun la guia, se obtienen trayectorias y presion central hasta +120 h, adecuado para prototipos de alerta temprana en regiones afectadas.
- Evaluacion comparativa de modelos de prediccion: el repositorio incluye puntuaciones guardadas, auditorias y procedencia, lo que facilita comparar TrackFormer con WeatherNext Cyclones Mini u otros modelos bajo metricas comunes (error de trayectoria, MAE de presion central).
- Educacion y formacion: al ejecutarse en un ordenador domestico con CPU, CUDA o MPS, sirve para ensenar conceptos de forecasting con transformers geoespaciales y validacion temporal.
- Analisis retrospectivo de tormentas historicas: el ejemplo de Mangkhut (2018) muestra como generar pronosticos retrospectivos con media de 50 miembros para estudiar el comportamiento del modelo en casos conocidos.
- Desarrollo de herramientas de visualizacion: la exportacion de mapas de presion y arrays con coordenadas y mascaras permite integrar el modelo en pipelines de visualizacion o sistemas de informacion geografica.
- Investigacion sobre incertidumbre: la media de 50 miembros con perturbaciones de entrada historica permite estudiar la dispersion de pronosticos y la sensibilidad a condiciones iniciales.

## Benchmarks y rendimiento

Resultados del informe de investigacion: 1.473 inicios diarios / 270 tormentas, todos los plazos de +6 a +120 h. Comparador: DeepMind WeatherNext Cyclones Mini <2024, resolucion nativa 1 grado, un miembro, software v0.3.0. TrackFormer usa los mismos pesos con 50 ejecuciones perturbadas de entrada historica. El autor indica que es una comparacion de desarrollo, no de computo equivalente ni de holdout certificado.

| Metrica (menor es mejor) | TrackFormer 1.2 | DeepMind Mini |
|---|---:|---:|
| Error medio de trayectoria, +6 a +120 h | 471,20 km | 498,37 km |
| Error de trayectoria a dia 5, +120 h | 1031,63 km | 1031,91 km |
| Error de direccion de trayectoria a 6 h | 34,96° | 39,76° |
| MAE de presion central (JMA) | 12,84 hPa | 10,20 hPa |

La metrica de presion usa 134 inicios / 40 tormentas / 2.637 registros validos comunes, subconjunto de las mismas 270 tormentas. Los errores se promedian dentro de cada inicio, luego dentro de cada tormenta y finalmente de forma equitativa entre tormentas. En el subconjunto estricto 2025-2026, Mini es mejor en trayectoria: 258,7 km frente a 469,4 km (61 inicios / 18 tormentas). El autor senala que el solapamiento historico y la desigualdad de entradas y numero de miembros limitan la interpretacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 3,5 GB, por lo que se espera un consumo en el orden de varios GB en GPU.
- GPU recomendadas: no especificadas por el autor; el script soporta `--device cuda`, `--device mps` y `--device cpu`.
- Cabe en GPU de consumo: el diseno explicito del modelo es ejecutarse en un ordenador domestico, lo que sugiere compatibilidad con GPU de consumo, aunque no se detallan modelos concretos.
- Opciones de despliegue: inferencia directa con PyTorch mediante `python models/trackformer_1_2_field/predict.py causal_issue_packet.npz forecast.npz --device <cpu|cuda|mps>`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un LLM.
- Latencia y throughput: no disponibles. La media de 50 miembros implica 50 ejecuciones por pronostico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento (error trayectoria +6/+120 h) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrackFormer 1.2 | no disponible | 9 analisis (-48 a 0 h), hasta +120 h | 471,20 km / 1031,63 km | MIT | Pesos y codigo publicos en Hugging Face |
| DeepMind WeatherNext Cyclones Mini (<2024) | no disponible | nativo 1 grado, un miembro | 498,37 km / 1031,91 km | no disponible en la informacion | Comparador citado en el informe |
| Otros modelos de prediccion ciclonica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte que la comparacion con WeatherNext Cyclones Mini es de desarrollo, no de computo equivalente ni de holdout certificado sin tocar; en el subconjunto estricto 2025-2026 Mini obtiene mejor error de trayectoria (258,7 km frente a 469,4 km).
- El ejemplo de Mangkhut (2018) es un caso retrospectivo seleccionado y no representa la habilidad tipica ni en casos no vistos.
- El MAE de presion central de TrackFormer (12,84 hPa) es peor que el de Mini (10,20 hPa).
- No se reclama reentrenamiento completo bit a bit: falta el argv/runtime original y el ID de snapshot bruto de IBTrACS.
- El checkpoint seleccionado (epoca 4) no coincide con el de minima perdida de validacion (epoca 2), y hay discrepancias documentadas entre el batch efectivo inferido (16) y la receta archivada (10).
- Cobertura geografica limitada al Pacifico Occidental; no se documenta soporte para otras cuencas.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling ni razonamiento general.
- La evaluacion de presion se basa en un subconjunto (134 inicios / 40 tormentas) y no implica que el resto de tormentas carezca de observaciones.
- La licencia MIT permite uso comercial, pero el modelo es de investigacion y no se documenta validacion operativa certificada.

## Enlaces

- Hugging Face: https://huggingface.co/euler314/trackformer-1.2
- Repositorio de pesos y entrenamiento: https://huggingface.co/euler314/typhoon-predict/tree/main/training/trackformer_1_2
- Pesos de inferencia: https://huggingface.co/euler314/typhoon-predict/resolve/main/models/trackformer_1_2_field/weights.pt
- Demo en vivo / historico: https://trackformer-weatherlab.rudin-euler-8253.chatgpt.site/live
- Video de ejemplo Mangkhut: https://huggingface.co/euler314/typhoon-predict/resolve/87a6e366b42bb4cc0edc95d2c50c55fca21a2c93/docs/trackformer_1_2_mangkhut.mp4
- Manual de entrenamiento y reproducibilidad (PDF): docs/TrackFormer_1.2_Training_and_Reproducibility.pdf (referenciado en la model card)
- Guia de entrada/salida: models/trackformer_1_2_field/README.md (referenciada en la model card)
