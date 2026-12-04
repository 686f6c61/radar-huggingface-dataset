# cbarkinozer/LFM2.5-8B-A1B-Turkish-CPT

## Resumen

LFM2.5-8B-A1B-Turkish-CPT es un adaptador de continued pretraining (CPT) en turco desarrollado por el usuario independiente cbarkinozer sobre el modelo base LiquidAI/LFM2.5-8B-A1B. Se trata de un experimento de investigación, no de un lanzamiento oficial de Liquid AI, entrenado con QLoRA sobre una única GPU NVIDIA RTX 4090 de 24 GB durante aproximadamente 100 millones de tokens de texto crudo. El adaptador resultante contiene 217.710.592 parámetros entrenables y se distribuye en formato PEFT sobre una base cuantizada en NF4.

El modelo hereda la arquitectura MoE del LFM2.5-8B-A1B: 8.000 millones de parámetros totales con aproximadamente 1.000 millones activos, 32 expertos en cada una de las 22 capas dispersas más dos capas densas. El adaptador cubre los 44 tensores de parámetros de expertos fusionados, dejando congelados routers, embeddings y cabeza de salida. El contexto de entrenamiento fue de 12.288 tokens con ventanas de evaluación de 2.048.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de adaptación lingüística de bajo coste sobre una arquitectura MoE moderna; por otro, y de forma más importante, el propio autor reporta que el CPT mejora la predicción de texto y la discriminación gramatical en turco pero degrada severamente el seguimiento de instrucciones, las tareas downstream y la terminación de generación. Es, por tanto, un adaptador intermedio de investigación, no un asistente turco listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (LFM2.5), 22 capas dispersas con 32 expertos cada una + 2 capas densas |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | Aproximadamente 1.000 millones (modelo base) |
| Parametros entrenables del adaptador | 217.710.592 |
| Longitud de contexto | 12.288 tokens (entrenamiento); ventanas de evaluación de 2.048 |
| Tipos de cuantizacion | NF4 (QLoRA) sobre los 44 tensores de expertos fusionados; computo en BF16 |
| Idiomas soportados | Turco (tr) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (adaptador PEFT), librería peft |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B es un transformer con mezcla de expertos (MoE) que combina 22 capas dispersas, cada una con 32 expertos, y dos capas densas, alcanzando 8.000 millones de parámetros totales con aproximadamente 1.000 millones activos por token. El adaptador se entrenó con QLoRA: los 44 tensores de parámetros de expertos fusionados se cuantizaron en NF4 y se cubrieron con adaptadores de bajo rango, mientras que routers, embeddings y cabeza de salida permanecieron congelados. El checkpoint de partida es la revisión dd83f5cb02aa2938b66bba9a9998d38d0517c1f3, que corresponde a la variante con instrucciones y razonamiento afinados, no a la variante -Base.

El entrenamiento consistió en continued pretraining sobre texto crudo con un único token EOS por documento y pérdida de lenguaje causal sobre todos los tokens. Se procesaron 99.990.332 tokens crudos de entrenamiento, 100.049.045 tokens supervisados tras el desplazamiento, 48.876 secuencias empaquetadas y 3.055 actualizaciones. Los datasets citados son wikimedia/wikipedia y HuggingFaceFW/fineweb-2. No se aplicó SFT, DPO, GRPO ni supervisión de razonamiento en turco. El entrenamiento se ejecutó con Unsloth sobre una RTX 4090 de 24 GB, con generación estática y compilación desactivadas durante la evaluación, usando la ruta de caché dinámica eager.

## Capacidades

- Predicción de texto en turco: el adaptador reduce la NLL de 6,8794 a 2,3584 en Wikipedia y de 7,5186 a 2,6825 en texto web, según la evaluación del autor.
- Discriminación gramatical en turco: la precisión macro en TurBLiMP sube del 64,13 % al 82,38 %, una mejora de 18,25 puntos porcentuales.
- Modelado de lenguaje causal: entrenado con pérdida estándar de next-token sobre texto crudo, sin instrucciones.
- Capacidad multilingüe: limitada al turco como idioma objetivo del adaptador; el modelo base conserva sus capacidades originales pero el adaptador no las refuerza.
- Tool calling y function calling: no disponible como capacidad entrenada en este adaptador.
- Razonamiento multi-paso y agentes: no disponible; de hecho, el seguimiento de instrucciones y la terminación de generación se degradan severamente según el autor.
- Modo thinking: el modelo base incorpora comportamiento de razonamiento nativo, pero el adaptador no lo preserva de forma fiable; la evaluación reporta respuestas que no terminan con normalidad.

## Casos de uso

- Investigación sobre continued pretraining en lenguas de bajos recursos: el adaptador sirve como punto de partida reproducible para estudiar cómo el CPT en texto crudo afecta a un MoE y qué regresiones introduce, con métricas antes/después documentadas.
- Estudio de olvido catastrófico en adaptadores QLoRA: los datos de regresión en TQuAD, XQuAD, traducción y resumen permiten analizar la pérdida de capacidades de instrucción tras el CPT y diseñar estrategias de mitigación.
- Base para un posterior SFT en turco: el autor lo describe explícitamente como adaptador intermedio para un afinamiento de instrucciones posterior, dado que la gramática y la NLL mejoran aunque el seguimiento de instrucciones no.
- Evaluación de modelos de lenguaje en turco: útil para reproducir experimentos de NLL en Wikipedia y FineWeb2 y de discriminación gramatical con TurBLiMP, con protocolo detallado de ventanas y puntuación.
- Comparación de arquitecturas MoE frente a densas en adaptación lingüística: el estudio previo con LFM3-1.7B (LoRA BF16) y este con LFM2.5-8B-A1B (QLoRA NF4) permiten contrastar ganancias gramaticales (+15,06 pp frente a +18,25 pp) bajo presupuestos de hardware distintos.
- Docencia y divulgación técnica: ejemplo documentado de entrenamiento QLoRA de un MoE de 8B en una GPU de consumo, con todos los hiperparámetros y métricas de evaluación publicados.

