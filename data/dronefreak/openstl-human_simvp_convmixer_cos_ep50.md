# dronefreak/OpenSTL-human_simvp_convmixer_cos_ep50

## Resumen

OpenSTL SimVP + ConvMixer para Human3.6M es un checkpoint de prediccion espacio-temporal de fotogramas de video, no un modelo de lenguaje. Se trata de una réplica no oficial (mirror) del peso `human_simvp_convmixer_cos_ep50.pth` publicado en el release `human-weights` del repositorio OpenSTL, mantenido por el CAIRI AI Lab de la Westlake University y presentado en el paper "OpenSTL: A Comprehensive Benchmark of Spatio-Temporal Predictive Learning" (NeurIPS 2023 Datasets and Benchmarks Track).

El modelo resuelve la tarea de forecasting de video: dado un clip de 4 fotogramas RGB de 256x256, predice los 4 fotogramas siguientes. La arquitectura combina SimVP (una red convolucional pura para prediccion espacio-temporal, sin atención) con bloques ConvMixer en el encoder, y se ha entrenado durante 50 épocas con schedule coseno sobre el dataset Human3.6M (Ionescu et al., TPAMI 2014), un corpus de captura de movimiento humano con video multi-cámara.

Su relevancia es acotada y muy específica: sirve como referencia reproducible para experimentos de prediccion de movimiento humano, para comparar variantes de OpenSTL o como componente de pipelines de investigación en vision por computador. Con 3,13 M de parámetros y 39,4 FLOPs, es un modelo minúsculo que no compite en la categoría de los LLM ni de los modelos generativos de video a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ConvMixer (CNN pura, sin atención) |
| Parametros totales | 3.149.571 (3,13 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 x 3 x 256 x 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| FLOPs | 39,4 |
| FPS | 84 |
| Entrada / salida | 4 x 3 x 256 x 256 → 4 x 3 x 256 x 256 |
| Entrenamiento | 50 epocas, schedule coseno |
| Dataset | Human3.6M |

## Arquitectura y entrenamiento

SimVP es una arquitectura convolucional pura para prediccion espacio-temporal que prescinde de mecanismos de atencion. El encoder comprime la dimension espacial y expande la de canales; el modulo de traduccion, en esta variante, incorpora bloques ConvMixer (convoluciones depthwise y pointwise con mezcla de canales) para modelar dependencias temporales; el decoder reconstruye los fotogramas futuros. La entrada son 4 fotogramas RGB de 256x256 y la salida son los 4 fotogramas siguientes, en un esquema 4 → 4.

El entrenamiento se realizo sobre Human3.6M durante 50 épocas con un schedule de learning rate coseno. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de su origen (captura de movimiento humano multi-vista). No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision predictiva. La innovacion tecnica destacable es precisamente la simplicidad: un modelo convolucional de 3,13 M de parametros que alcanza SSIM 0,9822 y PSNR 33,67 en el benchmark, sin atención ni mecanismos recurrentes.

## Capacidades

- Prediccion de fotogramas futuros de video (video prediction) en el dominio de movimiento humano.
- Forecasting espacio-temporal con ventana fija de 4 fotogramas de entrada y 4 de salida.
- Procesamiento de video RGB a resolucion 256x256 con 3 canales.
- Inferencia rápida en CPU y GPU: 84 FPS segun la documentacion de OpenSTL.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video.

## Casos de uso

- Investigacion en prediccion de movimiento humano: el checkpoint sirve como baseline reproducible para comparar variantes de SimVP, ConvMixer u otras arquitecturas de OpenSTL sobre Human3.6M con la misma configuracion 4 → 4.
- Reproduccion de resultados del benchmark OpenSTL: al ser un mirror con safetensors bit-identico y loader `openstl_hub.py`, permite validar las metricas publicadas (MSE 115,8, MAE 1527,4, SSIM 0,9822, PSNR 33,67, LPIPS 0,03436) sin depender del .pth original.
- Prototipado de sistemas de analisis de video deportivo o biomecanico: predice la evolucion inmediata de una secuencia de movimiento para detectar anomalías posturales o anticipar trayectorias en clips cortos.
- Componente en pipelines de aumentacion de datos de video: genera fotogramas futuros plausibles para enriquecer datasets de captura de movimiento con escasez de muestras.
- Educacion y docencia en vision por computador: modelo pequeno (3,13 M de parametros) que cabe en cualquier GPU consumer y permite experimentar con forecasting espacio-temporal sin infraestructura pesada.
- Pruebas de integracion de OpenSTL v0.3.0: el repo incluye `config.json` reconstruido desde el log y verificacion de carga estricta en CPU, util para validar entornos antes de lanzar entrenamientos mayores.
- Benchmarking de eficiencia: con 39,4 FLOPs y 84 FPS, sirve como referencia de latencia para comparar metodos de prediccion de video en entornos de produccion con requisitos de tiempo real.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del mirror):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 3,1M | 39,4 | 84 | 115,8 | 1527,4 | 0,9822 | 33,67 | 0,03436 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos del benchmark OpenSTL (PredRNN, MIM, PhyDNet, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con precision FP32; el modelo tiene 3,13 M de parametros y procesa clips de 4 x 3 x 256 x 256, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100). No requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido en el repo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo). Requiere OpenSTL v0.3.0 y `timm<=0.6.11`.
- Latencia y throughput: 84 FPS segun la documentacion de OpenSTL; el forward pass en CPU esta verificado por el autor del mirror.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ConvMixer (este) | 3,13 M | 4 → 4 fotogramas 256x256 | Prediccion de video en Human3.6M | Apache-2.0 | Hugging Face (mirror) |
| Otras variantes OpenSTL (SimVP, PredRNN, MIM, PhyDNet) | no disponible en la informacion | 4 → 4 fotogramas | Prediccion espacio-temporal | Apache-2.0 | Repo OpenSTL |
| Modelos generativos de video a gran escala (p. ej. difusion) | ordenes de magnitud superior | variable | Generacion de video | variable | variable |

