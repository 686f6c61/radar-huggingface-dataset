# dronefreak/OpenSTL-kth20_phydnet_one_ep100

## Resumen

OpenSTL-kth20_phydnet_one_ep100 es un checkpoint de prediccion de video espacio-temporal basado en el metodo PhyDNet, publicado como espejo no oficial dentro del ecosistema OpenSTL. No es un modelo de lenguaje ni un transformer generativo: es una red convolucional recurrente disenada para predecir los proximos 10 fotogramas de una secuencia de video a partir de 10 fotogramas observados, en resolucion 128x128 y en escala de grises. Lo desarrolla originalmente el grupo que publico PhyDNet y lo reimplementa el CAIRI AI Lab de la Westlake University dentro del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track); este repositorio concreto lo mantiene el usuario dronefreak como mirror con pesos en safetensors.

El modelo opera sobre el dataset KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), que contiene secuencias de acciones humanas como caminar, correr, saludar o aplaudir. La tarea concreta es la configuracion "10 a 20": recibe 10 fotogramas y predice los 20 siguientes. Con 3,09 millones de parametros y 93,6 GFLOPs por inferencia, es un modelo extremadamente ligero pensado para investigacion en forecasting espacio-temporal, no para despliegue comercial de vision por computador.

Su relevancia actual es acotada pero clara: sirve como referencia reproducible del metodo PhyDNet dentro de OpenSTL, permite validar pipelines de prediccion de video sin grandes recursos de computo y ofrece pesos verificados bit a bit frente al release original. El repositorio incluye el checkpoint original `.pth`, una copia identica en `model.safetensors`, el log de entrenamiento y un script de carga (`openstl_hub.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (CNN recurrente con descomposicion fisica, reimplementacion en OpenSTL) |
| Parametros totales | 3,09 M (5.830.763 segun safetensors del repo, discrepancia con la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x128x128 |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de vision, no de texto) |
| Licencia | Apache-2.0 (pesos); dataset KTH Actions con terminos propios (uso no comercial) |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

PhyDNet combina una red convolucional recurrente con un modulo de descomposicion fisica que separa la dinamica de la escena en un componente fisico (evolucion temporal predecible) y un componente residual aprendido. En la reimplementacion de OpenSTL se mantiene esta estructura: una rama recurrente que propaga el estado oculto a traves de los fotogramas y una rama convolucional que captura informacion espacial. La entrada es un tensor de forma `(batch, 10, 1, 128, 128)` con valores en `[0, 1]` y la salida es `(batch, 20, 1, 128, 128)`.

El entrenamiento se realizo durante 100 epocas con el scheduler OneCycle sobre el dataset KTH Actions, segun el log incluido en el repositorio. No se documentan en la informacion disponible detalles sobre el numero exacto de tokens o muestras, composicion del dataset mas alla de KTH, ni uso de tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se describen innovaciones adicionales como decodificacion especulativa o atencion lineal, que no forman parte de esta arquitectura.

## Capacidades

- Prediccion de video espacio-temporal: genera 20 fotogramas futuros a partir de 10 observados en escala de grises y resolucion 128x128.
- Forecasting de movimiento humano: entrenado especificamente sobre acciones de KTH (caminar, correr, saltar, saludar, aplaudir, boxear).
- Inferencia determinista en CPU y GPU: el forward pass funciona sin GPU, segun la verificacion del autor del mirror.
- Carga estricta reproducible: el script `openstl_hub.py` reconstruye el modelo desde el log y realiza carga estricta (`strict=True`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni ninguna capacidad fuera del forecasting de video.

## Casos de uso

- Reproduccion de resultados academicos: validar las metricas publicadas (MSE 91,12, SSIM 0,8322, PSNR 23,41) en un entorno propio usando los pesos en safetensors y el loader incluido, util para comparar implementaciones de PhyDNet.
- Baseline en investigacion de prediccion de video: servir como referencia ligera (3,1 M de parametros) frente a metodos mas pesados en experimentos de forecasting espacio-temporal sobre KTH u otros datasets de acciones.
- Pruebas de pipelines de inferencia en CPU: al caber holgadamente en memoria y ejecutarse en CPU, permite integrar el modelo en tests de integracion de sistemas de vision sin GPU dedicada.
- Docencia y divulgacion: ejemplo didactico de descomposicion fisica en modelos recurrentes, con pesos verificados y script de carga sencillo.
- Prototipado de vigilancia o analisis de movimiento a pequena escala: para experimentar con prediccion de trayectorias humanas en resolucion baja antes de escalar a modelos mayores.
- Verificacion de integridad de checkpoints: el repositorio documenta round trip bit-exacto y SHA-256 de cada fichero, util como caso de estudio de buenas practicas de publicacion de pesos.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del mirror):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 3,1 M | 93,6 G | 58 | 91,12 | 765,6 | 0,8322 | 23,41 | 0,50155 |

No se proporcionan comparaciones con otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 3,09 M de parametros en FP32 (unos 12 MB de pesos) y procesa tensores de 10x1x128x128.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100. Una GTX 1050 o superior es mas que suficiente.
- Cabe en cualquier GPU consumer actual y tambien en CPU; el autor verifico un forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: se reportan 58 FPS en la configuracion de referencia de OpenSTL; no se especifica el hardware empleado para esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PhyDNet (este) | 3,09 M | 10 frames 1x128x128 | Prediccion de video KTH | Apache-2.0 (pesos) | Hugging Face (mirror) |
| Otros metodos OpenSTL (SimVP, PredRNN, ConvLSTM) | variable, mayor en general | misma configuracion KTH | Prediccion de video KTH | Apache-2.0 | Repositorio OpenSTL |
| PhyDNet original (Le Guen y Thome) | no disponible en la informacion | no disponible | Prediccion de video | no disponible | Repositorio original |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto ni mantiene conversaciones; no debe evaluarse como un LLM.
- Dominio muy restringido: entrenado solo sobre KTH Actions en escala de grises y 128x128; el rendimiento fuera de ese dominio sera pobre.
- Terminos del dataset: los autores de KTH declaran el dataset para uso no comercial, por lo que el uso comercial de estos pesos debe revisarse aunque la licencia del codigo sea Apache-2.0.
- Discrepancia de parametros: la model card indica 3,09 M pero el recuento de safetensors es 5.830.763; conviene verificar antes de citar cifras.
- Mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no fueron re-evaluadas.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero la prediccion de fotogramas futuros puede divergir rapidamente en secuencias largas o con movimiento no visto.
- Sin soporte documentado de cuantizacion ni de frameworks de servido de alto rendimiento.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_phydnet_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (arXiv 2306.11249): https://arxiv.org/abs/2306.11249
- Benchmark repo OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
