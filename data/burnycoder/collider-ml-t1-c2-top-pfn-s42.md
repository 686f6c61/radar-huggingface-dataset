# BurnyCoder/collider-ml-t1-c2-top-pfn-s42

## Resumen

BurnyCoder/collider-ml-t1-c2-top-pfn-s42 es un modelo de aprendizaje automatico para clasificacion de jets en fisica de altas energias (jet tagging), desarrollado por Libor "Burny" Burian en Hypercurious Lab. Concretamente, el modelo discrimina entre jets originados por quarks top y jets de QCD (gluones y quarks ligeros), una tarea central en los analisis de colisionadores como el LHC. El identificador de ejecucion es `t1_c2_top_pfn_s42`, encuadrado en el track `track1` (control) y entrenado sobre el dataset `top`.

El modelo es extremadamente compacto: 57.130 parametros, lo que lo situa en la categoria de modelos ligeros de proposito especifico, no en la de modelos de lenguaje. La model card menciona la etiqueta `lorentz-equivariant`, lo que sugiere el uso de arquitecturas con invarianza o equivarianza de Lorentz para procesar las componentes de los constituyentes del jet (energia y momento). El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia radica en que demuestra un enfoque de "physics-informed machine learning" con un coste computacional minimo y metricas de evaluacion detalladas (ROC AUC de 0,97173, ECE de 0,00134), lo que lo hace interesante como referencia reproducible en tareas de jet tagging y como ejemplo de modelos pequenos con calibracion muy ajustada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetada como `lorentz-equivariant` y `pfn` en el nombre; framework PyTorch) |
| Parametros totales | 57.130 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de clasificacion, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio PyTorch; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Las etiquetas indican `lorentz-equivariant` y `pytorch`, y el nombre del run incluye `pfn`, lo que apunta a una Particle Flow Network (PFN) o una variante equivariante de Lorentz de la misma. Con 57.130 parametros, el modelo es lo bastante pequeno para entrenarse y evaluarse en una sola GPU de consumo.

El entrenamiento se realizo sobre el dataset `top`, dentro del track `track1` (`control`). No se especifican el numero de ejemplos, la composicion del dataset, el numero de epocas, la funcion de perdida ni si se aplico algun tipo de calibracion post-hoc; la metrica ECE aparece como "val temp-scaled", lo que sugiere que se aplico escalado de temperatura sobre el conjunto de validacion. Tampoco se documenta el uso de tecnicas como aumento de datos o regularizacion. El codigo y el paper asociado se enlazan en el repositorio de GitHub del autor.

## Capacidades

- Clasificacion binaria de jets: distingue jets de top frente a jets de QCD.
- Etiquetado a nivel de jet a partir de las componentes de los constituyentes (energia, momento, numero de constituyentes).
- Prediccion con probabilidad calibrada (ECE de 0,00134 en validacion con escalado de temperatura).
- Evaluacion con metricas especificas de fisica de colisionadores: ROC AUC, R50, R30 y QCD Mass-Sculpting DCorr.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta soporte de vision, audio ni modo de razonamiento.

## Casos de uso

- Seleccion de eventos en analisis de top: el modelo puede aplicarse como filtro rapido para separar candidatos a jets de top de jets de QCD en pipelines de reconstruccion offline, gracias a su ROC AUC de 0,97173 y su bajo coste computacional.
- Control de calidad de datos en simulacion: al ser un modelo de 57.130 parametros, puede ejecutarse sobre grandes muestras simuladas para verificar la coherencia de la etiquetacion y detectar anomalias en la distribucion de jets.
- Estudio de calibracion de clasificadores: su ECE de 0,00134 lo convierte en una referencia util para comparar metodos de calibracion (temperature scaling) en modelos de jet tagging.
- Pruebas de reproducibilidad en investigacion: el run `t1_c2_top_pfn_s42` con track `control` y dataset `top` sirve como linea base reproducible para comparar arquitecturas equivariantes de Lorentz frente a baselines no equivariantes.
- Prototipado en GPU de consumo: con 57.130 parametros, el modelo cabe en cualquier GPU consumer y permite iterar rapidamente en experimentos de fisica de altas energias sin acceso a cluster.
- Evaluacion de metricas de sculpting: el valor de QCD Mass-Sculpting DCorr (0,79754) permite usar el modelo para estudiar el impacto de la clasificacion en la forma de la distribucion de masa de QCD, relevante en busquedas de nuevas fisicas.
- Docencia y divulgacion: como ejemplo compacto de ML aplicado a fisica de colisionadores con metricas publicadas y codigo abierto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 0,91698 |
| ROC AUC / Macro OvO AUC | 0,97173 |
| R50 | 94,79531 |
| R30 | 302,71964 |
| ECE (val temp-scaled) | 0,00134 |
| QCD Mass-Sculpting DCorr | 0,79754 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Los valores anteriores son las metricas de evaluacion del propio run, extraidas de `results/t1_c2_top_pfn_s42.json` segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 57.130 parametros en precision completa (float32) los pesos ocupan aproximadamente 0,23 MB, por lo que el cuello de botella es el tamano del lote y de las entradas, no el modelo.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere memoria alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo (el framework declarado en las etiquetas); no se documentan exportaciones a ONNX, TorchScript, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de clasificacion de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no incluye comparaciones con otros clasificadores de jet tagging (por ejemplo, redes basadas en ParticleNet, ParT o arquitecturas equivariantes de Lorentz), ni se han encontrado referencias en la busqueda web asociada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/collider-ml-t1-c2-top-pfn-s42 | 57.130 | No aplica | ROC AUC 0,97173 | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre el dataset `top`, el modelo puede degradarse si se aplica a distribuciones de jets distintas a las de entrenamiento (dominios de colisionador o condiciones de seleccion diferentes).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de sobreconfianza en las probabilidades predichas fuera de la distribucion de entrenamiento; la ECE reportada corresponde a validacion con escalado de temperatura y no garantiza calibracion en otros conjuntos.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: licencia MIT, permite uso comercial, modificacion y redistribucion con atribucion; no se especifican restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, y el repositorio ocupa 0,0 GB, lo que sugiere que los pesos pueden no estar publicados o que el repositorio solo contiene la model card; conviene verificar la disponibilidad real de los artefactos antes de integrarlo. Tampoco se documenta el pipeline de inferencia ni el formato exacto de entrada, por lo que es necesario consultar el repositorio de GitHub del autor para reproducir la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-c2-top-pfn-s42
- Codigo y paper: https://github.com/BurnyCoder/collider-physics-machine-learning
