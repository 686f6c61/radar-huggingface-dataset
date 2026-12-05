# dronefreak/OpenSTL-kitticaltech_convlstm_one_ep100

## Resumen

OpenSTL-kitticaltech_convlstm_one_ep100 es un checkpoint de prediccion video-espaciotemporal basado en ConvLSTM, publicado como espejo no oficial de los pesos de referencia del benchmark OpenSTL (CAIRI AI Lab, Westlake University). El modelo resuelve una tarea concreta de forecasting: dado un historico de 10 fotogramas RGB de 128x160 pixeles, predice el siguiente fotograma (10 a 1). No es un modelo de lenguaje ni un modelo generativo multimodal; es una red convolucional recurrente entrenada especificamente para anticipar la evolucion de escenas de conduccion.

El checkpoint corresponde al par de datasets KITTI (entrenamiento) y Caltech Pedestrian (evaluacion), con 15,03 millones de parametros y 595 GFLOPs por inferencia. Su relevancia actual es acotada pero util: sirve como referencia reproducible para comparar metodos de prediccion espacio-temporal dentro del ecosistema OpenSTL, y como componente de bajo coste para tareas de anticipacion visual en robotica y conduccion autonoma.

Arquitectura ConvLSTM, contexto fijo de 10 fotogramas, salida de 1 fotograma, licencia Apache-2.0 en el codigo y los pesos, aunque los datos de entrenamiento (KITTI) imponen restricciones adicionales no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (convolucional recurrente, reimplementacion de OpenSTL) |
| Parametros totales | 15.031.808 (15,03 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada (10 x 3 x 128 x 160) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la entrada es video RGB) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento KITTI con CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| Salida | 1 fotograma (1 x 3 x 128 x 160) |
| FLOPs por inferencia | 595,0 G |
| FPS reportados | 33 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

ConvLSTM combina convoluciones 2D con celdas recurrentes LSTM, de modo que la memoria temporal se aplica sobre mapas de caracteristicas espaciales en lugar de sobre vectores planos. El modelo consume una secuencia de 10 fotogramas RGB normalizados en [0, 1] con resolucion 128x160 y produce un unico fotograma futuro de la misma resolucion. Es una reimplementacion de OpenSTL de un metodo previo (Shi et al.), no una arquitectura original del benchmark.

El entrenamiento se realizo durante 100 epocas con planificador OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) y se evaluo en Caltech Pedestrian (Dollar et al., CVPR 2009). No se documenta en la informacion disponible el numero exacto de tokens o muestras, la composicion detallada del dataset ni si se aplicaron tecnicas de refinamiento tipo RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica principal es la propia celda ConvLSTM, que preserva estructura espacial a lo largo del tiempo; el checkpoint no incorpora decodificacion especulativa ni atencion lineal.

## Capacidades

- Prediccion del siguiente fotograma en secuencias de video de escenas de conduccion (KITTI) y de peatones (Caltech).
- Modelado espacio-temporal con memoria recurrente sobre mapas convolucionales.
- Entrada fija de 10 fotogramas y salida de 1 fotograma, sin flexibilidad de horizonte largo en esta configuracion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video RGB.
- Inferencia determinista y reproducible con carga estricta verificada en OpenSTL v0.3.0.

## Casos de uso

- Prediccion de trayectorias de peatones en entornos urbanos: el modelo anticipa el siguiente fotograma de una escena de Caltech Pedestrian y puede alimentar modulos de planificacion de movimiento con una estimacion visual de corto plazo.
- Anticipacion de obstaculos en conduccion asistida: integrado en un pipeline de percepcion, predice la evolucion inmediata de la escena KITTI para activar alertas o frenadas preventivas.
- Benchmark reproducible de metodos espacio-temporales: sirve como linea base ConvLSTM dentro de OpenSTL para comparar MSE, MAE, SSIM, PSNR y LPIPS frente a otros metodos (PredRNN, SimVP, etc.).
- Docencia e investigacion en forecasting de video: su tamano reducido (15 M de parametros) y su licencia Apache-2.0 lo hacen adecuado para experimentos academicos y replicacion de resultados.
- Prototipado de sistemas de vigilancia: prediccion de movimiento en secuencias de camaras fijas con peatones, reutilizando el dominio Caltech.
- Componente de bajo coste en robotica movil: con 595 GFLOPs y 33 FPS, puede ejecutarse en GPUs de gama media para anticipacion visual en tiempo casi real.
- Validacion de pipelines de datos de video: la carga estricta y el forward pass en CPU verificados permiten usarlo como test de integracion en infraestructuras de entrenamiento.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 15,0 M | 595,0 G | 33 | 139,6 | 1583,3 | 0,9345 | 27,46 | 0,08575 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark OpenSTL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una sola muestra de 10 fotogramas a 128x160; el modelo pesa unos 60 MB en FP32.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; funciona correctamente en RTX 3060, RTX 4090, A100 y H100, aunque el modelo es demasiado pequeno para aprovechar GPUs de datacenter.
- Cabe holgadamente en GPUs de consumo, incluidas GTX 1650 o integradas con soporte CUDA.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, timm <= 0.6.11, huggingface_hub y safetensors; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 33 FPS reportados en la configuracion de referencia; el forward pass en CPU esta verificado pero sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL ConvLSTM (este) | 15,0 M | 10 fotogramas 128x160 | 10 a 1 frame | Apache-2.0 (datos KITTI no comercial) | Hugging Face |
| OpenSTL PredRNN | no disponible en la informacion | 10 fotogramas 128x160 | 10 a 1 frame | Apache-2.0 | Repositorio OpenSTL |
| OpenSTL SimVP | no disponible en la informacion | 10 fotogramas 128x160 | 10 a 1 frame | Apache-2.0 | Repositorio OpenSTL |
| ConvLSTM original (Shi et al.) | no disponible en la informacion | variable | forecasting espacio-temporal | no disponible | publicacion original |

Los datos de PredRNN y SimVP no se detallan en la informacion proporcionada; se indican como alternativas del mismo benchmark sin cifras verificadas.

## Limitaciones y advertencias

- El checkpoint es un espejo no oficial; no esta afiliado ni respaldado por los autores de OpenSTL.
- Los datos de entrenamiento (KITTI raw, CC BY-NC-SA 3.0) son no comerciales, por lo que el uso comercial de los pesos requiere revisar esos terminos aunque la licencia del codigo sea Apache-2.0.
- Horizonte de prediccion muy corto: solo 1 fotograma futuro, sin soporte para predicciones multi-paso.
- Resolucion fija de 128x160 y secuencia fija de 10 fotogramas; no admite entradas de distinta longitud o tamano sin reentrenamiento.
- Entrenado en dominios especificos (conduccion KITTI, peatones Caltech); el rendimiento fuera de esos dominios no esta garantizado.
- Riesgo de desenfoque y perdida de detalle en predicciones por la naturaleza del MSE; el MAE reportado (1583,3) es elevado en terminos absolutos.
- No es un modelo de lenguaje: no procesa texto, no tiene sesgos linguisticos ni capacidades de razonamiento simbolico.
- Las metricas no han sido re-evaluadas en este repositorio; se toman de la documentacion de OpenSTL.
- Posibles sesgos derivados de los datasets: escenas diurnas, entornos urbanos y demografia concreta de Caltech Pedestrian.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_convlstm_one_ep100
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
