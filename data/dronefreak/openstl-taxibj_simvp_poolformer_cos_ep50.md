# dronefreak/OpenSTL-taxibj_simvp_poolformer_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_poolformer_cos_ep50 es un checkpoint de predicción espacio-temporal entrenado sobre el conjunto de datos TaxiBJ, que modela flujos de multitudes de taxis en rejillas de 32x32 píxeles con dos canales. Lo desarrolla el CAIRI AI Lab de la Westlake University dentro del proyecto OpenSTL, un benchmark integral de aprendizaje predictivo espacio-temporal presentado en NeurIPS 2023 (Datasets and Benchmarks Track). Este repositorio concreto es un espejo no oficial del peso original publicado en la release taxibj-weights de GitHub, con una copia bit a bit idéntica en safetensors.

El modelo combina la arquitectura SimVP (Simplified Video Prediction), que aprende la dinámica temporal de forma puramente convolucional sin módulos recurrentes ni mecanismos de atención complejos, con un bloque PoolFormer que sustituye la atención por un pooling de tokens para capturar dependencias espaciales globales. Con 7,75 millones de parámetros y 2,06 GFLOPs, está pensado para pronosticar 4 fotogramas futuros a partir de 4 fotogramas observados de un mapa de calor de tráfico.

Es relevante ahora como pieza de referencia para investigadores que trabajan en predicción de series espacio-temporales (tráfico, climatología, vídeo) y quieren un baseline ligero, reproducible y con licencia permisiva para comparar arquitecturas. Su tamaño reducido permite ejecutarlo en CPU y en GPUs de consumo, lo que facilita la experimentación rápida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + PoolFormer (convolucional espacio-temporal con pooling de tokens) |
| Parametros totales | 7.753.314 (7,75 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 4 fotogramas (4 x 2 x 32 x 32) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precisión nativa) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| FLOPs | 2,06 G |
| FPS (inferencia) | 1827 |
| Forma de entrada | 4 x 2 x 32 x 32 (T x C x H x W) |
| Forma de salida | 4 x 2 x 32 x 32 (T x C x H x W) |
| Entrenamiento | 50 épocas, schedule coseno |

## Arquitectura y entrenamiento

SimVP es un modelo de predicción de vídeo puramente convolucional que prescinde de módulos recurrentes y de atención explícita. Su diseño consta de un encoder que comprime la secuencia de entrada a lo largo del eje temporal y espacial, un traductor que modela la dinámica latente y un decoder que expande la representación hasta los fotogramas futuros. En esta variante, el traductor incorpora bloques PoolFormer, que reemplazan la autoatención por una operación de pooling sobre los tokens (promedio de vecinos) seguida de una capa MLP, lo que reduce el coste computacional manteniendo un campo receptivo global.

El entrenamiento se realizó durante 50 épocas con un schedule de learning rate coseno sobre el dataset TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), que registra flujos de entrada y salida de taxis en Pekín en rejillas de 32x32 con dos canales. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset más allá de su origen. No se menciona uso de RLHF ni DPO, al tratarse de una tarea de regresión espacio-temporal. El checkpoint se publica como espejo no oficial del peso original de la release taxibj-weights, verificado con carga estricta y forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Predicción espacio-temporal de flujos de multitudes: genera 4 fotogramas futuros de un mapa de calor de tráfico a partir de 4 fotogramas observados.
- Modelado de dinámica temporal y dependencias espaciales globales mediante bloques PoolFormer.
- Inferencia rápida: 1827 FPS según la documentación de OpenSTL.
- Ejecución en CPU y GPU de consumo gracias a su tamaño reducido (7,75 M de parámetros).
- Integración con el ecosistema OpenSTL mediante el loader `openstl_hub.py` incluido en el repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo numérico de regresión, no un modelo de lenguaje.
- No dispone de capacidades multilingües, de visión general ni de modo de razonamiento; su dominio es exclusivamente la predicción de series espacio-temporales en rejillas.

## Casos de uso

