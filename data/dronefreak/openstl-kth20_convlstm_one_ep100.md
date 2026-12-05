# dronefreak/OpenSTL-kth20_convlstm_one_ep100

## Resumen

OpenSTL-kth20_convlstm_one_ep100 es un checkpoint de prediccion de video espacio-temporal entrenado con la arquitectura ConvLSTM dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado como espejo no oficial en Hugging Face por el usuario dronefreak. No es un modelo de lenguaje: es un modelo de vision que, dadas 10 fotogramas consecutivos de una accion humana (resolucion 128x128 en escala de grises), predice los 20 fotogramas siguientes.

El modelo resuelve la tarea de *spatiotemporal forecasting* sobre el conjunto de datos KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), un benchmark clasico de reconocimiento de acciones humanas. Con 14,93 millones de parametros y una ventana de entrada fija de 10 fotogramas a 128x128, es un modelo compacto pensado para investigacion en prediccion de video, no para generacion de texto ni para tareas de NLP.

Su relevancia actual es la de servir como referencia reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track): permite cargar el checkpoint original en formato safetensors, verificar la carga estricta y ejecutar inferencia en CPU o GPU con la version 0.3.0 del repositorio OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (red convolucional recurrente espacio-temporal) |
| Parametros totales | 14.928.384 (14,93 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada; 20 fotogramas de salida (ventana fija) |
| Tipos de cuantizacion | no disponible (solo pesos en punto flotante) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento con terminos propios |
| Formato de pesos | safetensors y PyTorch (.pth) |
| Resolucion de entrada | 1 canal x 128 x 128 por fotograma |
| Resolucion de salida | 1 canal x 128 x 128 por fotograma |
| FLOPs | 1368,0 G |
| FPS | 16 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

ConvLSTM es una variante de LSTM en la que las operaciones de puerta se sustituyen por convoluciones, de modo que el estado oculto conserva estructura espacial. El modelo procesa secuencias de 10 fotogramas de 128x128 en un solo canal y genera 20 fotogramas futuros mediante decodificacion autoregresiva sobre el estado recurrente. La implementacion incluida es la reimplementacion de ConvLSTM que forma parte de OpenSTL, no el codigo original de los autores del metodo.

El entrenamiento se realizo durante 100 epocas con el planificador OneCycle sobre el conjunto KTH Actions, que contiene seis clases de acciones humanas (caminar, correr, saltar, etc.) grabadas en cuatro escenarios. El checkpoint original `kth20_convlstm_one_ep100.pth` procede de la release `kth20-weights` del repositorio OpenSTL; el espejo anade una copia bit-exacta en safetensors, un `config.json` con los hiperparametros registrados y un script `openstl_hub.py` para cargar el modelo con carga estricta. No se documento el numero exacto de tokens ni la composicion detallada del dataset mas alla de la referencia a KTH Actions.

## Capacidades

- Prediccion de video a corto plazo: genera 20 fotogramas futuros a partir de 10 observados.
- Modelado de movimiento humano: entrenado especificamente sobre las seis clases de acciones de KTH.
- Inferencia determinista por fotograma: salida de un canal en escala de grises a 128x128.
- Carga estricta verificada: el safetensors reproduce bit a bit los pesos del .pth original.
- Ejecucion en CPU y GPU: el forward pass se valido en CPU con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en prediccion espacio-temporal: usar el checkpoint como linea base reproducible para comparar metodos de forecasting de video dentro del benchmark OpenSTL.
- Reproduccion de resultados del paper: cargar los pesos y verificar las metricas publicadas (MSE 47,65; SSIM 0,8977; PSNR 26,99) sobre KTH Actions.
- Prototipado de vigilancia y analisis de movimiento: dado que modela acciones humanas a 128x128, sirve para experimentos de anticipacion de movimiento en secuencias de camara fija.
- Docencia y divulgacion: ejemplo compacto (14,93 M de parametros) para explicar arquitecturas ConvLSTM y prediccion de video sin necesidad de grandes recursos.
- Validacion de pipelines de conversion: el safetensors bit-exacto permite probar herramientas de carga, serializacion y despliegue con un caso controlado.
- Benchmarking de hardware: con 1368 GFLOPs y 16 FPS de referencia, es util para medir throughput de GPUs y CPUs en cargas de vision recurrentes.
- Pruebas de integracion con OpenSTL: validar la version 0.3.0 del framework, el cargador `openstl_hub.py` y la compatibilidad con `timm<=0.6.11`.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 14,9 M | 1368,0 G | 16 | 47,65 | 445,5 | 0,8977 | 26,99 | 0,26686 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark mas alla de esta fila.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precision completa; el modelo tiene 14,93 M de parametros y procesa lotes pequenos de 128x128.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Despliegue: PyTorch con OpenSTL v0.3.0, `timm<=0.6.11`, `huggingface_hub` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 16 FPS de referencia y 1368 GFLOPs por inferencia segun la documentacion de OpenSTL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (entrada/salida) | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-kth20_convlstm_one_ep100 | 14,93 M | 10 / 20 fotogramas | Prediccion de video KTH | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos de OpenSTL (p. ej. PredRNN, SimVP) | no disponible en la informacion | 10 / 20 fotogramas | Prediccion de video KTH | Apache-2.0 | Repositorio OpenSTL |
| ConvLSTM original (Shi et al.) | no disponible en la informacion | variable | Prediccion espacio-temporal | no disponible | Codigo de los autores |

No se dispone de datos comparativos detallados de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena exclusivamente con KTH Actions, por lo que su dominio esta limitado a acciones humanas en los escenarios de ese dataset; no generaliza a otros tipos de video.
- Alucinacion: como modelo generativo de video, puede producir fotogramas plausibles pero incorrectos; las metricas publicadas (MSE 47,65) reflejan error no despreciable.
- Limitaciones de contexto: ventana fija de 10 fotogramas de entrada y 20 de salida; no admite secuencias mas largas sin cambios en el codigo.
- Restricciones de licencia: los pesos son Apache-2.0, pero el dataset KTH Actions se declara de uso libre solo para fines no comerciales; conviene revisar esos terminos antes de cualquier uso comercial.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; los cambios o retiradas se gestionan mediante discusion en el repositorio.
- Metricas no re-medidas: los resultados de la tabla proceden de la documentacion de OpenSTL y no han sido re-evaluados en este espejo.
- Dependencias fragiles: requiere OpenSTL v0.3.0 y `timm<=0.6.11`, lo que puede complicar la integracion en entornos modernos.
- No apto para NLP ni para tareas de texto: carece de tokenizador, vocabulario y capacidades linguisticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_convlstm_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones vis-video: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
