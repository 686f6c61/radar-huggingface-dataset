# dronefreak/OpenSTL-fmnist_mau_one_ep200

## Resumen

OpenSTL-fmnist_mau_one_ep200 es un checkpoint de predicción espacio-temporal (video prediction) entrenado sobre el benchmark Moving Fashion-MNIST, con una ventana de entrada de 10 fotogramas y una ventana de salida de 10 fotogramas a resolución 64x64 en escala de grises. El modelo implementa el método MAU (Memory Attention Unit), una arquitectura recurrente con atención sobre memoria, dentro del framework OpenSTL desarrollado por el CAIRI AI Lab de la Westlake University. El checkpoint forma parte de la release oficial `mfmnist-weights` del repositorio OpenSTL y este repositorio es un espejo no oficial que añade pesos en safetensors, un `config.json` con los hiperparámetros registrados y un script de carga.

Se trata de un modelo muy pequeño: 4.483.588 parámetros (4.48M), con 17.8 GFLOPs por inferencia y unas 201 FPS según la documentación de OpenSTL. No es un modelo de lenguaje ni un modelo multimodal de propósito general; es un modelo de investigación para forecasting de secuencias de vídeo sintéticas, pensado para reproducir resultados del benchmark OpenSTL y para servir como referencia de comparación frente a otros métodos (SimVP, PredRNN, ConvLSTM, etc.).

Su relevancia es acotada y de nicho: resulta útil para investigadores que trabajan en predicción espacio-temporal, para validar pipelines de evaluación con OpenSTL v0.3.0 y como ejemplo mínimo de cómo empaquetar un checkpoint de PyTorch en safetensors con carga estricta. No está pensado para producción ni para tareas fuera del dominio de Moving Fashion-MNIST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Memory Attention Unit), reimplementación en OpenSTL; modelo recurrente con atención sobre memoria para predicción espacio-temporal |
| Parametros totales | 4.483.588 (4.48M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en fp32) |
| Idiomas soportados | no aplica (modelo de vídeo, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`fmnist_mau_one_ep200.pth`) |
| Resolución de entrada | 10 x 1 x 64 x 64 (T x C x H x W) |
| Resolución de salida | 10 x 1 x 64 x 64 (T x C x H x W) |
| FLOPs | 17.8G |
| FPS | 201 |
| Framework | PyTorch, OpenSTL v0.3.0, timm<=0.6.11 |

## Arquitectura y entrenamiento

MAU (Memory Attention Unit) es un método de predicción espacio-temporal que combina mecanismos recurrentes con atención sobre una memoria de estados pasados, orientado a modelar dependencias temporales de medio-largo plazo en secuencias de vídeo. En OpenSTL se reimplementa como un `method` con `_predict(x, y)` que recibe la secuencia observada y devuelve la predicción de los siguientes fotogramas. La entrada y la salida son tensores de forma `(batch, 10, 1, 64, 64)` con valores en `[0, 1]`.

El entrenamiento se realizó durante 200 épocas con un schedule OneCycle sobre el dataset Moving Fashion-MNIST, una versión sintética y en movimiento del Fashion-MNIST original (Xiao et al., 2017), en la que los objetos se desplazan por el plano de la imagen. No se documenta el número exacto de tokens ni la composición detallada del dataset más allá de su origen sintético. No hay información sobre RLHF, DPO ni ajuste por preferencias, ya que no es un modelo generativo de lenguaje. La innovación técnica destacable es la propia MAU como bloque de atención recurrente, junto con el empaquetado reproducible del checkpoint (round-trip bit-exacto a safetensors, carga estricta verificada en CPU con OpenSTL v0.3.0).

## Capacidades

- Predicción de vídeo a corto plazo: dado un clip de 10 fotogramas en escala de grises a 64x64, genera los 10 fotogramas siguientes.
- Forecasting espacio-temporal sobre secuencias sintéticas de objetos en movimiento (Moving Fashion-MNIST).
- Reconstrucción aproximada de la dinámica de traslación de formas simples; útil para estudiar propagación de error multi-paso.
- Carga estricta y reproducible desde safetensors o desde el `.pth` original.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del vídeo en escala de grises.
- No es un modelo de propósito general: su dominio está limitado al benchmark para el que fue entrenado.

