# aimagelab/JAMES-LLaVA-1.5-7b

## Resumen

JAMES-LLaVA-1.5-7b es un conjunto de artefactos de interpretabilidad y deteccion de alucinaciones publicado por el grupo aimagelab (Universita di Modena e Reggio Emilia) sobre el modelo vision-lenguaje LLaVA-1.5-7b. No se trata de un modelo generativo nuevo, sino de dos componentes auxiliares que se acoplan al modelo base: J-List, una lente jacobiana que proyecta los estados de los tokens visuales al espacio de la capa final, y JAMES, un clasificador binario de alucinaciones entrenado sobre las menciones de objetos del benchmark CHAIR.

El problema que aborda es la deteccion de objetos alucinados en descripciones de imagenes generadas por LLaVA-1.5-7b. En lugar de requerir una segunda pasada generativa o un modelo juez externo, JAMES combina caracteristicas del estado residual interno (componentes principales del hidden state en el indice 14) con la evidencia extraida por la lente jacobiana en las 32 capas del decodificador, produciendo una senal de alucinacion por mencion de objeto.

Es relevante para investigadores que trabajan en fiabilidad de modelos multimodales, ya que ofrece un mecanismo de inspeccion interna (interpretabilidad basada en gradientes) reutilizable sobre cualquier modelo LLaVA-1.5-7b sin reentrenar el generador. El repositorio pesa aproximadamente 1 GB y se distribuye bajo licencia Llama 2, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos auxiliares sobre LLaVA-1.5-7b (transformer decoder + proyector visual); J-List es una pila de 31 matrices jacobianas de 4096x4096 y JAMES es un clasificador sobre 255 features |
| Parametros totales | No disponible (los artefactos suman ~1 GB en fp16; el modelo base LLaVA-1.5-7b tiene 7.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los tensores se publican en fp16) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 |
| Formato de pesos | safetensors (`jlist.safetensors`, `james.safetensors`) |

## Arquitectura y entrenamiento

J-List se compone de 31 matrices de 4096x4096 en fp16, una por cada capa del decodificador (0 a 30). Cada matriz actua como una lente jacobiana que transforma un estado visual de una capa intermedia al basis de la capa final, donde la matriz de desanidamiento `W_U` lo lee como una distribucion de tokens. Esto permite inspeccionar que token predeciria el modelo a partir de una representacion visual en cualquier profundidad de la red.

