# dronefreak/OpenSTL-fmnist_simvp_convnext_one_ep200

## Resumen

OpenSTL-fmnist_simvp_convnext_one_ep200 es un checkpoint de prediccion espacio-temporal (video prediction) que combina la arquitectura SimVP con un backbone ConvNeXt. Lo publica el usuario dronefreak como espejo no oficial del peso `fmnist_simvp_convnext_one_ep200.pth` del release `mfmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo original es de los autores de OpenSTL; este repositorio solo anade formato safetensors, `config.json` y un cargador.

El modelo resuelve una tarea muy concreta: dado un clip de 10 fotogramas de 1x64x64 en escala de grises, predecir los 10 fotogramas siguientes. El benchmark es Moving Fashion-MNIST, un dataset sintetico generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que las prendas se desplazan por la escena. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un predictor de video de dominio especifico con 37,31 millones de parametros.

Su relevancia es la de un artefacto de referencia reproducible: permite validar implementaciones de SimVP+ConvNeXt contra un checkpoint oficial con metricas publicadas (MSE 26,41, SSIM 0,8908, PSNR 22,49), sirve como baseline en investigacion de forecasting espacio-temporal y como ejemplo de empaquetado limpio de pesos PyTorch en safetensors. No tiene utilidad fuera de la prediccion de video sobre datos de tipo Moving Fashion-MNIST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (Simple Video Prediction) con backbone ConvNeXt |
| Parametros totales | 37.313.921 (37,31 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`fmnist_simvp_convnext_one_ep200.pth`) |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 |
| FLOPs | 14,1 G |
| FPS | 344 |
| Tamano del repo | 0,3 GB |
| Libreria | PyTorch (OpenSTL v0.3.0, timm <= 0.6.11) |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puro de tipo CNN: un encoder que comprime la dimension espacial y temporal, un traductor (translator) que modela la dinamica temporal en el espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante el backbone del encoder/decoder es ConvNeXt, en lugar de las ConvNeXt/Inception/UNet habituales de otras configuraciones de SimVP. El modelo opera sobre clips de 10 fotogramas monocanal de 64x64 y produce otros 10 fotogramas de la misma forma, con un coste de 14,1 GFLOPs por inferencia.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre Moving Fashion-MNIST, un dataset sintetico derivado de Fashion-MNIST en el que las imagenes se desplazan. No se documentan en la informacion disponible el numero exacto de tokens o muestras, la composicion del dataset ni si hubo etapas de RLHF/DPO (no aplicables a este tipo de modelo). Tampoco se detalla si se aplicaron tecnicas como decodificacion especulativa o atencion lineal; SimVP es una arquitectura convolucional sin atencion.

El repositorio es un espejo: el `.pth` y el `.log` originales se mantienen sin cambios, y se anaden `model.safetensors` (verificado como bit-exacto en ida y vuelta), `config.json` reconstruido a partir del log, un cargador `openstl_hub.py` y un GIF de comparacion. Las metricas no se han re-evaluado; proceden de la documentacion de OpenSTL.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados de 1x64x64 en escala de grises.
- Forecasting espacio-temporal sobre secuencias sinteticas de tipo Moving Fashion-MNIST (prendas en movimiento).
- Inferencia determinista y reproducible: carga estricta con OpenSTL v0.3.0 y forward pass en CPU verificado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera del video monocanal 64x64.
- Exportacion a safetensors para integracion en pipelines de PyTorch.

## Casos de uso

- Baseline en investigacion de prediccion de video: sirve como referencia reproducible para comparar nuevos metodos de forecasting espacio-temporal contra las metricas publicadas (MSE 26,41, SSIM 0,8908, PSNR 22,49) sobre Moving Fashion-MNIST.
- Validacion de implementaciones de SimVP+ConvNeXt: el checkpoint permite comprobar que una reimplementacion del modelo produce salidas equivalentes, gracias a la carga estricta y al round trip bit-exacto en safetensors.
- Pruebas de integracion de OpenSTL: util para verificar la instalacion de OpenSTL v0.3.0 y timm <= 0.6.11 en un entorno nuevo antes de entrenar modelos propios.
- Docencia y demostraciones: el GIF incluido y la API `_predict` permiten ilustrar de forma visual como un modelo convolucional aprende dinamica temporal sin atencion.
- Prototipado de pipelines de video sintetico: se puede encadenar la prediccion de 10 fotogramas para generar secuencias sinteticas de prueba en tareas de aumento de datos o test de sistemas de vision.
- Benchmarking de hardware: con 14,1 GFLOPs y 344 FPS documentados, es util para medir throughput y latencia de GPUs o CPUs en cargas convolucionales pequenas.
- Referencia para empaquetado de pesos: el repositorio ejemplifica como migrar un `.pth` a safetensors manteniendo compatibilidad y verificacion criptografica.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL (no re-medidos en este repositorio):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 37,3 M | 14,1 G | 344 | 26,41 | 102,56 | 0,8908 | 22,49 |

No se han publicado en la informacion disponible comparaciones con otros metodos sobre este mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 37,31 M de parametros en float32 el peso ocupa aproximadamente 150 MB, y un lote pequeno de clips 10x1x64x64 requiere del orden de cientos de MB incluyendo activaciones. No se dispone de una cifra oficial medida.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para ejecutarse incluso en CPU. Una RTX 4090 o A100 quedan sobredimensionadas para inferencia individual.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm <= 0.6.11; el cargador `openstl_hub.py` del repositorio simplifica la carga. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 344 FPS documentados en la configuracion de referencia; el forward pass en CPU esta verificado pero no se publica su latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ConvNeXt (este) | 37,3 M | 10x1x64x64 → 10x1x64x64 | 10 fotogramas | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otras variantes SimVP de OpenSTL (p. ej. SimVP + UNet/Inception) | no disponible | misma tarea | 10 fotogramas | Apache-2.0 | release `mfmnist-weights` de OpenSTL |
| PredNet / ConvLSTM (baselines clasicos de video prediction) | no disponible | variable | variable | variable | implementaciones en OpenSTL |

No se dispone en la informacion proporcionada de una comparativa numerica con alternativas sobre el mismo benchmark.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice video monocanal 64x64 de tipo Moving Fashion-MNIST; no generaliza a video natural, color, alta resolucion ni a otras tareas.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no soporta tool calling ni agentes.
- Riesgo de alucinacion en el sentido de predicciones plausibles pero incorrectas: al ser un modelo determinista de forecasting, los fotogramas futuros pueden divergir de la realidad en secuencias largas o fuera de distribucion.
- Sesgos: hereda los sesgos del dataset Fashion-MNIST (prendas, poses y categorias limitadas) y del proceso de sintesis de movimiento.
- Limitacion de contexto: la ventana es fija de 10 fotogramas de entrada; no admite secuencias mas largas sin reencadenar predicciones.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (Fashion-MNIST y su version sintetica) tienen sus propios terminos, que pueden restringir algunos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado y proceden de la documentacion original.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y timm <= 0.6.11; versiones mas recientes pueden romper la carga estricta.
- Sin garantias de produccion: no hay tests de robustez, cuantizacion ni despliegue a gran escala documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_convnext_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mfmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
