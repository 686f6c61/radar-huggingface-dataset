# dronefreak/OpenSTL-weather_t2m_mau_cos_ep50

## Resumen

OpenSTL-weather_t2m_mau_cos_ep50 es un checkpoint de predicción espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench. Concretamente, el modelo resuelve una tarea de pronóstico meteorológico a corto plazo: dado un tensor de entrada de 12 fotogramas de 2 m de temperatura (a resolución de 5.625°), predice los 12 fotogramas siguientes, es decir, una ventana de 12 a 12 horas. El método empleado es MAU (Memory in the Autoencoder, reimplementado por OpenSTL), un modelo con 5,46 millones de parámetros y 39,6 GFLOPs por inferencia.

El interés de este repositorio es doble. Por un lado, es un espejo no oficial del checkpoint `weather_t2m_mau_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio GitHub de OpenSTL, con una copia bit a bit idéntica convertida a safetensors y un cargador (`openstl_hub.py`) que reconstruye la configuración a partir del log de entrenamiento. Por otro, sirve como ejemplo de modelo científico de pequeño tamaño y licencia permisiva (Apache-2.0) listo para integrarse en pipelines de evaluación de predicción espacio-temporal.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multilingüe. Es un modelo de visión por vídeo aplicado a reanálisis ERA5, y su relevancia actual reside en la reproducibilidad de benchmarks meteorológicos y en la disponibilidad de pesos en formato safetensors para entornos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Memory in the Autoencoder), reimplementación de OpenSTL para predicción espacio-temporal |
| Parametros totales | 5.458.308 (5,46 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de 12 fotogramas de entrada y 12 de salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y PyTorch (weather_t2m_mau_cos_ep50.pth) |

## Arquitectura y entrenamiento

MAU es un modelo de predicción espacio-temporal que combina un autoencoder convolucional con un mecanismo de memoria recurrente para capturar dependencias temporales en secuencias de mapas. OpenSTL lo incluye como una de sus líneas base reimplementadas, y este checkpoint corresponde a la variante entrenada con programación de tasa de aprendizaje coseno durante 50 épocas. La entrada y la salida tienen forma `12 x 1 x 32 x 64` (12 pasos temporales, 1 canal, 32 filas, 64 columnas), lo que corresponde a la malla de 5.625° de WeatherBench para la variable de temperatura a 2 m.

Los datos de entrenamiento proceden de WeatherBench (Rasp et al., JAMES 2020), un conjunto de reanálisis ERA5 del Copernicus Climate Change Service regrillado a resoluciones estándar. El modelo consume 39,6 GFLOPs por inferencia y alcanza 237 FPS según la documentación de OpenSTL, aunque estas cifras no han sido re-medidas en este repositorio. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo científico de predicción y no de generación.

## Capacidades

- Predicción de temperatura a 2 m a partir de 12 fotogramas de entrada, generando 12 fotogramas futuros (ventana de 12 a 12 horas).
- Predicción espacio-temporal sobre mallas regulares de 32 x 64 celdas, con un único canal.
- Inferencia en CPU y GPU mediante el cargador `openstl_hub.py` y el framework OpenSTL v0.3.0.
- Carga estricta de pesos verificada bit a bit contra el `.pth` original.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la predicción de vídeo científico.

## Casos de uso

- Evaluación de líneas base en investigación de predicción meteorológica: el checkpoint permite reproducir la métrica MSE 1.251, MAE 0.7036 y RMSE 1.119 reportada por OpenSTL para la configuración de 50 épocas, sirviendo como referencia contra la que comparar modelos nuevos.
- Prototipado de pipelines de nowcasting a corto plazo: con 5,46 M de parámetros y 39,6 GFLOPs, el modelo se ejecuta en CPU y permite iterar rápidamente en la construcción de sistemas de pronóstico a 12 horas sobre mallas de baja resolución.
- Docencia y formación en predicción espacio-temporal: al ser un modelo pequeño con licencia Apache-2.0 y pesos en safetensors, es adecuado para ejercicios prácticos sobre autoencoders con memoria y evaluación con métricas estándar.
- Integración en suites de benchmarking: el repositorio `OpenSTL-WeatherBench` agrupa varios checkpoints, lo que facilita la comparación sistemática entre métodos (MAU, SimVP, PredRNN, etc.) bajo la misma configuración de datos.
- Validación de conversión de formatos: el par `.pth`/`safetensors` con verificación bit a bit sirve como caso de prueba para herramientas de conversión y carga estricta en producción.
- Experimentos de ajuste fino sobre ERA5: al partir de un checkpoint preentrenado y de un cargador reproducible, se puede reentrenar o adaptar a otras variables o resoluciones con un coste computacional bajo.
- Generación de visualizaciones comparativas ground truth vs predicción: el GIF incluido y la API de `_predict` permiten producir animaciones de validación cualitativa para informes técnicos.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 5.46M | 39.6G | 237 | 1.251 | 0.7036 | 1.119 |

Datos tomados de la documentación de OpenSTL y no re-medidos en este repositorio. No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en precisión completa, dado su tamaño de 5,46 M de parámetros; el tensor de entrada `1 x 12 x 1 x 32 x 64` en float32 ocupa aproximadamente 98 KB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM; también se ejecuta en CPU sin problemas.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (`timm<=0.6.11`), carga vía `openstl_hub.py` y `huggingface_hub`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: 237 FPS según la documentación de OpenSTL, no re-medidos; en CPU la latencia será notablemente mayor y depende del hardware.

## Comparativa con modelos similares

| Modelo | Params | Contexto/ventana | MSE (WeatherBench 5.625°) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MAU (este) | 5,46 M | 12 → 12 pasos | 1.251 | Apache-2.0 | Hugging Face (espejo) + GitHub OpenSTL |
| Otras líneas base de OpenSTL (SimVP, PredRNN, etc.) | no disponible en la información proporcionada | 12 → 12 pasos | no disponible en la información proporcionada | Apache-2.0 (OpenSTL) | GitHub OpenSTL |
| Modelos de predicción meteorológica de gran escala (GraphCast, Pangu-Weather, etc.) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de cifras comparativas de otros métodos sobre la misma configuración, por lo que la comparativa cuantitativa queda limitada a la línea base de OpenSTL.

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse mediante discussion en el repositorio.
- Las métricas reportadas proceden de la documentación de OpenSTL y no han sido re-evaluadas en este repositorio; la conversión a safetensors se verificó bit a bit, pero el rendimiento no se re-midió.
- Resolución fija de 5.625° y una sola variable (temperatura a 2 m); no es directamente extrapolable a otras resoluciones o variables sin reentrenamiento.
- Ventana fija de 12 a 12 horas: no admite contextos variables ni horizontes más largos sin cambios en la arquitectura.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos aunque el código y los pesos sean Apache-2.0.
- MAU es una reimplementación de OpenSTL de un método de otro grupo; debe citarse también el paper original de MAU además del paper de OpenSTL.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, razonamiento, código ni tareas de agentes.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones poco realistas fuera del dominio de entrenamiento (climas extremos, regiones no representadas).
- No se documentan sesgos específicos ni evaluaciones de robustez en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_mau_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repositorio de benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
