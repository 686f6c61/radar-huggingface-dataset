# dronefreak/OpenSTL-mmnist_convlstm_one_ep200

## Resumen

OpenSTL ConvLSTM para Moving MNIST es un checkpoint de predicción de vídeo espacio-temporal entrenado sobre el conjunto sintético Moving MNIST. Se trata de un espejo no oficial del peso `mmnist_convlstm_one_ep200.pth` publicado en el release `mmnist-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University), convertido a safetensors y empaquetado con un cargador específico para Hugging Face. El modelo resuelve la tarea de forecasting de 10 fotogramas de entrada a 10 fotogramas de salida sobre secuencias de 64×64 píxeles en escala de grises.

Arquitectónicamente es una red convolucional recurrente (ConvLSTM) con 15,08 millones de parámetros, no un transformer ni un modelo de lenguaje. Su relevancia es fundamentalmente como referencia reproducible de benchmark: permite validar pipelines de evaluación de OpenSTL y sirve como baseline ligero para experimentos de predicción espacio-temporal sin necesidad de infraestructura pesada.

El checkpoint se entrenó durante 200 épocas con schedule OneCycle y reporta MSE 29,80, MAE 90,64, SSIM 0,9288 y PSNR 22,10 sobre Moving MNIST en el setting 10→10. Es un artefacto de investigación, no un modelo generativo de propósito general: no procesa texto, no soporta tool calling y no tiene capacidades multilingües.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (red convolucional recurrente espacio-temporal) |
| Parametros totales | 15.083.520 (15,08 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas × 1 canal × 64 × 64 |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y .pth (original de PyTorch) |

## Arquitectura y entrenamiento

ConvLSTM combina convoluciones 2D con celdas LSTM para modelar dependencias espaciales y temporales simultáneamente. La entrada tiene forma `(batch, 10, 1, 64, 64)` y la salida `(batch, 10, 1, 64, 64)`. El modelo consume 56,8 GFLOPs por inferencia y alcanza 113 FPS según la documentación de OpenSTL. Esta implementación es la re-implementación de OpenSTL del método ConvLSTM original de Shi et al., no el código de referencia de los autores originales.

El entrenamiento se realizó sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético generado a partir de dígitos MNIST que se desplazan por el plano con posibles rebotes. Se entrenó durante 200 épocas con schedule OneCycle. No se documenta el número exacto de tokens ni composición adicional del dataset, ni si hubo RLHF/DPO (no aplica a este tipo de modelo). La innovación técnica es la propia celda ConvLSTM, que sustituye las conexiones densas del LSTM por convoluciones para preservar la estructura espacial.

## Capacidades

- Predicción de vídeo espacio-temporal: genera 10 fotogramas futuros a partir de 10 fotogramas observados.
- Forecasting sobre secuencias de 64×64 en escala de grises con un único canal.
- Reconstrucción de trayectorias de dígitos en movimiento (tarea específica de Moving MNIST).
- Evaluación reproducible de métricas MSE, MAE, SSIM y PSNR.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del vídeo en escala de grises.

## Casos de uso

- Validación de pipelines OpenSTL: sirve como baseline de referencia para comprobar que la instalación de OpenSTL v0.3.0, el cargador `openstl_hub.py` y el flujo de inferencia funcionan correctamente antes de entrenar modelos propios.
- Reproducción de benchmarks académicos: permite replicar las métricas publicadas (MSE 29,80, SSIM 0,9288) en Moving MNIST para comparar contra nuevas arquitecturas espacio-temporales.
- Docencia en predicción de vídeo: ejemplo mínimo y ligero (15 M de parámetros, 0,1 GB) para ilustrar el funcionamiento de ConvLSTM en cursos de deep learning sin requerir GPUs de gama alta.
- Pruebas de integración en CI: por su tamaño reducido y su forward pass determinista en CPU, encaja en tests automatizados que verifican la compatibilidad de safetensors y del cargador.
- Investigación en forecasting de series espacio-temporales: punto de partida para experimentos con datasets sintéticos antes de escalar a datos reales de radar, tráfico o vídeo médico.
- Comparación de métodos de compresión o cuantización: al ser un modelo pequeño con métricas bien definidas, permite medir el impacto de técnicas de cuantización sobre SSIM y PSNR sin ambigüedad.

## Benchmarks y rendimiento

Resultados publicados por OpenSTL en la model card (no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 15,0 M | 56,8 G | 113 | 29,80 | 90,64 | 0,9288 | 22,10 |

No se han publicado resultados comparativos adicionales con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para un batch de tamaño 1 (modelo de 15 M de parámetros, ~60 MB de pesos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100, H100 sin aprovechar su capacidad.
- Cabe holgadamente en cualquier GPU de consumo actual y también ejecuta en CPU.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 113 FPS según OpenSTL; el forward pass en CPU es viable para pruebas puntuales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL ConvLSTM (este) | 15,08 M | 10×1×64×64 | Predicción de vídeo | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL PredRNN / PredRNN++ | no disponible en la información | 10×1×64×64 | Predicción de vídeo | Apache-2.0 | Release oficial OpenSTL |
| OpenSTL SimVP | no disponible en la información | 10×1×64×64 | Predicción de vídeo | Apache-2.0 | Release oficial OpenSTL |

No se dispone de datos comparativos de parámetros, métricas ni contexto de las alternativas dentro de la información proporcionada; la comparación numérica queda como no disponible.

## Limitaciones y advertencias

- Modelo de investigación limitado a Moving MNIST: no generaliza a vídeo real, color, mayor resolución ni dominios distintos sin reentrenamiento.
- No procesa texto ni lenguaje natural; no es un LLM y no debe evaluarse como tal.
- Riesgo de degradación rápida en predicciones a largo plazo (horizonte fijo de 10 fotogramas).
- Sesgos heredados del dataset MNIST (dígitos manuscritos en escala de grises, dominio muy acotado).
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas en este repositorio.
- La licencia Apache-2.0 cubre el código y los pesos de OpenSTL, pero los datos de entrenamiento (MNIST vía Moving MNIST) tienen sus propios términos que pueden restringir ciertos usos.
- La licencia Apache-2.0 permite uso comercial del artefacto, pero su aplicabilidad práctica en producción es nula fuera del ámbito de benchmark.
- Requiere la rama `OpenSTLv0.3.0` y `timm<=0.6.11` para cargar correctamente; versiones distintas pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_convlstm_one_ep200
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper original ConvLSTM (Shi et al.): no disponible en la información proporcionada
- Paper Moving MNIST (Srivastava et al., ICML 2015): no disponible en la información proporcionada
