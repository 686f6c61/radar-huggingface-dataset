# kevinjdnz/weathernext2-mini-auckland

## Resumen
WeatherNext 2 Mini Auckland es un ajuste fino regional (fine-tune) con LoRA de WeatherNext 2 Mini, el modelo de predicción meteorológica global de Google DeepMind, adaptado específicamente para Nueva Zelanda y la zona de Auckland. Lo publica el usuario kevinjdnz en Hugging Face como derivado de código abierto bajo licencia CC-BY-4.0, con el objetivo de mejorar la precisión de las previsiones locales sin sacrificar el modelo base global.

El modelo resuelve un problema clásico en predicción meteorológica con modelos de IA: los modelos globales de resolución gruesa (1 grado, unos 100 km) tienen errores notables en regiones concretas. Mediante adaptadores LoRA entrenados sobre pesos congelados del modelo base, se logra un énfasis regional en el cálculo de la pérdida (CRPS) que reduce el RMSE de temperatura a 2 m en un 20,6% de media frente a estaciones reales de Auckland y en un 21,2% a 24 h frente a reanálisis ERA5.

Es relevante ahora porque demuestra que es posible especializar modelos meteorológicos globales de forma barata: el ajuste se entrenó en una única RTX 4070 Ti SUPER de 16 GB con 2.000 pasos, y el adaptador ocupa solo 9,7 MB sobre un modelo base de 59,1 millones de parámetros. Es un ejemplo práctico de fine-tuning regional de bajo coste con validación contra observaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de malla (mesh-transformer), adaptado con LoRA sobre pesos congelados del modelo base |
| Parametros totales | 59.100.773 (modelo base); 2.416.640 entrenables en el adaptador LoRA (4,09%) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo meteorológico: inicia cada predicción a las 06:00 UTC y avanza en pasos de 6 h hasta 72 h) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; entrenamiento en bf16) |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (modelo fusionado y adaptador `adapter_model.safetensors` de 9,7 MB) |

## Arquitectura y entrenamiento
El modelo base es WeatherNext 2 Mini de Google DeepMind, un transformer de malla de 59,1 millones de parámetros que predice variables meteorológicas sobre una rejilla equiangular con polos de 1 grado (181x360), con 13 niveles de presión más superficie y 14 variables. Sobre esos pesos congelados se entrenaron adaptadores LoRA con r=16, alpha=32 y dropout=0, dirigidos a las proyecciones de autoatención (q/k/v/o), los MLP (fc1/fc2), el MLP de actualización de nodos de la malla y el MLP de cabeza. No se modifica ninguna arquitectura ni peso base fuera de los adaptadores.

El entrenamiento usó datos de ERA5 vía WeatherBench2 del 1 de enero de 2018 al 30 de junio de 2019, con frecuencia de 6 horas. La innovación técnica clave es la ponderación regional de la pérdida basada en CRPS: la caja de Nueva Zelanda (lat -47,5 a -34,0, lon 166 a 179) se pondera x8 y el núcleo de Auckland (lat -38,5 a -36,0, lon 173,5 a 176) x16, un enfoque de rejilla estirada a la Nipen/Subich aplicado sobre un modelo global en lugar de recortar la región. Se ejecutó en una RTX 4070 Ti SUPER de 16 GB (WSL2) con batch=1, gradient checkpointing y bf16 a ~0,6 pasos/s durante 2.000 pasos; la pérdida de validación (`val_crps`) bajó de 0,965 a 0,817 sin picos.

