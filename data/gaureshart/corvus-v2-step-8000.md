# gaureshart/corvus-v2-step-8000

## Resumen

Corvus v2 (step 8000) es un checkpoint intermedio de un modelo de seleccion de jugadas de ajedrez desarrollado por gaureshart mediante fine-tuning sobre el modelo base corvus-v1. Se construye con la libreria Laya y se entrena sobre el dataset MyChessLab Open Chess Evaluations (configuracion sf19-12m-mpv3), con evaluaciones derivadas de Stockfish y un objetivo de entropia cruzada suave. El modelo cuenta con 421 millones de parametros y un repositorio de 0,8 GB en formato safetensors.

Su relevancia es acotada: se trata de un proyecto experimental con cero descargas y cero likes en el Hub, publicado el 27 de diciembre de 2026, que no ha completado su primera epoca de entrenamiento ni la etapa de calibracion final. El autor lo plantea explicitamente como material de investigacion para ranking de jugadas, no como motor de ajedrez listo para produccion.

La ficha se elabora a partir de los metadatos del Hub y de la model card; no hay informacion publicada sobre arquitectura interna, contexto, benchmarks ni requisitos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (libreria Laya; sin detalle de capas ni tipo de transformer en la model card) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (tarea de seleccion de jugadas de ajedrez, no generacion de lenguaje natural) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna: solo indica que el modelo se ha construido con la libreria Laya y que parte de corvus-v1 como modelo base. Con 421.293.830 parametros y un tamano de repositorio de 0,8 GB, los pesos encajan en precision de 16 bits (aproximadamente 842 MB teoricos), lo que es coherente con un checkpoint sin cuantizar.

El entrenamiento se realizo sobre el dataset MyChessLab Open Chess Evaluations con la configuracion sf19-12m-mpv3, con objetivo de entropia cruzada suave (soft cross-entropy) y 8.000 actualizaciones del optimizador completadas en 2 GPU. El checkpoint corresponde a una epoca parcial: no es el modelo final de una epoca y no ha pasado por la etapa de calibracion final. No se documentan el numero de tokens, la composicion del dataset, ni el uso de RLHF o DPO.

## Capacidades

- Seleccion y ranking de jugadas de ajedrez en posiciones dadas, segun la intencion declarada ("chess move-selection model").
- Enfoque en ajedrez posicional, a juzgar por la etiqueta "positional-chess" del repositorio.
- Entrenamiento con evaluaciones etiquetadas por Stockfish (configuracion sf19-12m-mpv3), orientado a replicar rankings de motor.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre ranking de jugadas: el modelo puntua candidatos en posiciones concretas y permite comparar su ordenacion con la de Stockfish sobre el dataset de evaluaciones.
- Estudio de modelos pequenos para ajedrez: con 421 millones de parametros sirve como referencia de partida para analizar el efecto del numero de actualizaciones en checkpoints intermedios (step 8000 frente a versiones finales).
- Generacion de etiquetas auxiliares en pipelines de datos: su salida de ranking puede usarse como senal complementaria en conjuntos de posiciones ya evaluados por motor, siempre tras validacion independiente.
- Experimentos de destilacion: al entrenarse con entropia cruzada suave sobre evaluaciones de Stockfish, es un candidato natural para estudiar transferencia de distribuciones de motor a modelos reducidos.
- Evaluacion comparativa de checkpoints: al existir corvus-v1 como base y corvus-v2 en fase intermedia, permite medir la curva de aprendizaje de un fine-tuning de ajedrez.
- Pruebas de integracion en la libreria Laya: sirve como ejemplo funcional de carga de safetensors y ejecucion de inferencia con Laya en entornos de 2 GPU.
- No se recomienda su uso como motor de juego en produccion ni en competicion sin una evaluacion propia y sin el cierre del entrenamiento y la calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia por tamano, 421 millones de parametros en FP16 suponen unos 0,84 GB de pesos, a los que habria que sumar activaciones y bucle de busqueda, no cuantificados.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 2 GPU, sin especificar modelo.
- GPU de consumo: no disponible; por tamano de pesos, un modelo de 421 millones de parametros en FP16 cabria en GPU de consumo de 8 GB o superiores, pero no hay documentacion que lo confirme.
- Opciones de despliegue: no disponible. El repositorio usa la libreria Laya y safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| corvus-v2-step-8000 | 421.293.830 | no disponible | CC BY 4.0 | Checkpoint intermedio, 0 descargas |
| corvus-v1 | no disponible | no disponible | no disponible | Modelo base declarado en la model card |

No se dispone de informacion suficiente para comparar con otros modelos de seleccion de jugadas de ajedrez: no hay benchmarks publicados ni datos de arquitectura o contexto de las alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio tras 8.000 actualizaciones; no ha completado una epoca ni la calibracion final, por lo que su calidad puede estar por debajo del modelo final.
- El propio autor advierte de que debe evaluarse de forma independiente antes de usarse como motor de ajedrez.
- No hay benchmarks, ni datos de fuerza de juego (Elo, accuracy sobre posiciones), ni comparacion con Stockfish.
- Sin informacion sobre sesgos; en ajedrez, el sesgo derivado de las evaluaciones de Stockfish y del dataset de entrenamiento no esta analizado.
- Riesgo de alucinacion no evaluado: en un modelo de ranking de jugadas, el riesgo se traduce en ordenaciones erroneas o ilegales si no se filtra por legalidad.
- No se documentan la longitud de contexto ni el vocabulario de jugadas, lo que limita saber que tipos de posiciones puede procesar.
- Licencia CC BY 4.0: permite uso comercial y modificaciones con atribucion, pero exige citar autor y fuente; no incluye garantias.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validacion externa.
- El dataset de entrenamiento esta bajo CC BY 4.0; su procedencia y posible inclusion de partidas con derechos no esta detallada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gaureshart/corvus-v2-step-8000
- Dataset de entrenamiento: https://huggingface.co/datasets/mychesslab/open-chess-evals
- Repositorio del modelo base: gaureshart/corvus-v1 (referenciado en la model card, sin URL directa en la informacion disponible)
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
