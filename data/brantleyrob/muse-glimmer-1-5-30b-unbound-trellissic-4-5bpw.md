# BrantleyRob/Muse-Glimmer-1.5-30B-Unbound-TrellisSIC-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-TrellisSIC-4.5bpw es una cuantización de 4,50 bits por peso (bpw) del modelo de texto nokeepai/Muse-Glimmer-1.5-30B-Unbound, publicada por el usuario BrantleyRob en Hugging Face. El artefacto ocupa 15,69 GB en formato MLX y se distribuye junto a un codificador visual sin cuantizar de 3,8 GB, lo que permite inferencia de imagen y texto con dos scripts propios: `glimmer_cptc_mlx.py` (Apple Silicon, solo texto) y `glimmer_cptc_torch.py` (NVIDIA, texto e imágenes). El modelo base tiene 30.000 millones de parámetros, aunque no se detallan en la ficha el número de parámetros activos, la longitud de contexto ni la arquitectura concreta.

La relevancia de esta publicación es metodológica más que de modelo nuevo: combina redondeo secuencial con tasas asignadas mediante water-filling (WaterSIC), códigos de trellis de longitud fija (CPTC), un presupuesto único de bits ponderado por información de Fisher y almacenamiento exacto de valores atípicos. El autor reporta una divergencia KL sobre 77.764 tokens retenidos de 0,0275 a nivel global (0,00768 excluyendo el 2 % de tokens más inestables) frente a 0,0892 de un Q4_K de llama.cpp de tamaño equivalente, es decir, 3,2 veces menor en todos los tokens y 4,9 veces menor sin ese 2 %.

