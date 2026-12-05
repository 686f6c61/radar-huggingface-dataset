# dronefreak/OpenSTL-human_simvp_vit_cos_ep50

## Resumen

OpenSTL-human_simvp_vit_cos_ep50 es un checkpoint de prediccion espacio-temporal de video perteneciente al benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo implementa la variante SimVP combinada con un backbone ViT, y esta entrenado sobre el conjunto de datos Human3.6M para la tarea de prediccion de 4 fotogramas futuros a partir de 4 fotogramas observados, con resolucion de 256x256 pixeles y 3 canales de color.

El modelo resuelve el problema de forecasting espacio-temporal: dado un clip corto de video, genera los fotogramas siguientes. No es un modelo de lenguaje ni un modelo generativo multimodal generalista, sino un predictor de video especializado con 28,3 millones de parametros. Su relevancia radica en ser una referencia reproducible del benchmark OpenSTL, util para comparar metodos de prediccion espacio-temporal y para experimentar con arquitecturas hibridas convolucionales y de atencion en el dominio del movimiento humano.

Este repositorio concreto es un espejo no oficial del checkpoint original `human_simvp_vit_cos_ep50.pth` publicado en el release `human-weights` del repositorio OpenSTL, convertido a safetensors con verificacion bit a bit, y acompanado de un loader (`openstl_hub.py`) y un `config.json` con los hiperparametros registrados. La licencia del codigo y los pesos es Apache-2.0, aunque los datos de entrenamiento tienen sus propias condiciones academicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ViT (predictor espacio-temporal hibrido convolucional-transformer) |
| Parametros totales | 28.318.979 (28,32 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 4 fotogramas de 3x256x256 y salida de 4 fotogramas de 3x256x256 |
| Tipos de cuantizacion | no disponible (checkpoint en precision original; sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento con licencia academica propia |
| Formato de pesos | safetensors (principal) y PyTorch `.pth` original |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP con un encoder y decoder de tipo ViT. SimVP propone un predictor espacio-temporal simple basado en un unico modulo convolucional que captura dependencias espaciales y temporales de forma conjunta, evitando arquitecturas recurrentes o de atencion complejas. En esta variante, el modulo central se sustituye por bloques tipo Vision Transformer, de ahi la denominacion SimVP + ViT. La entrada es un tensor de forma 4 x 3 x 256 x 256 y la salida tiene la misma forma, es decir, se predicen 4 fotogramas futuros a partir de 4 observados.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno, segun los hiperparametros registrados en el `config.json` y el log incluido. El conjunto de datos es Human3.6M (Ionescu et al., TPAMI 2014), un corpus de captura de movimiento humano con secuencias de video etiquetadas. No se documenta en la informacion disponible el numero exacto de tokens o fotogramas de entrenamiento, ni si hubo tecnicas de RLHF o ajuste por preferencias (no aplicables en este dominio). El checkpoint se distribuye con el prefijo DDP `module.` eliminado y verificado mediante carga estricta y forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 4 fotogramas futuros a partir de 4 fotogramas de entrada en resolucion 256x256.
- Forecasting espacio-temporal: modela dependencias conjuntas espacio-temporales en secuencias de video.
- Prediccion de movimiento humano: entrenado especificamente sobre Human3.6M, por lo que su dominio optimo es la dinamica de cuerpos humanos.
- Evaluacion reproducible: incluye loader (`openstl_hub.py`) para reconstruir el modelo desde el log y cargar los pesos de forma estricta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Benchmark de prediccion espacio-temporal: utilizar el checkpoint como referencia SimVP + ViT en la comparativa de metodos del benchmark OpenSTL sobre Human3.6M, gracias a que las metricas publicadas (MSE, MAE, SSIM, PSNR, LPIPS) permiten una comparacion directa.
- Investigacion en prediccion de movimiento humano: analizar como un modelo hibrido convolucional-transformer captura la dinamica corporal en secuencias de Human3.6M y comparar con variantes puramente convolucionales o recurrentes.
- Prototipado de sistemas de anticipacion de pose: integrar el predictor en pipelines de vision por computador que necesiten estimar la evolucion inmediata de una secuencia de video de una persona, por ejemplo en estudios de biomecanica.
- Educacion y divulgacion: usar el GIF incluido y el loader para demostrar de forma visual la diferencia entre ground truth y prediccion en un caso controlado.
- Base para fine-tuning en dominios acotados: al ser un checkpoint de 28 M de parametros con licencia Apache-2.0, sirve como punto de partida para reentrenar sobre otros conjuntos de video con caracteristicas similares.
- Validacion de infraestructura de inferencia: por su tamano reducido (0,2 GB de repo) y su forward pass en CPU verificado, es util para probar entornos de despliegue de modelos de vision antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 28,3 M | 239,0 | 17 | 136,3 | 1603,5 | 0,9796 | 33,10 | 0,03729 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para una muestra de entrada de 4 x 3 x 256 x 256, dado el tamano de 28,3 M de parametros (unos 113 MB en FP32) y las activaciones intermedias.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta el modelo sin problemas. Para lotes grandes, una A100 o H100 aporta margen pero no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU, como verifica el propio autor con un forward pass.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` y OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 17 FPS segun la tabla de resultados de OpenSTL, medido en el entorno original no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ViT (este) | 28,3 M | 4 frames 3x256x256 | Prediccion de video | Apache-2.0 | Hugging Face (espejo) |
| SimVP base (OpenSTL) | no disponible | 4 frames 3x256x256 | Prediccion de video | Apache-2.0 | Repo OpenSTL |
| Otras variantes OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible | 4 frames 3x256x256 | Prediccion de video | Apache-2.0 | Repo OpenSTL |

La informacion disponible no incluye una comparativa cuantitativa con alternativas fuera del benchmark OpenSTL, por lo que no se pueden aportar cifras de rendimiento relativas a otros modelos.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre Human3.6M, por lo que su rendimiento fuera de secuencias de movimiento humano no esta garantizado.
- Resolucion y horizonte fijos: entrada y salida de 4 fotogramas a 256x256; no admite otras configuraciones sin reentrenamiento.
- Riesgo de alucinacion visual: como todo predictor generativo de video, puede producir fotogramas plausibles pero incorrectos en escenarios con oclusiones o movimientos atipicos.
- Sesgos del dataset: Human3.6M tiene una composicion demografica y de escenarios concreta; el modelo hereda esos sesgos.
- Restricciones de licencia de datos: aunque los pesos son Apache-2.0, Human3.6M se distribuye bajo licencia academica tras registro y sus terminos pueden restringir usos comerciales. Verificar antes de cualquier despliegue en produccion.
- Espejo no oficial: el repositorio no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- Sin soporte linguistico ni multimodal: no es adecuado para tareas de texto, codigo, razonamiento o dialogo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_vit_cos_ep50
- Repositorio benchmark Human3.6M en HF: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