- Predicción de tráfico urbano: el modelo estima la densidad de flujo de taxis en los próximos 4 intervalos a partir de los 4 anteriores, útil para sistemas de gestión de movilidad y planificación de rutas en rejillas de 32x32.
- Baseline de investigación en predicción espacio-temporal: sirve como referencia reproducible para comparar nuevas arquitecturas (Transformers, SSM, modelos híbridos) sobre el benchmark TaxiBJ con métricas MSE, MAE, SSIM y PSNR ya publicadas.
- Prototipado rápido en CPU: al tener 7,75 M de parámetros y 2,06 GFLOPs, permite iterar en un portátil sin GPU para validar pipelines de datos y preprocesado antes de escalar a modelos mayores.
- Docencia y experimentación: su licencia Apache-2.0 y su tamaño lo hacen adecuado para cursos de aprendizaje profundo aplicado a series temporales y vídeo.
- Predicción de ocupación en infraestructuras: el mismo esquema 4→4 puede adaptarse a otros mapas de calor (aparcamientos, aforos, sensores ambientales) reentrenando el modelo sobre datos propios.
- Validación de pipelines de despliegue: útil para probar integraciones con OpenSTL, carga de safetensors y verificación de forward pass en entornos de CI antes de migrar a checkpoints de mayor tamaño.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epoch | 7,75 M | 2,06 G | 1827 | 0,3273 | 15,39 | 0,9840 | 39,46 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en precisión nativa (7,75 M de parámetros, ~31 MB en fp32), más el espacio para tensores de entrada y activaciones.
- GPU recomendadas: cualquier GPU moderna sirve; se puede usar A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama baja. El modelo no aprovecha la capacidad de GPUs de datacenter por su reducido tamaño.
- Cabe en cualquier GPU de consumo e incluso en CPU; el forward pass en CPU está verificado según la model card.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, el loader `openstl_hub.py` incluido, y `timm<=0.6.11` como dependencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 1827 FPS según la documentación de OpenSTL; la latencia por lote es del orden de milisegundos en GPU y de decenas de milisegundos en CPU, aunque no se aportan medidas desglosadas.

## Comparativa con modelos similares

| Modelo | Params | Contexto / ventana | MSE (TaxiBJ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + PoolFormer (este) | 7,75 M | 4 → 4 fotogramas, 2x32x32 | 0,3273 | Apache-2.0 | Hugging Face (espejo) y GitHub |
| SimVP (variante base OpenSTL) | no disponible en la información | 4 → 4 fotogramas | no disponible en la información | Apache-2.0 | GitHub OpenSTL |
| Otros métodos del benchmark OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la información | 4 → 4 fotogramas | no disponible en la información | Apache-2.0 | GitHub OpenSTL |

No se dispone en la información proporcionada de cifras comparativas de otros métodos del benchmark para este mismo split, por lo que la comparativa cuantitativa queda limitada al dato propio.

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; los autores pueden solicitar cambios o retirada.
- Dominio muy restringido: entrenado exclusivamente sobre TaxiBJ (flujos de taxis en Pekín, rejilla 32x32, 2 canales); no generaliza a otras ciudades, resoluciones o variables sin reentrenamiento.
- Ventana fija de 4 fotogramas de entrada y 4 de salida; no admite contextos variables.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de degradación ante distribuciones distintas a las del entrenamiento (eventos atípicos, cambios de estacionalidad, festivos).
- Las métricas publicadas proceden de la documentación de OpenSTL y no han sido re-evaluadas en este repositorio; conviene verificarlas antes de usarlas como referencia en producción.
- La licencia Apache-2.0 cubre el código y los pesos, pero los datos de entrenamiento (TaxiBJ) tienen sus propios términos que pueden restringir ciertos usos.
- Requiere `timm<=0.6.11` y OpenSTL v0.3.0; versiones más recientes pueden romper la carga estricta del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_poolformer_cos_ep50
- Repositorio benchmark OpenSTL-TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos taxibj-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones vis-traffic: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
