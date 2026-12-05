# dronefreak/OpenSTL-weather_tcc_simvp_gsta_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_gsta_cos_ep50 es un checkpoint de predicción espacio-temporal entrenado sobre WeatherBench para la variable de cobertura nubosa total (total cloud cover, tcc) a resolución de 5.625°. No es un modelo de lenguaje: es un modelo de video-predicción que, dadas 12 observaciones horarias consecutivas, genera las 12 horas siguientes en una rejilla de 32 x 64 celdas. El checkpoint forma parte del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en NeurIPS 2023 (Datasets and Benchmarks Track).

La arquitectura combina SimVP (un codificador-decodificador convolucional con un traductor intermedio) con gSTA (gated Spatio-Temporal Attention), una variante de atención espacio-temporal que mejora la captura de dependencias de largo alcance frente a SimVP puro. El modelo tiene 12,77 millones de parámetros, consume 7,01 GFLOPs por muestra y alcanza 504 FPS en la configuración reportada por los autores.

Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak, que convierte el peso original `.pth` a safetensors de forma bit-exacta y añade un cargador (`openstl_hub.py`) y un `config.json` con los hiperparámetros registrados. Es relevante para quien quiera reproducir o integrar el baseline de OpenSTL para tcc sin depender del formato PyTorch serializado original, aunque el modelo en sí no es un modelo generativo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SimVP + gSTA (CNN encoder-decoder con atención espacio-temporal con compuertas) |
| Parámetros totales | 12.767.009 (12,76 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 12 fotogramas de entrada (12 h); salida de 12 fotogramas (12 h) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo numérico espacio-temporal) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y `.pth` original |
| Resolución de rejilla | 32 x 64 (5.625°) |
| Canales | 1 (total cloud cover) |
| FLOPs | 7,01 GFLOPs |
| FPS | 504 |
| Entrenamiento | 50 épocas, schedule cosine |

## Arquitectura y entrenamiento

SimVP es una arquitectura puramente convolucional para predicción de video: un encoder que comprime la secuencia de entrada, un traductor que modela la dinámica temporal y un decoder que reconstruye los fotogramas futuros. La variante gSTA incorpora módulos de atención espacio-temporal con compuertas (gated Spatio-Temporal Attention) en el traductor, lo que permite modelar dependencias entre posiciones distantes de la rejilla sin el coste cuadrático de una atención global completa.

El entrenamiento se realizó sobre WeatherBench (Rasp et al., JAMES 2020), que consiste en reanálisis ERA5 del Copernicus Climate Change Service remuestreado a 5.625°. La tarea concreta es predecir 12 horas futuras de cobertura nubosa total a partir de 12 horas pasadas, con entrada y salida de forma 12 x 1 x 32 x 64. El schedule de aprendizaje es cosine y el entrenamiento se detuvo a las 50 épocas. No se reporta en la información disponible el número exacto de tokens ni la composición detallada del dataset más allá de la fuente ERA5.

## Capacidades

- Predicción espacio-temporal determinista de cobertura nubosa total a 12 horas vista.
- Entrada: tensor de forma (batch, 12, 1, 32, 64) con valores normalizados en [0, 1].
- Salida: tensor de forma (batch, 12, 1, 32, 64) con la predicción de las 12 horas siguientes.
- Inferencia en CPU y GPU mediante PyTorch; el repo incluye un cargador que reconstruye la configuración desde el log de entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es multilingüe ni procesa texto.
- No tiene modo thinking, visión general ni audio: es un modelo numérico específico de una variable climática.

## Casos de uso

- Baseline de investigación en predicción meteorológica a corto plazo: sirve como referencia cuantitativa (MSE 0,04657) para comparar nuevos métodos de nowcasting de nubosidad sobre WeatherBench 5.625°.
- Reproducción de experimentos de OpenSTL: al ser un espejo bit-exacto con cargador incluido, permite validar pipelines de evaluación sin depender del `.pth` original.
- Evaluación de arquitecturas espacio-temporales: útil para estudiar el efecto de gSTA frente a SimVP puro en una variable concreta y una resolución baja.
- Prototipado de pipelines de inferencia climática: con 12,76 M de parámetros y 504 FPS, se puede desplegar en una sola GPU consumer para pruebas de integración.
- Generación de visualizaciones y GIFs comparativos (ground truth vs predicción) para divulgación o docencia en meteorología computacional.
- Estudio de transferencia y fine-tuning: punto de partida para adaptar el modelo a otras variables ERA5 o a resoluciones superiores, dado su bajo coste computacional.
- Validación de herramientas de conversión de pesos (`.pth` a safetensors) y de carga estricta en OpenSTL v0.3.0.

## Benchmarks y rendimiento

Resultados reportados por los autores en la documentación de OpenSTL (no re-evaluados en este espejo):

| Configuración | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 épocas | 12,76 M | 7,01 G | 504 | 0,04657 | 0,14688 | 0,21580 |

No se han publicado en la información disponible resultados comparativos con otros métodos sobre esta misma variable y resolución.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un batch pequeño; el modelo tiene 12,76 M de parámetros (unos 51 MB en fp32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe holgadamente en GPU consumer y también ejecuta en CPU (el autor verificó un forward pass en CPU).
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Throughput: 504 FPS según la documentación de OpenSTL; la latencia depende del hardware y del tamaño de batch.
- Dependencias: OpenSTL v0.3.0, `timm<=0.6.11`, `huggingface_hub` y `safetensors`.

## Comparativa con modelos similares

| Modelo | Params | Contexto (frames) | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+gSTA (este) | 12,76 M | 12 → 12 | 32 x 64 | Apache-2.0 | HF (espejo) + release OpenSTL |
| SimVP (sin gSTA) | no disponible en esta ficha | 12 → 12 | 32 x 64 | Apache-2.0 | OpenSTL |
| Otros métodos OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible | 12 → 12 | 32 x 64 | Apache-2.0 | OpenSTL |

No se dispone en la información proporcionada de métricas comparativas entre estas variantes para la variable tcc a 5.625°, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo específico de una única variable (cobertura nubosa total) y una única resolución (5.625°); no generaliza a otras variables ni rejillas sin reentrenamiento.
- Predicción determinista: no produce incertidumbre ni ensembles.
- Horizonte fijo de 12 horas; no está diseñado para predicciones más largas.
- Los datos de entrenamiento derivan de ERA5 (Copernicus Climate Change Service), cuya licencia puede imponer restricciones adicionales al uso comercial de los pesos o de las predicciones derivadas.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas en este repositorio.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe error de predicción acumulado (RMSE 0,21580) que debe tenerse en cuenta en cualquier uso operativo.
- No debe confundirse con un modelo de lenguaje: no procesa texto, no soporta instrucciones ni diálogo.
- Para producción meteorológica real se requiere validación adicional contra observaciones y comparación con modelos operativos (IFS, GraphCast, etc.), no incluida aquí.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_gsta_cos_ep50
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): referencia citada en la model card, sin URL directa en la información disponible.