Es importante advertir de que el formato no es compatible con llama.cpp, LM Studio, Ollama ni vLLM: requiere los scripts del propio repositorio. Además, el modelo base se distribuye con la etiqueta "uncensored", sin entrenamiento de seguridad y siguiendo instrucciones dañinas, por lo que no debe exponerse a usuarios finales sin moderación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de imagen y texto; la cuantización solo afecta al modelo de texto) |
| Parametros totales | 30.000 millones (según el nombre del modelo base; no desglosado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las mediciones de calidad solo cubren hasta 1.024 tokens) |
| Tipos de cuantizacion | TrellisSIC a 4,50 bpw (códigos de trellis CPTC + redondeo secuencial WaterSIC + presupuesto de bits por Fisher + valores atípicos exactos); codificador visual sin cuantizar |
| Idiomas soportados | No disponibles (el conjunto de calibración incluye texto multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario MLX/TrellisSIC; no compatible con GGUF, safetensors estándar ni los runners habituales |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura del modelo base (tipo de transformer, mecanismo de atención, número de capas o cabezas, datos de entrenamiento, tokens vistos, uso de RLHF o DPO). La ficha solo indica que es un modelo de imagen y texto con 30.000 millones de parámetros y que la etiqueta "uncensored" indica ausencia de entrenamiento de seguridad.

La parte documentada es el procedimiento de cuantización, que aplica cuatro técnicas sobre los pesos del modelo de texto sin reentrenamiento:

1. **WaterSIC (redondeo secuencial con tasas water-filled)**: factoriza el segundo momento de la entrada de cada capa como H = M·diag(d)·Mᵀ con M triangular superior unitaria, redondea columnas de forma secuencial dejando que cada una absorba el error de las anteriores, y reparte los bits por columna aproximadamente según ½·log₂(d_j·σ_j²).
2. **Códigos de trellis CPTC**: de longitud fija, con pérdida de 0,05 a 0,1 bits entre 2 y 6 bits (frente a 0,255 bits por peso del esquema de rejilla con codificación entrópica de WaterSIC). Cada trellis recorre una columna sobre 256 filas de salida, de modo que todos sus valores comparten el mismo d_j.
3. **Presupuesto único de bits para todo el modelo**: ponderación de filas de salida por información de Fisher, corregida midiendo la KL real con ruido de tamaño realista en seis bandas de profundidad, para que todas las columnas compitan por los mismos bits al precio medido.
4. **Valores atípicos exactos**: los pesos que superan entre 4 y 6 desviaciones estándar de su columna se guardan sin pérdida y el trellis recibe peso cero en esas posiciones.

La calibración usó 481.280 tokens de texto web, chat, razonamiento matemático, código e instrucciones multilingües. El autor comprueba el comportamiento teórico del codificador: 1,937, 2,937, 3,934, 4,925 y 5,905 bits efectivos frente a los 1,948, 2,943, 3,934, 4,926 y 5,904 bits predichos por el artículo; la pérdida tras codificar queda entre 0,65 y 1,04 veces la predicción según el grupo de capas.

## Capacidades

- Generación de texto y de conversación multi-turno (etiqueta `conversational`).
- Comprensión conjunta de imagen y texto (pipeline `image-text-to-text`), siempre que se use el script para NVIDIA con el codificador visual de 3,8 GB; la ruta MLX es solo de texto.
- Razonamiento matemático y generación de código, presentes en el conjunto de evaluación de la cuantización (aunque no se miden benchmarks de tarea).
- Conversación multilingüe (presente en los conjuntos de prueba, aunque no se listan idiomas concretos).
- Comportamiento "uncensored": el modelo base sigue instrucciones dañinas según la advertencia del autor.
- No hay información sobre tool calling, function calling, uso de agentes, ventana de contexto real, modo de razonamiento ni etiquetas think.

## Casos de uso

- **Cuantización de referencia en investigación**: el repositorio documenta un método reproducible de cuantización (WaterSIC + CPTC) con métricas de KL y de coincidencia de token frente a BF16 y a Q4_K/Q5_K de llama.cpp, por lo que sirve como caso de estudio para investigar compresión de modelos de 30B a 4,5 bpw.
- **Inferencia local en Apple Silicon (solo texto)**: el script MLX permite cargar 15,69 GB de pesos y ejecutar generación de texto en equipos con memoria unificada suficiente, sin depender de llama.cpp ni de Ollama.
- **Inferencia multimodal en estaciones NVIDIA (texto e imagen)**: el script PyTorch con el codificador visual de 3,8 GB cubre tareas de preguntas sobre imágenes y captions en servidores con GPU dedicada.
- **Plataformas con presupuesto de VRAM ajustado**: un modelo de 30B a 4,50 bpw ocupa 15,69 GB, lo que permite desplegarlo en GPUs de 24 GB (por ejemplo RTX 4090 o A10) dejando margen para activaciones y KV cache a contextos moderados.
- **Evaluación comparativa de recetas de cuantización**: los números de KL por conjunto (WikiText-2, web, chat, matemáticas, código, chat multilingüe) sirven para contrastar recetas propias frente a este esquema, si bien el autor indica que no ha comparado con GSQ-RCO ni KLDQ.
- **Generación de código y razonamiento matemático en entornos controlados**: los conjuntos de prueba de código y matemáticas muestran las mayores coincidencias con BF16 (97,04 % y 98,84 % respectivamente), lo que sugiere uso en pipelines internos de generación de código a baja temperatura y sin exposición pública.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el autor lo indica explícitamente ("Not measured: task benchmarks (GPQA, coding, tool calls), refusal behaviour, contexts beyond 1,024 tokens, and image quality"). Las únicas métricas publicadas son de fidelidad de cuantización.

**KL en nats por token (medias de seis conjuntos de prueba; menor es mejor)**

| Metrica | Esta cuantizacion, 15,69 GB | llama.cpp Q4_K, 15,67 GB | llama.cpp Q5_K, 19,15 GB | BF16 con un paso de ruido (suelo) |
|---|---|---|---|---|
| KL, todos los tokens | 0,0275 | 0,0892 | 0,0441 | 0,0124 |
| KL, sin el 2 % superior de tokens | 0,00768 | 0,03796 | 0,01285 | 0,00146 |
| KL, token mediano | 0,001487 | 0,008511 | 0,002403 | 0,000115 |
| KL, percentil 99 | 0,643 | 2,082 | 1,095 | 0,255 |
| Mismo token mas probable que BF16 | 96,60 % | 92,85 % | 95,82 % | 98,70 % |

**KL sin el 2 % superior de tokens, por conjunto de prueba**

| Conjunto | Esta cuantizacion | Q4_K | Q5_K | BF16 (suelo) |
|---|---|---|---|---|
| WikiText-2 test | 0,00390 | 0,01669 | 0,00458 | 0,00022 |
| Texto web | 0,00296 | 0,01144 | 0,00381 | 0,00015 |
| Chat | 0,01457 | 0,06931 | 0,02382 | 0,00289 |
| Razonamiento matematico | 0,00076 | 0,00652 | 0,00195 | 0,00012 |
| Codigo | 0,00729 | 0,04515 | 0,01529 | 0,00202 |
| Chat multilingue | 0,01659 | 0,07868 | 0,02763 | 0,00338 |
| **Media** | **0,00768** | **0,03796** | **0,01285** | **0,00146** |

**Coincidencia con el token mas probable de BF16, por conjunto de prueba**

| Conjunto | Esta cuantizacion | Q4_K | Q5_K | BF16 (suelo) |
|---|---|---|---|---|
| WikiText-2 test | 96,91 % | 93,91 % | 96,72 % | 99,20 % |
| Texto web | 97,18 % | 94,42 % | 96,81 % | 99,28 % |
| Chat | 95,16 % | 90,07 % | 93,92 % | 97,81 % |
| Razonamiento matematico | 98,84 % | 96,53 % | 98,13 % | 99,58 % |
| Codigo | 97,04 % | 93,49 % | 96,20 % | 98,55 % |
| Chat multilingue | 94,49 % | 88,66 % | 93,16 % | 97,77 % |
| **Media** | **96,60 %** | **92,85 %** | **95,82 %** | **98,70 %** |

Perplejidad en WikiText-2 test: BF16 6,8082; esta cuantización 6,8272. Todas las cifras se midieron sobre los mismos 77.764 tokens retenidos, con el mismo código y con cuantizaciones reales de llama.cpp como línea base (cada matriz al tipo indicado, con matriz de importancia del mismo texto de calibración).

## Requisitos de hardware

- **Pesos del modelo de texto**: 15,69 GB en el formato TrellisSIC a 4,50 bpw; el repositorio completo ocupa 19,6 GB.
- **Codificador visual**: 3,8 GB adicionales, almacenado sin cuantizar, solo necesario en la ruta PyTorch.
- **VRAM estimada para inferencia**: no publicada. Como referencia de tamaño, la suma de pesos (15,69 GB, o 19,49 GB con visión) requiere al menos esa memoria más el margen de activaciones y KV cache; no hay cifras medidas de pico de memoria.
- **Ruta MLX**: Apple Silicon con memoria unificada, solo texto. No se especifican modelos de chip ni cantidades mínimas de memoria.
- **Ruta PyTorch (NVIDIA)**: GPU NVIDIA con textura suficiente para 19,5 GB de pesos más estado de inferencia; no se listan modelos de GPU concretos (A100, H100, RTX 4090) ni si cabe en GPU de consumo.
- **Opciones de despliegue**: únicamente los scripts propios del repositorio, `glimmer_cptc_mlx.py` y `glimmer_cptc_torch.py`. llama.cpp, LM Studio, Ollama y vLLM no pueden cargar este formato, por lo que no existen pesos GGUF ni integración con TGI.
- **Latencia y throughput**: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Contexto | Fidelidad o rendimiento | Licencia | Compatibilidad con runners |
|---|---|---|---|---|---|---|
| Este modelo (TrellisSIC 4,5 bpw) | 30B | 4,50 bpw, 15,69 GB | No disponible | KL 0,0275 (todos los tokens), 96,60 % de coincidencia de token con BF16 | Apache 2.0 | Solo scripts propios (MLX y PyTorch) |
| Base en BF16 (nokeepai/Muse-Glimmer-1.5-30B-Unbound) | 30B | 16 bits, sin tamano indicado | No disponible | Referencia; KL 0 con un paso de ruido = suelo de 0,0124 | Apache 2.0 | Librerias estandar del formato original |
| llama.cpp Q4_K del mismo modelo | 30B | ~4 bits, 15,67 GB | No disponible | KL 0,0892; coincidencia 92,85 % | Apache 2.0 | llama.cpp, LM Studio, Ollama |
| llama.cpp Q5_K del mismo modelo | 30B | ~5 bits, 19,15 GB | No disponible | KL 0,0441; coincidencia 95,82 % | Apache 2.0 | llama.cpp, LM Studio, Ollama |

No se dispone de comparaciones con otras recetas ajustadas de GGUF (GSQ-RCO, KLDQ) ni con modelos de otros fabricantes de tamaño similar, tal como reconoce el autor.

## Limitaciones y advertencias

- **Modelo sin censura**: según la advertencia del modelo fuente, sigue instrucciones dañinas y no tiene entrenamiento de seguridad superpuesto. No debe exponerse a usuarios finales sin un sistema de moderación propio.
- **Formato incompatible**: no se puede cargar en llama.cpp, LM Studio, Ollama ni vLLM. La adopción exige usar los scripts del repositorio, lo que limita el soporte de herramientas, batching y despliegue en producción.
- **Sesgos**: no disponibles; el autor no ha medido sesgos ni comportamiento de rechazo.
- **Alucinación**: no se han evaluado tasas de alucinación ni benchmarks de tarea (GPQA, código, tool calling).
- **Contexto no verificado**: las mediciones de calidad solo cubren hasta 1.024 tokens; no hay datos sobre ventana de contexto ni comportamiento en secuencias largas.
- **Calidad de imagen no medida**: el codificador visual se almacena sin cuantizar, pero no se ha evaluado la calidad de las respuestas multimodales.
- **Idiomas no declarados**: no se listan idiomas soportados; la calibración y las pruebas incluyen chat multilingüe, cuyo error de cuantización es el mayor de los seis conjuntos (KL sin el 2 % superior de 0,01659).
- **Licencia Apache 2.0**: permite uso comercial, pero no exime de la responsabilidad sobre el contenido generado por un modelo sin salvaguardas.
- **Repositorio recién publicado**: 0 descargas y 0 "likes" en el momento de la consulta, sin evidencia de uso en producción ni revisión de la comunidad.
- **Dependencia de una sola persona**: la cuantización y los scripts los mantiene un autor individual, sin garantía de soporte o actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BrantleyRob/Muse-Glimmer-1.5-30B-Unbound-TrellisSIC-4.5bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Articulo WaterSIC: https://arxiv.org/abs/2603.04956
- Articulo CPTC (trellis codes): https://arxiv.org/abs/2611.22019
- Tercer articulo citado en las etiquetas: https://arxiv.org/abs/2609.14706
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
