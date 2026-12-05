# dronefreak/OpenSTL-mmnist_cifar_prednet_one_ep200

## Resumen

OpenSTL PredNet para Moving MNIST-CIFAR es un checkpoint de investigación para predicción espacio-temporal de vídeo, no un modelo de lenguaje. Lo publica el usuario `dronefreak` en Hugging Face como espejo no oficial de los pesos `mmnist_cifar_prednet_one_ep200.pth` del repositorio OpenSTL (CAIRI AI Lab, Westlake University), presentado en el paper de NeurIPS 2023 Datasets and Benchmarks Track. La tarea concreta es forecasting de 10 a 10 fotogramas: recibe 10 frames de entrada de 3x64x64 píxeles y genera los 10 siguientes.

El modelo implementa PredNet, una arquitectura de red neuronal predictiva con módulos apilados que predicen la entrada del siguiente nivel y propagan solo el error de predicción. Con 12,52 millones de parámetros y 8,6 GFLOPs por inferencia, está entrenado durante 200 épocas con schedule OneCycle sobre el dataset sintético Moving MNIST-CIFAR, generado por OpenSTL combinando dígitos de MNIST con imágenes de CIFAR-10.

Su relevancia es acotada: sirve como referencia reproducible para investigar predicción de vídeo y como baseline dentro del benchmark OpenSTL. No es un modelo generativo de propósito general ni soporta texto, código o diálogo. La licencia es Apache-2.0, aunque los términos del dataset de entrenamiento pueden restringir ciertos usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredNet (red neuronal predictiva con módulos apilados y propagación de error de predicción) |
| Parametros totales | 12.515.244 (12,52 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 3x64x64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_cifar_prednet_one_ep200.pth`) |

## Arquitectura y entrenamiento

PredNet es una red neuronal predictiva jerárquica: cada capa predice la actividad de la capa inferior y transmite únicamente el error de predicción hacia arriba, mientras las predicciones descienden. El checkpoint corresponde a la reimplementación de OpenSTL, con forma de entrada 10x3x64x64 y salida 10x3x64x64. El modelo tiene 12,52 M de parámetros y consume 8,6 GFLOPs por inferencia.

El entrenamiento se realizó durante 200 épocas con schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintético construido por OpenSTL a partir de dígitos de MNIST y fotografías de CIFAR-10. No se documentan en la información disponible detalles sobre aumentos de datos, tamaño exacto del conjunto ni técnicas de regularización. El espejo verifica carga estricta y forward pass en CPU con OpenSTL v0.3.0, pero no reevalúa métricas.

## Capacidades

- Predicción de vídeo a corto plazo: genera los 10 fotogramas siguientes a partir de 10 observados, con resolución 64x64 y 3 canales.
- Forecasting espacio-temporal en dominios sintéticos de objetos en movimiento.
- Evaluación reproducible como baseline del benchmark OpenSTL.
- Inferencia determinista por forward pass; no hay muestreo estocástico documentado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del vídeo sintético.

## Casos de uso

- Investigación en predicción de vídeo: sirve como baseline PredNet reproducible para comparar nuevas arquitecturas espacio-temporales bajo las mismas condiciones de entrenamiento y métricas del benchmark OpenSTL.
- Reproducción de resultados académicos: permite verificar las cifras publicadas (MSE 286,70, SSIM 0,8139) sin reentrenar, cargando el checkpoint con el loader incluido.
- Docencia y experimentación: al ser pequeño (12,5 M de parámetros) y caber en CPU, es adecuado para prácticas sobre redes predictivas y error de predicción.
- Pruebas de pipelines de forecasting: útil para validar infraestructura de inferencia de vídeo (carga de safetensors, formas de tensor, preprocesado) antes de escalar a modelos mayores.
- Estudio de propagación de error: al predecir 10 pasos hacia delante, permite analizar cómo se degrada la calidad con el horizonte temporal.
- Benchmarking de hardware: con 945 FPS documentados, sirve para medir throughput de GPUs o CPUs en cargas de visión de baja resolución.

## Benchmarks y rendimiento

Resultados publicados en la documentación de OpenSTL (no remedidos por el espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 12,5 M | 8,6 G | 945 | 286,70 | 514,14 | 0,8139 | 17,49 |

No se han publicado en la información disponible comparaciones directas con otros métodos sobre este mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de tamaño 1; el checkpoint ocupa unos 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no requiere A100 ni H100. Una RTX 4090 o similar queda sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (`timm<=0.6.11`), carga mediante `openstl_hub.py` y `huggingface_hub`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 945 FPS según la documentación de OpenSTL; la latencia concreta depende del hardware y del tamaño de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredNet (este) | 12,52 M | 10x3x64x64 | Predicción de vídeo | Apache-2.0 | Hugging Face (espejo) |
| Otros métodos OpenSTL (SimVP, ConvLSTM, etc.) | no disponible en la información | 10x3x64x64 | Predicción de vídeo | Apache-2.0 | Repositorio OpenSTL |
| PredNet original (Lotter et al.) | no disponible en la información | variable | Predicción de vídeo | según implementación original | Repositorio original |

No se dispone de datos comparativos de rendimiento entre estos métodos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión especializado: no procesa texto, código ni diálogo; no debe evaluarse como modelo de lenguaje.
- Entrenado exclusivamente sobre Moving MNIST-CIFAR sintético; la generalización a vídeo real no está demostrada.
- Resolución fija de 64x64 y horizonte fijo de 10 fotogramas; no admite entradas de otra forma sin reentrenamiento.
- Riesgo de degradación acumulada del error al predecir secuencias largas.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido reevaluadas.
- La licencia Apache-2.0 cubre el código y los pesos de OpenSTL, pero los términos del dataset de entrenamiento (MNIST y CIFAR-10) pueden imponer restricciones adicionales a ciertos usos.
- Sin descargas ni validación comunitaria en el momento de la consulta; idoneidad para producción no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_prednet_one_ep200
- Repositorio benchmark: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
