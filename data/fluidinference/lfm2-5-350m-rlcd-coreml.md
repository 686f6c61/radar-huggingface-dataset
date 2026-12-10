# FluidInference/lfm2-5-350m-rlcd-coreml

## Resumen

LFM2.5-350M-RLCD Core ML es una exportación en formato Core ML del modelo LFM2.5-350M-RLCD, un checkpoint de 354.483.968 parámetros derivado de LiquidAI/LFM2.5-350M y adaptado para predicción estructurada mediante RLCD (Reinforcement Learning from Contrastive Decisions). Lo publica el usuario FluidInference y no está pensado para generación libre de texto, sino para una ruta de decisión restringida: dado un contexto y un esquema JSON cerrado, el modelo puntúa cada valor candidato sumando las log-probabilidades de todos los tokens que lo componen.

El artefacto es una conversión de forma fija (256 tokens de contexto, 8 candidatos por llamada, 16 tokens por valor) que recalcula el prompt completo para cada candidato en lugar de reutilizar la caché híbrida de atención y convolución del modelo original. Por tanto, es fiel al método de puntuación, pero no reproduce el mismo calendario de cómputo ni la misma velocidad que la implementación nativa con caché. Su interés es práctico: permite ejecutar un clasificador de decisiones estructuradas sobre Apple Silicon con Core ML, con un único `.mlpackage` de unos 710 MB en FP16.

La relevancia es acotada pero clara para quien despliega en macOS o iOS: ofrece una alternativa local a llamadas a API para tareas de enrutamiento y clasificación con salida restringida, sin generación abierta y con validación explícita frente al scorer nativo. La licencia LFM Open License v1.0 impone un umbral de ingresos para el uso comercial, lo que condiciona su adopción en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2.5 con atención híbrida y convolución (según descripción del export); grafo Core ML de forma fija |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256 tokens (forma fija del artefacto) |
| Tipos de cuantizacion | FP16 (artefacto validado); se menciona una exportación FP32 de referencia local no incluida |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0); código upstream bajo licencia incluida como LICENSE-CODE |
| Formato de pesos | Core ML `.mlpackage` (`lfm350_rlcd_fp16_L256_B8_V16.mlpackage`), 709.563.326 bytes; checkpoint fuente en safetensors |
| Candidatos por llamada | 8 (más de 8 se procesan en varias llamadas) |
| Tokens por valor | 16 máximo |
| Unidades de cómputo validadas | `.all` en el Mac Apple Silicon probado |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-350M, un transformer de 354 millones de parámetros. La variante RLCD parte de esos pesos, que según el manifiesto de la release son copias byte a byte de LiquidAI/LFM2.5-350M, y añade una ruta de decisión restringida con un renderizador de prompt y esquema propio. El export Core ML no modifica el checkpoint: reutiliza los mismos pesos y el mismo renderizador upstream, y lo que cambia es el grafo de inferencia.

La innovación del artefacto es de despliegue, no de entrenamiento. Para cada valor permitido, el grafo suma las log-probabilidades de todos los tokens del valor, en lugar de limitarse al primer token. Al no compartir la caché híbrida de atención y convolución del modelo original, recalcula el prompt por candidato: es un método de puntuación fiel, pero con un coste computacional mayor que la implementación con caché. El runtime solo acepta un esquema JSON plano y cerrado con campos de tipo string-enum o boolean obligatorios, y rechaza entradas de más de 256 tokens o valores de más de 16 tokens sin truncar silenciosamente.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el proceso de RLHF o DPO aplicado en la variante RLCD.

## Capacidades

- Puntuación de decisiones estructuradas: elige entre valores de un enum cerrado o booleanos dados un contexto y un esquema.
- Suma de log-probabilidades sobre todos los tokens de cada valor candidato, no solo el primero.
- Procesamiento por lotes de hasta 8 candidatos por llamada; los conjuntos mayores se reparten en varias llamadas.
- Soporte de esquemas JSON planos y cerrados con `additionalProperties: false`.
- Ejecución local en Apple Silicon mediante Core ML con unidades de cómputo `.all`.
- No incluye generación de texto libre: la conversión excluye explícitamente esa ruta.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia y un esquema con `route` como enum (`billing`, `support`), el modelo devuelve la categoría. El caso de 9 candidatos del ejemplo upstream requiere dos llamadas al procesar más de 8 candidatos.
- Clasificación de facturación con validación de esquema: un contexto como "The invoice has a duplicate charge" se puntúa contra valores cerrados, lo que evita salidas fuera de catálogo en pipelines financieros.
- Moderación de contenido con etiquetas fijas: definir un enum de categorías y booleanos de escalado, y dejar que el modelo puntúe cada combinación permitida sin riesgo de texto libre.
- Extracción de decisiones binarias en local: campos booleanos obligatorios en el esquema para flujos tipo "requiere revisión manual" o "es duplicado", ejecutados en el propio Mac sin enviar datos a la nube.
- Prototipado de agentes con acciones discretas: usar el modelo como selector de la siguiente acción dentro de un conjunto cerrado, integrándolo en una app macOS o iOS vía Core ML.
- Evaluación offline de políticas de decisión: al ser determinista en la puntuación y con validación frente al scorer nativo (9/9 casos coincidentes), sirve para comparar variantes de esquema antes de desplegar la versión nativa con caché.
- Clasificación en dispositivos con requisitos de privacidad: el artefacto corre íntegramente en el dispositivo, lo que encaja en flujos donde el contexto no puede salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de validación del export son los siguientes:

