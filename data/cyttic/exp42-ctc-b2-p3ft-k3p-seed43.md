# cyttic/exp42-ctc-b2-p3ft-k3p-seed43

## Resumen

`cyttic/exp42-ctc-b2-p3ft-k3p-seed43` es un modelo de reconocimiento de texto manuscrito (HTR) basado en Vision Transformer y entrenado con pérdida CTC, afinado por el usuario `cyttic` a partir de `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k` con semilla 43. Forma parte de la serie experimental "Pinkas pilot (exp42)" y está orientado a la lectura de manuscritos históricos del corpus Pinkas.

El ajuste se realizó sobre 83 líneas reales de Pinkas repartidas en 3 páginas del conjunto de adaptación. En las 3 páginas de desarrollo (108 líneas, con estirado de contraste y decodificación voraz) el modelo reporta un CER de 0,3559 y un WER de 0,8844, lo que indica un rendimiento todavía muy por debajo de lo necesario para transcripción automática de calidad en producción.

El modelo tiene 87.279.756 parámetros en `safetensors` (0,3 GB de repositorio), se distribuye bajo licencia CC BY-NC-SA 4.0 y no declara idiomas soportados ni pipeline en el Hub. Su relevancia es principalmente metodológica: documenta una iteración de ajuste fino sobre datos reales escasos para medir la transferencia desde un modelo base entrenado con datos generados por LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con cabeza CTC (según el nombre del experimento y la nomenclatura `ctc` del run) |
| Parametros totales | 87.279.756 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión sobre recortes de línea, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un "vit CTC reader", es decir, un Vision Transformer que procesa imágenes de líneas manuscritas y emite secuencias de caracteres mediante una función de pérdida Connectionist Temporal Classification, lo que evita la necesidad de alineación a nivel de carácter o de palabra durante el entrenamiento. Los 87,3 millones de parámetros encajan con un ViT de tamaño base adaptado a una salida CTC, aunque el autor no detalla el número de capas, la resolución de entrada ni el tamaño del vocabulario.

El ajuste fino parte de `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k` con la semilla 43 y utiliza 83 líneas reales del corpus Pinkas procedentes de 3 páginas de adaptación. La evaluación se hace sobre 3 páginas de desarrollo con 108 líneas, aplicando estirado de contraste y decodificación voraz, con CER 0,3559 y WER 0,8844. No se indica el número de tokens, la composición completa del conjunto de entrenamiento, el uso de RLHF o DPO, ni ninguna innovación técnica adicional.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (HTR) mediante decodificación CTC.
- Inferencia sobre recortes de línea preprocesados, concretamente con estirado de contraste según la evaluación reportada.
- Generación de predicciones en formato tabular: el repositorio incluye `dev_predictions.tsv` con las salidas sobre el conjunto de desarrollo.
- Registro reproducible del proceso: se incluyen `results.json` y el log de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Modo de razonamiento (etiquetas think), visión general, audio o multimodalidad fuera de HTR: no disponibles.

## Casos de uso

- Investigación en reconocimiento de manuscritos históricos: sirve como punto de partida para medir cuánto transfiere un modelo base entrenado con datos generados por LLM (50k líneas sintéticas, según el nombre del checkpoint) a 83 líneas reales de Pinkas, con métricas CER/WER explícitas para comparar estrategias de adaptación.
- Línea base para experimentos de ajuste fino con pocos datos: el run con semilla 43 permite repetir el protocolo con otras semillas y estimar la varianza del ajuste sobre 3 páginas de adaptación.
- Análisis de sensibilidad al preprocesado: la evaluación con estirado de contraste es un punto de referencia para cuantificar el efecto de mejoras de imagen (binarización, normalización de altura, eliminación de ruido) sobre el CER.
- Extracción de métricas en pipelines de evaluación internos: los archivos `results.json` y `dev_predictions.tsv` permiten integrar el modelo en un flujo de comparación automática de checkpoints de la serie exp42.
- Filtrado y cribado de colecciones documentales: aunque el WER de 0,8844 impide transcripción automática fiable, las predicciones pueden usarse para detectar presencia de una página, localizar líneas con escritura o prefiltrar material antes de una transcripción humana.
- Estudio comparativo de decodificación: el informe cita decodificación voraz; el checkpoint sirve como referencia base frente a búsqueda de haz, decodificación restringida por léxico o modelos de lenguaje de rescate.
- Reproducción de experimentos de la serie exp42: cualquier investigador puede reentrenar o inferir con el mismo protocolo y contrastar con los resultados publicados (CER 0,3559, WER 0,8844).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible más allá de la evaluación propia en el conjunto de desarrollo de Pinkas:

