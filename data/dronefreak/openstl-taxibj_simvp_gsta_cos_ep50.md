# dronefreak/OpenSTL-taxibj_simvp_gsta_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_gsta_cos_ep50 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos TaxiBJ de flujo de multitudes, publicado como espejo no oficial por el usuario dronefreak a partir del release oficial de OpenSTL. No es un modelo de lenguaje: es una red convolucional recurrente espacio-temporal (SimVP con bloques gSTA) que, dadas 4 observaciones consecutivas de un mapa de flujo de 2 canales y 32x32 pixeles, predice los 4 frames siguientes. El modelo es relevante como referencia reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track) para tareas de forecasting urbano, trafico y climatologia.

El checkpoint contiene 9.968.738 parametros (9,96 M), ocupa alrededor de 0,1 GB en el repositorio y se distribuye en formato safetensors con copia bit-exacta del .pth original. La arquitectura SimVP combina un encoder-decodificador convolucional con un modulo de traduccion temporal y bloques gSTA (gated Spatio-Temporal Attention), una variante de atencion espacio-temporal con compuertas. El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno.

Su interes practico es doble: por un lado, sirve como baseline ligero y desplegable en CPU para experimentos de prediccion de series espacio-temporales; por otro, la publicacion incluye un loader (`openstl_hub.py`) y un `config.json` reconstruido a partir del log de entrenamiento, lo que facilita la carga estricta con OpenSTL v0.3.0 sin necesidad de reproducir el pipeline de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloques gSTA (encoder-decodificador convolucional + atencion espacio-temporal con compuertas) |
| Parametros totales | 9.968.738 (9,96 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 4 frames, salida de 4 frames |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision/forecasting, sin capacidad linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y .pth (PyTorch original) |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de modulos recurrentes explicitos o de transformers completos: un encoder convolucional comprime cada frame de entrada, un translator aprende la dinamica temporal en el espacio latente y un decoder reconstruye los frames futuros. La variante gSTA incorpora bloques de atencion espacio-temporal con compuertas (gated Spatio-Temporal Attention), que modelan dependencias a largo plazo entre parches sin el coste cuadratico de una atencion global completa. La entrada es un tensor de forma 4 x 2 x 32 x 32 (4 frames, 2 canales, 32x32) y la salida tiene la misma forma.

El entrenamiento se realizo sobre TaxiBJ, un dataset de flujo de multitudes en Pekin derivado del dataset original de ST-ResNet (Zhang, Zheng y Qi, AAAI 2017), con 50 epocas y un scheduler coseno. No se documentan en la informacion disponible el numero exacto de tokens o muestras, la composicion detallada del dataset ni el uso de RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint se publica como espejo no oficial del release `taxibj-weights` de OpenSTL; el autor verifica round-trip bit-exacto a safetensors, carga estricta y forward pass en CPU con OpenSTL v0.3.0, pero no ha re-evaluado las metricas.

## Capacidades

- Prediccion espacio-temporal de video: dado un tensor de 4 frames de 2 canales y 32x32, genera los 4 frames siguientes.
- Forecasting de flujo de multitudes y trafico sobre rejillas urbanas de 32x32.
- Inferencia en CPU (verificada por el autor) y en GPU mediante PyTorch.
- Carga estricta con OpenSTL v0.3.0 a traves del loader `openstl_hub.py` incluido en el repositorio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del forecasting de rejillas.

## Casos de uso

- Prediccion de flujo de trafico urbano: el modelo toma 4 mapas consecutivos de densidad de vehiculos o multitudes en una rejilla 32x32 y predice los 4 siguientes, util para planificacion de rutas y gestion de semaforos en prototipos de investigacion.
- Baseline en experimentos academicos de forecasting espacio-temporal: sirve como referencia ligera (9,96 M de parametros) contra la que comparar arquitecturas nuevas en el benchmark OpenSTL.
- Prediccion meteorologica a corto plazo sobre rejillas de baja resolucion: la misma forma de entrada (4 x C x 32 x 32) permite reutilizar el modelo con canales de temperatura, precipitacion o viento tras un reentrenamiento o fine-tuning.
- Monitorizacion de afluencia en recintos: con mapas de ocupacion de 32x32 se pueden anticipar aglomeraciones en estaciones, estadios o eventos con horizonte de 4 pasos.
- Prototipado en entornos sin GPU: al ejecutar en CPU con un coste de 2,62 GFLOPs por muestra, es viable para demos, notebooks y validacion de pipelines antes de escalar a modelos mayores.
- Generacion de datos sinteticos de series espacio-temporales: las predicciones pueden usarse como aumentacion o simulacion en pipelines de entrenamiento de otros modelos de forecasting.
- Investigacion sobre atencion espacio-temporal: los bloques gSTA permiten estudiar el efecto de la atencion con compuertas en tareas de prediccion sin el coste de un transformer completo.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 9,96 M | 2,62 G | 1217 | 0,3246 | 15,03 | 0,9844 | 39,71 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos sobre TaxiBJ.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch pequeno (9,96 M de parametros, aproximadamente 40 MB de pesos, mas activaciones de 4 x 2 x 32 x 32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en RTX 3060, RTX 4090, A100 o H100, aunque el modelo es tan pequeno que la GPU no es necesaria.
- Cabe en cualquier GPU de consumo e incluso en CPU; el autor verifica un forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 1217 FPS segun la documentacion de OpenSTL, con 2,62 GFLOPs por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + gSTA (este) | 9,96 M | 4 -> 4 frames, 32x32 | Forecasting TaxiBJ | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL SimVP (sin gSTA) | no disponible en la informacion | 4 -> 4 frames | Forecasting TaxiBJ | Apache-2.0 | Release oficial OpenSTL |
| ST-ResNet (Zhang et al., 2017) | no disponible en la informacion | ventana configurable | Forecasting TaxiBJ | no disponible | Codigo original |

No se dispone en la informacion proporcionada de datos de rendimiento de las alternativas para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto ni responde a prompts; cualquier uso como modelo conversacional es invalido.
- Dominio muy restringido: entrenado exclusivamente sobre TaxiBJ (flujo de multitudes en Pekin); el rendimiento fuera de ese dominio o con otra resolucion de rejilla no esta garantizado.
- Forma de entrada fija: 4 x 2 x 32 x 32; no admite ventanas de contexto mayores ni resoluciones distintas sin reentrenamiento.
- Riesgo de alucinacion en el sentido de predicciones fisicamente implausibles en horizontes largos; el modelo solo predice 4 pasos.
- Sesgos derivados de los datos de entrenamiento: la distribucion de TaxiBJ refleja patrones concretos de Pekin y puede no generalizar a otras ciudades o periodos.
- Restricciones de licencia: el checkpoint es Apache-2.0, pero el dataset TaxiBJ tiene sus propios terminos que pueden restringir ciertos usos; el autor lo advierte explicitamente.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el publicador del espejo.
- Sin mantenimiento documentado: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_gsta_cos_ep50
- Repositorio benchmark OpenSTL-TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
