# dronefreak/OpenSTL-weather_tcc_mim_cos_ep50

## Resumen

OpenSTL-weather_tcc_mim_cos_ep50 es un checkpoint de predicción espacio-temporal entrenado con el método MIM (Memory In Memory) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en NeurIPS 2023 Datasets and Benchmarks Track. El modelo resuelve una tarea concreta: pronosticar las próximas 12 horas de cobertura nubosa total (total cloud cover, variable `tcc`) a partir de las 12 horas previas, sobre rejilla de baja resolución de WeatherBench a 5.625 grados (32 x 64 celdas).

No es un modelo de lenguaje ni un transformer generativo: es una red convolucional recurrente espacio-temporal de 37,75 millones de parámetros que opera sobre tensores de forma 12 x 1 x 32 x 64 (12 pasos temporales, un canal, 32 filas, 64 columnas). Su relevancia es la de un artefacto de referencia reproducible para investigación en nowcasting meteorológico y para comparar métodos de predicción espacio-temporal bajo una misma métrica (MSE, MAE, RMSE).

Este repositorio es un espejo no oficial del checkpoint original `weather_tcc_mim_cos_ep50.pth` del release `weather-5-625-weights` de OpenSTL, convertido a safetensors de forma bit a bit idéntica. El autor del espejo no está afiliado a OpenSTL, y las métricas publicadas proceden de la documentación de OpenSTL, no han sido re-medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), red convolucional recurrente espacio-temporal (implementación de OpenSTL) |
| Parametros totales | 37.748.736 (37,75 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 12 pasos temporales (12 horas) y horizonte de salida de 12 pasos (12 horas) |
| Tipos de cuantizacion | no disponible; pesos en fp32 (PyTorch/safetensors) |
| Idiomas soportados | no aplica (modelo numérico de predicción meteorológica, sin capacidad lingüística) |
| Licencia | Apache-2.0 (checkpoint y código OpenSTL); los datos ERA5/WeatherBench tienen sus propias condiciones |
| Formato de pesos | safetensors (`model.safetensors`), PyTorch `.pth` (`weather_tcc_mim_cos_ep50.pth`), `config.json` y script de carga `openstl_hub.py` |
| Entrada / salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 (valores en [0, 1]) |
| FLOPs | 109 G |
| FPS | 126 |
| Entrenamiento | 50 épocas, schedule coseno |
| Tamaño del repo | 0,3 GB |

## Arquitectura y entrenamiento

MIM (Memory In Memory) es una arquitectura de predicción espacio-temporal que combina módulos convolucionales con mecanismos de memoria recurrente para modelar dependencias de corto y largo plazo en secuencias de mapas. OpenSTL la reimplementa como uno de los métodos incluidos en su benchmark, con una única entrada de un canal (cobertura nubosa total) sobre rejilla de 32 x 64 celdas. La ventana de entrada de 12 pasos se procesa para predecir los 12 pasos siguientes, sin mecanismos de atención ni componentes de lenguaje.

El entrenamiento se realizó durante 50 épocas con schedule de learning rate coseno sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalizado y remuestreado a 5.625 grados, distribuido por el Copernicus Climate Change Service. No se documentan en la información disponible detalles sobre composición exacta del dataset, aumento de datos ni fases de RLHF/DPO (no aplicables a este tipo de modelo). El checkpoint del espejo es bit a bit idéntico al `.pth` original y se ha verificado con carga estricta y forward en CPU usando OpenSTL v0.3.0.

## Capacidades

- Predicción espacio-temporal determinista de cobertura nubosa total a 12 horas vista, sobre rejilla 32 x 64.
- Generación de secuencias de 12 mapas consecutivos (salida 12 x 1 x 32 x 64) a partir de 12 mapas observados.
- Modelado de dependencias temporales de corto y medio plazo mediante módulos de memoria recurrentes.
- Inferencia rápida: 126 FPS y 109 GFLOPs por muestra según la documentación de OpenSTL.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No soporta visión genérica, audio ni modo thinking; su única modalidad es la predicción numérica de campos en rejilla.
- Carga reproducible mediante `openstl_hub.load_openstl`, que reconstruye la configuración desde el log de entrenamiento.

## Casos de uso

- Investigación en nowcasting meteorológico: usar el modelo como línea base reproducible para comparar nuevos métodos de predicción espacio-temporal sobre la misma rejilla y métricas (MSE, MAE, RMSE).
- Evaluación de benchmarks espacio-temporales: integrarlo en pipelines de OpenSTL para reproducir la tabla de resultados del método MIM en la variable `tcc` a 5.625 grados.
- Docencia y divulgación: ilustrar cómo una red convolucional recurrente con memoria predice campos geofísicos, con el GIF de comparación verdad vs predicción incluido en el repo.
- Prototipado de sistemas de predicción por conjuntos: usar el checkpoint como miembro determinista de un ensemble junto a otros métodos de OpenSTL (SimVP, PredRNN, etc.) para estudiar dispersión y errores.
- Validación de infraestructura de despliegue: al ser pequeño (37,75 M de parámetros), sirve para probar pipelines de inferencia en CPU o GPU consumer antes de escalar a modelos mayores.
- Análisis de sensibilidad de resolución: emplear la variante 5.625 grados para estudiar el impacto de la baja resolución frente a las variantes 2.8125 y 1.40625 grados de WeatherBench incluidas en OpenSTL.
- Reproducibilidad y auditoría de artefactos: el repo incluye SHA-256 de cada fichero y verificación de round-trip safetensors, útil para auditar releases de modelos científicos.

## Benchmarks y rendimiento

Resultados publicados en la documentación de OpenSTL para el checkpoint `weather_tcc_mim_cos_ep50` (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 37,75 M | 109 G | 126 | 0,05729 | 0,15293 | 0,23936 |

No se han publicado en la información disponible resultados comparativos con otros métodos (SimVP, PredRNN, ConvLSTM, etc.) para esta misma variable y resolución.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en fp32 para un lote de tamaño 1 (37,75 M de parámetros ≈ 151 MB de pesos, más activaciones de 12 x 1 x 32 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU consumer y también ejecuta en CPU (verificado en el repo con forward en CPU).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (`timm<=0.6.11`), script `openstl_hub.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 126 FPS según la documentación de OpenSTL; la latencia por muestra depende del hardware y no se detalla.

## Comparativa con modelos similares

| Modelo | Params | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MIM (este) | 37,75 M | 12 → 12 pasos, 32 x 64 | Predicción `tcc` 5.625° | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros métodos OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) | variable | misma ventana y rejilla | misma tarea | Apache-2.0 | repo OpenSTL-WeatherBench |
| Variantes de mayor resolución de WeatherBench (2.8125°, 1.40625°) | variable | misma ventana, mayor rejilla | misma tarea | Apache-2.0 | releases de OpenSTL |

No se dispone en la información proporcionada de cifras comparativas de rendimiento entre estos métodos para la variable `tcc` a 5.625 grados.

## Limitaciones y advertencias

- Modelo determinista: no genera incertidumbre ni distribuciones predictivas; para ensembles hay que combinar varias semillas o métodos.
- Resolución muy baja (5.625°, 32 x 64 celdas): no apto para predicción operativa a escala regional o local.
- Una sola variable (`tcc`) y un solo canal: no predice temperatura, viento, precipitación ni otras variables de ERA5.
- Horizonte fijo de 12 horas: no admite ventanas arbitrarias sin reentrenamiento o adaptación.
- Métricas no re-medidas por el autor del espejo; proceden de la documentación de OpenSTL y pueden no reproducirse exactamente en otro hardware o versión de librerías.
- Espejo no oficial: no afiliado ni respaldado por los autores de OpenSTL; cambios o retirada a petición de los autores.
- Licencia Apache-2.0 para el checkpoint, pero los datos ERA5/WeatherBench tienen condiciones propias (Copernicus) que pueden restringir usos derivados.
- Sin capacidades de lenguaje, tool calling ni agentes; no debe evaluarse con benchmarks de LLM.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de predicciones físicamente inconsistentes fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_mim_cos_ep50
- Repo benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
