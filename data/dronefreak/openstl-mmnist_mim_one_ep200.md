# dronefreak/OpenSTL-mmnist_mim_one_ep200

## Resumen

OpenSTL-mmnist_mim_one_ep200 es un checkpoint de prediccion espacio-temporal entrenado con el metodo MIM (Memory In Memory) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea concreta de video-prediction: dado un clip de 10 fotogramas de 64x64 píxeles en escala de grises (Moving MNIST), generar los 10 fotogramas siguientes. No es un modelo de lenguaje ni un modelo generativo de proposito general; es una red neuronal convolucional recurrente especializada en forecasting de secuencias visuales sinteticas.

El repositorio es un espejo no oficial creado por el usuario dronefreak que convierte el peso original `mmnist_mim_one_ep200.pth` de la release `mmnist-weights` de OpenSTL a formato safetensors, con verificacion de round-trip bit a bit y carga estricta en OpenSTL v0.3.0. Incluye ademas `config.json` con los hiperparametros registrados y un loader (`openstl_hub.py`) que reconstruye el modelo a partir del log de entrenamiento.

Con 38,04 millones de parametros y un tamano de repo de 0,3 GB, es un modelo pequeno pensado para investigacion y reproduccion de benchmarks, no para despliegue en produccion. Su relevancia es acotada: sirve como referencia reproducible del metodo MIM en Moving MNIST y como ejemplo de empaquetado correcto de checkpoints de investigacion en el ecosistema Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), red convolucional recurrente espacio-temporal (implementacion de OpenSTL) |
| Parametros totales | 38.043.648 (38,04 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x64x64 y salida de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_mim_one_ep200.pth`) |

## Arquitectura y entrenamiento

MIM (Memory In Memory) es una arquitectura recurrente convolucional disenada para prediccion espacio-temporal. Combina modulos de memoria no estacionaria y estacionaria para modelar la dinamica temporal de la secuencia, con capas convolucionales que procesan cada fotograma. La implementacion incluida en este repositorio es la de OpenSTL, que a su vez reimplementa el metodo original de otro grupo de investigacion; la model card pide citar tambien el paper original de MIM.

El entrenamiento se realizo sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST que rebotan dentro de un marco de 64x64. El checkpoint corresponde a 200 epocas con schedule OneCycle. La configuracion de entrada/salida es 10 -> 10 fotogramas. No se documenta en la informacion disponible el numero de tokens ni la composicion exacta del dataset mas alla de su origen sintetico, ni si hubo RLHF/DPO (no aplica en este tipo de modelo).

La innovacion tecnica relevante aqui no esta en el modelo sino en el empaquetado: el espejo incluye una verificacion de round-trip bit-exacto entre `.pth` y safetensors, carga estricta con OpenSTL v0.3.0 y un forward pass en CPU verificado. La model card advierte ademas de un problema upstream: el checkpoint `mmnist_mau_one_ep2000.pth` es byte-identico a `mmnist_mim_one_ep2000.pth` (mismo SHA-256), por lo que la fila de MAU a 2000 epocas enlaza en realidad a un modelo MIM.

## Capacidades

- Prediccion de video sintetico: genera los 10 fotogramas siguientes a partir de 10 fotogramas de entrada de 1x64x64 en escala de grises.
- Forecasting espacio-temporal sobre secuencias de digitos en movimiento (Moving MNIST).
- Inferencia en CPU y GPU mediante PyTorch, con loader especifico (`openstl_hub.load_openstl`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.
- No es un modelo de proposito general: su dominio esta limitado al dataset sintetico de entrenamiento.

## Casos de uso

- Reproduccion de benchmarks academicos: permite verificar los resultados publicados de MIM en Moving MNIST (MSE 22,55; MAE 69,97; SSIM 0,9498; PSNR 23,56) sin necesidad de reentrenar, gracias a la carga estricta y al round-trip bit-exacto.
- Docencia e investigacion en prediccion espacio-temporal: sirve como baseline pequeno (38 M de parametros) para comparar metodos de video-prediction en un entorno controlado y reproducible.
- Pruebas de pipelines de evaluacion: util para validar herramientas de metricas (MSE, MAE, SSIM, PSNR) y de carga de checkpoints en formato safetensors frente a `.pth`.
- Desarrollo de sistemas de prevision de secuencias visuales: como punto de partida para experimentar con variantes de arquitectura sobre datos sinteticos antes de escalar a datasets reales.
- Validacion de infraestructura de despliegue: al ser un modelo pequeno con forward pass verificado en CPU, sirve para probar entornos de inferencia (contenedores, CI) sin requerir GPU.
- Referencia de empaquetado en Hugging Face: el repositorio ejemplifica como convertir y documentar un checkpoint de investigacion con config, loader y verificacion de integridad, util para equipos que publican modelos academicos.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 200 epoch | 38,0 M | 179,2 G | 37 | 22,55 | 69,97 | 0,9498 | 23,56 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 38 M de parametros; en FP32 ocupa aproximadamente 150 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. La inferencia en CPU es viable.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), loader `openstl_hub.py`, `huggingface_hub` y `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 37 FPS segun la model card (valor de referencia de OpenSTL, no re-medido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MIM (este) | 38,04 M | 10x1x64x64 -> 10x1x64x64 | Video-prediction Moving MNIST | Apache-2.0 | Hugging Face (espejo no oficial) |
| OpenSTL MAU (upstream) | no disponible | 10x1x64x64 -> 10x1x64x64 | Video-prediction Moving MNIST | Apache-2.0 | Release OpenSTL (checkpoint de 2000 epocas no disponible realmente) |
| Otros metodos de OpenSTL (PredRNN, SimVP, etc.) | no disponible | 10x1x64x64 -> 10x1x64x64 | Video-prediction Moving MNIST | Apache-2.0 | Release OpenSTL |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: solo funciona con secuencias de Moving MNIST de 1x64x64 en escala de grises; no generaliza a video real ni a otras resoluciones.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero la prediccion de fotogramas futuros puede divergir de la realidad fisica en secuencias fuera de distribucion.
- Sesgos conocidos: los derivados del dataset sintetico (digitos MNIST, movimiento controlado); no se documentan sesgos adicionales.
- Limitaciones de contexto o idioma: entrada y salida fijas de 10 fotogramas; no hay soporte multilingue.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos, que pueden restringir algunos usos.
- Caveat de produccion: es un espejo no oficial sin afiliacion con los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Problema upstream documentado: el checkpoint MAU de 2000 epocas nunca se publico realmente (es byte-identico al MIM de 2000 epocas), lo que puede inducir a error si se compara con la tabla oficial.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_mim_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