## Capacidades
- Predicción meteorológica global con énfasis regional en Nueva Zelanda y Auckland, hasta 72 horas en pasos de 6 horas.
- Previsión de temperatura a 2 m y viento a 10 m con mejoras medibles frente al modelo base.
- Generación de campos sobre rejilla de 1 grado con 13 niveles de presión y variables de superficie.
- Integración como modelo de forecasting en `transformers` mediante `WeatherNext2ForWeatherForecasting` y `WeatherNext2FeatureExtractor`.
- Uso en dos modalidades: modelo fusionado listo para inferencia o modelo base + adaptador LoRA con PEFT (`merge_and_unload`).
- No es un modelo de lenguaje: no tiene capacidad de texto, código, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Investigación meteorológica regional: evaluar cómo el fine-tuning con ponderación regional mejora las previsiones globales de resolución gruesa frente a reanálisis ERA5 en la caja de Nueva Zelanda, usando el adaptador y comparando contra el base con las tablas publicadas.
- Prototipos de predicción local para Auckland: alimentar el modelo con el estado inicial a las 06:00 UTC para obtener previsiones de temperatura a 2 m y viento a 10 m a 24, 48 y 72 h como línea base para estudios de previsión.
- Validación de metodología de LoRA en modelos científicos: reutilizar la configuración (r=16, alpha=32, pérdida CRPS ponderada) para experimentar con otras regiones o variables, gracias a que el adaptador son solo 9,7 MB sobre un base de 59,1 M.
- Sistemas de demostración educativa: montar demos de forecasting con `transformers` que muestren mejoras por lead time frente a observaciones reales de estación (METAR/ISD del aeropuerto de Auckland 93119), sin necesidad de infraestructura GPU grande.
- Análisis de ciclos diurnos: el patrón en diente de sierra del RMSE de temperatura versus lead (inicios a las 06:00 UTC con pasos de 6 h) permite estudiar el ciclo diurno en las predicciones del modelo.
- Base para pipelines de verificación meteorológica: generar previsiones regionales y puntuarlas automáticamente contra ERA5 y estaciones con scripts propios, dado que el repo incluye `results/station_check.json` como referencia reproducible.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre la ventana de test 2019-03-01 a 2019-06-27 (no vista en entrenamiento). "Base" = WeatherNext 2 Mini congelado; "tuned" = este repositorio.

Versus ERA5 (RMSE ponderado por latitud sobre la caja de Nueva Zelanda):

| Lead | Temp 2 m base -> tuned | Viento 10 m base -> tuned | Persistencia (temp) |
|---|---|---|---|
| 24 h | 0,530 -> 0,418 C (-21,2%) | 0,984 -> 0,812 m/s (-17,4%) | 1,417 C |
| 72 h | 0,672 -> 0,539 C (-19,7%) | 1,395 -> 1,295 m/s (-7,2%) | 1,889 C |

Versus observaciones reales de la estación del aeropuerto de Auckland 93119 (METAR/ISD, sin interpolación):

| Lead | T base | T tuned | T ERA5 | W base | W tuned | W ERA5 |
|---|---|---|---|---|---|---|
| 6 h | 0,881 | 0,786 | 0,673 | 1,770 | 1,913 | 1,699 |
| 12 h | 1,730 | 1,207 | 1,105 | 1,838 | 1,623 | 1,590 |
| 18 h | 2,163 | 1,422 | 1,450 | 1,741 | 1,615 | 1,479 |
| 24 h | 1,357 | 1,257 | 1,050 | 1,949 | 1,857 | 1,529 |
| 30 h | 0,940 | 0,732 | 0,665 | 2,022 | 2,019 | 1,792 |
| 36 h | 1,846 | 1,250 | 1,199 | 1,950 | 1,741 | 1,581 |
| 42 h | 2,249 | 1,487 | 1,560 | 2,023 | 1,865 | 1,599 |
| 48 h | 1,660 | 1,555 | 1,146 | 1,589 | 1,412 | 1,343 |
| 54 h | 1,008 | 0,935 | 0,671 | 2,222 | 2,129 | 1,636 |
| 60 h | 1,875 | 1,427 | 1,094 | 2,476 | 2,207 | 1,603 |
| 66 h | 2,309 | 1,563 | 1,449 | 1,971 | 1,791 | 1,486 |
| 72 h | 1,454 | 1,358 | 1,050 | 2,350 | 2,147 | 1,541 |

