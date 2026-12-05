# dronefreak/OpenSTL-human_simvp_mlpmixer_cos_ep50

## Resumen

OpenSTL-human_simvp_mlpmixer_cos_ep50 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos Human3.6M, publicado como espejo no oficial dentro del ecosistema OpenSTL. El modelo implementa la arquitectura SimVP combinada con bloques MLP-Mixer, y resuelve la tarea de forecasting de fotogramas: dado un historial de 4 fotogramas RGB de 256x256, predice los 4 fotogramas siguientes. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track); este repositorio concreto es un espejo mantenido por el usuario dronefreak.

El modelo tiene 46,97 millones de parametros y un coste computacional de 164 GFLOPs por inferencia, con una tasa de 34 FPS. Su relevancia es acotada pero clara: sirve como referencia reproducible para investigacion en prediccion de movimiento humano y como pieza de comparacion dentro del benchmark OpenSTL, no como modelo generativo de proposito general. No es un modelo de lenguaje ni procesa texto: es un modelo puramente visual y convolucional/MLP.

La ficha describe un artefacto de investigacion con licencia Apache-2.0 en el codigo y los pesos, pero con la advertencia de que los datos de entrenamiento (Human3.6M) tienen su propia licencia academica que puede restringir usos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + MLP-Mixer (red convolucional/MLP para prediccion espacio-temporal) |
| Parametros totales | 46.967.939 (46,97 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 x 3 x 256 x 256) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF/int8/int4) |
| Idiomas soportados | no disponible (modelo sin entrada de texto) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento con licencia academica propia |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 4 x 3 x 256 x 256 -> 4 x 3 x 256 x 256 |
| FLOPs | 164,0 |
| FPS | 34 |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un encoder convolucional que comprime la dimension espacial de cada fotograma, un modulo de traduccion temporal en el espacio latente y un decoder convolucional que reconstruye los fotogramas futuros. En esta variante, el modulo de traduccion se sustituye por bloques MLP-Mixer, que alternan mezclas de tokens (parches espaciales) y mezclas de canales mediante perceptrones multicapa. El resultado es una arquitectura sin atencion, mas ligera y con menor coste cuadratico que un transformer espacio-temporal equivalente.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre Human3.6M, un dataset de captura de movimiento humano con secuencias de video multi-camara. No se documenta en la informacion disponible el numero exacto de tokens o fotogramas vistos, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de vision de este tipo). La innovacion tecnica principal es la combinacion SimVP + MLP-Mixer dentro del benchmark OpenSTL, que permite comparar metodos de prediccion espacio-temporal bajo un protocolo comun.

## Capacidades

- Prediccion de video a corto plazo: dado un historial de 4 fotogramas, genera los 4 fotogramas siguientes.
- Forecasting de movimiento humano sobre secuencias de Human3.6M (poses, articulaciones y apariencia RGB).
- Modelado espacio-temporal sin mecanismos de atencion, con coste lineal respecto al numero de parches.
- Inferencia por lotes en GPU o CPU (se verifica forward en CPU con OpenSTL v0.3.0).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision de proposito general, audio ni otras modalidades.

## Casos de uso

- Investigacion en prediccion de video: usar el checkpoint como baseline reproducible en experimentos de forecasting espacio-temporal, comparando MSE, MAE, SSIM, PSNR y LPIPS bajo el protocolo OpenSTL.
- Prediccion de movimiento humano en entornos controlados: generar los siguientes 4 fotogramas de una secuencia de Human3.6M para estudiar la dinamica de poses y articulaciones en laboratorio.
- Reproduccion de resultados del benchmark: cargar los pesos con `openstl_hub.py` y validar las metricas publicadas (MSE 125,7; MAE 1511,9; SSIM 0,9819; PSNR 33,49; LPIPS 0,03417) sobre el split de test.
- Docencia y formacion: ejemplo didactico de arquitectura SimVP + MLP-Mixer y de como empaquetar un checkpoint de investigacion en safetensors con cargador propio.
- Prototipado de sistemas de anticipacion visual: experimentar con prediccion de fotogramas futuros en pipelines de vision por computador antes de escalar a modelos mayores.
- Comparacion de familias de modelos: usar este checkpoint como referencia de la familia MLP-Mixer frente a variantes convolucionales o basadas en atencion dentro de OpenSTL.
- Validacion de infraestructura de despliegue: probar cargas estrictas, conversiones de formato y forwards en CPU/GPU con un modelo de 47 M de parametros y 0,4 GB de repo.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 47,0 M | 164,0 | 34 | 125,7 | 1511,9 | 0,9819 | 33,49 | 0,03417 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos del benchmark (PredRNN, ConvLSTM, SimVP sin MLP-Mixer, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 47 M de parametros en fp32 (unos 188 MB de pesos). Con activaciones para un lote de 1 a 4 secuencias de 4 x 3 x 256 x 256, la VRAM necesaria es del orden de 1 a 2 GB, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se ha verificado forward en CPU. Para lotes grandes, una RTX 3060/4090 o una A100 aportan margen.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; el repositorio incluye `openstl_hub.py` como cargador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 34 FPS segun la model card; el coste es de 164 GFLOPs por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MLP-Mixer (este) | 46,97 M | 4 -> 4 fotogramas 256x256 | Prediccion de video | Apache-2.0 | Hugging Face (espejo) |
| SimVP (variante base OpenSTL) | no disponible en la informacion | 4 -> 4 fotogramas | Prediccion de video | Apache-2.0 | Repo OpenSTL |
| ConvLSTM (baseline OpenSTL) | no disponible en la informacion | 4 -> 4 fotogramas | Prediccion de video | Apache-2.0 | Repo OpenSTL |
| PredRNN (baseline OpenSTL) | no disponible en la informacion | 4 -> 4 fotogramas | Prediccion de video | Apache-2.0 | Repo OpenSTL |

No se dispone en la informacion proporcionada de cifras de parametros, contexto o rendimiento de las alternativas para completar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; los autores pueden solicitar cambios o retirada.
- Entrenado exclusivamente sobre Human3.6M: no generaliza a otros dominios de video sin reentrenamiento o fine-tuning.
- Human3.6M tiene su propia licencia academica tras registro; sus terminos pueden restringir el uso comercial de modelos derivados. Verificar antes de cualquier despliegue en produccion.
- Las metricas no han sido re-evaluadas en este repositorio; proceden de la documentacion de OpenSTL.
- No es un modelo generativo de proposito general: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de alucinacion visual: como todo modelo de prediccion, puede generar fotogramas plausibles pero incorrectos en secuencias con movimiento complejo o fuera de distribucion.
- Dependencia de versiones especificas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.
- No se documentan sesgos demograficos concretos, pero al entrenarse sobre Human3.6M (numero limitado de sujetos y escenarios de laboratorio) puede heredar sesgos de representacion del dataset.
- Ventana fija de 4 fotogramas de entrada: no admite contextos mas largos sin cambios en la arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_mlpmixer_cos_ep50
- Repositorio benchmark Human3.6M: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
