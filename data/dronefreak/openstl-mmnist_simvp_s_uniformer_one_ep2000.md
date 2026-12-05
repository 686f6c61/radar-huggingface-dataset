# dronefreak/OpenSTL-mmnist_simvp_s_uniformer_one_ep2000

## Resumen

OpenSTL SimVP + UniFormer sobre Moving MNIST es un checkpoint de prediccion espacio-temporal de video, no un modelo de lenguaje. Lo publica el usuario dronefreak en Hugging Face como espejo no oficial del peso `mmnist_simvp_s_uniformer_one_ep2000.pth` de la release `mmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University (Tan et al., NeurIPS 2023 Datasets and Benchmarks Track).

El modelo resuelve una tarea acotada: dado un clip de 10 fotogramas de 1x64x64 pixeles (digitos de MNIST desplazandose por la imagen), predecir los 10 fotogramas siguientes. Combina la arquitectura SimVP (un encoder-decoder convolucional puro para forecasting espacio-temporal) con bloques UniFormer, que introducen atencion local-global dentro del predictor. Tiene 44,83 millones de parametros y un coste de 16,5 GFLOPs por inferencia.

Es relevante como referencia reproducible de benchmark, no como modelo de produccion general: sirve para comparar metodos de prediccion de video, validar implementaciones de OpenSTL y estudiar el comportamiento de arquitecturas hibridas convolucional-atencion en secuencias sinteticas. El repo incluye pesos en safetensors y PyTorch, `config.json` con hiperparametros y un script de carga (`openstl_hub.py`) verificado con carga estricta en OpenSTL v0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con bloques UniFormer (atencion local-global) |
| Parametros totales | 44.839.425 (44,83 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de entrada 10 x 1 x 64 x 64 y salida 10 x 1 x 64 x 64 |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth); repo de 0,4 GB |
| Entrada / salida | video 10x1x64x64 en [0,1] / prediccion 10x1x64x64 |
| Coste computacional | 16,5 GFLOPs por inferencia |
| Throughput | 296 FPS (segun documentacion de OpenSTL, no remedido) |
| Entrenamiento | 2000 epocas, scheduler OneCycle |
| Dataset | Moving MNIST (Srivastava et al., ICML 2015), sintetizado a partir de MNIST |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal enteramente convolucional: un encoder comprime los fotogramas de entrada, un translator modela la evolucion temporal en el espacio latente y un decoder reconstruye los fotogramas futuros. En esta variante, el translator incorpora bloques UniFormer, que combinan atencion local (dentro de vecindades) y atencion global para capturar dependencias de largo alcance sin el coste cuadratico de un transformer completo sobre todos los tokens. El resultado es un modelo compacto de 44,83 M de parametros y 16,5 GFLOPs, adecuado para secuencias cortas y resoluciones bajas.

El entrenamiento se realizo durante 2000 epocas con schedule OneCycle sobre Moving MNIST, un dataset sintetico generado desplazando digitos de MNIST sobre un lienzo de 64x64. No se documenta en la informacion disponible el numero exacto de tokens ni si hubo RLHF/DPO (no aplica a este dominio). La model card indica que las metricas provienen de la documentacion de OpenSTL y no han sido re-evaluadas en este espejo; el autor verifico unicamente la equivalencia bit a bit del round-trip a safetensors, la carga estricta y un forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados de 1x64x64.
- Forecasting espacio-temporal sobre secuencias sinteticas de digitos en movimiento.
- Reconstruccion de trayectorias y posiciones de objetos simples en el plano de la imagen.
- Integracion con el framework OpenSTL mediante `_predict(x, y)` y carga estricta desde el log de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Reproduccion de benchmarks de prediccion de video: sirve como referencia fija para comparar nuevas arquitecturas espacio-temporales contra el resultado publicado de SimVP + UniFormer en Moving MNIST (MSE 18,01, SSIM 0,9609).
- Validacion de pipelines de OpenSTL: el script `openstl_hub.py` y el `config.json` permiten reconstruir el metodo y verificar la carga estricta, util para test de integracion en CI del propio framework.
- Docencia e investigacion en forecasting espacio-temporal: el modelo es lo bastante pequeno (44,83 M de parametros) para entrenar y evaluar en una sola GPU consumer, lo que facilita experimentos controlados sobre arquitecturas hibridas convolucional-atencion.
- Estudio de mecanismos de atencion local-global: al aislar los bloques UniFormer dentro de SimVP, permite analizar como la atencion afecta a la prediccion de movimiento en secuencias sinteticas.
- Pruebas de infraestructura de inferencia: con 16,5 GFLOPs y 296 FPS documentados, es adecuado para medir latencia y throughput de stacks de serving sin la variabilidad de modelos grandes.
- Generacion de datos sinteticos de video para aumentar datasets de tracking: las predicciones pueden usarse como pares entrada-salida en tareas de seguimiento de objetos simples, siempre que se valide la calidad de la prediccion.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 2000 epocas | 44,8 M | 16,5 G | 296 | 18,01 | 57,52 | 0,9609 | 24,92 |

Datos tomados de la documentacion de OpenSTL, no re-medidos en este espejo. No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (44,83 M de parametros, ~180 MB de pesos) mas el buffer de activaciones de una secuencia 10x1x64x64; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para lotes grandes o entrenamiento, A100 o H100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU con soporte CUDA, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo, OpenSTL v0.3.0 con `timm<=0.6.11`, y carga via `huggingface_hub` + `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 296 FPS segun la documentacion de OpenSTL; no se dispone de mediciones de latencia por peticion en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + UniFormer (este) | 44,83 M | 10x1x64x64 | MSE 18,01, SSIM 0,9609 | Apache-2.0 | Hugging Face (espejo) |
| SimVP base (OpenSTL) | no disponible en la informacion | 10x1x64x64 | no disponible en la informacion | Apache-2.0 | OpenSTL release |
| PredRNN / ConvLSTM (OpenSTL) | no disponible en la informacion | 10x1x64x64 | no disponible en la informacion | Apache-2.0 | OpenSTL release |

No se dispone en la informacion proporcionada de cifras comparativas de estos metodos sobre Moving MNIST; la comparativa queda limitada a la disponibilidad y licencia.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice secuencias sinteticas de digitos MNIST en 64x64; no generaliza a video real, escenas naturales ni resoluciones mayores.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- Riesgo de alucinacion en el sentido de predicciones fisicamente implausibles: al ser un modelo generativo de video, puede producir trayectorias incoherentes en secuencias fuera de distribucion.
- Metricas no re-evaluadas: los valores de MSE, MAE, SSIM y PSNR provienen de la documentacion de OpenSTL y no han sido verificados en este espejo.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarlo los autores via discussion.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos, que pueden restringir algunos usos.
- Dependencia de version: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones posteriores pueden romper la carga estricta.
- Sin soporte documentado de cuantizacion: no se ofrecen variantes GGUF, AWQ ni GPTQ.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_uniformer_one_ep2000
- Repo de benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
