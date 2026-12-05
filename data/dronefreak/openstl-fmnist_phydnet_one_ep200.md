# dronefreak/OpenSTL-fmnist_phydnet_one_ep200

## Resumen

OpenSTL PhyDNet para Moving Fashion-MNIST es un checkpoint de investigación de predicción espacio-temporal de vídeo, no un modelo de lenguaje. Lo publica el usuario dronefreak en Hugging Face como espejo no oficial del peso `fmnist_phydnet_one_ep200.pth` de la release `mfmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo implementa PhyDNet, un método de predicción de fotogramas futuros a partir de fotogramas observados.

El checkpoint está entrenado sobre Moving Fashion-MNIST, un conjunto sintético generado a partir de Fashion-MNIST en el que las imágenes se desplazan por el lienzo. La tarea concreta es la configurada en el benchmark: recibir 10 fotogramas de entrada de 1 canal y 64x64 píxeles y predecir los 10 fotogramas siguientes, es decir, una ventana de entrada y salida de 10 x 1 x 64 x 64. El modelo tiene 3,09 millones de parámetros según la model card (5.830.763 según el recuento real de safetensors, discrepancia que conviene tener en cuenta) y se distribuye con pesos en safetensors y en PyTorch.

Su relevancia es acotada y muy específica: sirve como referencia reproducible para experimentos de forecasting espacio-temporal, para comparar arquitecturas dentro de OpenSTL y para validar pipelines de carga con la librería `openstl_hub.py` incluida. No es un modelo generativo de propósito general ni admite instrucciones en lenguaje natural; su única función es la predicción de secuencias de vídeo en el dominio de Moving Fashion-MNIST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (red de predicción espacio-temporal con descomposición física, reimplementación de OpenSTL) |
| Parametros totales | 3,09 M según model card; 5.830.763 según safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida, 1 canal, 64x64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch (.pth) |

## Arquitectura y entrenamiento

PhyDNet es un modelo de predicción espacio-temporal que descompone la dinámica de la secuencia en una componente física y una componente residual aprendida, combinando un módulo de dinámica física con un encoder-decoder convolucional. En esta ficha se usa la reimplementación que OpenSTL hace del método original, por lo que la arquitectura exacta corresponde a la variante integrada en el benchmark OpenSTL v0.3.0.

El entrenamiento se realizó durante 200 épocas con un schedule OneCycle sobre Moving Fashion-MNIST, un dataset sintético derivado de Fashion-MNIST (Xiao et al., 2017) en el que los dígitos de moda se desplazan por el lienzo para generar secuencias. La model card no detalla el número de tokens ni la composición exacta del dataset, ni indica si hubo RLHF, DPO u otras fases de alineamiento, algo que no aplica a este tipo de modelo. El checkpoint se publica como copia bit a bit del peso oficial, con verificación de carga estricta y forward en CPU con OpenSTL v0.3.0; las métricas no se han reevaluado.

## Capacidades

- Predicción de fotogramas futuros: dado un tensor de 10 fotogramas de 1x64x64, genera los 10 fotogramas siguientes.
- Forecasting espacio-temporal en el dominio de Moving Fashion-MNIST.
- Carga reproducible mediante `openstl_hub.py` con `load_openstl`, que reconstruye la configuración a partir del log de entrenamiento.
- Inferencia en CPU verificada, además de GPU.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Reproducción de experimentos de OpenSTL: cargar el checkpoint con `openstl_hub.py` y ejecutar `_predict` para obtener predicciones de referencia y comparar con otras variantes del benchmark.
- Validación de pipelines de carga: el repo incluye un loader y un forward en CPU verificados, útil para comprobar que la integración con OpenSTL v0.3.0 funciona antes de escalar a otros pesos.
- Docencia e investigación en predicción de vídeo: sirve como ejemplo mínimo de forecasting espacio-temporal con 3 millones de parámetros y una ventana bien definida.
- Pruebas de infraestructura de inferencia: al ser un modelo pequeño, permite medir latencia y throughput de frameworks sin consumir recursos significativos.
- Desarrollo de métricas: usar las predicciones para implementar y depurar MSE, MAE, SSIM y PSNR sobre secuencias sintéticas.
- Baseline en estudios comparativos: emplearlo como referencia de PhyDNet frente a otras arquitecturas del benchmark OpenSTL sobre el mismo dataset.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no reevaluados):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 200 epoch | 3,1M | 15,3G | 182 | 34,75 | 125,66 | 0,8567 | 22,03 |

No se han publicado resultados comparativos adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para un lote de una muestra con 10 fotogramas de 1x64x64; el modelo tiene pocos millones de parámetros.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada pueden ejecutar la inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU, como verifica la propia model card.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0, `timm<=0.6.11`, `huggingface_hub` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 182 FPS según la documentación de OpenSTL; no se han medido latencias por hardware en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PhyDNet (este) | 3,09 M (card) / 5,83 M (safetensors) | 10 → 10 fotogramas, 1x64x64 | MSE 34,75, SSIM 0,8567, PSNR 22,03 | Apache-2.0 | Hugging Face y release OpenSTL |
| Otras variantes OpenSTL sobre Moving Fashion-MNIST | no disponible | misma ventana | no disponible en esta información | Apache-2.0 | repo OpenSTL-MovingFMNIST |
| PhyDNet original (implementación de los autores) | no disponible | no disponible | no disponible | no disponible | publicación original |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación limitado a predicción de vídeo sobre Moving Fashion-MNIST; no generaliza a otros dominios sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde instrucciones y no admite tool calling.
- Discrepancia entre los parámetros declarados en la model card (3,09 M) y el recuento real de safetensors (5.830.763); conviene verificar antes de usarlo en comparaciones.
- Las métricas proceden de la documentación de OpenSTL y no se han reevaluado en este repo.
- Es un espejo no oficial, sin afiliación ni respaldo de los autores de OpenSTL; el crédito corresponde al CAIRI AI Lab y a los autores de PhyDNet.
- La licencia Apache-2.0 cubre el código y los pesos, pero los datos de entrenamiento (Fashion-MNIST y su versión sintética) tienen sus propios términos, que pueden restringir algunos usos.
- Riesgo de alucinación no aplica en el sentido habitual, pero las predicciones pueden degradarse en secuencias fuera de la distribución sintética de entrenamiento.
- No se documentan sesgos, limitaciones de idioma ni caveats de producción adicionales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_phydnet_one_ep200
- Repo benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
