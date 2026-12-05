# dronefreak/OpenSTL-fmnist_convlstm_l_one_ep200

## Resumen

OpenSTL ConvLSTM-L sobre Moving Fashion-MNIST es un checkpoint de prediccion espacio-temporal de video entrenado dentro del benchmark OpenSTL (CAIRI AI Lab, Westlake University), presentado en el track de datasets y benchmarks de NeurIPS 2023. No es un modelo de lenguaje: es una red convolucional recurrente (ConvLSTM-L) que recibe 10 fotogramas de 64x64 en escala de grises y predice los 10 fotogramas siguientes. El repositorio de Hugging Face es un mirror no oficial del peso `fmnist_convlstm_l_one_ep200.pth` publicado en el release `mfmnist-weights` del repositorio oficial de OpenSTL, convertido a safetensors de forma bit-exacta y acompanado de un `config.json` con los hiperparametros registrados y un cargador (`openstl_hub.py`).

El modelo tiene 33.782.784 parametros (33,78 M) y una carga computacional de 127,0 GFLOPs por muestra segun la documentacion de OpenSTL. Su interes es acotado y muy especifico: sirve como referencia reproducible de la familia ConvLSTM-L en la tarea Moving Fashion-MNIST, util para validar implementaciones, comparar metodos de prediccion espacio-temporal y estudiar el comportamiento de arquitecturas recurrentes convolucionales en secuencias sinteticas de digitos y prendas en movimiento.

No debe confundirse con un modelo generativo de proposito general: no procesa texto, no tiene ventana de contexto en tokens ni soporta tool calling. Su relevancia actual es la de un artefacto de investigacion empaquetado de forma limpia (safetensors, licencia Apache-2.0, carga estricta verificada con OpenSTL v0.3.0), no la de un componente listo para producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM-L (red convolucional recurrente espacio-temporal, reimplementacion de OpenSTL) |
| Parametros totales | 33.782.784 (33,78 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x64x64 y salida de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas; el repo solo incluye pesos en safetensors y el .pth original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (los datos de entrenamiento tienen sus propios terminos) |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`fmnist_convlstm_l_one_ep200.pth`) |

## Arquitectura y entrenamiento

ConvLSTM-L es una pila de celdas LSTM en las que las operaciones de puerta se implementan como convoluciones en lugar de productos matriciales densos, de modo que la recurrencia preserva la estructura espacial de cada fotograma. La variante "L" corresponde a la configuracion grande dentro de la familia ConvLSTM de OpenSTL. El modelo opera sobre tensores de forma `(batch, 10, 1, 64, 64)` y devuelve `(batch, 10, 1, 64, 64)`; la prediccion se obtiene con el metodo interno `_predict(x, y)`, donde `y` es un tensor de ceros de la misma forma que la salida esperada.

El entrenamiento se realizo durante 200 epocas con planificador OneCycle sobre Moving Fashion-MNIST, un dataset sintetico derivado de Fashion-MNIST (Xiao et al., 2017) en el que las imagenes se desplazan para generar secuencias. No se documentan en la informacion disponible el numero exacto de tokens o muestras, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica relevante no esta en el modelo en si, sino en el empaquetado: conversion bit-exacta a safetensors, reconstruccion de los argumentos del modelo a partir del log de entrenamiento, carga estricta verificada y forward pass en CPU comprobado con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera los 10 fotogramas siguientes a partir de 10 fotogramas observados de 64x64 en escala de grises.
- Prediccion espacio-temporal determinista: salida continua en el espacio de pixeles, sin muestreo estocastico.
- Modelado de movimiento: aprende desplazamientos y trayectorias de objetos sinteticos (prendas de vestir en movimiento) sobre fondo uniforme.
- Carga reproducible: `openstl_hub.py` reconstruye la configuracion desde el log y realiza carga estricta de pesos.
- Compatibilidad con el ecosistema OpenSTL: se integra con la API de metodos del benchmark (`_predict`) y con la version OpenSTLv0.3.0.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, texto, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Validacion de implementaciones de ConvLSTM: sirve como referencia numerica para comprobar que una reimplementacion propia reproduce la metrica publicada (MSE 25,51, MAE 104,85, SSIM 0,8928, PSNR 22,67) sobre Moving Fashion-MNIST.
- Reproduccion de benchmarks academicos: permite replicar la fila de ConvLSTM-L a 200 epocas en la tabla de OpenSTL sin depender del release original de GitHub.
- Baseline en investigacion de prediccion espacio-temporal: punto de comparacion para metodos mas recientes (Transformers espacio-temporales, modelos difusivos de video) en una tarea sintetica y de bajo coste.
- Docencia y divulgacion: ejemplo minimo y ejecutable en CPU de una arquitectura recurrente convolucional, con pesos pequenos (0,3 GB de repo) y carga en pocas lineas.
- Pruebas de pipelines de inferencia de video: al tener forma de entrada y salida fija, es util para validar preprocesado, batching y postprocesado de secuencias en entornos de prueba.
- Estudio de degradacion temporal: analisis de como se acumula el error a lo largo de los 10 fotogramas predichos, util para investigar estrategias de prediccion autoregresiva.
- Verificacion de integridad de artefactos: el round trip bit-exacto a safetensors y los SHA-256 publicados permiten usarlo como caso de prueba en sistemas de gestion de modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del mirror:

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 33,8 M | 127,0 G | 50 | 25,51 | 104,85 | 0,8928 | 22,67 |

