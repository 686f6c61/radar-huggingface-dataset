# dronefreak/OpenSTL-kth20_dmvfn_one_ep100

## Resumen

OpenSTL DMVFN para KTH Actions (10 a 20 fotogramas) es un checkpoint de prediccion espacio-temporal de video, no un modelo de lenguaje. Se trata de una copia no oficial en safetensors del peso `kth20_dmvfn_one_ep100.pth` publicado por el equipo de OpenSTL (CAIRI AI Lab, Westlake University) en el release `kth20-weights`. El modelo implementa DMVFN (Deformable Motion Video Frame Network), un metodo de prediccion de video que deforma y agrega caracteristicas espacio-temporales para generar los fotogramas siguientes a partir de una secuencia de entrada.

El checkpoint resuelve una tarea concreta de pronostico espacio-temporal: dado un clip de 10 fotogramas de 128x128 en escala de grises (acciones humanas del dataset KTH), predecir el siguiente fotograma y, encadenando la prediccion, completar hasta 20 fotogramas. Con 3,52 millones de parametros y 0,88 GFLOPs, es un modelo extremadamente ligero pensado como referencia de benchmark, no como sistema de produccion.

Su relevancia es la de un artefacto de investigacion reproducible: permite cargar el modelo con OpenSTL v0.3.0, verificar la carga estricta y ejecutar inferencia en CPU, sirviendo como linea base para comparar metodos de prediccion de video. No es un modelo conversacional ni tiene capacidades de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DMVFN (Deformable Motion Video Frame Network), red convolucional espacio-temporal con deformacion de caracteristicas |
| Parametros totales | 3.522.922 (3,52 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 fotogramas x 1 canal x 128 x 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (pesos); dataset KTH con terminos propios, gratuito solo para uso no comercial |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 10 x 1 x 128 x 128 de entrada; 1 x 1 x 128 x 128 de salida por fotograma |
| FLOPs | 0,88 G |
| FPS | 727 |
| Entrenamiento | 100 epocas, schedule OneCycle |

## Arquitectura y entrenamiento

DMVFN es una red neuronal convolucional para prediccion de video que combina modulos de deformacion de caracteristicas con agregacion temporal. El checkpoint corresponde a la reimplementacion de DMVFN incluida en OpenSTL, el benchmark de aprendizaje predictivo espacio-temporal publicado en NeurIPS 2023 (Datasets and Benchmarks Track). La red opera sobre clips de 10 fotogramas monocromo de 128x128 y produce el siguiente fotograma; la prediccion multi-paso se obtiene realimentando la salida.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre el dataset KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), que contiene acciones humanas como caminar, correr, saludar o boxear. No se documentan en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de su origen. El wrapper de entrenamiento de DMVFN descarga VGG19 para la funcion de perdida, aunque el checkpoint distribuido solo contiene la red, no el wrapper.

La innovacion tecnica principal es el uso de deformacion de caracteristicas para alinear movimientos entre fotogramas, lo que permite capturar movimiento humano con un numero muy reducido de parametros. El mirror anade `model.safetensors` sin el prefijo `module.` de DDP, un `config.json` con los hiperparametros registrados, un loader `openstl_hub.py` y verifica carga estricta y forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera el siguiente fotograma a partir de 10 fotogramas de entrada y permite encadenar predicciones hasta 20 fotogramas.
- Pronostico espacio-temporal de movimiento humano en clips monocromo de 128x128.
- Inferencia en CPU: el forward pass funciona sin GPU, lo que facilita la reproducibilidad.
- Carga estricta verificada con OpenSTL v0.3.0 y round trip bit-exacto a safetensors.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del video.

## Casos de uso

- Linea base de benchmark en investigacion: sirve para comparar nuevos metodos de prediccion de video contra DMVFN sobre KTH con metricas MSE, MAE, SSIM, PSNR y LPIPS ya reportadas.
- Reproducibilidad de experimentos: el loader `openstl_hub.py` y el `config.json` permiten reconstruir la red y verificar resultados sin depender del `.pth` original.
- Prototipado de prediccion de movimiento en entornos con recursos limitados: con 3,52 M de parametros y 0,88 GFLOPs se puede ejecutar en CPU o en GPUs de gama baja para pruebas de concepto.
- Docencia y demostraciones: el GIF incluido y la simplicidad del pipeline permiten ilustrar prediccion espacio-temporal en clases o tutoriales.
- Validacion de pipelines de conversion de pesos: el mirror es util para probar flujos de conversion `.pth` a safetensors con carga estricta y verificacion SHA-256.
- Investigacion sobre acciones humanas: permite estudiar el comportamiento de un modelo convolucional ligero en secuencias de KTH antes de escalar a arquitecturas mayores.
- Pruebas de integracion en OpenSTL: sirve para validar la version v0.3.0 del framework y sus utilidades de carga desde Hugging Face.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos por el autor del mirror):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 3,5 M | 0,88 G | 727 | 59,61 | 413,2 | 0,8976 | 26,65 | 0,12842 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de memoria es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 727 FPS reportados en la documentacion de OpenSTL; el forward en CPU es viable para pruebas puntuales.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros checkpoints de OpenSTL (por ejemplo, variantes ConvLSTM, PredRNN o SimVP sobre KTH) que permitan una comparativa numerica fiable. Los resultados de DMVFN frente a otros metodos del benchmark OpenSTL estan en el paper original, pero no se incluyen aqui.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenSTL DMVFN KTH 10→20 | 3,52 M | 10 x 1 x 128 x 128 | Apache-2.0 (pesos) | Hugging Face (mirror) |
| Otros metodos OpenSTL sobre KTH | no disponible | no disponible | Apache-2.0 | no disponible |
| Alternativas fuera de OpenSTL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidades conversacionales.
- Dominio muy restringido: entrenado solo sobre KTH Actions, con clips monocromo de 128x128 y acciones humanas; no generaliza a otros dominios de video sin reentrenamiento.
- Prediccion a corto plazo: el horizonte practico es de 10 fotogramas adicionales; el error se acumula al realimentar predicciones.
- Licencia del dataset: los autores de KTH declaran el dataset gratuito solo para uso no comercial, por lo que el uso comercial de estos pesos debe revisarse con cuidado pese a la licencia Apache-2.0 del codigo.
- Mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- Riesgo de alucinacion en el sentido de predicciones visuales inexactas: el modelo puede generar fotogramas plausibles pero incorrectos, especialmente en movimientos rapidos o poco representados.
- Sin soporte documentado de cuantizacion ni de despliegue en frameworks de servido de modelos de lenguaje.
- Dependencia de version: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_dmvfn_one_ep100
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KTH: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
