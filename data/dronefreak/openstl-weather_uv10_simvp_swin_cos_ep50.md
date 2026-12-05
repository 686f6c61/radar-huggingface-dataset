# dronefreak/OpenSTL-weather_uv10_simvp_swin_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_swin_cos_ep50 es un checkpoint de predicción espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) y publicado como espejo no oficial en Hugging Face por el usuario dronefreak. El modelo implementa la combinación SimVP + Swin sobre el benchmark WeatherBench a resolución de 5.625°, con el objetivo de predecir 12 horas futuras de las componentes u y v del viento a 10 metros a partir de 12 horas de observaciones previas.

Técnicamente no es un modelo de lenguaje: es una red convolucional/transformer de vídeo-predicción con 12,45 millones de parámetros, entrada de forma 12 × 2 × 32 × 64 (12 pasos temporales, 2 canales, 32 × 64 celdas de rejilla) y salida idéntica. Se entrena durante 50 épocas con schedule coseno y reporta MSE 1.4996, MAE 0.8145 y RMSE 1.2246 sobre el conjunto de validación de WeatherBench, con 6.89 GFLOPs y 577 FPS según la documentación de OpenSTL.

Su relevancia es acotada pero clara: sirve como referencia reproducible para experimentos de nowcasting meteorológico a baja resolución, como baseline en comparativas de modelos espacio-temporales y como ejemplo de empaquetado de pesos en safetensors con loader propio para un checkpoint de investigación. No está pensado para producción meteorológica real ni para tareas de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + Swin (red espacio-temporal de predicción de vídeo) |
| Parametros totales | 12.452.770 (12,42 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en fp32 safetensors/pth) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch) |

## Arquitectura y entrenamiento

El modelo combina SimVP (SimVP: Simpler yet Better Video Prediction) con bloques Swin Transformer como extractor espacial. La entrada es un tensor de forma 12 × 2 × 32 × 64 que representa 12 pasos horarios de las componentes u y v del viento a 10 m sobre una rejilla global de 32 × 64 celdas (resolución 5.625°). La salida replica la misma forma para los 12 pasos siguientes, es decir, un horizonte de predicción de 12 horas. El checkpoint reporta 6.89 GFLOPs por inferencia y 577 FPS según la documentación de OpenSTL, aunque estas cifras no han sido re-medidas por el autor del espejo.

El entrenamiento se realizó durante 50 épocas con schedule de learning rate coseno sobre WeatherBench (Rasp et al., JAMES 2020), un dataset derivado de reanálisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625°. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del split, más allá de que sigue la configuración estándar del release `weather-5-625-weights` de OpenSTL. No hay RLHF, DPO ni ajuste por preferencias: es un modelo puramente supervisado con pérdida de regresión (MSE) sobre las series temporales.

El espejo añade `model.safetensors` con round-trip bit-exacto verificado, `config.json` con los hiperparámetros registrados en el log, un loader (`openstl_hub.py`) que reconstruye el modelo con carga estricta y un GIF de comparación ground truth vs predicción. Los archivos originales `.pth` y `.log` se mantienen sin cambios.

## Capacidades

- Predicción espacio-temporal de las componentes u y v del viento a 10 m sobre una rejilla global de 32 × 64 celdas (5.625°).
- Horizonte de predicción fijo de 12 horas a partir de 12 horas de observaciones.
- Generación de campos bidimensionales por paso temporal (no genera texto, código ni respuestas en lenguaje natural).
- Inferencia determinista: no hay muestreo estocástico ni modo thinking.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión general, audio ni agénticas.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU.

## Casos de uso

