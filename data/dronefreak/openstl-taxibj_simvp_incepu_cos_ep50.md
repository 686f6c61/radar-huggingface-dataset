# dronefreak/OpenSTL-taxibj_simvp_incepu_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_incepu_cos_ep50 es un checkpoint de prediccion espaciotemporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el conjunto de datos TaxiBJ de flujo de multitudes. El modelo implementa la arquitectura SimVP con un encoder IncepU y resuelve una tarea concreta: dado un tensor de 4 fotogramas de entrada de 2 canales y 32x32 pixeles, predecir los 4 fotogramas siguientes. No es un modelo de lenguaje ni un modelo generativo multimodal; es un modelo de vision por computador especializado en forecasting de series espacio-temporales.

El checkpoint contiene 13,79 millones de parametros y se distribuye como espejo no oficial de los pesos publicados en la release `taxibj-weights` del repositorio OpenSTL, con una copia bit-identica en formato safetensors y un `config.json` con los hiperparametros registrados. El entrenamiento original fue de 50 epocas con un schedule de learning rate coseno. La licencia es Apache-2.0.

Su relevancia es acotada pero clara: sirve como referencia reproducible para experimentos de prediccion de trafico y flujo de personas, y como bloque de comparacion dentro del benchmark OpenSTL. Para desarrolladores que trabajen en movilidad urbana, simulacion de aglomeraciones o pipelines de vision espacio-temporal, este checkpoint ofrece un punto de partida ligero (0,1 GB de repo) que cabe en cualquier GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder IncepU (red convolucional espaciotemporal) |
| Parametros totales | 13.794.914 (13,79 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 x 2 x 32 x 32) y 4 de salida |
| Tipos de cuantizacion | no disponible; pesos en safetensors y PyTorch `.pth` en precision original |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que prescinde de modulos recurrentes o de atencion compleja: aplica un encoder convolucional para comprimir la secuencia de entrada, un traductor que modela la evolucion temporal en el espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante el encoder es IncepU, una pila de bloques tipo Inception con convoluciones de distintos tamanos de kernel para capturar patrones a varias escalas espaciales. La entrada y la salida son tensores de forma `4 x 2 x 32 x 32`: cuatro pasos temporales, dos canales (flujo de entrada y de salida en TaxiBJ) y rejilla de 32x32 celdas.

El entrenamiento se realizo sobre TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), un dataset de flujo de multitudes derivado de datos GPS de taxis en Pekin. La configuracion registrada es de 50 epocas con schedule coseno. No se documentan en la informacion disponible detalles sobre aumento de datos, funcion de perdida exacta ni tecnicas de regularizacion mas alla de lo que refleja el log de entrenamiento. El checkpoint es un espejo bit-identico del original: no se han reentrenado ni reajustado los pesos.

## Capacidades

- Prediccion espaciotemporal de mapas de flujo de multitudes a partir de 4 fotogramas observados.
- Forecasting de trafico y densidad de personas sobre rejillas de 32x32 con 2 canales.
- Generacion de secuencias de 4 pasos futuros coherentes con la dinamica aprendida del dataset TaxiBJ.
- Inferencia rapida: 533 FPS segun la documentacion de OpenSTL, adecuada para escenarios de simulacion en tiempo real.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU funcional.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Prediccion de flujo de trafico urbano: el modelo toma los ultimos 4 mapas de densidad de vehiculos o personas y devuelve los 4 siguientes, util para alimentar paneles de movilidad con antelacion de minutos.
- Simulacion de aglomeraciones en eventos: integrado en un pipeline de gestion de masas, permite estimar la evolucion del flujo en una rejilla de 32x32 y anticipar puntos criticos.
- Benchmarking de modelos espacio-temporales: sirve como baseline reproducible dentro de OpenSTL para comparar nuevas arquitecturas con las mismas metricas (MSE, MAE, SSIM, PSNR).
- Investigacion academica en forecasting: punto de partida ligero (13,79 M de parametros) para ablaciones sobre encoder, schedule o numero de epocas sin requerir hardware especializado.
- Prototipado en GPU consumer: su tamano reducido permite iterar rapidamente en una RTX 3060 o superior, validando ideas antes de escalar a modelos mayores.
- Docencia y divulgacion: ejemplo claro de prediccion video-a-video con arquitectura convolucional, adecuado para explicar el paradigma SimVP en cursos de vision por computador.
- Generacion de datos sinteticos de trafico: las predicciones pueden usarse para aumentar datasets de simulacion con secuencias plausibles bajo la dinamica de TaxiBJ.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 13,79 M | 3,61 G | 533 | 0,3282 | 15,45 | 0,9835 | 39,45 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precision original (13,79 M de parametros); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia puntual.
- Cabe holgadamente en GPU consumer: GTX 1650, RTX 3060, RTX 4090, asi como en portatiles con grafica integrada moderna.
- Despliegue: requiere clonar OpenSTL en la rama `OpenSTLv0.3.0`, instalar `timm<=0.6.11`, `huggingface_hub` y `safetensors`; el loader `openstl_hub.py` reconstruye el modelo desde el log y hace carga estricta.
- Throughput: 533 FPS segun la documentacion de OpenSTL; la latencia por batch es del orden de milisegundos en GPU moderna.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + IncepU (este) | 13,79 M | 4 -> 4 fotogramas, 2x32x32 | Forecasting TaxiBJ | Apache-2.0 | Hugging Face (espejo) |
| Otros checkpoints OpenSTL TaxiBJ (p. ej. PredRNN, PhyDNet, ConvLSTM) | variable | 4 -> 4 fotogramas, 2x32x32 | Forecasting TaxiBJ | Apache-2.0 | Release `taxibj-weights` de OpenSTL |
| ST-ResNet (Zhang et al., 2017) | no disponible | ventana configurable | Forecasting de flujo | no disponible | Implementaciones de terceros |

No se dispone en la informacion proporcionada de una comparativa numerica frente a PredRNN, PhyDNet o ConvLSTM sobre el mismo split; los resultados de OpenSTL para esos metodos existen en el repositorio original pero no se han incluido aqui.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no razona, no responde a instrucciones y no tiene capacidades de agente.
- Entrenado exclusivamente sobre TaxiBJ (Pekin): su generalizacion a otras ciudades, resoluciones o canales es limitada sin reentrenamiento.
- Rejilla fija de 32x32 y ventana fija de 4 fotogramas: no admite entradas de otra forma sin modificar la arquitectura.
- Riesgo de deriva en predicciones a medio plazo: al ser un modelo de forecasting, los errores se acumulan en horizontes largos; las metricas reportadas corresponden solo a 4 pasos.
- Sesgos derivados de los datos: TaxiBJ refleja patrones de movilidad de una ciudad y periodo concretos, con posibles sesgos demograficos y temporales.
- Licencia Apache-2.0 permite uso comercial del codigo y pesos, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos que pueden restringir algunos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- Requiere versiones concretas de dependencias (`timm<=0.6.11`, OpenSTL v0.3.0); versiones mas recientes pueden romper la carga estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_incepu_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repositorio espejo agregado en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
