# dronefreak/OpenSTL-kth20_simvp_uniformer_one_ep100

## Resumen

OpenSTL-kth20_simvp_uniformer_one_ep100 es un checkpoint de prediccion espacio-temporal de video (video prediction / spatiotemporal forecasting) entrenado sobre el conjunto de datos KTH Actions. No es un modelo de lenguaje: se trata de un modelo de vision que recibe una secuencia de 10 fotogramas en escala de grises de 128x128 píxeles y predice los 20 fotogramas siguientes. Combina la arquitectura SimVP (un codificador-decodificador convolucional para prediccion de video) con bloques UniFormer para el modelado espacio-temporal.

El modelo original fue publicado por el CAIRI AI Lab de la Westlake University como parte del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track). Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak, que convierte el checkpoint original `.pth` a formato safetensors (bit a bit identico) y anade un `config.json` con los hiperparametros y un script de carga (`openstl_hub.py`) para facilitar su uso desde Hugging Face.

Es relevante para investigadores que trabajen en prediccion de video y forecasting espacio-temporal, ya que permite reproducir el resultado del benchmark KTH sin descargar el release completo de GitHub. El modelo tiene 14,42 millones de parametros (nota: la documentacion original de OpenSTL indica 11,8M, discrepancia advertida por el propio autor del espejo) y una licencia Apache-2.0 sobre el codigo y los pesos, aunque los datos de entrenamiento tienen sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (codificador-decodificador convolucional) con bloques UniFormer |
| Parametros totales | 14.425.665 (14,42M); la documentacion de OpenSTL indica 11,8M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x128x128 y salida de 20 fotogramas de 1x128x128 |
| Tipos de cuantizacion | no disponible (checkpoint en precision original, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (modelo de vision, no procesa texto) |
| Licencia | Apache-2.0 (pesos y codigo); el dataset KTH Actions es de uso no comercial segun sus autores |
| Formato de pesos | safetensors, PyTorch `.pth` y log de entrenamiento |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un codificador convolucional que comprime la secuencia de entrada, un modulo de traduccion espacio-temporal (aqui implementado con bloques UniFormer, que combinan atencion local y global para capturar dependencias espacio-temporales) y un decodificador que reconstruye los fotogramas futuros. La forma de entrada es `10 x 1 x 128 x 128` (10 fotogramas, 1 canal en escala de grises, 128x128) y la de salida `20 x 1 x 128 x 128`. El checkpoint corresponde a la variante `kth20_simvp_uniformer_one_ep100`, entrenada durante 100 epocas con un schedule OneCycle.

El entrenamiento se realizo sobre KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), un dataset de reconocimiento de acciones humanas con seis clases (andar, correr, correr en el sitio, etc.) grabadas en video. No se dispone de informacion sobre el numero exacto de tokens o clips usados, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO, ya que no aplica a este tipo de modelo. La innovacion tecnica principal es la combinacion de SimVP con UniFormer, que aporta atencion espacio-temporal al pipeline convolucional clasico de SimVP. El checkpoint se distribuye como espejo del release `kth20-weights` de OpenSTL, con verificacion de carga estricta y forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas en escala de grises de 128x128, genera los 20 fotogramas siguientes.
- Forecasting espacio-temporal: modela la evolucion temporal de secuencias visuales, util para anticipar movimiento.
- Reconocimiento implicito de movimiento humano: entrenado sobre KTH Actions, captura patrones de acciones humanas (andar, correr, etc.).
- Inferencia por lotes: el script de carga permite procesar tensores de forma `(batch, 10, 1, 128, 128)`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video en escala de grises.

## Casos de uso

