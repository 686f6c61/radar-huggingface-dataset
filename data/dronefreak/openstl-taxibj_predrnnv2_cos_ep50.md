# dronefreak/OpenSTL-taxibj_predrnnv2_cos_ep50

## Resumen

OpenSTL-taxibj_predrnnv2_cos_ep50 es un checkpoint de predicción espaciotemporal entrenado con la arquitectura PredRNN.V2 sobre el conjunto de datos TaxiBJ, que modela flujos de multitudes y tráfico en rejillas urbanas de 32x32 píxeles con dos canales (flujo de entrada y salida). Lo publica el usuario dronefreak como espejo no oficial del peso `taxibj_predrnnv2_cos_ep50.pth` del release `taxibj-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023.

El modelo resuelve una tarea concreta de video-prediction: dado un historial de 4 fotogramas de una rejilla de flujo de tráfico, genera los 4 fotogramas siguientes. No es un modelo de lenguaje ni un transformer generativo de texto; es una red recurrente espaciotemporal con 23,67 millones de parámetros y 42,63 GFLOPs por inferencia, pensada para evaluar y comparar métodos de forecasting espacio-temporal dentro del benchmark OpenSTL.

Su relevancia es fundamentalmente académica y de referencia: sirve como línea base reproducible para investigación en predicción de series espaciotemporales (tráfico, meteorología, vídeo sintético) y como ejemplo de empaquetado en safetensors de pesos originalmente distribuidos en formato PyTorch. La licencia Apache-2.0 facilita su reutilización, aunque los términos del dataset TaxiBJ pueden imponer restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (red recurrente espaciotemporal con memoria dual, reimplementada en OpenSTL) |
| Parametros totales | 23.674.880 (23,67 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada y 4 de salida |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`taxibj_predrnnv2_cos_ep50.pth`) |

## Arquitectura y entrenamiento

PredRNN.V2 es una red recurrente espaciotemporal que combina convoluciones 2D para extraer representaciones espaciales con celdas recurrentes que propagan estado a lo largo del eje temporal. Su innovación principal frente a PredRNN original es la memoria espaciotemporal dual (una memoria vertical entre capas y una memoria horizontal entre pasos temporales), lo que permite modelar dependencias de largo plazo en secuencias de mapas. En esta implementación de OpenSTL, la entrada tiene forma `4 x 2 x 32 x 32` (4 pasos temporales, 2 canales, rejilla 32x32) y la salida `4 x 2 x 32 x 32`.

El checkpoint se entrenó durante 50 épocas con un schedule de learning rate coseno sobre el dataset TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), que registra flujos de entrada y salida de pasajeros de taxi en Pekín en rejillas urbanas. El autor del espejo indica que los pesos son bit-idénticos al `.pth` original y que la conversión a safetensors se verificó con una carga estricta y un forward en CPU usando OpenSTL v0.3.0. No se documentan detalles adicionales sobre composición exacta del dataset, aumentos de datos ni técnicas de regularización más allá del schedule coseno.

## Capacidades

- Predicción espaciotemporal de rejillas 2D: dado un historial de 4 fotogramas de flujo, genera los 4 siguientes.
- Forecasting de flujos de tráfico y multitudes en rejillas urbanas de 32x32 con 2 canales.
- Modelado de dependencias temporales medias (ventana de 4 pasos) mediante memoria recurrente dual.
- Inferencia determinista por lotes; no soporta condicionamiento por texto ni prompts.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión general, audio ni modo thinking.
- Capacidad de evaluación reproducible dentro del benchmark OpenSTL (métricas MSE, MAE, SSIM, PSNR).

## Casos de uso

- Predicción de flujo de tráfico urbano a corto plazo: el modelo toma 4 fotogramas históricos de una rejilla 32x32 y predice los 4 siguientes, útil para simulaciones de movilidad y planificación de capacidad en redes de taxi o transporte público.
- Línea base en investigación de series espaciotemporales: sirve como referencia reproducible (MSE 0,3834, MAE 15,55) para comparar nuevos métodos de forecasting dentro del benchmark OpenSTL.
- Evaluación de técnicas de compresión y empaquetado de pesos: al estar disponible en safetensors y `.pth` bit-idénticos, permite validar pipelines de conversión y carga estricta en producción.
- Predicción de ocupación en rejillas de sensores: cualquier fenómeno que se pueda rasterizar en 32x32 con dos canales (por ejemplo, entradas y salidas de un recinto) puede modelarse con este checkpoint tras un reentrenamiento.
- Docencia y reproducción de experimentos: el script `openstl_hub.py` y el `config.json` con hiperparámetros registrados facilitan replicar el forward y estudiar la arquitectura PredRNN.V2 sin partir del repositorio original.
- Integración en pipelines de simulación urbana: el modelo puede incorporarse como módulo de predicción a corto plazo en simuladores de tráfico que operen con rejillas de baja resolución y ventanas de 4 pasos.
- Benchmarking de hardware para modelos recurrentes convolucionales: con 42,63 GFLOPs y 378 FPS reportados, es útil para medir throughput en GPUs consumer y comparar con otros métodos de OpenSTL.

## Benchmarks y rendimiento

Resultados reportados en la documentación de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epoch | 23,67 M | 42,63 G | 378 | 0,3834 | 15,55 | 0,9826 | 39,49 |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,67 M de parámetros en FP32 el peso ocupa aproximadamente 95 MB, y un lote pequeño cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia puntual (el autor verificó un forward en CPU).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, carga vía `openstl_hub.py` y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 378 FPS reportados en la documentación de OpenSTL; la latencia concreta depende del hardware y del tamaño de lote, y no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | MSE (TaxiBJ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN.V2 (este) | 23,67 M | 4 → 4 fotogramas, 2x32x32 | 0,3834 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros métodos OpenSTL (p. ej. SimVP, ConvLSTM) | no disponible en esta ficha | 4 → 4 fotogramas | no disponible en esta ficha | Apache-2.0 (OpenSTL) | Repositorio OpenSTL |
| PredRNN.V2 original (paper) | no disponible en esta ficha | variable | no disponible en esta ficha | según autores originales | Publicación académica |

No se dispone en la información proporcionada de cifras comparativas de otros métodos sobre TaxiBJ para esta ficha.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice rejillas 2x32x32 con ventana fija 4 → 4; no es un modelo de propósito general ni un LLM.
- Entrenado exclusivamente con TaxiBJ; el rendimiento fuera de ese dominio (otras ciudades, otras resoluciones, otros canales) no está garantizado y requeriría reentrenamiento.
- Riesgo de deriva y acumulación de error en predicciones multi-paso: al ser un modelo recurrente, los errores pueden amplificarse si se encadenan predicciones más allá de los 4 pasos nativos.
- Sesgos inherentes al dataset TaxiBJ: los patrones aprendidos reflejan la movilidad de taxis en Pekín en el periodo cubierto, y pueden no generalizar a otros contextos socioeconómicos o geográficos.
- Licencia Apache-2.0 para los pesos, pero los términos del dataset TaxiBJ pueden restringir algunos usos; el autor advierte explícitamente de ello.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL, y las métricas no han sido re-evaluadas por el publicador del espejo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación comunitaria.
- No se documentan cuantizaciones ni optimizaciones para despliegue en entornos de bajos recursos más allá del forward estándar en PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_predrnnv2_cos_ep50
- Repositorio benchmark OpenSTL-TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017): no se proporciona URL directa en la información disponible.