| Metrica | Resultado |
|---|---|
| Coincidencia con el scorer nativo (9 casos RLCD upstream) | 9/9 |
| Diferencia máxima de log-likelihood por candidato | 0,0478 |
| Latencia mediana por llamada al modelo (B8/L256, tras la primera llamada) | 65,1 ms |
| Ruta CPU+ANE forzada | Error de likelihood grande en el fixture seleccionado (descartada) |
| Ruta solo CPU | No supera el umbral predeclarado de 0,5 de error de likelihood |
| Ruta `.all` | Supera la validación |

La latencia de 65,1 ms mide solo llamadas al modelo, no la latencia extremo a extremo de una petición. El autor no reclama que el artefacto reproduzca el Decision Index reportado por el tracker.

## Requisitos de hardware

- Espacio en disco: aproximadamente 710 MB para el `.mlpackage` FP16; el repositorio completo ocupa 0,7 GB.
- Hardware validado: Mac con Apple Silicon, ejecutando con unidades de cómputo `.all`.
- No se recomienda forzar CPU+ANE: en el fixture probado produjo un error de likelihood grande pese a elegir los mismos valores.
- Solo CPU no cumple el umbral de error de 0,5 de likelihood.
- VRAM unificada estimada: no disponible de forma explícita; el tamaño del artefacto sugiere que cabe en equipos Apple Silicon de gama consumer, pero no se aportan cifras.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el artefacto es Core ML para Apple Silicon.
- Despliegue: Core ML con el `runtime.py` incluido y `runtime-requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 65,1 ms de mediana por llamada al modelo en B8/L256 tras la primera llamada; no se documenta el rendimiento end-to-end.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM2.5-350M-RLCD Core ML (este) | 354.483.968 | 256 tokens fijos | Core ML `.mlpackage` FP16 | LFM Open License v1.0 | Puntuación de decisiones estructuradas en Apple Silicon |
| notnotsamuel/LFM2.5-350M-RLCD (upstream) | 354.483.968 | no disponible | safetensors | LFM Open License v1.0 | Misma ruta RLCD con caché híbrida nativa |
| LiquidAI/LFM2.5-350M | 350M (aprox.) | no disponible | safetensors | LFM Open License v1.0 | Modelo base de generación |

La comparación con alternativas de la misma categoría (clasificadores de decisión estructurada) no está disponible en la información proporcionada. Frente al upstream, la diferencia principal es el calendario de cómputo: el export recalcula el prompt por candidato y no comparte caché, por lo que no iguala su velocidad.

## Limitaciones y advertencias

- No genera texto libre: la conversión excluye explícitamente esa ruta, así que no sirve como modelo de chat o completado.
- Ventana de contexto fija de 256 tokens; entradas mayores lanzan un error, no se truncan.
- Valores de más de 16 tokens lanzan un error.
- Solo acepta esquemas JSON planos y cerrados con campos string-enum o boolean obligatorios; no admite esquemas anidados ni tipos libres.
- Más de 8 candidatos implican varias llamadas, con el coste de latencia asociado.
- El grafo FP16 no debe forzarse a CPU+ANE; hacerlo produce errores de likelihood grandes en el fixture probado.
- La ruta solo CPU no supera el umbral de error de 0,5 de likelihood.
- La validación se limita a 9 casos upstream; no hay estimación de accuracy ni del Decision Index.
- La licencia LFM Open License v1.0 otorga uso comercial con un umbral de ingresos; hay que leer el texto incluido antes de usarlo en producto.
- El artefacto es una modificación del modelo upstream y debe acreditarse como tal.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; el formato restringido reduce la superficie, pero no se aportan métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidInference/lfm2-5-350m-rlcd-coreml
- Modelo base: https://huggingface.co/notnotsamuel/LFM2.5-350M-RLCD
- Checkpoint de origen: https://huggingface.co/notnotsamuel/LFM2.5-350M-RLCD/tree/deb589d803d141cabd158ef55f6617b128529f36
- Tareas RLCD upstream: https://huggingface.co/notnotsamuel/LFM2.5-350M-RLCD/blob/deb589d803d141cabd158ef55f6617b128529f36/rlcd/tasks.py
- Licencia LFM: https://huggingface.co/notnotsamuel/LFM2.5-350M-RLCD/blob/deb589d803d141cabd158ef55f6617b128529f36/LICENSE
- Modelo base de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-350M
