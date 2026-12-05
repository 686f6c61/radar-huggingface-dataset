# dronefreak/OpenSTL-kth20_simvp_vit_one_ep100

## Resumen

OpenSTL-kth20_simvp_vit_one_ep100 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos KTH Actions. Lo desarrolla originalmente el CAIRI AI Lab de la Westlake University como parte del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), y esta publicacion concreta es un espejo no oficial creado por el usuario dronefreak que convierte el peso original `.pth` a safetensors con una copia bit a bit identica. No es un modelo de lenguaje: es un modelo de vision que, dadas 10 fotogramas de entrada de 128x128 en escala de grises, predice los 20 fotogramas siguientes.

El modelo combina la arquitectura SimVP (un predictor espacio-temporal convolucional con encoder, traductor y decoder) con un bloque ViT, y cuenta con 15,33 millones de parametros segun el fichero safetensors, aunque la documentacion de OpenSTL declara 12,7 millones para esta misma fila. Su relevancia es acotada: sirve como referencia reproducible para investigacion en forecasting de video y como ejemplo de publicacion de pesos en formato moderno, pero no es un modelo de proposito general ni tiene capacidades de texto, codigo o dialogo.

La ficha describe exclusivamente lo que consta en la model card y los metadatos del repositorio; los datos no disponibles se indican como tales y no se extrapolan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ViT (predictor espacio-temporal convolucional con bloque transformer) |
| Parametros totales | 15.329.601 (segun safetensors); la documentacion de OpenSTL declara 12,7M para esta fila |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x128x128, salida de 20 fotogramas de 1x128x128 |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); el dataset KTH Actions tiene terminos propios que restringen el uso comercial |
| Formato de pesos | safetensors y PyTorch `.pth` original |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un encoder convolucional que comprime la secuencia de entrada, un traductor que modela la dinamica temporal y un decoder que reconstruye los fotogramas futuros, con un bloque ViT incorporado en la variante publicada. La entrada es un tensor de forma (1, 10, 1, 128, 128) y la salida (1, 20, 1, 128, 128), es decir, prediccion de 20 fotogramas a partir de 10 observados en video monocanal de 128x128 pixeles.

El entrenamiento se realizo durante 100 epocas con un scheduler OneCycle sobre el dataset KTH Actions (acciones humanas, Schuldt, Laptev y Caputo, ICPR 2004). No consta en la informacion disponible el numero de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). El espejo anade `model.safetensors` sin el prefijo `module.` de DDP, un `config.json` con los hiperparametros registrados en el log y un script `openstl_hub.py` para cargar el modelo; se verifico la carga estricta y un forward en CPU con OpenSTL v0.3.0, pero las metricas no se reevaluaron.

## Capacidades

- Prediccion de video a corto plazo: genera 20 fotogramas futuros a partir de 10 fotogramas observados.
- Forecasting espacio-temporal en video monocanal de 128x128 pixeles.
- Modelado de movimiento humano en el dominio de KTH Actions (caminar, correr, saludar, etc.).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: no procesa texto.
- Sin modo thinking, vision general, audio ni otras modalidades.
- Sin generacion de texto, codigo ni matematicas.

## Casos de uso

- Investigacion en prediccion de video: servir como baseline reproducible de SimVP+ViT sobre KTH para comparar nuevas arquitecturas de forecasting espacio-temporal con las mismas metricas (MSE, MAE, SSIM, PSNR, LPIPS).
- Reproduccion de resultados del benchmark OpenSTL: el checkpoint permite verificar las cifras publicadas en la documentacion sin reentrenar, gracias a la copia safetensors bit a bit identica.
- Prototipos de vigilancia y analisis de movimiento: predecir la evolucion de una secuencia de fotogramas de una persona para detectar anomalias de movimiento en video de baja resolucion.
- Educacion y docencia: ejemplo practico de pipeline de carga de pesos en safetensors, reconstruccion de configuracion desde un log y forward en CPU para cursos de vision por computador.
- Pruebas de integracion de OpenSTL: validar la compatibilidad de la version v0.3.0 con `timm<=0.6.11` y el flujo de carga desde Hugging Face Hub.
- Experimentos de compresion y eficiencia: al ser un modelo de 15,33M de parametros y 112 GFLOPs, sirve para medir latencia y throughput en hardware modesto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados en la model card (procedentes de la documentacion de OpenSTL, no remedidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 12,7M | 112,0G | 28 | 56,57 | 459,3 | 0,8947 | 26,19 | 0,27494 |

No se han publicado resultados comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 15,33M de parametros en fp32 el peso ocupa aproximadamente 61 MB, y el coste dominante es el tensor de activaciones de la secuencia (10 a 20 fotogramas de 1x128x128).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; se ha verificado un forward en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch y OpenSTL v0.3.0 mediante `openstl_hub.py`; no consta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: la documentacion declara 28 FPS para esta configuracion; no se dispone de mediciones propias.

## Comparativa con modelos similares

No se dispone de datos de otros checkpoints de la familia OpenSTL en la informacion proporcionada para establecer una comparativa numerica fiable. La model card menciona que este checkpoint tambien esta incluido en el repositorio `OpenSTL-KTH` junto con otras variantes, pero no se detallan sus metricas.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenSTL-kth20_simvp_vit_one_ep100 | 15,33M | 10 fotogramas 1x128x128 | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otras variantes OpenSTL-KTH | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a instrucciones; cualquier uso conversacional es inadecuado.
- Dominio muy restringido: entrenado solo con KTH Actions, video monocanal de 128x128 y movimiento humano; el rendimiento fuera de ese dominio no esta caracterizado.
- Discrepancia de parametros: la documentacion de OpenSTL declara 12,7M y el checkpoint contiene 15,33M; conviene verificar antes de citar cifras.
- Licencia de los datos: el dataset KTH Actions es gratuito para uso no comercial segun sus autores; el uso comercial de estos pesos requiere revisar esos terminos aunque la licencia del codigo sea Apache-2.0.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, y las metricas no han sido reevaluadas por el publicador del espejo.
- Riesgo de alucinacion en sentido estricto no aplica, pero si existe riesgo de predicciones visualmente plausibles pero incorrectas en secuencias fuera de distribucion.
- Sin soporte documentado de cuantizacion ni de despliegue en servidores de inferencia estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: baja validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_vit_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
