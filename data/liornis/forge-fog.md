# Liornis/forge-fog

## Resumen

FORGE (FOG Representation via Generative Encoding) es un conjunto de codificadores auto-supervisados para la deteccion de freezing of gait (FOG) en pacientes con enfermedad de Parkinson a partir de un unico acelerometro lumbar. Lo desarrolla el autor Liornis y se distribuye con licencia MIT. No es un modelo de lenguaje: es un modelo de series temporales especializado en clasificacion de ventanas de acelerometria, preentrenado mediante masked autoencoding sobre 11.724 horas (unos 21 millones de ventanas) de registros domiciliarios sin etiquetar de 65 participantes.

El modelo se presenta en tres variantes de contexto temporal: LC (ventana de 1000 frames, 14,1 M de parametros), MC (500 frames, 14,1 M) y SC (200 frames, 12,9 M). Sobre estos codificadores se entrenan cabezas BiGRU de clasificacion con el cohorte DeFOG (57 participantes) y se evalua sin entrenamiento en el cohorte objetivo sobre cuatro cohortes externas. El resultado principal es un ICC(%TF) de 0,899 [0,700, 0,970] frente a anotacion experta por video en un cohorte independiente.

Su relevancia actual radica en que demuestra que el preentrenamiento auto-supervisado sobre datos domiciliarios no etiquetados mejora de forma medible la deteccion de FOG respecto al entrenamiento supervisado desde cero, y que un unico IMU lumbar puede sostener un detector con buena discriminacion bajo cambios de estudio, protocolo y dispositivo, aunque el umbral fijo de operacion no siempre transfiere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer con masked autoencoding (MAE) sobre series temporales; cabezas BiGRU para clasificacion |
| Parametros totales | 14.147.072 (LC y MC); 12.918.272 (SC) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1000 frames (LC), 500 frames (MC), 200 frames (SC) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FORGE emplea un esquema de preentrenamiento auto-supervisado tipo masked autoencoder sobre senales de acelerometro de un solo eje lumbar. El preentrenamiento usa 11.724 horas (aproximadamente 21 millones de ventanas) de grabaciones domiciliarias sin etiquetar de 65 participantes. Se liberan tres codificadores con distintas ventanas de contexto (LC, MC y SC), que comparten el mismo paradigma de enmascarado y reconstruccion espectral-temporal.

El ajuste downstream se realiza exclusivamente sobre el cohorte DeFOG (57 participantes) con validacion cruzada a nivel de participante en 3 folds. Para cada contexto y fold se publican tres fases de pesos: probe (sonda congelada), finetune y supervised (entrenamiento desde cero como control). El detector liberado es un ensemble de nueve cabezas BiGRU (3 folds x 3 semillas: 42, 43, 44) sobre el codificador MC congelado, con un punto de operacion fijo de 0,35 heredado de DeFOG. La innovacion principal es el uso de datos domiciliarios no etiquetados para aprender representaciones transferibles, evaluadas en regimen zero-shot sobre cohortes externas.

## Capacidades

- Deteccion de freezing of gait a partir de acelerometria lumbar de un solo sensor.
- Clasificacion de ventanas temporales en tres resoluciones de contexto (200, 500 y 1000 frames).
- Extraccion de representaciones auto-supervisadas reutilizables para otras tareas de series temporales.
- Inferencia con codificador congelado mas sonda ligera (frozen probe), lo que reduce el coste de adaptacion.
- Ensemble de nueve cabezas con estimacion de incertidumbre mediante intervalos de confianza publicados.
- Evaluacion cross-study, cross-protocol y cross-device documentada en cuatro cohortes externas.
- No soporta tool calling, agentes, vision, audio ni generacion de texto.

## Casos de uso

- Monitorizacion ambulatoria de pacientes de Parkinson: el codificador MC procesa ventanas de 500 frames de acelerometro lumbar para estimar la proporcion de tiempo en freezing durante el dia, con un ICC de 0,899 en cohorte externa.
- Ensayos clinicos con endpoints motores: el ensemble de nueve cabezas permite agregar predicciones con intervalos de confianza y reducir la varianza entre sujetos en la cuantificacion de FOG.
- Deteccion en tiempo casi real con sensor unico: la variante SC (200 frames) reduce la latencia de ventana y el coste computacional, adecuada para prototipos embebidos o moviles.
- Adaptacion a nuevas cohortes con pocas etiquetas: la fase probe con codificador congelado permite entrenar solo una cabeza BiGRU sobre datos locales sin reentrenar el backbone.
- Investigacion en representaciones de series temporales: los codificadores preentrenados sirven como inicializacion para otras tareas de clasificacion con acelerometria (marcha, actividad, caidas).
- Analisis retrospectivo de registros domiciliarios largos: la ventana LC de 1000 frames captura contexto temporal amplio para revisar episodios de FOG en grabaciones de varias horas.
- Control de calidad en despliegues multicentrico: los resultados cross-device y cross-protocol documentados permiten anticipar el comportamiento del detector al cambiar de hardware o protocolo.

