# dronefreak/OpenSTL-weather_tcc_simvp_incepu_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_incepu_cos_ep50 es un checkpoint de predicción espacio-temporal entrenado con la arquitectura SimVP (Simplified Video Prediction) y el codificador IncepU, dentro del benchmark OpenSTL desarrollado por el CAIRI AI Lab de la Universidad de Westlake. El modelo resuelve una tarea concreta de predicción meteorológica: pronosticar las siguientes 12 horas de cobertura nubosa total (total cloud cover, tcc) a partir de las 12 horas previas, sobre la malla de 5.625 grados de WeatherBench.

Se trata de un modelo de visión por computador aplicado a reanálisis ERA5, no de un modelo de lenguaje. Con 14,67 millones de parámetros, procesa tensores de entrada de forma 12 x 1 x 32 x 64 (12 pasos temporales, un canal, malla 32x64) y produce una salida de la misma forma. Su relevancia es la de un artefacto de referencia reproducible: es un espejo no oficial del peso original publicado en el release `weather-5-625-weights` del repositorio OpenSTL, con una copia en safetensors verificada bit a bit.

Este repositorio no añade capacidades nuevas al modelo original; su valor está en el empaquetado (safetensors, config.json, loader `openstl_hub.py`) que facilita la carga estricta con OpenSTL v0.3.0 sin depender del formato .pth original. Es útil para investigadores que quieran reproducir resultados de predicción espacio-temporal o comparar métodos sobre WeatherBench sin gestionar manualmente los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con codificador IncepU (red convolucional espacio-temporal) |
| Parametros totales | 14.666.017 (14,67 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (pesos); datos ERA5 sujetos a licencia de Copernicus |
| Formato de pesos | safetensors y .pth (PyTorch) |
| FLOPs | 8,03 G |
| FPS | 160 |
| Resolucion de entrada | 12 x 1 x 32 x 64 |
| Resolucion de salida | 12 x 1 x 32 x 64 |
| Entrenamiento | 50 epocas, schedule coseno |
| Benchmark | WeatherBench 5.625 grados, total cloud cover, 12 a 12 horas |

## Arquitectura y entrenamiento

SimVP es una arquitectura de predicción de vídeo simplificada que sustituye los mecanismos recurrentes o de atención complejos por un codificador convolucional, un traductor espacio-temporal y un decodificador. En esta variante el codificador es IncepU, un bloque con convoluciones paralelas de distintos tamaños de kernel inspirado en Inception, que captura patrones atmosféricos a varias escalas espaciales. El modelo opera sobre una rejilla regular de 32 x 64 celdas que cubre el globo a 5.625 grados de resolución.

El entrenamiento se realizó sobre WeatherBench (Rasp et al., JAMES 2020), un conjunto de reanálisis ERA5 remuestreado del Servicio de Cambio Climático de Copernicus. La tarea es autoregresiva por ventanas: se dan 12 fotogramas horarios de cobertura nubosa y se predicen los 12 siguientes. El checkpoint corresponde a 50 épocas con schedule coseno del learning rate. No se documentan en la información disponible detalles sobre función de pérdida específica, aumentos de datos ni composición exacta del split de entrenamiento/validación más allá de lo indicado.

La innovación técnica relevante no está en el modelo en sí, sino en el empaquetado: el repositorio reconstruye la configuración de entrenamiento a partir del log original y ofrece una carga estricta (`strict load`) verificada con OpenSTL v0.3.0, además de un round-trip safetensors bit-exacto respecto al .pth. Esto reduce el riesgo de desalineación de pesos al integrar el modelo en pipelines de investigación.

## Capacidades

- Predicción espacio-temporal de cobertura nubosa total a 5.625 grados de resolución, con horizonte de 12 horas.
- Pronóstico determinista sobre rejilla regular 32 x 64 a partir de 12 fotogramas de entrada.
- Modelado de dinámica atmosférica a múltiples escalas espaciales gracias a los kernels paralelos de IncepU.
- Inferencia por lotes sobre tensores PyTorch, compatible con GPU y CPU.
- Integración con el ecosistema OpenSTL v0.3.0 mediante el loader `openstl_hub.py`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües, de visión general, audio ni modo de razonamiento (thinking mode).
- No genera texto: su salida es un tensor de predicciones meteorológicas.

## Casos de uso

- Investigación en predicción meteorológica a corto plazo: usar el modelo como baseline SimVP+IncepU para comparar nuevos métodos de predicción espacio-temporal sobre WeatherBench a 5.625 grados, aprovechando que las métricas de referencia (MSE 0,04765) están publicadas.
- Reproducción de experimentos de OpenSTL: cargar el checkpoint con `openstl_hub.py` y verificar resultados frente a la tabla oficial sin depender del .pth original, útil para auditorías de reproducibilidad.
- Docencia y formación: ilustrar cómo funciona una arquitectura convolucional de predicción de vídeo aplicada a datos climáticos, con un modelo pequeño (14,67 M de parámetros) que cabe en cualquier GPU consumer.
- Benchmarking de eficiencia: comparar latencia y throughput (160 FPS, 8,03 G FLOPs) frente a otros métodos de OpenSTL en la misma tarea y resolución.
- Prototipado de pipelines de asimilación de datos: integrar las predicciones de cobertura nubosa como entrada auxiliar en sistemas mayores de nowcasting, siempre con validación adicional.
- Generación de visualizaciones comparativas: producir GIFs de ground truth vs predicción (como el incluido en el repo) para comunicar resultados de investigación o material divulgativo.
- Pruebas de despliegue en CPU: al ser un modelo pequeño, sirve para validar flujos de inferencia en entornos sin GPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos en este repo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 14,67 M | 8,03 G | 160 | 0,04765 | 0,15029 | 0,21829 |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta misma ficha (MMLU, HumanEval, GSM8K no aplican; son benchmarks de lenguaje). Para comparaciones con otros métodos de OpenSTL, consultar el paper arXiv:2306.11249.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (14,67 M de parámetros, ~59 MB de pesos, más activaciones de un tensor 1 x 12 x 1 x 32 x 64).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU consumer (GTX 1050, RTX 2060, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 160 FPS según la documentación de OpenSTL (medido en el hardware de referencia del benchmark, no especificado en la información disponible).
- Dependencias: `timm<=0.6.11`, `huggingface_hub`, `safetensors`, rama OpenSTLv0.3.0 del repositorio.

## Comparativa con modelos similares

La información disponible no incluye una comparativa directa con otros checkpoints sobre la misma tarea. Se indican alternativas de la misma familia OpenSTL/WeatherBench de forma cualitativa:

| Modelo | Parametros | Contexto/ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + IncepU (este) | 14,67 M | 12 -> 12 h | tcc 5.625 grados | Apache-2.0 | Hugging Face (espejo) |
| Otros métodos OpenSTL (ConvLSTM, PredRNN, etc.) | no disponible en esta ficha | 12 -> 12 h | tcc 5.625 grados | Apache-2.0 | release `weather-5-625-weights` |
| SimVP + IncepU en otras variables (temperatura, viento) | 14,67 M aprox. | 12 -> 12 h | otras variables WeatherBench | Apache-2.0 | release `weather-5-625-weights` |

Para una comparativa cuantitativa rigurosa, consultar las tablas del paper OpenSTL (arXiv:2306.11249) y el repositorio `OpenSTL-WeatherBench`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no tiene capacidades de razonamiento, código ni matemáticas.
- Dominio muy restringido: solo predice cobertura nubosa total a 5.625 grados y horizonte de 12 horas; no es un modelo meteorológico general.
- Resolución gruesa: la malla 32 x 64 a 5.625 grados no captura fenómenos locales; las predicciones son de escala planetaria.
- Horizonte limitado: 12 horas de salida; no se documenta estabilidad en predicciones autoregresivas más largas.
- Riesgo de deriva y acumulación de error en predicciones encadenadas; el modelo es determinista y no produce incertidumbre.
- Sesgos heredados de ERA5 y de WeatherBench: la distribución de entrenamiento condiciona el comportamiento en regímenes poco representados.
- Licencia de datos: aunque los pesos son Apache-2.0, ERA5 está sujeto a la licencia de Copernicus, que puede restringir ciertos usos comerciales de datos derivados.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas en este repositorio.
- Sin garantías de producción: no se documentan pruebas de robustez, calibración ni validación fuera del split de WeatherBench.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones posteriores pueden romper la carga estricta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_incepu_cos_ep50
- Repositorio agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): referencia citada en la model card, sin URL directa en la información disponible
- ERA5 / Copernicus Climate Change Service: referencia citada en la model card, sin URL directa en la información disponible
