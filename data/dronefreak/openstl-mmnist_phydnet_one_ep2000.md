# dronefreak/OpenSTL-mmnist_phydnet_one_ep2000

## Resumen

OpenSTL-mmnist_phydnet_one_ep2000 es un checkpoint de prediccion espacio-temporal (spatiotemporal forecasting) entrenado sobre el benchmark Moving MNIST con el metodo PhyDNet, dentro del framework OpenSTL. No es un modelo de lenguaje: es un modelo de vision por video que, dadas 10 fotogramas de entrada de 64x64 en escala de grises, predice los 10 fotogramas siguientes. Lo publica el usuario dronefreak como espejo no oficial del checkpoint original `mmnist_phydnet_one_ep2000.pth` del release `mmnist-weights` del repositorio OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University.

El modelo resuelve un problema acotado de investigacion: la prediccion de secuencias visuales sinteticas con digitos MNIST en movimiento, util como banco de pruebas reproducible para comparar metodos de aprendizaje espacio-temporal. Su relevancia es metodologica, no de producto: sirve para validar implementaciones, reproducir resultados de papers y como linea base en experimentos de forecasting de video.

La arquitectura es una red neuronal convolucional recurrente con descomposicion fisica (PhyDNet), con 5.830.763 parametros segun los pesos en safetensors (la model card indica 3.09M, discrepancia que conviene verificar). El contexto no es textual: la ventana de entrada es fija de 10 fotogramas de 1 canal a 64x64. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (CNN recurrente con descomposicion fisica, reimplementacion en OpenSTL) |
| Parametros totales | 5.830.763 segun safetensors; 3.09M segun la model card (discrepancia no resuelta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada de 1x64x64; salida de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_phydnet_one_ep2000.pth`) |

## Arquitectura y entrenamiento

PhyDNet combina una rama recurrente convolucional con una rama de "descomposicion fisica" que separa la dinamica de la secuencia en un componente fisico de baja dimension y un residuo aprendido. OpenSTL reimplementa este metodo y lo evalua en un banco comun de tareas espacio-temporales. El checkpoint corresponde a la configuracion Moving MNIST con prediccion de 10 a 10 fotogramas, entrenada durante 2000 epocas con un schedule OneCycle.

Los datos de entrenamiento son Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST en movimiento, con secuencias de 20 fotogramas. No se documenta en la informacion disponible el numero exacto de secuencias de entrenamiento, la composicion del split ni si hubo tecnicas de regularizacion adicionales. El checkpoint es un espejo bit-identico del original, verificado con round trip safetensors y carga estricta en OpenSTL v0.3.0; no se re-evaluaron las metricas.

## Capacidades

- Prediccion de video: genera 10 fotogramas futuros a partir de 10 fotogramas observados de 1x64x64.
- Forecasting espacio-temporal sobre secuencias sinteticas de digitos en movimiento.
- Inferencia determinista en CPU y GPU (verificada una pasada forward en CPU).
- Carga mediante `openstl_hub.py` con reconstruccion de la configuracion desde el log de entrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del video sintetico.

## Casos de uso

- Reproduccion de resultados de OpenSTL: cargar el checkpoint con la version exacta de OpenSTL y verificar las metricas reportadas (MSE 20.35, SSIM 0.9559) en un entorno controlado.
- Linea base en investigacion de forecasting de video: comparar nuevos metodos contra PhyDNet en Moving MNIST con una referencia publica y reproducible.
- Validacion de pipelines de inferencia: probar el flujo de carga safetensors, config y forward pass antes de integrar modelos mayores en un framework propio.
- Docencia y divulgacion: ilustrar el funcionamiento de la descomposicion fisica en modelos recurrentes con un ejemplo visual claro (el GIF incluido en el repo).
- Test de infraestructura de despliegue: al ser un modelo pequeno (5.8M parametros, 15.3 GFLOPs), sirve para validar entornos de inferencia sin consumir recursos significativos.
- Pruebas de regresion en CI: comprobar que una actualizacion de OpenSTL o de las dependencias no rompe la carga estricta del checkpoint ni la forma de salida esperada.
- Experimentos de extension del dominio: adaptar la cabeza de prediccion a otras secuencias sinteticas de baja resolucion como prueba de concepto.

## Benchmarks y rendimiento

Datos de la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 2000 epocas | 3.1M | 15.3G | 182 | 20.35 | 61.47 | 0.9559 | 24.21 |

No se han publicado resultados comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para inferencia (5.8M parametros, ~23 MB de pesos, mas activaciones de 10x1x64x64).
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Funciona en CPU.
- Cabe sobradamente en GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en entornos sin GPU.
- Despliegue: inferencia directa con PyTorch y el loader `openstl_hub.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Rendimiento: 182 FPS reportados en la documentacion de OpenSTL; latencia concreta por batch no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (frames) | MSE (Moving MNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyDNet (este checkpoint) | 3.1M (card) / 5.8M (safetensors) | 10 -> 10 | 20.35 | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (ConvLSTM, SimVP, etc.) | no disponible | 10 -> 10 | no disponible en esta ficha | Apache-2.0 | Repo OpenSTL |
| Metodos fuera de OpenSTL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada; para una comparativa rigurosa conviene consultar la tabla completa del paper de OpenSTL (NeurIPS 2023 D&B).

## Limitaciones y advertencias

- Modelo de investigacion acotado a Moving MNIST sintetico; no generaliza a video real ni a otras resoluciones o canales.
- Entrada y salida fijas de 10x1x64x64; no admite secuencias de longitud variable sin reentrenamiento.
- Discrepancia entre el numero de parametros de la model card (3.09M) y el de safetensors (5.830.763); conviene verificarlo antes de citar cifras.
- Las metricas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion de OpenSTL.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL.
- Los datos de entrenamiento (MNIST/Moving MNIST) tienen sus propios terminos, que pueden restringir algunos usos aunque el codigo sea Apache-2.0.
- Sin capacidades linguisticas, de tool calling ni de agentes; no debe evaluarse con criterios de modelos de lenguaje.
- Riesgo de alucinacion no aplica en el sentido habitual, pero la prediccion de fotogramas puede divergir rapidamente en secuencias fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_phydnet_one_ep2000
- Repo espejo del benchmark: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL: https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