## Benchmarks y rendimiento

Resultados del detector liberado (ensemble de nueve cabezas MC congeladas, sin entrenamiento en el cohorte objetivo, umbral 0,35):

| Cohorte (N) — tipo de cambio | AUROC | AP | ICC(%TF) |
|---|---|---|---|
| FogAtHome-provoking (12) — cross-study | 0,887 [0,830, 0,922] | 0,804 [0,573, 0,902] | 0,899 [0,700, 0,970] |
| tDCS-FOG (71) — cross-protocol | 0,917 [0,863, 0,950] | 0,812 [0,550, 0,923] | 0,876 [0,810, 0,920] |
| Stanford (7) — sitio, dispositivo y estado de medicacion | 0,734 [0,624, 0,846] | 0,400 | -0,119 [-0,920, 0,670] |
| FogAtHome daily living (11) — naturalistico | 0,803 [0,737, 0,877] | 0,105 | 0,656 [-0,129, 0,872] |

Referencia in-distribution: AP a nivel de ventana de 0,730 en los folds de validacion de DeFOG. El AP de 0,812 en tDCS-FOG se conserva como resultado historico de analisis fold-safe; el manifiesto publico del codigo registra AP 0,866 [0,661, 0,946] para el ensamblado de nueve cabezas con los 71 participantes.

Comparacion controlada (conjunto de modelos distinto, mismo entrenamiento downstream y solo cambia la inicializacion del codificador):

| Cohorte | Metrica | Auto-supervisado | Supervisado desde cero | Diferencia [IC 95%] |
|---|---|---|---|---|
| FogAtHome-provoking | AUROC | 0,861 | 0,752 | +0,109 [0,029, 0,182] |
| FogAtHome-provoking | AP | 0,784 | 0,592 | +0,192 [0,064, 0,338] |
| tDCS-FOG | AUROC | 0,869 | 0,657 | +0,212 [0,126, 0,280] |
| tDCS-FOG | AP | 0,811 | 0,501 | +0,310 [0,133, 0,397] |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los codificadores de 12-14 M de parametros; el repo completo ocupa 2,6 GB por incluir todos los checkpoints.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien es viable en CPU para inferencia por lotes.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: PyTorch nativo con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FORGE (este modelo) | 12,9-14,1 M | 200-1000 frames | MAE auto-supervisado + BiGRU | MIT | Hugging Face |
| Alternativas especificas de FOG con acelerometria | no disponible | no disponible | no disponible | no disponible | no disponible |
| Codificadores genericos de series temporales (p. ej. family de MAE temporales) | no disponible | no disponible | MAE | variable | no disponible |

No se dispone de datos verificables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- El umbral fijo de 0,35 no transfiere a todos los cohortes: en Stanford la discriminacion se mantiene (AUROC 0,734) pero el ICC cae a -0,119; el umbral optimo en ese cohorte es 0,18.
- En FogAtHome daily living el AP es 0,105 porque la metrica se calcula dentro de un dominio condicionado a marcha (58,18 h de 301,8 h, 2,92% de FOG), no sobre la grabacion completa.
- El rendimiento en cohortes con pocos participantes (Stanford N=7, FogAtHome daily living N=11) tiene intervalos de confianza amplios.
- El ajuste downstream se limita al cohorte DeFOG; el comportamiento en poblaciones con caracteristicas distintas no esta caracterizado.
- Requiere un acelerometro lumbar; no se documenta funcionamiento con otras ubicaciones o tipos de sensor.
- No es un modelo linguistico ni multimodal: no genera texto, no soporta tool calling ni agentes.
- No se documentan sesgos demograficos ni analisis de equidad por subgrupo.
- Licencia MIT permite uso comercial, pero se trata de una herramienta de investigacion: no debe usarse como dispositivo medico sin validacion regulatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liornis/forge-fog
