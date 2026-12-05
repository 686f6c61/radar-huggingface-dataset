# dronefreak/OpenSTL-fmnist_simvp_hornet_one_ep200

## Resumen

OpenSTL-fmnist_simvp_hornet_one_ep200 es un checkpoint de prediccion espacio-temporal (video prediction) entrenado sobre el conjunto sintetico Moving Fashion-MNIST. Lo publica el usuario dronefreak en Hugging Face como espejo no oficial del peso original `fmnist_simvp_hornet_one_ep200.pth` de la release `mfmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision que, dadas 10 fotogramas de entrada de 1x64x64 pixeles, predice los 10 fotogramas siguientes.

La arquitectura combina SimVP (un meta-formulador encoder-decoder puramente convolucional para forecasting espacio-temporal, sin atencion) con bloques HorNet (convoluciones recursivas de alto orden con sesgo inductivo similar a la atencion). El checkpoint tiene 45.738.305 parametros, consume 16,3 GFLOPs por inferencia y alcanza 287 FPS segun la documentacion de OpenSTL.

Es relevante como pieza de referencia del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track): permite reproducir resultados sobre Moving Fashion-MNIST sin depender del formato `.pth` original, gracias a una copia safetensors verificada bit a bit y un cargador (`openstl_hub.py`) que reconstruye la configuracion desde el log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + HorNet (encoder-decoder convolucional con convoluciones recursivas de alto orden) |
| Parametros totales | 45.738.305 (45,74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada (10 x 1 x 64 x 64) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y `.pth` en precision original) |
| Idiomas soportados | no disponible (modelo de vision, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que evita por completo los mecanismos de atencion: usa un encoder convolucional que comprime la dimension espacial, un traslador (translator) que modela la evolucion temporal en el espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante, los bloques del traslador se sustituyen por bloques HorNet, basados en convoluciones recursivas de alto orden (gnConv) que capturan interacciones espaciales de orden superior con un coste computacional lineal. La entrada y salida son tensores de forma 10 x 1 x 64 x 64 (10 fotogramas, 1 canal, 64x64 pixeles).

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre Moving Fashion-MNIST, un conjunto sintetico generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que las prendas se desplazan por el plano de la imagen. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de su origen sintetico. No consta RLHF ni DPO: es un modelo puramente supervisado con perdida de reconstruccion espacio-temporal. El checkpoint es una copia bit-identica del peso oficial, verificada con round-trip safetensors, carga estricta y forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas, genera los 10 fotogramas siguientes.
- Forecasting espacio-temporal sobre secuencias de imagenes en escala de grises de 64x64.
- Modelado de movimiento y deformacion de objetos simples (prendas de vestir en movimiento).
- Inferencia rapida: 287 FPS y 16,3 GFLOPs por muestra segun la documentacion de OpenSTL.
- Carga programatica mediante `openstl_hub.py`, que reconstruye hiperparametros desde el log y hace carga estricta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve como referencia exacta del resultado SimVP + HorNet en Moving Fashion-MNIST (MSE 29,19, SSIM 0,8796) para comparar nuevos metodos de prediccion espacio-temporal bajo las mismas condiciones.
- Baseline en investigacion de video prediction: punto de partida para experimentos de ablacion sobre arquitecturas convolucionales sin atencion en datasets sinteticos controlados.
- Validacion de pipelines de carga: el par safetensors + `openstl_hub.py` permite verificar que un entorno OpenSTL v0.3.0 carga correctamente pesos y configuracion antes de lanzar experimentos largos.
- Docencia y divulgacion: ejemplo minimalista y de bajo coste (0,4 GB de repo) para explicar forecasting espacio-temporal y diferencias entre enfoques convolucionales y basados en atencion.
- Pruebas de integracion en CI: al ser un modelo pequeno y rapido, se puede usar como caso de prueba para validar versiones de timm, PyTorch y safetensors en pipelines de integracion continua.
- Prototipado de prediccion de movimiento en dominios simplificados: sirve para evaluar tecnicas de preprocesado, normalizacion y metricas (MSE, MAE, SSIM, PSNR) antes de escalar a datasets reales de mayor resolucion.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 45,7 M | 16,3 G | 287 | 29,19 | 110,17 | 0,8796 | 22,03 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un batch de 1 (45,7 M de parametros, unos 183 MB de pesos, mas activaciones de 10 x 1 x 64 x 64).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para ejecutarse incluso en CPU. Una RTX 4090 o A100 quedan sobredimensionadas para inferencia individual y solo tienen sentido para batches grandes o entrenamiento.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o integradas con suficiente memoria compartida; tambien en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 287 FPS reportados en la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + HorNet (este) | 45,74 M | 10 x 1 x 64 x 64 | 10 fotogramas | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| SimVP (vanilla, OpenSTL) | no disponible en la informacion | 10 x 1 x 64 x 64 | 10 fotogramas | Apache-2.0 | Release OpenSTL |
| PredRNN / PredRNN-v2 (OpenSTL) | no disponible en la informacion | 10 x 1 x 64 x 64 | 10 fotogramas | Apache-2.0 | Release OpenSTL |
| ConvLSTM (OpenSTL) | no disponible en la informacion | 10 x 1 x 64 x 64 | 10 fotogramas | Apache-2.0 | Release OpenSTL |

No se dispone de cifras comparativas de rendimiento entre estos metodos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto, no responde preguntas y no sirve para tareas de lenguaje.
- Dominio muy restringido: entrenado exclusivamente sobre Moving Fashion-MNIST sintetico; no generaliza a video real sin reentrenamiento.
- Resolucion fija de 64x64 y un solo canal en escala de grises; no admite otras resoluciones sin cambios en la arquitectura.
- Ventana temporal fija de 10 fotogramas de entrada y 10 de salida; no hay contexto variable.
- Riesgo de error acumulado en predicciones de mas de 10 pasos si se encadena autoregresivamente; no documentado en la informacion disponible.
- Sesgos: al derivarse de Fashion-MNIST, hereda las limitaciones de representatividad de ese dataset (prendas de bajo nivel, sin diversidad demografica relevante).
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento tienen sus propios terminos, que pueden restringir algunos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el publicador del espejo.
- Sin descargas ni likes en el momento de la consulta; sin garantia de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_hornet_one_ep200
- Repositorio benchmark del autor: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