- Baseline en investigación de nowcasting meteorológico: sirve para comparar nuevas arquitecturas espacio-temporales contra un resultado reproducible (MSE 1.4996, RMSE 1.2246) sobre WeatherBench 5.625°.
- Docencia y reproducción de experimentos: el loader `openstl_hub.py` y el `config.json` permiten reconstruir el modelo con OpenSTL v0.3.0 y ejecutar un forward pass en CPU sin GPU, útil en aulas y tutoriales.
- Pruebas de pipelines de predicción por rejilla: integrable en scripts que consumen tensores ERA5 regridados y necesitan un modelo ligero (12,4 M parámetros, ~0,1 GB) para validar el flujo de datos antes de escalar a modelos mayores.
- Estudio de atención espacial en meteorología: al combinar SimVP con Swin, permite analizar mapas de atención sobre regiones concretas del globo en experimentos académicos.
- Generación de visualizaciones comparativas: el GIF incluido y la salida 12 × 2 × 32 × 64 facilitan figuras ground truth vs predicción para publicaciones y blogs técnicos.
- Benchmarking de eficiencia: con 6.89 GFLOPs y 577 FPS reportados, sirve como referencia de coste computacional en comparativas de modelos de predicción espacio-temporal.
- Validación de empaquetado safetensors: el round-trip bit-exacto verificado lo convierte en un ejemplo práctico de migración de checkpoints `.pth` a safetensors para repositorios de investigación.

## Benchmarks y rendimiento

Resultados reportados en la model card, procedentes de la documentación de OpenSTL y no re-evaluados por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 12.42M | 6.89G | 577 | 1.4996 | 0.8145 | 1.2246 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo. Tampoco se ofrecen métricas desglosadas por variable (u frente a v) ni por región geográfica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de tamaño 1 (12,45 M parámetros × 4 bytes ≈ 50 MB de pesos, más activaciones de la rejilla 12 × 2 × 32 × 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el forward pass se ha verificado en CPU, por lo que no requiere GPU dedicada.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y en hardware integrado modesto.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo autorregresivo de lenguaje.
- Latencia y throughput: 577 FPS reportados en la documentación de OpenSTL (no re-medidos); con 6.89 GFLOPs por inferencia, la latencia esperada en GPU moderna es de milisegundos por muestra.
- Dependencias: `timm<=0.6.11`, `huggingface_hub`, `safetensors` y el repositorio OpenSTL en la rama `OpenSTLv0.3.0`.

## Comparativa con modelos similares

| Modelo | Params | Contexto / ventana | MSE (WeatherBench 5.625°) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + Swin (este) | 12,42 M | 12 → 12 pasos | 1.4996 | Apache-2.0 | Hugging Face (espejo) |
| Otros checkpoints OpenSTL WeatherBench | no disponible | 12 → 12 pasos | no disponible | Apache-2.0 | Hugging Face (`dronefreak/OpenSTL-WeatherBench`) |
| SimVP original (sin Swin) | no disponible | 12 → 12 pasos | no disponible | Apache-2.0 | Repo OpenSTL |
| Modelos de predicción meteorológica de mayor escala (p. ej. GraphCast, Pangu-Weather) | cientos de millones a miles de millones | horizontes de días | no comparable (distinta resolución y benchmark) | varía | varía |

La información disponible no incluye resultados numéricos de los modelos alternativos en este mismo benchmark, por lo que la comparación cuantitativa queda limitada al checkpoint de este repositorio. Para una comparativa rigurosa habría que consultar la tabla completa de OpenSTL (`chengtan9907/OpenSTL`) y el repositorio `dronefreak/OpenSTL-WeatherBench`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe evaluarse con benchmarks de NLP.
- Resolución muy baja (5.625°): la rejilla de 32 × 64 celdas no captura fenómenos locales ni estructuras de mesoescala; no es apto para predicción operativa.
- Horizonte fijo de 12 horas: no admite ventanas de contexto variables ni predicciones autoregresivas más allá de los 12 pasos de salida.
- Solo dos variables (u y v del viento a 10 m): no predice temperatura, precipitación, presión ni otras variables meteorológicas.
- Entrenamiento corto (50 épocas) con schedule coseno: puede estar infraajustado respecto a configuraciones más largas del propio OpenSTL.
- Riesgo de alucinación en el sentido de predicciones físicamente inconsistentes fuera del régimen de entrenamiento; no hay validación de conservación de masa ni de coherencia física documentada.
- Sesgos geográficos y temporales heredados de ERA5 y del split de WeatherBench; no se documenta el reparto exacto train/val/test en la información disponible.
- Licencia Apache-2.0 para el código y los pesos, pero los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus que puede restringir usos derivados; hay que revisarla antes de uso comercial.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL, y las métricas no han sido re-evaluadas por el autor del espejo.
- Dependencia de `timm<=0.6.11`, una versión antigua que puede entrar en conflicto con otros proyectos.
- Sin garantías de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_swin_cos_ep50
- Repositorio agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