La comparacion con alternativas de la misma categoria queda limitada: la informacion proporcionada no incluye metricas de otros metodos de OpenSTL para el mismo split, por lo que no es posible establecer una comparativa numerica fiable. Frente a modelos generativos de video modernos, este checkpoint es varios ordenes de magnitud mas pequeno y esta especializado en un unico dominio (movimiento humano sobre Human3.6M).

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre Human3.6M; el rendimiento fuera de escenas de movimiento humano con camaras y condiciones similares sera degradado.
- Ventana fija: solo acepta 4 fotogramas de entrada y produce 4 de salida a 256x256; no admite contexto variable ni resoluciones distintas sin reentrenamiento.
- Sin capacidades linguisticas ni multimodales mas alla del video; no es utilizable como asistente, chatbot ni para tareas de texto.
- Riesgo de alucinacion visual: como todo modelo predictivo, puede generar fotogramas futuros plausibles pero incorrectos cuando el movimiento es ambiguo o poco representado en el dataset.
- Licencia del modelo Apache-2.0, pero los datos de entrenamiento (Human3.6M) tienen su propia licencia academica tras registro que puede restringir usos comerciales; es imprescindible revisarla antes de cualquier despliegue en produccion.
- Mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del mirror.
- Repo practicamente vacio en cuanto a adopcion: 0 descargas y 0 likes en el momento de la consulta, sin garantias de mantenimiento.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`, lo que puede complicar la integracion en entornos con dependencias mas recientes.
- Sin cuantizaciones publicadas ni soporte para runtimes de inferencia optimizados (ONNX, TensorRT, etc.) documentado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_convmixer_cos_ep50
- Repo benchmark Human3.6M en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL (GitHub): https://github.com/chengtan9907/OpenSTL
- Release de pesos `human-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
