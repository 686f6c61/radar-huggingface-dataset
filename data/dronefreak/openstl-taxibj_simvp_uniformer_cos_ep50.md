# dronefreak/OpenSTL-taxibj_simvp_uniformer_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_uniformer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el conjunto de datos TaxiBJ, que modela flujos de multitudes en la ciudad de Pekin a partir de rejillas de 32x32 con dos canales (flujo de entrada y de salida). El modelo combina SimVP, un marco de prediccion de video basado en un autoencoder convolucional puro sin recurrencia ni atencion, con un bloque UniFormer que aporta atencion local-global sobre las representaciones espacio-temporales. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, publicado en NeurIPS 2023 Datasets and Benchmarks Track. El repositorio es un espejo no oficial creado por el usuario dronefreak a partir de los pesos originales de la release `taxibj-weights`.

El modelo resuelve una tarea muy concreta: dado un historico de 4 fotogramas de una rejilla 2x32x32, predecir los 4 fotogramas siguientes. Con 9,53 millones de parametros y 2,71 GFLOPs, esta disenado para ser extremadamente ligero y rapido (1333 FPS segun la documentacion de OpenSTL), lo que lo hace util como referencia de rendimiento en prediccion espacio-temporal y como componente en pipelines de prevision de trafico o movilidad urbana. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un modelo de vision por computador especializado en forecasting de series de mapas de calor.

Su relevancia actual radica en que sirve como baseline reproducible y ligero dentro del ecosistema OpenSTL, y en que el checkpoint se distribuye en safetensors con carga estricta verificada, lo que facilita su integracion en experimentos de investigacion sin depender del formato `.pth` original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + UniFormer (autoencoder convolucional con bloques de atencion local-global) |
| Parametros totales | 9.526.882 (9,53 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 4 fotogramas (4 x 2 x 32 x 32) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, `.pth` (PyTorch) y `.log` de entrenamiento |
| Entrada / salida | 4 x 2 x 32 x 32 in, 4 x 2 x 32 x 32 out |
| FLOPs | 2,71 G |
| FPS | 1333 |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un marco de prediccion de video que prescinde de convoluciones recurrentes y de atencion global: codifica cada fotograma de entrada mediante un encoder convolucional, agrega la informacion temporal con un modulo de traduccion y decodifica la secuencia futura con un decoder convolucional. Sobre esa base, esta variante incorpora bloques UniFormer, que combinan atencion local (dentro de ventanas espacio-temporales) con atencion global, mejorando la captura de dependencias de largo alcance sin el coste cuadratico de un transformer completo. El resultado es un modelo puramente feed-forward, paralelizable y muy rapido en inferencia.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el conjunto TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), que registra flujos de entrada y salida de pasajeros de taxi en rejillas de 32x32 a lo largo del tiempo. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica destacable es la combinacion SimVP + UniFormer dentro del benchmark OpenSTL, que permite comparar de forma homogenea metodos de prediccion espacio-temporal bajo las mismas condiciones de entrenamiento.

## Capacidades

- Prediccion espacio-temporal de mapas de flujo: dado un historico de 4 fotogramas de una rejilla 2x32x32, genera los 4 fotogramas siguientes.
- Forecasting de trafico y movilidad urbana sobre rejillas de 32x32 con dos canales (flujo de entrada y de salida).
- Inferencia muy rapida (1333 FPS) gracias a su arquitectura feed-forward sin recurrencia.
- Modelado de dependencias espacio-temporales mediante atencion local-global (UniFormer) combinada con convoluciones (SimVP).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la prediccion de rejillas.

## Casos de uso

- Prevision de flujo de trafico urbano: el modelo toma 4 fotogramas historicos de una rejilla de 32x32 y predice los 4 siguientes, lo que permite anticipar congestiones en zonas de la ciudad a corto plazo con un coste computacional minimo.
- Baseline en investigacion de prediccion espacio-temporal: sirve como referencia reproducible (MSE 0,3268, MAE 15,16) para comparar nuevos metodos dentro del benchmark OpenSTL.
- Planificacion de recursos de transporte: la prediccion de flujos de entrada y salida de taxis por zona permite dimensionar flotas o turnos de conductores con antelacion de minutos.
- Prototipado rapido en entornos con recursos limitados: sus 9,53 M de parametros y 2,71 GFLOPs permiten ejecutarlo en CPU o en GPUs de gama baja para validar pipelines de forecasting antes de escalar a modelos mayores.
- Simulacion y analisis de movilidad urbana: integrado en herramientas de analisis de datos de movilidad, el modelo puede generar escenarios contrafactuales de flujo a partir de historicos reales.
- Educacion y docencia: como ejemplo compacto y bien documentado de arquitectura SimVP + UniFormer para ensenar tecnicas de prediccion de video y forecasting espacio-temporal.
- Componente en sistemas de alerta temprana: la prediccion a 4 pasos puede alimentar sistemas que detecten picos anormales de flujo y activen avisos operativos.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epoch | 9,52 M | 2,71 G | 1333 | 0,3268 | 15,16 | 0,9844 | 39,64 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en precision de entrenamiento (9,53 M de parametros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para ejecutarse incluso en CPU. GPUs como RTX 3060, RTX 4090, A100 o H100 no aportan ventaja significativa por el reducido tamano.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` proporcionado; el modelo se ejecuta mediante `method._predict(x, y)` tras cargar con `load_openstl`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: 1333 FPS segun la documentacion de OpenSTL, lo que equivale a menos de 1 ms por inferencia en el hardware de referencia.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros checkpoints comparables del benchmark OpenSTL (por ejemplo, variantes SimVP puras, PredRNN, ConvLSTM o Earthformer) con sus metricas y especificaciones para establecer una comparativa rigurosa. La model card unicamente reporta los resultados de esta variante. Se indica, por tanto, que la comparativa detallada no esta disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice rejillas de 2x32x32 con 4 fotogramas de entrada y 4 de salida; no es reutilizable para otras resoluciones o tareas sin reentrenamiento.
- Entrenado exclusivamente sobre TaxiBJ (Pekin), por lo que su rendimiento puede degradarse en otras ciudades, paises o patrones de movilidad distintos.
- Riesgo de error acumulado en predicciones multi-paso: al predecir 4 fotogramas de golpe, los errores pueden amplificarse en horizontes mayores si se usa de forma autoregresiva.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones ni razonamiento.
- Los datos de entrenamiento (TaxiBJ) tienen sus propios terminos de uso, que pueden restringir aplicaciones comerciales aunque la licencia del codigo y pesos sea Apache-2.0.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, y las metricas no han sido re-evaluadas por el autor del espejo.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, aunque al derivarse de datos de movilidad de una unica ciudad puede reflejar patrones locales no generalizables.
- Advertencia de produccion: verificar la compatibilidad con la version exacta de OpenSTL (v0.3.0) y con `timm<=0.6.11`, tal como indica la model card.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_uniformer_cos_ep50
- Repositorio benchmark TaxiBJ en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