(Unidades: T en grados C, W en m/s; todos los valores son RMSE, menor es mejor.) Resumen del autor: el tune gana al base en 12/12 leads de temperatura (media -20,6%) y 11/12 de viento (media -6,5%). En los leads de 18 h y 42 h la temperatura del tune incluso queda más cerca de la observación que ERA5. No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K, por no ser un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 59,1 M de parámetros y el adaptador 2,4 M entrenables (9,7 MB), por lo que cabe holgadamente en GPU de consumo.
- GPU de entrenamiento usada: una única RTX 4070 Ti SUPER de 16 GB (WSL2), batch=1, gradient checkpointing y bf16, a ~0,6 pasos/s durante 2.000 pasos.
- Cabe en GPU de consumo: sí, demostrado con RTX 4070 Ti SUPER 16 GB para entrenamiento; la inferencia requiere bastante menos memoria (no se publican cifras concretas).
- Opciones de despliegue: `transformers` con `WeatherNext2ForWeatherForecasting` (modelo fusionado) o `peft` + `transformers` cargando el adaptador (`adapter/`). En la documentación se muestra `use_kernels=False`.
- Latencia y throughput estimados: no disponibles para inferencia; solo se indica ~0,6 pasos/s en entrenamiento con batch=1 en la GPU citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento en la region | Licencia |
|---|---|---|---|---|
| WeatherNext 2 Mini Auckland (este) | 59,1 M (+2,4 M adaptador) | Hasta 72 h en pasos de 6 h | Tuned 2 m temp: -20,6% RMSE medio vs base en estación | CC-BY-4.0 |
| WeatherNext 2 Mini (base, Google DeepMind) | 59,1 M | Hasta 72 h en pasos de 6 h | Base de referencia; peor que el tuned en 12/12 leads de temperatura | CC-BY-4.0 |
| ERA5 reanálisis (referencia de validación) | No aplica (reanálisis) | Datos cada 6 h | Sigue siendo más preciso en viento; en 2 leads de temp el tuned lo supera | Licencia ERA5 (no disponible aquí) |

No se dispone de otras alternativas comparables en la información proporcionada, como GraphCast o Pangu-Weather; no se incluyen datos de ellos.

## Limitaciones y advertencias
- Es un modelo de investigación y demostración, no un sistema de predicción operativo.
- Resolución global de 1 grado (~100 km) con énfasis regional en Nueva Zelanda; no resuelve microclimas.
- La validación de estación compara una celda de rejilla de ~100 km contra una observación puntual (desajuste de escala), por lo que el RMSE absoluto contra observaciones es mayor que el basado en ERA5; comparar base vs tuned dentro de cada tabla y no entre tablas.
- No hay validación de precipitación (no hay precipitación horaria METAR en estas estaciones).
- Entrenado con ERA5 de 2018-2019 y validado solo en otoño-invierno de 2019; el rendimiento fuera de ese periodo no está comprobado.
- Licencia CC-BY-4.0 heredada: obliga a atribuir a Google DeepMind y a citar la publicación de WeatherNext 2, indicando que es un fine-tune comunitario.
- Sesgos conocidos: no disponibles explícitamente; al tratarse de un modelo meteorológico no aplican riesgos de alucinación de lenguaje, pero sí posibles sesgos regionales derivados del periodo de entrenamiento.
- Uso comercial permitido por la licencia CC-BY-4.0 con atribución, aunque el autor lo restringe a investigación y demostración en su model card.
- Repo recién creado (0 descargas, 0 likes), sin pipeline declarado y con alcance de parámetros sin verificar; tratar los números de parámetros como referencia del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kevinjdnz/weathernext2-mini-auckland
- Modelo base (Google DeepMind): https://huggingface.co/weathernext-community/weathernext2-mini
- WeatherBench2 (datos de entrenamiento): https://www.weatherbench.co/
