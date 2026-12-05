# dronefreak/OpenSTL-kitticaltech_simvp_incepu_one_ep100

## Resumen

OpenSTL-kitticaltech_simvp_incepu_one_ep100 es un checkpoint de prediccion espacio-temporal de video entrenado con el metodo SimVP + IncepU dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado originalmente en NeurIPS 2023 (Datasets and Benchmarks Track). El modelo resuelve una tarea concreta de forecasting visual: dado un historico de 10 fotogramas consecutivos de 3x128x160 pixeles, predice el siguiente fotograma de la secuencia. Con 8,60 millones de parametros, es un modelo compacto pensado para experimentacion academica y validacion de metodos, no para generacion de video de proposito general.

Este repositorio es un espejo no oficial del checkpoint `kitticaltech_simvp_incepu_one_ep100.pth` de la release `kitti-weights` de OpenSTL, convertido a safetensors con verificacion bit a bit y acompanado de un cargador (`openstl_hub.py`) y del `config.json` reconstruido a partir del log de entrenamiento. La relevancia practica es acotada: sirve como referencia reproducible del resultado de SimVP con backbone IncepU en el benchmark KITTI a Caltech Pedestrian, y como punto de partida para quien quiera evaluar o reutilizar el modelo sin depender de pesos `.pth` sueltos.

La arquitectura es un modelo convolucional puro de prediccion espacio-temporal (no un transformer ni un LLM), entrenado 100 epocas con schedule OneCycle sobre KITTI raw y evaluado sobre Caltech Pedestrian. La licencia del codigo y los pesos es Apache-2.0, pero los datos de entrenamiento (KITTI) tienen terminos no comerciales que condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone IncepU (convolucional espacio-temporal) |
| Parametros totales | 8.601.923 (8,60 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 3x128x160 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento con terminos propios |
| Formato de pesos | safetensors, `.pth` (PyTorch), `config.json`, `openstl_hub.py` |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video puramente convolucional que aprende la dinamica espacio-temporal sin recurrencia ni atencion explicita. La variante IncepU sustituye el encoder/decoder por bloques de tipo Inception, combinando convoluciones de distintos tamanos de kernel para capturar patrones a varias escalas espaciales. La forma de entrada es `10 x 3 x 128 x 160` (10 fotogramas observados) y la salida es `1 x 3 x 128 x 160` (un fotograma predicho). El modelo consume 60,6 GFLOPs por inferencia y alcanza 57 FPS segun la documentacion de OpenSTL.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) y la evaluacion se hace sobre Caltech Pedestrian (Dollar et al., CVPR 2009). No se documentan en la informacion disponible fases de RLHF, DPO ni tecnicas de decodificacion especulativa; es un modelo supervisado de regresion de fotogramas. La innovacion tecnica principal del metodo es el diseno de un predictor espacio-temporal eficiente y facil de entrenar, que en el paper de OpenSTL se presenta como baseline solido frente a arquitecturas recurrentes y transformer.

## Capacidades

- Prediccion del siguiente fotograma en secuencias de video de conduccion y escenas urbanas.
- Forecasting espacio-temporal con entrada fija de 10 fotogramas y salida de 1 fotograma.
- Modelado de movimiento de peatones y trafico en el dominio KITTI/Caltech Pedestrian.
- Inferencia en CPU y GPU con un coste computacional bajo (60,6 GFLOPs, 57 FPS).
- Carga estricta y reproducible mediante `openstl_hub.py` y OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en prediccion de video: sirve como baseline reproducible para comparar nuevos metodos de forecasting espacio-temporal contra SimVP + IncepU en el benchmark KITTI a Caltech Pedestrian.
- Validacion de pipelines de OpenSTL: el cargador `openstl_hub.py` y el `config.json` permiten reconstruir el modelo y verificar la carga estricta en entornos de CI sin depender de pesos `.pth` sueltos.
- Prototipado de sistemas de anticipacion de movimiento en conduccion: el modelo predice el siguiente fotograma de una escena viaria, util para experimentar con deteccion temprana de peatones en entornos simulados.
- Docencia y divulgacion: con 8,60 M de parametros y 57 FPS, es adecuado para demostrar conceptos de prediccion espacio-temporal en cursos de vision por computador.
- Reproducibilidad academica: permite replicar los resultados reportados en el paper de OpenSTL sin reentrenar, usando el checkpoint original y el log de entrenamiento incluidos.
- Evaluacion de robustez de modelos convolucionales: al ser un modelo pequeno y rapido, facilita experimentos de ablacion sobre preprocesado, normalizacion y resolucion de entrada.
- Integracion en demos de video: el GIF incluido y la inferencia ligera permiten montar visualizaciones comparativas de ground truth frente a prediccion en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint de 100 epocas (no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 8,6 M | 60,6 G | 57 | 160,2 | 1690,8 | 0,9338 | 26,81 | 0,06755 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB con los pesos en precision original (8,60 M de parametros y entradas de 10x3x128x160); no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para ejecutarse tambien en CPU. No requiere A100 ni H100.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, `huggingface_hub` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 57 FPS y 60,6 GFLOPs por inferencia segun la documentacion de OpenSTL; no se han re-medido en este repositorio.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros checkpoints de OpenSTL ni de modelos comparables de prediccion espacio-temporal con los que establecer una comparativa cuantitativa fiable. La comparativa queda como no disponible.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no razona, no soporta tool calling ni agentes; no debe evaluarse como un LLM.
- Dominio restringido: entrenado en KITTI raw y evaluado en Caltech Pedestrian; el rendimiento fuera de escenas de conduccion y peatones no esta garantizado.
- Entrada fija: requiere exactamente 10 fotogramas de 3x128x160; no admite contextos variables ni resoluciones arbitrarias sin reentrenamiento.
- Predice un unico fotograma futuro; no es un generador de video de secuencias largas.
- Riesgo de alucinacion visual: como todo modelo de prediccion, puede generar fotogramas plausibles pero incorrectos en escenas complejas o con oclusiones.
- Restriccion de licencia para uso comercial: aunque los pesos son Apache-2.0, los datos de entrenamiento KITTI son no comerciales (CC BY-NC-SA 3.0), por lo que conviene revisar esos terminos antes de cualquier uso comercial.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas, solo se ha verificado la carga estricta y el round trip bit a bit.
- Dependencia de versiones: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta.
- Sin informacion sobre sesgos demograficos o geograficos mas alla del dominio de los datasets de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_incepu_one_ep100
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KITTI: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- GIF de ejemplo: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_incepu_one_ep100/resolve/main/assets/kitticaltech_SimVP_IncepU.gif