JAMES es un clasificador de alucinaciones que opera sobre las menciones de objetos de las descripciones generadas, evaluadas con la metodologia CHAIR. Usa 255 caracteristicas: 93 componentes principales del estado residual en el indice de hidden state 14, mas la evidencia de la lente jacobiana en las 32 capas. El modelo base referenciado es la revision `b234b804b114d9e37bb655e11cbbb5f5e971b7a9` de `llava-hf/llava-1.5-7b-hf`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Deteccion de alucinaciones de objeto en descripciones de imagenes generadas por LLaVA-1.5-7b, con una puntuacion por mencion segun el benchmark CHAIR.
- Interpretabilidad interna mediante lente jacobiana: proyeccion de estados visuales de cualquier capa al espacio de vocabulario de la capa final.
- Inspeccion de la evolucion de la representacion visual capa a capa (31 matrices, capas 0 a 30).
- Integracion como pipeline de post-procesado sobre las salidas del modelo base, sin modificar los pesos generativos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision adicional ni audio propias; estas dependen del modelo base LLaVA-1.5-7b.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de fiabilidad en sistemas de captioning: ejecutar JAMES sobre las descripciones generadas por LLaVA-1.5-7b para marcar menciones de objetos potencialmente alucinadas antes de publicar el resultado en un pipeline de accesibilidad o catalogacion de imagenes.
- Investigacion en interpretabilidad mecanicista: usar J-List para rastrear en que capa emerge la representacion de un objeto concreto y como se transforma hasta la capa final, comparando ejemplos con y sin alucinacion.
- Construccion de datasets de evaluacion: generar etiquetas automaticas de alucinacion sobre grandes volumenes de descripciones para entrenar o validar detectores posteriores, aprovechando la senal interna en lugar de un juez externo.
- Filtrado previo en anotacion asistida: en flujos de etiquetado de imagenes, descartar automaticamente captions con objetos no presentes antes de la revision humana, reduciendo el coste de correccion.
- Monitorizacion en produccion de asistentes visuales: desplegar JAMES como comprobador ligero (255 features) sobre las respuestas de un asistente basado en LLaVA-1.5-7b para disparar revisiones o respuestas de absteccion cuando la evidencia jacobiana indique alucinacion.
- Analisis comparativo de variantes del modelo base: aplicar la misma lente y clasificador a fine-tunes de LLaVA-1.5-7b para medir si el ajuste incrementa o reduce la tasa de objetos alucinados segun CHAIR.
- Docencia y divulgacion: ilustrar como se lee un estado interno con `W_U` y como una lente jacobiana revela informacion latente que la salida final oculta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base LLaVA-1.5-7b: aproximadamente 14-16 GB en fp16 para inferencia; los artefactos J-List y JAMES anaden cerca de 1 GB en fp16.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con margen; RTX 4090 (24 GB) suficiente para el modelo base y los artefactos en fp16.
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en RTX 3090 (24 GB); en GPUs de 16 GB requeriria cuantizacion del modelo base, no documentada en la informacion disponible.
- Opciones de despliegue: el paquete `james` con `JamesPipeline.from_pretrained`; el modelo base puede servirse con vLLM, TGI o llama.cpp, aunque la integracion de la lente y el clasificador requiere el pipeline especifico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|---|
| JAMES-LLaVA-1.5-7b (aimagelab) | Artefactos de deteccion de alucinaciones sobre LLaVA-1.5-7b | ~1 GB de artefactos + 7B del base | No disponible | Deteccion de alucinaciones e interpretabilidad | Llama 2 |
| LLaVA-1.5-7b (llava-hf) | VLM generativo | 7B | No disponible | Captioning y VQA | Llama 2 |
| Modelos juez externos (p. ej. clasificadores de fidelidad) | Clasificador independiente | Variable | No disponible | Deteccion de alucinaciones sin acceso a estados internos | Variable |

La comparativa con detectores externos es cualitativa: JAMES se diferencia por operar sobre estados internos del propio modelo en lugar de sobre el texto generado, lo que reduce el coste computacional por muestra, a cambio de quedar acoplado a la revision concreta de LLaVA-1.5-7b.

## Limitaciones y advertencias

- El clasificador JAMES esta entrenado especificamente sobre las menciones de objetos CHAIR de LLaVA-1.5-7b; su validez fuera de ese modelo, esa revision o ese esquema de evaluacion no esta garantizada.
- Solo detecta alucinaciones de objeto segun la definicion de CHAIR; no cubre alucinaciones de atributos, relaciones, acciones ni texto en imagen.
- Depende de la revision exacta del modelo base (`b234b804...`); cambios en los pesos pueden invalidar las matrices jacobianas y las features del clasificador.
- No se documentan sesgos demograficos, culturales o linguisticos en la informacion disponible.
- Riesgo de alucinacion del propio clasificador (falsos positivos y negativos) no cuantificado en la informacion disponible.
- Licencia Llama 2: uso comercial permitido con las condiciones de la licencia de Meta, incluida la obligacion de mantener el aviso de atribucion y las restricciones de uso aceptable.
- El repositorio no incluye pesos generativos; para usarlo hay que descargar por separado el modelo base.
- Idiomas soportados y longitud de contexto no documentados; heredados del modelo base pero sin verificacion publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimagelab/JAMES-LLaVA-1.5-7b
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Organizacion aimagelab: https://huggingface.co/aimagelab
- Benchmark CHAIR (paper de referencia): https://arxiv.org/abs/1809.02156
