# dronefreak/OpenSTL-mmnist_simvp_s_vit_one_ep200

## Resumen

OpenSTL-mmnist_simvp_s_vit_one_ep200 es un checkpoint de investigación para predicción espacio-temporal de vídeo, concretamente la tarea de forecasting de 10 fotogramas futuros a partir de 10 fotogramas observados sobre el benchmark Moving MNIST. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco de OpenSTL, un benchmark integral de aprendizaje predictivo espacio-temporal publicado en el track Datasets and Benchmarks de NeurIPS 2023. Este repositorio concreto es un espejo no oficial subido por el usuario dronefreak que convierte el peso original `.pth` a safetensors de forma bit a bit idéntica, y añade un `config.json` con los hiperparámetros registrados y un cargador (`openstl_hub.py`).

El modelo combina la arquitectura SimVP (un encoder-decoder convolucional puro para predicción de vídeo) con un backbone ViT, y cuenta con 46,10 millones de parámetros. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un modelo especializado que recibe un tensor de forma (10, 1, 64, 64) con valores en [0, 1] y devuelve otro tensor de la misma forma con los 10 fotogramas predichos. Su relevancia es la de un artefacto reproducible de benchmark: permite a investigadores comparar métodos de predicción espacio-temporal sin reentrenar, y sirve como referencia base para experimentos sobre Moving MNIST.

El contexto de uso es estrictamente académico y de prototipado: dígitos MNIST sintéticos en movimiento sobre un canvas de 64x64 píxeles en escala de grises. No debe confundirse con un modelo de vídeo de propósito general ni con un modelo multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con backbone ViT |
| Parametros totales | 46.102.273 (46,10 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth`, presumiblemente fp32) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_simvp_s_vit_one_ep200.pth`) |
| Forma de entrada | (10, 1, 64, 64), valores en [0, 1] |
| Forma de salida | (10, 1, 64, 64) |
| FLOPs | 16,9 G |
| FPS | 290 |
| Epocas de entrenamiento | 200, schedule OneCycle |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de predicción espacio-temporal que prescinde de mecanismos de atención complejos y de recurrencia explícita: usa un encoder convolucional que comprime la dimensión espacio-temporal, un módulo de traducción intermedio y un decoder que reconstruye los fotogramas futuros. En esta variante el backbone es un ViT, lo que introduce atención sobre los tokens espaciales dentro del pipeline SimVP. El resultado es un modelo compacto de 46,1 M de parámetros con 16,9 GFLOPs por inferencia y una tasa de 290 FPS según la documentación de OpenSTL.

El entrenamiento se realizó sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético generado a partir de dígitos MNIST que se desplazan y rebotan dentro de un canvas de 64x64. Se entrenaron 200 épocas con schedule OneCycle. No se documenta en la información disponible el número exacto de tokens ni composición detallada del dataset más allá de su origen sintético, ni si hubo RLHF/DPO (no aplica a un modelo de predicción de vídeo). La innovación técnica relevante es la propia receta SimVP+ViT como familia de métodos evaluada en el benchmark OpenSTL, no una técnica novedosa adicional.

## Capacidades

- Predicción de vídeo a corto plazo: dado un tensor de 10 fotogramas de 64x64 en escala de grises, genera los 10 fotogramas siguientes.
- Forecasting espacio-temporal determinista: salida única, sin muestreo estocástico ni modo de pensamiento.
- Reconstrucción de movimiento de dígitos: modela trayectorias de dígitos MNIST que se desplazan y rebotan en el canvas.
- Inferencia en CPU y GPU: el forward pass es compatible con CPU según verificación del autor del espejo.
- Carga estricta con OpenSTL v0.3.0 mediante `openstl_hub.load_openstl`, que reconstruye el modelo a partir del log de entrenamiento.
- No soporta tool calling, function calling, agentes, multi-step reasoning, capacidades multilingües, visión natural, audio ni modo thinking.

## Casos de uso

