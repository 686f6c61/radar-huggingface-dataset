# dronefreak/OpenSTL-taxibj_e3dlstm_cos_ep50

## Resumen

OpenSTL-taxibj_e3dlstm_cos_ep50 es un checkpoint de predicción espacio-temporal entrenado sobre el conjunto de datos TaxiBJ de flujos de multitudes de taxis. Lo publica el usuario dronefreak como espejo no oficial del peso `taxibj_e3dlstm_cos_ep50.pth` de la release `taxibj-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de visión por vídeo para forecasting de mapas de calor bidimensionales.

El modelo implementa la arquitectura E3D-LSTM (Eidetic 3D LSTM), una variante recurrente con convoluciones 3D que incorpora memoria eidética para retener información a largo plazo en secuencias de vídeo. Toma 4 fotogramas de entrada de forma 2 x 32 x 32 (dos canales, flujo de entrada y de salida) y predice los 4 fotogramas siguientes. Cuenta con 50,99 millones de parámetros y 98,19 GFLOPs por inferencia.

Su relevancia es acotada: se trata de un peso de benchmark para reproducir resultados del paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), no de un modelo listo para producción general. Resulta útil para investigadores que comparan métodos de predicción espacio-temporal sobre tráfico urbano y para quien quiera validar pipelines de inferencia con OpenSTL v0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E3D-LSTM (Eidetic 3D LSTM), red recurrente con convoluciones 3D y memoria eidética |
| Parametros totales | 50.987.008 (50,99 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencia fija de 4 fotogramas de entrada y 4 de salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precisión original) |
| Idiomas soportados | no aplica (modelo de visión, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| Entrada / salida | 4 x 2 x 32 x 32 → 4 x 2 x 32 x 32 |
| FLOPs | 98,19 G |
| FPS | 60 |
| Entrenamiento | 50 épocas, schedule OneCycle |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

E3D-LSTM combina capas convolucionales 3D con celdas recurrentes dotadas de memoria eidética, un mecanismo que permite a la red conservar representaciones de estados pasados durante horizontes largos y así modelar dependencias temporales en secuencias de vídeo. En este checkpoint la entrada son 4 fotogramas de 2 canales y 32 x 32 píxeles, y la salida es la misma forma desplazada 4 pasos en el tiempo. El modelo se entrena con 50 épocas y un schedule OneCycle, según los hiperparámetros registrados en el log original.

Los datos de entrenamiento provienen de TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), un conjunto de mapas de flujo de multitudes de taxis en Pekín. No se dispone de información sobre el número exacto de tokens o muestras, la composición detallada del dataset ni sobre si se aplicaron técnicas de RLHF o DPO, algo que no aplica a este tipo de modelo. La innovación técnica principal es la memoria eidética de E3D-LSTM, que el paper de OpenSTL reimplementa y evalúa de forma estandarizada frente a otros métodos espacio-temporales.

## Capacidades

- Predicción de secuencias de vídeo espacio-temporal: genera 4 fotogramas futuros a partir de 4 fotogramas observados.
- Forecasting de flujos de tráfico y multitudes sobre rejillas de 32 x 32 con dos canales (entrada y salida).
- Modelado de dependencias temporales de medio plazo gracias a la memoria eidética de la celda recurrente.
- Inferencia por lotes sobre tensores de forma (B, 4, 2, 32, 32) en CPU o GPU.
- Carga estricta y reproducible mediante el loader `openstl_hub.py` incluido en el repo.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de benchmarks académicos: sirve para replicar la fila de resultados de E3D-LSTM en TaxiBJ del paper OpenSTL y comparar MSE, MAE, SSIM y PSNR con otros métodos.
- Predicción de flujo de tráfico urbano: dado un histórico de 4 mapas de flujo de taxis en una rejilla de 32 x 32, el modelo estima los 4 intervalos siguientes para planificación de movilidad.
- Validación de pipelines de inferencia: útil para comprobar que una instalación de OpenSTL v0.3.0 carga pesos safetensors de forma estricta y ejecuta un forward en CPU.
- Investigación en modelos recurrentes con memoria: base para experimentos que comparen celdas E3D-LSTM frente a ConvLSTM, PredRNN o SwinLSTM sobre el mismo dataset.
- Docencia y demostraciones: el GIF incluido y la forma reducida de los tensores permiten ilustrar predicción de vídeo sin infraestructura pesada.
- Generación de datos sintéticos de tráfico: los mapas predichos pueden usarse como escenarios simulados en estudios de congestión, siempre con validación adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos en este repo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 50,99 M | 98,19 G | 60 | 0,3427 | 14,98 | 0,9842 | 39,64 |

No se han publicado en la información disponible comparaciones numéricas con otros métodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote pequeño, dado el tamaño de 50,99 M de parámetros y tensores de 4 x 2 x 32 x 32.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 ejecutan el modelo sin problemas, aunque el cuello de botella es la latencia de las celdas recurrentes, no la memoria.
- Cabe en cualquier GPU de consumo e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput reportado: 60 FPS según la documentación de OpenSTL; la latencia concreta no está medida en este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / secuencia | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E3D-LSTM (este checkpoint) | 50,99 M | 4 → 4 fotogramas, 2 x 32 x 32 | TaxiBJ | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros métodos OpenSTL (ConvLSTM, PredRNN, SwinLSTM) | no disponible en esta ficha | 4 → 4 fotogramas | TaxiBJ | Apache-2.0 | Repo OpenSTL y releases |
| ST-ResNet (referencia del dataset) | no disponible | no disponible | TaxiBJ | no disponible | Paper AAAI 2017 |

No se dispone de datos numéricos comparativos de estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no se han re-evaluado, solo se verificó la carga estricta y un forward en CPU.
- Dominio muy restringido: solo predice flujos de multitudes de taxis en una rejilla de 32 x 32; no generaliza a otros sensores, resoluciones o ciudades sin reentrenamiento.
- Horizonte corto: la predicción se limita a 4 fotogramas; no hay soporte para secuencias más largas sin cambios en la arquitectura.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas en picos de tráfico anómalos, eventos o zonas con pocos datos.
- Sesgos derivados del dataset TaxiBJ: cobertura geográfica y temporal limitada a Pekín y a un periodo concreto, lo que puede infrarepresentar patrones de otras regiones.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento tienen sus propios términos que pueden restringir usos comerciales.
- No apto para producción como sistema de predicción de tráfico real sin validación adicional, calibración y datos actualizados.
- No procesa texto ni imágenes naturales; cualquier uso fuera de forecasting espacio-temporal es inadecuado.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_e3dlstm_cos_ep50
- Repo benchmark TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
