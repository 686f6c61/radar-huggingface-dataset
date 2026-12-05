# dronefreak/OpenSTL-human_simvp_hornet_cos_ep50

## Resumen

OpenSTL-human_simvp_hornet_cos_ep50 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos Human3.6M con la arquitectura SimVP combinada con bloques HorNet. No se trata de un modelo de lenguaje: es un modelo de vision por computador que recibe 4 fotogramas RGB de 256x256 y predice los 4 fotogramas siguientes. Lo publica el usuario dronefreak como espejo no oficial de los pesos oficiales del proyecto OpenSTL (CAIRI AI Lab, Westlake University), presentados en el paper de NeurIPS 2023 Datasets and Benchmarks Track.

El modelo resuelve la tarea de forecasting de movimiento humano: dado un breve historial de video, genera una continuacion plausible de la secuencia. Es relevante como referencia reproducible para investigacion en prediccion de video, ya que el repositorio incluye pesos en safetensors bit-identicos al .pth original, configuracion reconstruida desde el log de entrenamiento y un script de carga estricto verificado con OpenSTL v0.3.0.

Con 28,12 millones de parametros y un repositorio de 0,2 GB, es un modelo ligero y facil de ejecutar en CPU o GPU consumer. Su utilidad practica esta acotada al dominio de Human3.6M (captura de movimiento en interiores) y a la ventana fija de 4 a 4 fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + HorNet (CNN espacio-temporal con bloques HorNet) |
| Parametros totales | 28.117.635 (28,12 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada y 4 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (los datos de entrenamiento tienen terminos propios) |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 4 x 3 x 256 x 256 → 4 x 3 x 256 x 256 |
| FLOPs | 143,0 |
| FPS | 33 |
| Epocas de entrenamiento | 50, con schedule coseno |

## Arquitectura y entrenamiento

SimVP es un modelo convolucional puro de prediccion espacio-temporal que evita el uso de transformers o recurrencias: codifica cada fotograma de forma independiente, agrega la informacion temporal mediante un modulo de traduccion y decodifica la secuencia futura. En esta variante, los bloques de la parte de traduccion se sustituyen por HorNet, que introduce convoluciones con kernel de alto orden (gnConv) para capturar dependencias espaciales de mayor alcance con coste cuadratico en lugar de lineal. El resultado es un modelo de 28,12 M de parametros y 143,0 FLOPs por inferencia.

El entrenamiento se realizo sobre Human3.6M (Ionescu et al., TPAMI 2014), un conjunto de captura de movimiento humano en interiores con licencia academica propia. Se entrenaron 50 epocas con schedule coseno; la configuracion exacta se reconstruyo desde el log de entrenamiento incluido en el repositorio. No se especifica en la informacion disponible el numero de tokens ni la composicion detallada del dataset mas alla del benchmark Human3.6M. No hay indicios de RLHF ni DPO, ya que no es un modelo generativo de lenguaje.

## Capacidades

- Prediccion de video a corto plazo: genera 4 fotogramas futuros a partir de 4 fotogramas observados en resolucion 256x256.
- Forecasting de movimiento humano: especializado en secuencias de personas capturadas en el dataset Human3.6M.
- Inferencia determinista: produce una unica prediccion por entrada, sin muestreo estocastico.
- Ejecucion en CPU y GPU: verificado un forward pass estricto en CPU con OpenSTL v0.3.0.
- Carga reproducible: safetensors bit-identico al .pth original, con prefijo DDP `module.` eliminado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en prediccion de video: sirve como baseline reproducible para comparar metodos espacio-temporales sobre Human3.6M con metricas MSE, MAE, SSIM, PSNR y LPIPS ya publicadas.
- Reproduccion de experimentos: el repositorio incluye config.json, log de entrenamiento y loader estricto, lo que permite replicar la inferencia sin reentrenar.
- Evaluacion de arquitecturas HorNet: util para medir el efecto de los bloques gnConv frente a SimVP clasico en tareas de forecasting.
- Prototipado de sistemas de seguimiento de movimiento: en entornos controlados de captura, puede anticipar la pose a muy corto plazo (4 fotogramas).
- Docencia y divulgacion: modelo pequeno que cabe en cualquier portatil y permite demostrar prediccion espacio-temporal sin infraestructura pesada.
- Benchmark de pipelines de inferencia: con 33 FPS y 143 FLOPs, es adecuado para medir latencia de frameworks (PyTorch, ONNX, TensorRT) en tareas de vision.
- Validacion de tecnicas de empaquetado de pesos: el round trip safetensors bit-exacto lo hace util para probar herramientas de conversion y verificacion de integridad.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 28,1 M | 143,0 | 33 | 118,1 | 1481,1 | 0,9824 | 33,73 | 0,03333 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints de OpenSTL ni con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un batch de 1 (28 M de parametros y tensores de 4x3x256x256).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0 y timm<=0.6.11; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 33 FPS segun la documentacion de OpenSTL; no se han re-medido en este repositorio.
- Almacenamiento: repositorio de 0,2 GB, con pesos en safetensors y .pth duplicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + HorNet (este) | 28,12 M | 4 → 4 fotogramas 256x256 | Prediccion de video en Human3.6M | Apache-2.0 | Hugging Face (espejo no oficial) |
| SimVP clasico (OpenSTL) | no disponible en esta ficha | 4 → 4 fotogramas | Prediccion de video | Apache-2.0 | Repositorio OpenSTL |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en esta ficha | 4 → 4 fotogramas | Prediccion de video | Apache-2.0 | Repositorio OpenSTL |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre Human3.6M; no generaliza a otros dominios de video sin reentrenamiento.
- Ventana fija: solo acepta 4 fotogramas de entrada y produce 4 de salida; no admite contextos variables.
- Sin capacidades linguisticas ni de razonamiento: no es un modelo de chat, codigo ni agentes.
- Riesgo de predicciones borrosas o desviadas en movimientos rapidos o poses no vistas, habitual en forecasting a corto plazo.
- Sesgos derivados del dataset: Human3.6M contiene un numero limitado de sujetos, acciones y condiciones de iluminacion, lo que puede introducir sesgos de dominio.
- Licencia de datos: aunque el codigo y los pesos son Apache-2.0, Human3.6M tiene licencia academica propia que puede restringir usos comerciales; es necesario revisarla antes de desplegar.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado en este repositorio.
- Sin cuantizaciones publicadas: no hay versiones GGUF, ONNX ni INT8 verificadas en la informacion disponible.
- Sin garantias de produccion: no se documentan pruebas de robustez, latencia en distintos hardware ni comportamiento con batches grandes.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_hornet_cos_ep50
- Repositorio benchmark Human3.6M (espejo): https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos oficiales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