- Reproducción de resultados de benchmark: cargar el checkpoint y verificar las métricas publicadas (MSE 35,15; MAE 95,87; SSIM 0,9139; PSNR 21,67) sobre el split de test de Moving MNIST para validar pipelines de evaluación propios.
- Baseline en investigación de predicción espacio-temporal: usar este SimVP+ViT como referencia contra la que comparar métodos nuevos (predrnn, convlstm, swin, etc.) en el mismo dataset y protocolo 10→10.
- Docencia y divulgación: ejemplo mínimo y reproducible de un modelo de predicción de vídeo con 46 M de parámetros que cabe en cualquier portátil y se ejecuta en CPU, útil para explicar encoder-decoder convolucional y forecasting.
- Pruebas de integración de safetensors: el repo incluye una verificación bit a bit del round trip `.pth` → safetensors, por lo que sirve como caso de test para herramientas de conversión y carga de pesos.
- Prototipado de pipelines de inferencia por lotes: con 290 FPS y 16,9 GFLOPs, es adecuado para medir throughput de frameworks (PyTorch nativo, TorchScript, ONNX) sin coste de GPU dedicada.
- Generación de secuencias sintéticas para data augmentation: los fotogramas predichos pueden usarse como datos sintéticos adicionales en experimentos de visión que necesiten trayectorias de dígitos controladas.

## Benchmarks y rendimiento

Resultados publicados en la documentación de OpenSTL para el checkpoint de 200 épocas (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 46,1 M | 16,9 G | 290 | 35,15 | 95,87 | 0,9139 | 21,67 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos de OpenSTL (por ejemplo, PredRNN, ConvLSTM o SwinLSTM) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (46,1 M de parámetros ≈ 184 MB de pesos, más activaciones de un tensor 10x1x64x64, despreciables).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, RTX 4090 o RTX 3060 no aportan ventaja significativa porque el modelo está limitado por overhead, no por cómputo.
- Cabe holgadamente en GPU de consumo: GTX 1050, RTX 2060, RTX 3050 o superiores; también en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`) y `timm<=0.6.11`; exportación a TorchScript u ONNX posible, aunque no documentada en la información disponible. No hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 290 FPS según la documentación de OpenSTL; en CPU la latencia será sensiblemente mayor y no está cuantificada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+ViT (este) | 46,1 M | 10 → 10 frames 64x64 | Moving MNIST | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL SimVP (sin ViT) | no disponible en la información | 10 → 10 frames 64x64 | Moving MNIST | Apache-2.0 | Release `mmnist-weights` de OpenSTL |
| PredRNN / ConvLSTM (líneas base clásicas) | no disponible en la información | 10 → 10 frames 64x64 | Moving MNIST | habitualmente MIT/Apache | Repos de investigación |
| SwinLSTM (OpenSTL) | no disponible en la información | 10 → 10 frames 64x64 | Moving MNIST | Apache-2.0 | Release `mmnist-weights` de OpenSTL |

No se dispone en la información proporcionada de cifras de parámetros ni de métricas de los métodos alternativos para una comparación cuantitativa rigurosa; consúltese el paper de OpenSTL (arXiv:2306.11249) para la tabla completa.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo dígitos MNIST sintéticos de 64x64 en escala de grises; no generaliza a vídeo natural, color, alta resolución ni escenas reales.
- Resolución y ventana fijas: la entrada debe ser exactamente (10, 1, 64, 64) y la salida es de 10 fotogramas; no admite otras longitudes sin reentrenar.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas: como todo modelo determinista de forecasting, puede generar trayectorias que se desvían de la realidad física; el MSE de 35,15 indica error apreciable.
- Es un espejo no oficial: el autor del repo no está afiliado a OpenSTL ni a Westlake University; los pesos son idénticos al release original pero las métricas no han sido re-evaluadas.
- Licencia Apache-2.0 para el código y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios términos que pueden restringir ciertos usos; verificar antes de uso comercial.
- Dependencia de versiones concretas: `timm<=0.6.11` y la rama `OpenSTLv0.3.0`; versiones más recientes pueden romper la carga estricta.
- Sin mantenimiento ni garantías: 0 descargas y 0 likes en el momento de la consulta; el repo se creó y actualizó el mismo día (2026-12-05).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_vit_one_ep200
- Repo benchmark Moving MNIST del mismo autor: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Moving MNIST (Srivastava et al., ICML 2015): no disponible enlace directo en la información proporcionada
