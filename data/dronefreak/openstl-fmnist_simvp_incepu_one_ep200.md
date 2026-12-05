# dronefreak/OpenSTL-fmnist_simvp_incepu_one_ep200

## Resumen

OpenSTL-fmnist_simvp_incepu_one_ep200 es un checkpoint de prediccion espacio-temporal de video entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) y publicado como espejo no oficial por el usuario dronefreak. Implementa la combinacion SimVP + IncepU sobre el benchmark Moving Fashion-MNIST, una tarea sintetica de forecasting que consiste en predecir 10 fotogramas futuros a partir de 10 fotogramas observados de 64x64 pixeles en escala de grises.

El modelo no es un LLM ni un modelo generativo de proposito general: es una red convolucional espacio-temporal especializada, con 57,95 millones de parametros y 19,4 GFLOPs por inferencia, disenada para evaluar arquitecturas de video prediction en condiciones controladas. Su relevancia es fundamentalmente academica y de investigacion: sirve como referencia reproducible para comparar metodos de forecasting espacio-temporal dentro del ecosistema OpenSTL.

La ficha describe un artefacto de investigacion con licencia Apache-2.0, pesos en safetensors y PyTorch, sin capacidades de lenguaje natural, tool calling ni agentes. Cualquier evaluacion debe hacerse en el contexto de video prediction sintetico, no de IA generativa de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + IncepU (CNN espacio-temporal, no transformer) |
| Parametros totales | 57.946.113 (57,95 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ventana fija de 10 fotogramas de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors FP32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 |
| FLOPs por inferencia | 19,4 G |
| FPS reportado | 209 |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

SimVP es una arquitectura de video prediction basada en un encoder-decoder convolucional con un modulo intermedio de traduccion espacio-temporal; en esta variante el bloque interno se sustituye por IncepU, una variante de inception adaptada al dominio. El modelo opera sobre tensores de 10 fotogramas monocanal de 64x64, sin mecanismos de atencion ni componentes de lenguaje. La salida es una secuencia de 10 fotogramas predichos.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre el dataset Moving Fashion-MNIST, sintetizado a partir de Fashion-MNIST (Xiao et al., 2017) mediante movimiento artificial de las imagenes. No se documenta el numero exacto de tokens ni de muestras, ni el uso de RLHF/DPO (no aplica a este dominio). El checkpoint original es `fmnist_simvp_incepu_one_ep200.pth` de la release `mfmnist-weights` del repositorio OpenSTL; el espejo anade `model.safetensors` con conversion bit-exacta verificada, `config.json` con hiperparametros extraidos del log y un loader (`openstl_hub.py`) compatible con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 observados en el dominio Moving Fashion-MNIST.
- Forecasting espacio-temporal sobre secuencias monocanal de 64x64.
- Inferencia en CPU y GPU con forward pass estricto verificado por el autor del espejo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades.
- No es un modelo de proposito general: su uso esta acotado al benchmark para el que fue entrenado.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve para verificar resultados publicados de SimVP + IncepU en Moving Fashion-MNIST dentro de pipelines de investigacion en video prediction.
- Baseline en experimentos de forecasting espacio-temporal: util como referencia cuantitativa (MSE 30,77; SSIM 0,8740) al comparar nuevas arquitecturas sobre el mismo dataset.
- Docencia y formacion: ejemplo didactico de red convolucional espacio-temporal con carga reproducible en PyTorch y pesos en safetensors.
- Validacion de tooling de conversion: el espejo incluye conversion bit-exacta .pth → safetensors, util para probar pipelines de serializacion y carga estricta.
- Pruebas de integracion de OpenSTL v0.3.0: el loader `openstl_hub.py` permite validar la compatibilidad del framework en entornos CI.
- Experimentos de sintesis de movimiento sobre Fashion-MNIST: base para estudiar como se comportan arquitecturas convolucionales en secuencias sinteticas controladas.
- Prototipado de visualizacion de predicciones: el GIF incluido y la salida tensorial facilitan demos de comparacion ground truth vs prediccion.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos por el autor del espejo) para el setting de 200 epocas:

| Metrica | Valor |
|---|---|
| Parametros | 58,0 M |
| FLOPs | 19,4 G |
| FPS | 209 |
| MSE | 30,77 |
| MAE | 113,94 |
| SSIM | 0,8740 |
| PSNR | 21,81 |

No se han publicado en la informacion disponible comparaciones con otros metodos sobre el mismo split mas alla de las tablas del paper OpenSTL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano del modelo (57,95 M de parametros) y la entrada de 10 x 1 x 64 x 64.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama baja cumplen sobradamente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` de OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 209 FPS reportados en la documentacion de OpenSTL; la latencia concreta depende del hardware y no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + IncepU (este) | 57,95 M | 10 frames 64x64 | Video prediction | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (p. ej. PredRNN, ConvLSTM, PhyDNet) | variable | 10 frames 64x64 | Video prediction | Apache-2.0 | Repo OpenSTL |
| SimVP original (paper Gao et al.) | variable | variable | Video prediction | Apache-2.0 | GitHub |

No se dispone en la informacion proporcionada de cifras comparativas detalladas con alternativas concretas; se recomienda consultar las tablas del paper OpenSTL (arXiv:2306.11249) para comparaciones homogeneas.

## Limitaciones y advertencias

- Dominio muy restringido: solo Moving Fashion-MNIST sintetico, 64x64 monocanal; no generaliza a video real ni a otras resoluciones sin reentrenamiento.
- No es un modelo de lenguaje: no admite prompts, texto, tool calling ni agentes.
- Sesgos: hereda los sesgos de Fashion-MNIST y del proceso de sintesis de movimiento; no se documenta un analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero las predicciones pueden divergir rapidamente en horizontes largos o secuencias fuera de distribucion.
- Restricciones de licencia: Apache-2.0 para el codigo y pesos, pero los datos de entrenamiento (Fashion-MNIST y su sintesis) tienen sus propios terminos que pueden restringir ciertos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse via discussion en el repo.
- Metricas no re-evaluadas: los valores de la tabla provienen de la documentacion de OpenSTL, no de una evaluacion independiente del espejo.
- Requiere `timm<=0.6.11` y OpenSTL v0.3.0 para carga estricta; versiones distintas pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_incepu_one_ep200
- Repo benchmark del espejo: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