- Prediccion de movimiento humano en investigación: usar el modelo para anticipar la evolucion de secuencias de acciones en KTH y comparar frente a otros metodos del benchmark OpenSTL, ya que reproduce exactamente la configuracion `kth20_simvp_uniformer_one_ep100`.
- Baseline en experimentos de video prediction: servir como referencia de 14,42M de parametros y 78,3G FLOPs para medir mejoras de nuevos metodos sobre el mismo dataset y misma division 10→20 fotogramas.
- Evaluacion de metricas de calidad de video: calcular MSE, MAE, SSIM, PSNR y LPIPS sobre las predicciones generadas para validar pipelines de evaluacion espacio-temporal.
- Prototipado de sistemas de vigilancia o monitorizacion: anticipar los siguientes fotogramas de una secuencia de camara en escala de grises para detectar anomalias de movimiento, siempre con las limitaciones de resolucion y del dataset de entrenamiento.
- Docencia y formacion: ejemplo compacto y reproducible de un modelo SimVP+UniFormer con carga estricta desde safetensors, util para explicar arquitecturas de prediccion de video en cursos de vision por computador.
- Integracion en pipelines de investigación con OpenSTL: cargar el checkpoint mediante `openstl_hub.load_openstl` y encadenarlo con utilidades de OpenSTL v0.3.0 para experimentos reproducibles.
- Generacion de datos sinteticos de movimiento: producir secuencias de 20 fotogramas a partir de 10 reales para aumentar datasets de acciones humanas en tareas de clasificacion auxiliar.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 11,8M (documentado) | 78,3G | 43 | 44,71 | 404,6 | 0,9058 | 27,16 | 0,24174 |

Nota: existe una discrepancia entre los 11,8M documentados y los 14,42M reales del checkpoint, advertida por el autor del repositorio. No se han publicado comparaciones adicionales con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 14,42M de parametros en FP32 el peso ocupa aproximadamente 58 MB, y el coste dominante es el tensor de activaciones de la secuencia (10→20 fotogramas de 1x128x128). Cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; funciona en CPU para pruebas puntuales. Para lotes grandes se recomienda una RTX 3060/4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; carga via `huggingface_hub` y `safetensors`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 43 FPS segun la documentacion de OpenSTL para la configuracion de 100 epocas (no re-medido en este espejo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+UniFormer (este) | 14,42M | 10→20 fotogramas 1x128x128 | MSE 44,71; SSIM 0,9058; PSNR 27,16 | Apache-2.0 (datos KTH no comercial) | Hugging Face (espejo no oficial) |
| SimVP (variante base en OpenSTL) | no disponible en la informacion | misma division 10→20 | no disponible en la informacion | Apache-2.0 | GitHub OpenSTL |
| Otros metodos del benchmark OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | misma division 10→20 | no disponible en la informacion | Apache-2.0 | GitHub OpenSTL |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto, no responde a prompts y no sirve para tareas de lenguaje, codigo o razonamiento.
- Entrada muy restringida: solo acepta 10 fotogramas en escala de grises de 128x128; no admite color, otras resoluciones ni longitudes de secuencia sin reentrenamiento.
- Dominio limitado: entrenado exclusivamente sobre KTH Actions; el rendimiento fuera de ese dominio (otras acciones, escenas, camaras) no esta garantizado.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos, especialmente en predicciones a largo plazo.
- Discrepancia de parametros: la documentacion indica 11,8M pero el checkpoint real tiene 14,42M; conviene verificar la configuracion antes de reproducir resultados.
- Licencia de datos: aunque los pesos son Apache-2.0, los autores de KTH Actions indican que el dataset es de uso no comercial, lo que puede restringir usos comerciales de estos pesos.
- Espejo no oficial: el repositorio no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- Sin cuantizaciones publicadas: no hay variantes GGUF, INT8 ni ONNX en el repositorio.
- Sin sesgos documentados: no se han publicado analisis de sesgos; al entrenar solo con KTH, puede reflejar los sesgos de ese dataset (acciones, condiciones de grabacion, demografia de los sujetos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_uniformer_one_ep100
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Dataset KTH Actions (espejo): https://huggingface.co/datasets/dronefreak/KTH-Actions
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL (GitHub): https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