## Benchmarks y rendimiento

Resultados de modelado de lenguaje y gramática (menor NLL mejor; mayor precisión mejor):

| Checkpoint | Wikipedia NLL | Web NLL | TurBLiMP macro accuracy |
|---|---:|---:|---:|
| Modelo de partida, NF4 | 6,8794 | 7,5186 | 64,13 % |
| 100M CPT, NF4 + adaptador | 2,3584 | 2,6825 | 82,38 % |

Resultados de instrucción y tareas (mismos 100 IDs históricos: 20 por tarea):

| Checkpoint | TQuAD F1 | XQuAD F1 | Traducción chrF | Resumen ROUGE-L | EOS normal /100 | Límite de salida /100 |
|---|---:|---:|---:|---:|---:|---:|
| Modelo de partida | 0,2048 | 0,1642 | 33,51 | 0,0986 | 100 | 0 |
| 100M CPT | 0,0070 | 0,0001 | 0,97 | 0,0092 | 18 | 82 |

Sonda de escritura en turco:

| Medida | Modelo de partida | 100M CPT |
|---|---:|---:|
| Prompts | 40 | 40 |
| Restricciones automáticas superadas | 10/12 | 0/12 |
| EOS normal | 40/40 | 5/40 |
| Límite de salida | 0/40 | 35/40 |
| Media de palabras en respuesta final | 103,95 | 1.549,65 |

Comparación con el estudio previo LFM3-1.7B-Turkish-CPT:

| Modelo | Gramática antes → después (100M) | Ganancia |
|---|---|---:|
| LFM3-1.7B, LoRA BF16 | 71,75 % → 86,81 % | +15,06 pp |
| LFM2.5-8B-A1B, QLoRA NF4 | 64,13 % → 82,38 % | +18,25 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Entrenamiento: una única NVIDIA RTX 4090 de 24 GB con QLoRA NF4 y Unsloth; el autor confirma que el entrenamiento completo cupo en esa GPU.
- VRAM estimada para inferencia del modelo base: aproximadamente 6-7 GB en cuantización NF4 de 4 bits, alrededor de 16 GB en FP8/BF16 parcial y más de 16 GB en BF16 completo para los 8B totales; el adaptador añade unos 0,9 GB en el repositorio.
- GPU recomendadas: RTX 4090, RTX 3090, A100 40 GB, H100 para despliegues con mayor throughput; el modelo base en NF4 cabe en GPUs de consumo de 12-16 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en RTX 3090 y GPUs de 16 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers con peft para cargar el adaptador sobre la base; llama.cpp, Ollama y vLLM requerirían fusionar el adaptador con la base y convertir a GGUF o safetensors, paso que el autor no publica.
- Latencia y throughput: no disponible; no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Turkish-CPT (este) | 8B totales, ~1B activos + 217,7M adaptador | 12.288 | lfm1.0 | Hugging Face, adaptador PEFT | CPT en turco, regresiones severas en instrucciones |
| LiquidAI/LFM2.5-8B-A1B | 8B totales, ~1B activos | no disponible | lfm1.0 | Hugging Face | Base oficial con instrucciones y razonamiento |
| cbarkinozer/LFM3-1.7B-Turkish-CPT | 1,7B | no disponible | no disponible | Hugging Face | CPT turco con LoRA BF16, ganancia gramatical de +15,06 pp |

La comparación con modelos turcos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente turco de propósito general: el autor lo describe como adaptador intermedio de investigación, no como modelo listo para uso.
- Regresión severa en instrucciones: TQuAD F1 cae de 0,2048 a 0,0070, XQuAD F1 de 0,1642 a 0,0001, traducción chrF de 33,51 a 0,97 y resumen ROUGE-L de 0,0986 a 0,0092.
- Fallo de terminación: solo 18 de 100 salidas terminan con EOS normal y 82 alcanzan el límite de salida, frente a 100/0 del modelo de partida.
- Escritura degradada: 0 de 12 restricciones automáticas superadas frente a 10 de 12, con respuestas que pasan de 103,95 a 1.549,65 palabras de media y contenido repetitivo o no relacionado con la tarea.
- Sesgos: no documentados; no se ha realizado evaluación de sesgos ni de seguridad.
- Riesgo de alucinación: elevado en generación libre por la degradación observada en coherencia y terminación.
- Limitaciones de idioma: el adaptador está orientado solo al turco; no se evaluó su impacto en otros idiomas.
- Restricciones de licencia: licencia lfm1.0 (other) heredada del modelo base; es necesario revisar los términos para uso comercial.
- Cobertura de evaluación parcial: la ejecución candidata sobre 500 preguntas se interrumpió y el informe final usa los 100 IDs estratificados; no se reclama una puntuación completa sobre 500.
- Muestra web no representativa: el cohorte de FineWeb2 es una muestra de conveniencia, no una estimación poblacional.
- Solo se publican el adaptador final y los assets del tokenizer; no se liberan pesos base fusionados, estados del optimizador, corpus crudos ni transcripciones de benchmarks.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/cbarkinozer/LFM2.5-8B-A1B-Turkish-CPT
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Estudio previo LFM3-1.7B-Turkish-CPT: https://huggingface.co/cbarkinozer/LFM3-1.7B-Turkish-CPT
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