## Casos de uso

- Reproducción de resultados del benchmark OpenSTL: cargar el checkpoint con `openstl_hub.load_openstl` y ejecutar `_predict` sobre el conjunto de test de Moving Fashion-MNIST para verificar las métricas publicadas (MSE 26.56, MAE 104.39, SSIM 0.8916, PSNR 22.51).
- Baseline en investigación de predicción espacio-temporal: comparar nuevos métodos (SimVP, PredRNN, ConvLSTM, etc.) contra MAU en igualdad de condiciones de entrada/salida (10→10, 64x64).
- Estudio de propagación de error: analizar cómo se degrada la predicción a lo largo de los 10 fotogramas de salida y en rollouts autoregresivos.
- Validación de pipelines de entrenamiento y evaluación: usar el `config.json` y el `.log` para reconstruir hiperparámetros y comprobar la reproducibilidad del setup.
- Docencia y divulgación: ejemplo mínimo y ligero (4.48M parámetros) para explicar arquitecturas recurrentes con atención en vídeo.
- Pruebas de integración de safetensors en PyTorch: verificar carga estricta, round-trip bit-exacto y compatibilidad con `huggingface_hub`.
- Referencia para ingeniería de empaquetado de checkpoints: modelo de cómo publicar un checkpoint de investigación con metadatos, script de carga y verificación de hashes.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 200 epoch | 4.5M | 17.8G | 201 | 26.56 | 104.39 | 0.8916 | 22.51 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos del benchmark (SimVP, PredRNN, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB en fp32 para un batch pequeño; el modelo tiene 4.48M parámetros (unos 18 MB en fp32).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090, RTX 2080 o incluso una GTX 1650 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con al menos 2 GB de VRAM; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; carga vía `huggingface_hub` + `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 201 FPS según la documentación de OpenSTL (no re-medido); 17.8 GFLOPs por inferencia.

## Comparativa con modelos similares

| Modelo | Params | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MAU (este) | 4.48M | 10→10 frames, 64x64 | Predicción espacio-temporal | Apache-2.0 | HF (espejo) y release oficial OpenSTL |
| Otros métodos OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) | no disponible en la información | 10→10 frames, 64x64 | Predicción espacio-temporal | Apache-2.0 (OpenSTL) | Repositorio OpenSTL y releases |
| MAU original (paper de los autores del método) | no disponible en la información | no disponible | Predicción espacio-temporal | no disponible | Repositorio de los autores originales |

No se dispone en la información proporcionada de cifras comparativas de parámetros, contexto o rendimiento frente a alternativas concretas; para una comparación rigurosa conviene consultar la tabla completa del paper de OpenSTL (NeurIPS 2023 D&B).

## Limitaciones y advertencias

- Dominio muy restringido: entrenado únicamente sobre Moving Fashion-MNIST sintético; no generaliza a vídeo real, color, otras resoluciones ni otras dinámicas.
- Resolución y modalidad fijas: entrada 10x1x64x64 en escala de grises; no admite otras formas sin reentrenamiento.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas: como todo modelo generativo de vídeo, puede producir fotogramas verosímiles que no corresponden a la dinámica real, especialmente en horizontes largos.
- Sesgos: hereda los sesgos del dataset Fashion-MNIST subyacente (categorías de ropa, poses y traslaciones sintéticas limitadas).
- Licencia Apache-2.0 para el código y los pesos, pero los datos de entrenamiento (Fashion-MNIST y su versión en movimiento) tienen sus propios términos, que pueden restringir algunos usos.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas en este repositorio.
- No apto para producción: no hay garantías de soporte, mantenimiento ni robustez fuera del benchmark.
- Dependencia de versiones concretas: OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.
- Sin soporte de texto, tool calling ni agentes; no debe evaluarse con criterios de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_mau_one_ep200
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mfmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
