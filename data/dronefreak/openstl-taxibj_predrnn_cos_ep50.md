# dronefreak/OpenSTL-taxibj_predrnn_cos_ep50

## Resumen

OpenSTL-taxibj_predrnn_cos_ep50 es un checkpoint de predicción espaciotemporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el conjunto de datos TaxiBJ de flujos de multitudes. Implementa el método PredRNN, una red recurrente espaciotemporal (ST-LSTM con memoria espacial y temporal acoplada) que predice 4 fotogramas futuros a partir de 4 fotogramas observados de mapas de flujo de 32x32 píxeles con 2 canales.

El modelo no es un LLM ni un modelo generativo de texto: es un modelo de forecasting de vídeo/tensores con 23,66 millones de parámetros y un coste de 42,40 GFLOPs por inferencia. Su relevancia es acotada y de nicho: sirve como referencia reproducible del benchmark OpenSTL para tareas de predicción de tráfico y flujos urbanos, y como componente dentro de pipelines de series temporales espaciales.

Este repositorio es un espejo no oficial del checkpoint `taxibj_predrnn_cos_ep50.pth` publicado en el release `taxibj-weights` de OpenSTL, con copia bit a bit en safetensors, `config.json` con los hiperparámetros registrados y un script de carga (`openstl_hub.py`). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (ST-LSTM recurrente espaciotemporal, reimplementacion de OpenSTL) |
| Parametros totales | 23.658.496 (23,66 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 4 fotogramas x 2 canales x 32 x 32 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |

## Arquitectura y entrenamiento

PredRNN es una red neuronal recurrente para predicción de vídeo que apila celdas ST-LSTM con una memoria espacial compartida entre capas y una memoria temporal por capa. En esta implementación de OpenSTL, el modelo recibe una secuencia de 4 fotogramas de entrada con forma `(B, 4, 2, 32, 32)` y produce 4 fotogramas de salida con la misma forma. El coste computacional declarado es de 42,40 GFLOPs y la tasa de inferencia reportada es de 416 FPS.

El entrenamiento se realizó durante 50 épocas con un scheduler de tasa de aprendizaje coseno sobre el dataset TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), que contiene mapas de flujo de entrada y salida de multitudes en Pekín. No se documentan en la información disponible detalles sobre el número de tokens, composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). Los hiperparámetros registrados están en `config.json`, reconstruidos a partir del log de entrenamiento.

## Capacidades

- Predicción espaciotemporal de mapas de flujo: genera 4 fotogramas futuros de 32x32 con 2 canales a partir de 4 fotogramas observados.
- Forecasting de tráfico y multitudes: orientado a la predicción de flujos de entrada y salida en entornos urbanos.
- Predicción de vídeo a corto plazo: la formulación es genérica para secuencias de tensores espaciotemporales.
- Inferencia determinista en CPU y GPU mediante `method._predict(x, y)`.
- Carga estricta (`strict load`) verificada con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Predicción de flujo de tráfico urbano: dado un histórico de 4 mapas de flujo de 32x32, el modelo estima los 4 siguientes, útil para sistemas de gestión de movilidad con horizonte de minutos.
- Benchmarking de métodos espaciotemporales: sirve como baseline PredRNN reproducible dentro del benchmark OpenSTL para comparar con ST-ResNet, ConvLSTM, SimVP u otros métodos.
- Investigación en forecasting de series temporales espaciales: permite validar nuevas arquitecturas contra un checkpoint con métricas publicadas (MSE 0,3194, MAE 15,31).
- Prototipado de sistemas de alerta temprana de congestión: la salida de 4 fotogramas permite detectar picos de flujo con antelación suficiente para activar protocolos.
- Reproducibilidad académica: al incluir safetensors bit a bit, `config.json` y script de carga, facilita la replicación de resultados sin depender del `.pth` original.
- Integración en pipelines de visión por computador: puede combinarse con detectores o segmentadores que produzcan mapas de densidad 32x32 como entrada.
- Evaluación de robustez de modelos recurrentes: útil para estudiar degradación de predicción a horizontes crecientes en datos de tráfico.

## Benchmarks y rendimiento

Resultados declarados en la model card, procedentes de la documentación de OpenSTL y no re-medidos en este repositorio:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epoch | 23,66 M | 42,40 G | 416 | 0,3194 | 15,31 | 0,9838 | 39,51 |

No se han publicado en la información disponible resultados comparativos frente a otros métodos del benchmark OpenSTL para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños, dado el tamaño de 23,66 M de parámetros y entradas de 4x2x32x32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 no aportan ventaja significativa por el reducido coste computacional.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, script `openstl_hub.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 416 FPS reportados en la documentación de OpenSTL; la latencia por inferencia individual es del orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | MSE (TaxiBJ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN (este) | 23,66 M | 4x2x32x32 | 0,3194 | Apache-2.0 | Hugging Face (espejo) |
| PredRNN original | no disponible | no disponible | no disponible | no disponible | Repositorio de los autores |
| Otros metodos OpenSTL (SimVP, ConvLSTM) | no disponible en la informacion | 4x2x32x32 | no disponible en la informacion | Apache-2.0 | Release OpenSTL |

No se dispone en la información proporcionada de métricas comparativas de otros métodos del benchmark para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Modelo de nicho: no es un LLM ni un modelo de propósito general; solo predice tensores espaciotemporales de 32x32 con 2 canales.
- Dominio restringido: entrenado exclusivamente con TaxiBJ (flujos de multitudes en Pekín); el rendimiento fuera de ese dominio no está garantizado.
- Horizonte corto: solo predice 4 fotogramas futuros; no soporta secuencias más largas sin cambios en la arquitectura.
- Resolución fija: entrada y salida limitadas a 32x32 píxeles y 2 canales.
- Métricas no re-evaluadas: los resultados de la tabla proceden de la documentación de OpenSTL, no de una verificación independiente en este repositorio.
- Licencia de datos: aunque el código y los pesos son Apache-2.0, el dataset TaxiBJ tiene sus propios términos que pueden restringir ciertos usos.
- Espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; PredRNN es una reimplementación de un método de otro grupo, cuyos autores deben citarse.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de predicciones poco fiables fuera de distribución.
- Sin soporte documentado de cuantización ni de despliegue en runtimes de inferencia especializados.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_predrnn_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones de tráfico: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
