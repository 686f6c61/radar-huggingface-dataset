# dronefreak/OpenSTL-fmnist_mim_one_ep200

## Resumen

OpenSTL MIM sobre Moving Fashion-MNIST es un checkpoint de prediccion espacio-temporal de video, no un modelo de lenguaje. Lo publica el repositorio OpenSTL (CAIRI AI Lab, Westlake University) y esta espejado en Hugging Face por el usuario `dronefreak` como copia no oficial del peso `fmnist_mim_one_ep200.pth` de la release `mfmnist-weights`. Implementa el metodo MIM (Memory In Memory) dentro del benchmark OpenSTL, presentado en NeurIPS 2023 Datasets and Benchmarks Track.

El modelo resuelve una tarea muy concreta: dado un lote de 10 fotogramas de 64x64 en un canal (secuencias sinteticas de prendas de vestir en movimiento derivadas de Fashion-MNIST), predecir los 10 fotogramas siguientes. Tiene 38,04 millones de parametros, entra en el repo con 0,3 GB y se entrenó durante 200 epocas con un schedule OneCycle. No procesa texto ni mantiene conversaciones: es un modelo de vision por computador para forecasting de video.

Su relevancia es la de un artefacto de referencia reproducible: sirve para validar pipelines de evaluacion en OpenSTL, para comparar metodos recurrentes/convolucionales frente a enfoques mas modernos (SimVP, PredRNN, SwinLSTM, etc.) en el mismo benchmark y para experimentar con prediccion espacio-temporal sin depender de datasets propietarios. La licencia Apache-2.0 facilita su reutilizacion, aunque los terminos del dataset original (Fashion-MNIST) pueden imponer restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), red recurrente espacio-temporal con celdas de memoria diferenciales, implementada en OpenSTL |
| Parametros totales | 38.043.648 (38,04 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`fmnist_mim_one_ep200.pth`) |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 |
| FLOPs | 179,2 G |
| FPS | 37 |
| Epocas de entrenamiento | 200 (OneCycle) |
| Libreria | PyTorch (OpenSTL v0.3.0) |

## Arquitectura y entrenamiento

MIM (Memory In Memory) es una arquitectura recurrente para prediccion espacio-temporal que descompone la dinamica en componentes estacionarias y no estacionarias mediante celdas de memoria con puertas diferenciales. En OpenSTL se reimplementa sobre PyTorch y se entrena con perdida de error cuadratico medio sobre secuencias de 10 fotogramas de entrada y 10 de salida, con resolucion 64x64 y un unico canal. El checkpoint se entreno 200 epocas con schedule OneCycle; el `config.json` incluido recoge los hiperparametros registrados en el log original.

Los datos de entrenamiento son Moving Fashion-MNIST, un dataset sintetico generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que cada prenda se desplaza por el plano de la imagen para crear secuencias. No hay RLHF, DPO ni ajuste por preferencias: es entrenamiento supervisado puro sobre video sintetico. La innovacion tecnica del metodo original es el mecanismo de memoria diferencial que separa informacion recurrente estable de cambios transitorios, lo que ayuda a modelar movimiento sin desvanecer el contexto temporal. El espejo en Hugging Face no altera los pesos: se verifico un round-trip bit-exacto a safetensors, carga estricta y forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 observados, con resolucion 64x64 y un canal.
- Forecasting espacio-temporal sobre secuencias sinteticas de objetos en movimiento.
- Reconstruccion aproximada de trayectorias y formas en dominios de baja resolucion.
- Evaluacion reproducible: métricas MSE, MAE, SSIM y PSNR comparables con el resto de metodos de OpenSTL.
- Carga estricta en PyTorch mediante el loader incluido (`openstl_hub.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision de alta resolucion, audio ni generacion de texto.

## Casos de uso

- Validacion de pipelines de evaluacion en OpenSTL: sirve como checkpoint de referencia para comprobar que el harness de entrenamiento/inferencia produce las metricas publicadas (MSE 23,09; SSIM 0,9043) antes de lanzar experimentos propios.
- Comparativa de metodos espacio-temporales: al compartir dataset y protocolo con PredRNN, SimVP, SwinLSTM y otros, permite situar MIM en la misma tabla de resultados sin reentrenar.
- Docencia y divulgacion: ejemplo minimo (38 M de parametros, 0,3 GB) para explicar prediccion de video, perdidas de reconstruccion y metricas perceptuales como SSIM y PSNR.
- Prototipado de forecasting en dominios sinteticos: base para experimentar con datos generados proceduralmente (prendas en movimiento) antes de pasar a datasets reales.
- Pruebas de integracion en CPU: el forward funciona en CPU con OpenSTL v0.3.0, util para tests de CI que verifican carga de safetensors y formas de salida.
- Benchmarking de infraestructura: con 179,2 GFLOPs y 37 FPS de referencia, sirve para medir throughput de GPUs y comparar frameworks de inferencia en cargas de vision.
- Base para fine-tuning en tareas de video sintetico de bajo coste: al ser Apache-2.0 y pequeno, se puede reentrenar en una sola GPU consumer para experimentos academicos.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en el espejo):

| Metodo | Epocas | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|---|
| MIM | 200 | 38,0 M | 179,2 G | 37 | 23,09 | 96,37 | 0,9043 | 23,13 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark Moving Fashion-MNIST.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un lote de 1 (38 M de parametros, ~152 MB de pesos, mas activaciones de 10x1x64x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para esta carga.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 37 FPS de referencia segun la documentacion de OpenSTL; la latencia real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MIM (este) | 38,0 M | 10 → 10 fotogramas 64x64 | Prediccion espacio-temporal | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| OpenSTL SimVP | no disponible en la informacion | 10 → 10 fotogramas 64x64 | Prediccion espacio-temporal | Apache-2.0 | OpenSTL |
| PredRNN / PredRNN++ | no disponible en la informacion | 10 → 10 fotogramas 64x64 | Prediccion espacio-temporal | no disponible | OpenSTL |
| SwinLSTM | no disponible en la informacion | 10 → 10 fotogramas 64x64 | Prediccion espacio-temporal | no disponible | OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de parametros, contexto o rendimiento para los metodos alternativos de OpenSTL; la comparacion cuantitativa requeriria consultar la documentacion del benchmark.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta instrucciones en lenguaje natural.
- Dominio muy restringido: solo se ha entrenado con Moving Fashion-MNIST sintetico; el rendimiento fuera de ese dataset no esta validado.
- Resolucion fija de 64x64 y un unico canal; no admite video en color ni alta definicion sin reentrenamiento.
- Ventana fija de 10 fotogramas de entrada y 10 de salida; no hay contexto extendido ni prediccion de largo plazo.
- Riesgo de desenfoque y acumulacion de error en predicciones a partir de los primeros fotogramas generados.
- Es un espejo no oficial: los autores de OpenSTL no lo mantienen ni lo respaldan; las metricas no se han re-evaluado en este repo.
- Licencia Apache-2.0 para el codigo y los pesos, pero los terminos del dataset original (Fashion-MNIST) pueden restringir algunos usos comerciales o de redistribucion.
- Sin garantias de produccion: no hay informes de sesgos, robustez ni evaluaciones de seguridad.
- El metodo MIM es una reimplementacion de OpenSTL de un trabajo de otro grupo; conviene citar tambien el paper original de MIM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_mim_one_ep200
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mfmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