No se han publicado en la informacion disponible resultados comparativos adicionales (por ejemplo, frente a otros metodos de OpenSTL en el mismo dataset) ni metricas desagregadas por horizonte de prediccion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 33,78 M de parametros en fp32 los pesos ocupan aproximadamente 135 MB, y el estado recurrente y las activaciones para un batch pequeno anaden decenas de MB. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no se requiere GPU dedicada; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El forward pass de verificacion se ejecuto en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con soporte CUDA (GTX 1650 en adelante).
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` y OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`, con `timm<=0.6.11`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 50 FPS segun la tabla de OpenSTL (no re-medido). La latencia por muestra depende del hardware; en CPU es viable para pruebas, en GPU es del orden de milisegundos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros metodos de OpenSTL sobre Moving Fashion-MNIST para establecer una comparativa numerica fiable. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (prediccion espacio-temporal), sin cifras de rendimiento:

| Modelo | Parametros | Contexto de entrada | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL ConvLSTM-L (este) | 33,78 M | 10x1x64x64 | RNN convolucional | Apache-2.0 | Hugging Face (mirror) y release de GitHub |
| Otros metodos de OpenSTL (p. ej. SimVP, PredRNN, PhyDNet) | no disponible | 10x1x64x64 | CNN, RNN o hibridos | Apache-2.0 | Repositorio OpenSTL |
| Modelos generativos de video de proposito general | ordenes de magnitud superiores | variable | difusion o transformer | variable | no comparable en esta tarea |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre Moving Fashion-MNIST sintetico; no generaliza a video real, color, alta resolucion ni escenas complejas.
- Entrada y salida fijas: 10 fotogramas de 1x64x64; no admite otras resoluciones ni longitudes sin cambios en la arquitectura.
- Sin capacidades linguisticas ni multimodales: no procesa texto, audio ni imagenes individuales fuera de la secuencia.
- Riesgo de alucinacion en sentido figurado: al ser un modelo determinista de regresion de pixeles, el error se manifiesta como desenfoque y deriva temporal, no como contenido inventado; el error se acumula en predicciones autoregresivas.
- Sesgos: los heredados de Fashion-MNIST (clases y apariencias limitadas) y del proceso de sintesis de movimiento; no se documenta un analisis de sesgos.
- Licencia: Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento tienen sus propios terminos, que pueden restringir algunos usos; conviene revisarlos antes de un uso comercial.
- Mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se re-evaluaron y podrian diferir de las del release original.
- Mantenimiento incierto: el repositorio registra 0 descargas y 0 likes, y las fechas de creacion y actualizacion son de diciembre de 2026; no hay garantia de soporte ni de actualizaciones.
- Dependencias fragiles: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_convlstm_l_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mfmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Rama de codigo OpenSTLv0.3.0: https://github.com/chengtan9907/OpenSTL/tree/OpenSTLv0.3.0
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset Fashion-MNIST (Xiao et al., 2017): no disponible en la informacion proporcionada
