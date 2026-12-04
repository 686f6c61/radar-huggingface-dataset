# gatheluck/raev2-k7-nyuv2-dpt

## Resumen

RAEv2 K7 DPT es un cabezal de estimacion de profundidad metrica (depth estimation) construido sobre el encoder congelado DINOv3-L/16 y entrenado sobre el conjunto de datos NYUv2. Lo desarrolla el equipo Vision Model Baselines (usuario gatheluck) como material reproducibilidad para la Figura 3 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo generativo ni un LLM: es un checkpoint de 48 tensores que implementa la cabeza DPT que transforma caracteristicas intermedias del encoder en un mapa de profundidad de 224 x 224 pixeles.

El modelo resuelve una tarea concreta de vision por computador: estimar la profundidad metrica en escenas de interior a partir de una unica imagen RGB. Se distribuyen tres semillas (seed-0, seed-1, seed-2) entrenadas de forma independiente para poder medir la variabilidad del entrenamiento; cada una se usa por separado y requiere descargar aparte el encoder fijo DINOv3-L/16 LVD-1689M. El repositorio pesa 0,2 GB y esta publicado bajo licencia DINOv3.

Su relevancia es acotada y experimental: sirve como referencia reproducible de un baseline de profundidad sobre NYUv2 y como ejemplo de adaptacion de un encoder de vision congelado mediante una cabeza ligera. No esta pensado para uso en produccion ni para tareas generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza DPT sobre encoder ViT congelado DINOv3-L/16 |
| Parametros totales | 48 tensores en la cabeza DPT; parametros del encoder no incluidos en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224 x 224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (license_name: dinov3-license, license: other) |
| Formato de pesos | safetensors (weights/seed-0.safetensors, seed-1, seed-2) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder ViT-L/16 DINOv3 congelado (variante LVD-1689M) con una cabeza DPT de 48 tensores. La cabeza lee mapas de caracteristicas intermedios normalizados en los bloques 5, 11, 17 y 23 (indexacion desde cero) del encoder, con 1.024 canales por mapa, y los combina para producir un mapa de profundidad de 224 x 224. El encoder no se incluye en el repositorio: debe obtenerse por separado el fichero `dinov3_vitl16_pretrain_lvd1689m-8aa4cbdd.pth` desde el repositorio nyu-visionx/RAEv2-models.

El entrenamiento se realizo sobre NYUv2 (654 imagenes de evaluacion en la particion original) y se repitio con tres semillas independientes para caracterizar la varianza. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de regresion de profundidad). La innovacion principal es metodologica: fijar el encoder y entrenar solo una cabeza ligera, lo que permite comparar baselines de vision de forma controlada y reproducible.

## Capacidades

- Estimacion de profundidad metrica monocular en escenas de interior (salida en metros).
- Entrada de imagen RGB a 224 x 224; salida de mapa de profundidad de la misma resolucion.
- Aprovechamiento de caracteristicas multi-escala del encoder DINOv3 en cuatro bloques (5, 11, 17, 23).
- Reproducibilidad mediante tres semillas con hashes SHA-256 publicados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa texto).
- Sin modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Reproduccion de baselines academicos: permite replicar la Figura 3 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era* cargando cada semilla y comparando el RMSE de profundidad no alineada.
- Evaluacion controlada de encoders de vision: al mantener el encoder congelado, sirve para aislar el efecto de la cabeza DPT y comparar variantes de adaptacion sobre NYUv2.
- Estudio de variabilidad de entrenamiento: las tres semillas permiten medir la desviacion tipica del RMSE (0,002 m) y analizar la estabilidad del entrenamiento.
- Prototipado de estimacion de profundidad en interiores: util para experimentar con mapas de profundidad metrica en imagenes de escenas domesticas antes de invertir en modelos mayores.
- Docencia e investigacion en vision: ejemplo minimo (0,2 GB) de como adaptar un ViT congelado con una cabeza ligera para una tarea densa de regresion.
- Verificacion de conversiones de pesos: los hashes SHA-256 y la comprobacion de que cada checkpoint reproduce pixel a pixel el mapa nativo permiten validar pipelines de conversion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RMSE de profundidad no alineada (NYUv2, 654 imagenes) | 0,436 ± 0,002 m (media ± desviacion tipica entre tres semillas) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo no realiza tareas linguisticas. Tampoco se detallan metricas adicionales de profundidad (AbsRel, delta1, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio de la cabeza pesa 0,2 GB, pero hay que sumar el encoder DINOv3-L/16 (aproximadamente 1.200 M de parametros en ViT-L), lo que en FP16 supone del orden de 2,5 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en FP16 del conjunto encoder + cabeza; A100 o H100 no son necesarias para esta carga.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas, aunque el dato exacto no esta publicado.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y construccion manual del adaptador y la cabeza segun `task_config.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAEv2 K7 DPT (este) | Cabeza DPT de 48 tensores + encoder DINOv3-L/16 | Imagen 224 x 224 | Profundidad metrica NYUv2 | DINOv3 License | Hugging Face (gatheluck/raev2-k7-nyuv2-dpt) |
| Depth Anything V2 | no disponible en la informacion | no disponible | Profundidad monocular | no disponible en la informacion | no disponible en la informacion |
| MiDaS | no disponible en la informacion | no disponible | Profundidad monocular | no disponible en la informacion | no disponible en la informacion |
| DPT original (Ranftl et al.) | no disponible en la informacion | no disponible | Profundidad monocular | no disponible en la informacion | no disponible en la informacion |

No se dispone en la informacion proporcionada de datos comparativos verificables de parametros, contexto o rendimiento de las alternativas, por lo que la comparativa cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en profundidad metrica de interiores; no realiza generacion de texto, codigo ni tareas linguisticas.
- Entrenado y evaluado sobre NYUv2 (654 imagenes de evaluacion); el rendimiento fuera de ese dominio (exteriores, otras camaras, otras resoluciones) no esta caracterizado.
- La evaluacion completa no se repitio para esta conversion: solo se verifico que cada checkpoint reproduce pixel a pixel el mapa de profundidad nativo en tres imagenes de test.
- Requiere descargar por separado el encoder DINOv3-L/16 y construir manualmente el adaptador y la cabeza; no es un pipeline autonomo.
- Las tres semillas deben usarse de una en una; no estan pensadas para promediarse ni combinarse en inferencia.
- Licencia DINOv3 License (license: other): conviene revisar los terminos antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- Riesgo de sesgo inherente al dataset NYUv2 (escenas de interior de un entorno geografico y cultural concreto).
- Riesgo de alucinacion en el sentido de predicciones de profundidad plausibles pero incorrectas en regiones ambiguas o con poca textura.
- Sin datos publicados de latencia, throughput ni consumo de VRAM, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-nyuv2-dpt
- Encoder DINOv3-L/16 LVD-1689M (nyu-visionx/RAEv2-models): https://huggingface.co/nyu-visionx/RAEv2-models/blob/213e3f0c7b94a496c29c6b385effd1b8fa47642b/encoders/dinov3/dinov3_vitl16_pretrain_lvd1689m-8aa4cbdd.pth
- Guia de evaluacion (CVPR_ADAPTATION.md): https://github.com/gatheluck/VisionModelBaselines/blob/main/docs/CVPR_ADAPTATION.md
- Dataset oficial NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
- Paper de referencia del dataset (Silberman et al., ECCV 2012): no disponible como enlace directo en la informacion proporcionada
- Repositorio del proyecto VisionModelBaselines: https://github.com/gatheluck/VisionModelBaselines