| Metrica | Valor | Configuracion evaluada |
|---|---|---|
| CER | 0.3559 | 3 páginas de desarrollo (108 líneas), estirado de contraste, decodificación voraz |
| WER | 0.8844 | 3 páginas de desarrollo (108 líneas), estirado de contraste, decodificación voraz |
| Lineas de adaptacion usadas en el ajuste | 83 | 3 páginas de adaptación |

No hay resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; con 87,3 millones de parámetros en `safetensors` (0,3 GB de repositorio), el peso en precisión completa ocupa del orden de 0,17–0,35 GB según se use fp16 o fp32, más el coste de activaciones del ViT sobre recortes de línea.
- GPU recomendadas: no disponibles; el tamaño permite ejecución en GPU de consumo, aunque el autor no publica umbrales.
- Cabe en GPU de consumo: presumiblemente sí, dado el tamaño, pero no está confirmado en la información disponible.
- Opciones de despliegue: no disponibles; el repositorio solo incluye `model.safetensors`, sin configuraciones de vLLM, llama.cpp, Ollama o TGI (y tampoco del pipeline deซี imagen habitual, como `transformers` con `AutoModel` personalizado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de HTR ni resultados de terceros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cyttic/exp42-ctc-b2-p3ft-k3p-seed43` | 87,3 M | no disponible | CC-BY-NC-SA-4.0 | repo 0,3 GB, 0 descargas |
| `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k` (checkpoint base) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo documentado: CER 0,3559 y WER 0,8844 sobre 108 líneas de desarrollo, muy lejos de un HTR utilizable para transcripción fiable.
- Entrenamiento con datos muy escasos: solo 83 líneas reales de 3 páginas de adaptación, lo que hace improbable la generalización a otras colecciones, escritores o resoluciones.
- Evaluación pequeña: 3 páginas y 108 líneas, con una única configuración de preprocesado (estirado de contraste) y decodificación voraz; no hay barras de error ni repeticiones con varias semillas.
- Sesgos conocidos: no disponibles en la información; el corpus fuente (Pinkas) condiciona el dominio a manuscritos históricos judíos y a la tipografía y estilo de ese corpus.
- Riesgo de alucinación: en HTR se traduce en sustituciones y omisiones de caracteres; el CER elevado indica que dichos errores son abundantes. No existe mecanismo de verificación ni integración con modelos de lenguaje en el checkpoint.
- Idiomas: no declarados. La model card no especifica alfabeto ni idiomas (hebreo o ladino serían hipótesis razonables por el corpus Pinkas, pero no están confirmadas en la información proporcionada).
- Restricción de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial; además, la cláusula ShareAlike obliga a aplicar la misma licencia a las obras derivadas, lo que puede ser problemático en productos propietarios.
- Es una iteración experimental ("pilot"): sin pipeline declarado en el Hub, sin idiomas listados, 0 descargas y 0 likes; la carga directa con librerías estándar puede requerir código propio.
- Datos de entrenamiento: derivados del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0); conviene revisar atribución y condiciones al redistribuir el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k3p-seed43
- Checkpoint base citado: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k (referencia por nombre; no se ha incluido el enlace completo en la información proporcionada)
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), mencionado en la model card sin URL explícita.
