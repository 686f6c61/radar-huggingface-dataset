# dronefreak/OpenSTL-mmnist_cifar_simvp_incepu_one_ep200

## Resumen

OpenSTL-mmnist_cifar_simvp_incepu_one_ep200 es un checkpoint de prediccion espacio-temporal de video entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) y publicado como espejo no oficial en Hugging Face por el usuario dronefreak. Implementa la arquitectura SimVP con un encoder IncepU para la tarea de forecasting de 10 a 10 fotogramas sobre el benchmark sintetico Moving MNIST-CIFAR, con entradas y salidas de forma 10 x 3 x 64 x 64.

No es un modelo de lenguaje: es una red convolucional pura para prediccion de video, con 57,95 millones de parametros y 19,4 GFLOPs por inferencia. El checkpoint se entrena durante 200 epocas con schedule OneCycle y alcanza un MSE de 59,83, MAE de 214,54, SSIM de 0,9414 y PSNR de 24,15 sobre el conjunto de evaluacion del benchmark.

Su relevancia es acotada: sirve como referencia reproducible para investigacion en prediccion espacio-temporal y como ejemplo de integracion de OpenSTL con safetensors y Hugging Face Hub. No esta pensado para produccion ni para tareas genericas de vision-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder IncepU (CNN espacio-temporal) |
| Parametros totales | 57.947.395 (57,95 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| Entrada / salida | 10 x 3 x 64 x 64 → 10 x 3 x 64 x 64 |
| FLOPs | 19,4 G |
| FPS | 209 |
| Framework | PyTorch (OpenSTL v0.3.0) |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

SimVP es un modelo convolucional puro que sustituye los mecanismos de atencion por bloques de convolucion espacio-temporal. El encoder IncepU aplica modulos tipo Inception para extraer representaciones multi-escala de cada fotograma; el predictor intermedio modela la dinamica temporal y el decoder reconstruye los fotogramas futuros. La entrada es una secuencia de 10 imagenes RGB de 64 x 64 y la salida son los 10 fotogramas siguientes, con la misma forma.

El entrenamiento se realizo durante 200 epocas con schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintetico generado por OpenSTL combinando digitos de MNIST con imagenes de CIFAR-10. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint original proviene del release `mmnist-cifar-weights` del repositorio OpenSTL; este repo anade una copia bit-identica en safetensors, un `config.json` con hiperparametros, un script `openstl_hub.py` para carga estricta y un GIF de demostracion.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados.
- Forecasting espacio-temporal sobre secuencias sinteticas con movimiento de objetos y fondos variables.
- Reconstruccion de trayectorias de digitos y objetos sobre fondo CIFAR-10.
- Inferencia en CPU y GPU con carga estricta via `load_openstl`.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo thinking, vision-lenguaje, audio ni otras capacidades generativas fuera de video.

## Casos de uso

- Investigacion en prediccion espacio-temporal: sirve como baseline reproducible para comparar nuevas arquitecturas contra SimVP + IncepU en Moving MNIST-CIFAR, con metricas publicadas (MSE 59,83, SSIM 0,9414).
- Reproducibilidad de experimentos: el repo incluye el `.pth` original, el log de entrenamiento y una copia safetensors bit-identica, lo que permite verificar resultados sin depender del release de GitHub.
- Docencia y formacion: ejemplo didactico de pipeline completo de entrenamiento, evaluacion y publicacion de checkpoints con OpenSTL.
- Pruebas de integracion con safetensors y Hugging Face Hub: util para validar flujos de carga estricta y conversion de pesos en proyectos de vision.
- Benchmarking de hardware: con 19,4 GFLOPs y 209 FPS declarados, permite medir throughput de GPUs y CPUs en cargas convolucionales pequenas.
- Prototipado de sistemas de vigilancia o robotica a pequena escala: aunque limitado a 64 x 64 y 10 fotogramas, puede servir como prueba de concepto antes de escalar a modelos mayores.
- Generacion de secuencias sinteticas para data augmentation: los fotogramas predichos pueden usarse como datos adicionales en experimentos controlados.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 58,0 M | 19,4 G | 209 | 59,83 | 214,54 | 0,9414 | 24,15 |

Datos tomados de la documentacion de OpenSTL, no re-medidos en este repo. No se han publicado en la informacion disponible resultados comparativos con otros metodos (PredRNN, ConvLSTM, PhyDNet, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1 (57,95 M parametros ≈ 232 MB en FP32, mas activaciones de 10 x 3 x 64 x 64).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe holgadamente en GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, `timm<=0.6.11` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 209 FPS declarados por OpenSTL, no re-medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + IncepU (este) | 57,95 M | 10 → 10 fotogramas, 64 x 64 | Prediccion de video | Apache-2.0 | Hugging Face + GitHub OpenSTL |
| PredRNN | no disponible en la informacion | no disponible | Prediccion de video | no disponible | Repositorios academicos |
| ConvLSTM | no disponible en la informacion | no disponible | Prediccion de video | no disponible | Multiples implementaciones |
| PhyDNet | no disponible en la informacion | no disponible | Prediccion de video | no disponible | Repositorios academicos |

No se dispone en la informacion proporcionada de datos cuantitativos de estos modelos alternativos sobre Moving MNIST-CIFAR para una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no razona, no soporta agentes ni tool calling.
- Entrenado exclusivamente sobre Moving MNIST-CIFAR sintetico; no generaliza a video real sin reentrenamiento.
- Resolucion fija de 64 x 64 y ventana fija de 10 fotogramas; no admite otras formas de entrada sin cambios en la arquitectura.
- Metricas no re-evaluadas en este repo: los valores proceden de la documentacion de OpenSTL.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL.
- Riesgo de alucinacion en el sentido de generar fotogramas plausibles pero incorrectos en escenarios fuera de distribucion.
- Sesgos heredados del dataset: los digitos de MNIST y las clases de CIFAR-10 introducen sesgos de clase y de apariencia.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (MNIST, CIFAR-10) tienen sus propios terminos que pueden restringir ciertos usos.
- No apto para produccion en sistemas criticos sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_incepu_one_ep200
- Repo benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos original: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
