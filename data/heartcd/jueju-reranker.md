# HeartCD/jueju-reranker

## Resumen

Jueju-25M (绝句) es un modelo de reranking de candidatos para métodos de entrada de pinyin chino, desarrollado por el usuario HeartCD. Su función es, dado un conjunto de candidatos homófonos o de pronunciación similar generados por un IME, seleccionar el que el usuario realmente pretende escribir según el contexto. No es un modelo generativo de propósito general, sino un componente especializado de desambiguación lingüística para teclados chinos.

El modelo parte de los pesos preentrenados del proyecto de código abierto chinese-ime-lm (水杉输入法, licencia Apache-2.0) y se afina mediante destilación de conocimiento desde un profesor de escala 122B, con 334.000 candidatos etiquetados de forma suave. La versión publicada, denominada soup70, es el resultado de interpolar los pesos de dos variantes (v1 y v1.1) en proporción 0,7/0,3, un ajuste de comportamiento sin coste de entrenamiento adicional.

Con 25 millones de parámetros y un artefacto ONNX cuantizado a uint8 de aproximadamente 30 MB, el modelo está diseñado para inferencia en tiempo real sobre un único hilo de CPU, lo que lo hace apto para despliegue en el borde (dispositivos de usuario final) dentro de motores de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (8 capas, 8 cabezas, dimensión 448), compatible con `LmStepGraph` de chinese-ime-lm |
| Parametros totales | 25M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `context_chars=64`, `max_positions=256` |
| Tipos de cuantizacion | uint8 dinámica (ONNX Runtime); pesos PyTorch en fp32 |
| Idiomas soportados | Chino (pinyin); vocabulario a nivel de carácter de 12.288 entradas |
| Licencia | Apache-2.0 |
| Formato de pesos | `checkpoint.pt` (PyTorch fp32), `ort/lm_step.ort` (ONNX Runtime uint8), `vocab.json`, `ort/model.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de 8 capas, 8 cabezas de atención y anchura 448, con vocabulario a nivel de carácter de 12.288 entradas. El modelo se inicializa con los pesos preentrenados de chinese-ime-lm (rerank-8x448) y se entrena mediante destilación de doble canal (entropía cruzada más divergencia KL) desde un profesor de escala 122B que generó 334.000 etiquetas suaves candidato a candidato. Esta primera variante (v1) se caracteriza por su capacidad de discriminación de hard negatives.

La variante v1.1 emplea la misma receta pero añade 60.000 muestras reales extraídas de inicios de frase con distribución natural, entrenadas solo con entropía cruzada, lo que le permite aprender la distribución marginal de inicio de frase (qué términos, aunque poco frecuentes globalmente, aparecen de forma habitual al comienzo de una oración). La versión publicada, soup70, interpola los pesos de v1 y v1.1 (0,7·v1 + 0,3·v1.1), logrando un equilibrio entre la discriminación de hard negatives y el modelado de la distribución de inicio de frase sin entrenamiento adicional. El entrenamiento se realizó en GPUs AMD con ROCm (Radeon Pro W7900D) a través de AMD Radeon Cloud y ModelScope.

## Capacidades

- Reranking de candidatos de pinyin: selecciona el candidato correcto entre un conjunto de homófonos, cuasi-homófonos y caracteres fácilmente confundibles según el contexto previo.
- Modelado de contexto de hasta 64 caracteres y 256 posiciones máximas.
- Discriminación de hard negatives (candidatos plausibles pero incorrectos).
- Modelado de la distribución marginal de inicio de frase (qué términos aparecen típicamente al comenzar una oración).
- Inferencia en tiempo real sobre un único hilo de CPU mediante el artefacto ONNX uint8.
- Compatibilidad con el protocolo de máquina de estados de pulsaciones (keystroke) de chinese-ime-lm.
- No dispone de generación de texto libre, tool calling, capacidades multimodales ni modo de razonamiento extendido.

## Casos de uso

- Reranking en motores de entrada de pinyin en escritorio: integrado en el flujo del IME, reordena la lista de candidatos tras cada pulsación usando el contexto de la frase en curso, reduciendo la necesidad de selección manual.
- Teclados de Android e iOS: el artefacto ONNX uint8 de ~30 MB y la inferencia en un solo hilo de CPU permiten ejecutarlo en el dispositivo sin depender de la nube, preservando la privacidad del texto tecleado.
- Desambiguación de homófonos en contextos técnicos: en dominios con vocabulario especializado (medicina, derecho, informática), el modelo prioriza candidatos coherentes con el contexto previo frente a la frecuencia global.
- Corrección de inicio de frase: la variante v1.1 y su interpolación en soup70 mejoran la selección del primer término de una oración, donde la frecuencia global es un mal predictor.
- Sistemas de escritura para usuarios con dificultades motoras: al reducir la interacción manual necesaria para elegir candidatos, disminuye el número de pulsaciones por frase.
- Investigación en destilación de conocimiento: sirve como caso de estudio reproducible de destilación desde un profesor de 122B a un estudiante de 25M con etiquetas suaves por candidato y ajuste posterior por interpolación de pesos.
- Evaluación comparativa de rerankers de IME: el modelo y sus baselines (msime-25M, 知意-L12, 含章, Qwen) permiten reproducir la comparativa de 52 preguntas sin contexto publicada por el autor.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre el artefacto uint8 de producción salvo donde se indica:

| Benchmark | msime-25M original | Jueju soup70 |
|---|---|---|
| 52 preguntas sin contexto (oficial del upstream) | 52/52 = 100% | 51/52 = 98,1% |
| Evaluación a nivel de palabra en inicio de frase, overall (n=2000) | 41,6% | 50,1% |
| — subconjunto frank0 (prior de frecuencia, la opción más frecuente es correcta) | 76,5% | 76,5% |
| — subconjunto hard de inicio de frase (la respuesta correcta no es la más frecuente) | 35,3% | 45,4% |
| frozen-178 (fp32, predominio de hard negatives) | 77,0% | 78,7% |
| ctx-v1 con contexto previo (n=1196) | 94,0% | 94,5% |

El autor señala una frontera conocida: en el escenario de escribir una frase completa de golpe al inicio (entradas largas de 24 o más letras sin contexto), todos los modelos de reranking quedan por debajo del original (85,1% frente a 89,7%).

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto de producción es ONNX uint8 y se ejecuta en CPU.
- GPU recomendadas: no necesarias para inferencia. El entrenamiento se realizó en AMD Radeon Pro W7900D con ROCm.
- GPU de consumo: irrelevante para el despliegue; el modelo cabe holgadamente en cualquier GPU, pero su diseño apunta a CPU.
- Despliegue: ONNX Runtime con `ort/lm_step.ort`; los pesos PyTorch (`checkpoint.pt`) requieren la implementación `LmStepGraph` de chinese-ime-lm.
- Latencia y throughput: el autor indica inferencia en tiempo real sobre un único hilo de CPU, pero no publica cifras concretas de latencia ni de throughput.
- Almacenamiento: repositorio de 0,3 GB; el artefacto ONNX ronda los 30 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (52 preguntas sin contexto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jueju-25M (soup70) | 25M | 64 caracteres / 256 posiciones | 98,1% | Apache-2.0 | Hugging Face, ModelScope |
| msime-25M (upstream) | 25M | No disponible | 100% | Apache-2.0 | chinese-ime-lm |
| 知意-L12 (Zhiyi-L12) | No disponible (el autor indica 5 veces el volumen de Jueju) | No disponible | 98,1% (empate) | No disponible | No disponible |
| 含章 (Hanzhang) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen (usado como referencia en la comparativa) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especializado exclusivamente en chino y en la tarea de reranking de candidatos de pinyin; no sirve para generación de texto ni otras tareas de NLP.
- Rendimiento inferior al modelo original en el escenario de entrada de frase completa sin contexto (85,1% frente a 89,7%); los usuarios que escriben frases enteras de golpe deben tenerlo en cuenta.
- El subconjunto frank0 no mejora respecto al original (76,5% en ambos), lo que indica que el prior de frecuencia no se ve reforzado por la destilación.
- Los benchmarks proceden del propio autor y no se han validado de forma independiente; la comparativa con competidores (知意, 含章, Qwen) carece de detalles sobre sus configuraciones.
- El profesor de destilación es un modelo de 122B no identificado explícitamente, lo que dificulta la reproducibilidad completa del proceso.
- La documentación está en chino; los artefactos son independientes del idioma, pero la integración requiere consultar el repositorio upstream.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar el aviso de licencia y la atribución (archivos `LICENSE`/`NOTICE`), incluyendo la atribución a chinese-ime-lm.
- Riesgo de sesgo hacia el vocabulario y las distribuciones del corpus de entrenamiento del profesor y del upstream; no se documentan análisis de sesgo.
- No se han publicado resultados de benchmarks independientes ni evaluaciones en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeartCD/jueju-reranker
- Espejo en ModelScope: https://www.modelscope.cn/models/Luke6B/jueju-reranker
- Repositorio upstream chinese-ime-lm: https://github.com/metasequoiaime/chinese-ime-lm
- Implementación de referencia (`neural/choice/model.py`): https://github.com/metasequoiaime/chinese-ime-lm/blob/main/neural/choice/model.py
