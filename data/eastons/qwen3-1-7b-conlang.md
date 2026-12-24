# EastonS/qwen3-1.7b-conlang

## Resumen

qwen3-1.7b-conlang es un ajuste fino del modelo base Qwen3-1.7B de Alibaba, desarrollado por EastonS, especializado en la traduccion de frases en lenguas inventadas (conlangs). El modelo aborda un problema concreto de razonamiento linguistico: descifrar la gramatica y el lexico de una lengua construida a partir de un numero reducido de ejemplos y traducir frases en ambos sentidos. Su relevancia actual radica en que demuestra que un modelo pequeno (1.700 millones de parametros) puede mejorar sustancialmente en una tarea de razonamiento estructurado mediante destilacion de trazas de modelos mucho mayores y aprendizaje por refuerzo con GRPO.

El proceso de entrenamiento consta de dos fases: un ajuste supervisado con LoRA sobre 8.223 trazas de razonamiento correctas generadas por modelos como gpt-oss-120b y DeepSeek-V4.1-Flash, seguido de 230 pasos de RL de grupo relativo (GRPO) sobre puzles generados de nuevo, con recompensa binaria (1 respuesta correcta, 0 incorrecta). El modelo final esta disponible como pesos fusionados en safetensors y como adaptador PEFT separado.

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso con modo de razonamiento ("thinking") que emite etiquetas think antes de la respuesta. El contexto efectivo durante el entrenamiento se limita a 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) con adaptadores LoRA y RL |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (limite usado en entrenamiento; contexto nativo de Qwen3 no disponible en la informacion) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en el repo) |
| Idiomas soportados | Ingles (segun la model card; las lenguas conlang son inventadas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado), adaptador PEFT en `rl-adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso con atencion estandar y modo de razonamiento explicito (etiquetas think). Sobre esa base se aplico un ajuste supervisado con LoRA de rango 32 y alpha 64, dropout 0,05, sobre las proyecciones q/k/v/o y gate/up/down. El dataset de entrenamiento consta de 8.223 trazas correctas (de 8.722 disponibles) que caben en 8.192 tokens, con un total de 22.097.491 tokens, de los cuales 16.637.218 corresponden a razonamiento y respuestas. Las trazas provienen de modelos mayores resolviendo puzles de traduccion en lenguas inventadas; por modo, 8.173 son de modo gramatica y solo 50 de modo olimpiada. La optimizacion uso AdamW con tasa de aprendizaje 0,0002, 374 pasos de 22 ejemplos, precision mixta fp16 con base congelada, en 2x Tesla T4 durante 3,5 horas.

La segunda fase aplico 230 pasos de aprendizaje por refuerzo con GRPO sobre puzles generados al vuelo, con recompensa binaria por respuesta correcta, mediante el codigo `conlang-rl`. El adaptador RL resultante se fusiono en los pesos de la fase SFT, aunque la model card advierte que el cambio es muy pequeno (aproximadamente el 0,07% del tamano de cada peso) y que bfloat16 no puede representar la mayor parte de esa actualizacion: en una respuesta de benchmark de 600 tokens, los pesos fusionados desplazaron las log-probabilidades aproximadamente un 77% de lo que lo hace el adaptador. Aun asi, ambos obtienen resultados equivalentes.

Los puzles tienen dos modalidades: modo gramatica (esquema gramatical con tres frases de ejemplo) y modo olimpiada (entre 8 y 16 frases de ejemplo sin gramatica explicita). Algunas lenguas usan escritura hebrea o arabe sin vocales.

## Capacidades

- Razonamiento linguistico sobre lenguas inventadas: descifra gramatica y lexico a partir de ejemplos y traduce frases en ambos sentidos (hacia la lengua y hacia el ingles).
- Modo de razonamiento explicito: emite etiquetas think antes de la respuesta, con una mediana de 4.295 tokens de salida en el benchmark.
- Soporte de traduccion en escrituras no latinas (hebrea y arabe sin vocales).
- Generacion de texto en ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multimodal ni de audio.

## Casos de uso

- Investigacion en linguistica computacional: el modelo permite estudiar como un transformer pequeno adquiere la capacidad de inducir gramaticas a partir de ejemplos, sirviendo de banco de pruebas controlado para hipotesis sobre razonamiento simbolico.
- Evaluacion de tecnicas de destilacion y RL: al estar entrenado con trazas de modelos mayores y GRPO, permite comparar recetas de entrenamiento en una tarea con metrica binaria y verificable.
- Desarrollo de sistemas de traduccion para lenguas de bajos recursos: el paradigma de resolver conlangs con pocos ejemplos es analogo al de lenguas reales con escasos datos, por lo que el modelo puede servir como base experimental para escenarios de few-shot translation.
- Educacion y entretenimiento: aplicaciones de puzles linguisticos o juegos de logica donde el usuario propone una lengua inventada y el modelo intenta traducir, como en la demo publica del autor.
- Generacion de datos sinteticos: el modelo puede producir intentos de traduccion y razonamientos sobre lenguas inventadas que sirvan como datos de entrenamiento o evaluacion para otros sistemas.
- Benchmarking de razonamiento de modelos pequenos: la tarea Conlang Translation Puzzles de Kaggle actua como prueba reproducible; el modelo puede usarse como referencia de linea base en entornos con GPU modestas (RTX 5070 Ti, T4).
- Aplicaciones de analisis de patrones en texto cifrado o codigos no estandar: el modelo aprende a inferir reglas a partir de ejemplos, habilidad transferible a dominios de descifrado estructurado.

## Benchmarks y rendimiento

Resultados sobre los 240 puzles no vistos del split de test de EastonS/conlang-translation-puzzles (temperatura 0,6, top-p 0,95, top-k 20, hasta 7.168 tokens nuevos, bfloat16 en una RTX 5070 Ti con vLLM):

| Metrica | Qwen3-1.7B | SFT (`v1-sft`) | SFT + RL adapter | Este repo (`model.safetensors`) |
|---|---|---|---|---|
| Precision global | 0,004 ± 0,006 | 0,110 ± 0,035 | 0,133 ± 0,037 | 0,146 ± 0,040 |
| Modo gramatica | 0,008 | 0,221 | 0,267 | 0,292 |
| Modo olimpiada | 0,000 | 0,000 | 0,000 | 0,000 |
| Escritura latina | 0,008 | 0,204 | 0,213 | 0,229 |
| Escritura hebrea | 0,000 | 0,008 | 0,058 | 0,058 |
| Escritura arabe | 0,000 | 0,025 | 0,050 | 0,067 |
| Hacia la lengua | 0,000 | 0,092 | 0,083 | 0,104 |
| Hacia el ingles | 0,008 | 0,129 | 0,183 | 0,188 |
| Uso de etiqueta answer | 79% | 76% | 69% | 76% |
| Cierre del razonamiento | 92% | 76% | 70% | 76% |
| Limite de tokens alcanzado | 9% | 24% | 31% | 24% |
| Mediana de tokens de salida | 4.609 | 3.333 | 5.021 | 4.295 |

Mejoras declaradas: frente a `v1-sft`, +3,5 puntos (IC 95%: +0,8 a +6,3; 24 puzles mejor, 8 peor). El adaptador RL sobre `v1-sft`: +2,3 puntos (IC 95%: -0,2 a +4,8). SFT frente a Qwen3-1.7B: +10,6 puntos (IC 95%: ±3,4). Como referencia, gemini-3.8-flash obtuvo 0,733 en los mismos 240 puzles. El mismo recetario aplicado a Qwen3-0.6B paso de 0,000 a 0,069.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion. Un modelo de 1.700 millones de parametros en bfloat16 ocupa aproximadamente 3,4 GB solo en pesos; con cache KV para 8.192 tokens y activaciones el consumo sera mayor.
- GPU recomendadas: el autor evaluo en RTX 5070 Ti con vLLM en bfloat16; el entrenamiento se realizo en 2x Tesla T4. No se detallan otras configuraciones validadas.
- Cabe en GPU de consumo: si, por tamano (1.700 millones de parametros), aunque la informacion no confirma pruebas en modelos concretos de consumo aparte de la RTX 5070 Ti.
- Opciones de despliegue: vLLM (usado por el autor), transformers (libreria declarada) y text-generation-inference (tag incluido); no se documenta compatibilidad con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Se conoce el limite de evaluacion de 7.168 tokens nuevos por muestra y que el 24% de las respuestas alcanzan ese limite.

## Comparativa con modelos similares

| Modelo | Parametros | Especialidad | Precision en benchmark | Licencia |
|---|---|---|---|---|
| Qwen3-1.7B (base) | 1.700 M | Generacion de texto general | 0,004 | Apache 2.0 |
| qwen3-1.7b-conlang (este) | 1.700 M | Traduccion de conlangs | 0,146 | Apache 2.0 |
| qwen3-0.6b-conlang | 600 M | Traduccion de conlangs | 0,069 | No disponible |
| gemini-3.8-flash | No disponible | Generalista comercial | 0,733 | Propietaria |

No se dispone de datos de otros modelos abiertos especializados en conlangs en la informacion proporcionada.

## Limitaciones y advertencias

- Precision baja en terminos absolutos: 0,146 en el benchmark, lejos de modelos grandes (gemini-3.8-flash: 0,733) y muy limitada en modo olimpiada (0,000 en todas las variantes).
- El modo olimpiada no se beneficia del entrenamiento porque solo 50 de las 8.223 trazas pertenecen a ese modo.
- El modo de razonamiento puede no cerrarse dentro del limite de tokens: en el 24% de las muestras se agoto el limite y en el 76% se uso la etiqueta answer; una respuesta sin cierre cuenta como incorrecta.
- El modelo fue ajustado solo en ingles; no hay evidencia de capacidades en castellano ni en otras lenguas reales.
- La seleccion del paso 230 de RL se hizo puntuando varios checkpoints sobre los mismos 240 puzles del benchmark, lo que infla ligeramente el resultado.
- Cada puntuacion es una unica ejecucion de 2 muestras por puzle; los intervalos de confianza son amplios (±0,040 en la metrica global).
- La fusion del adaptador RL en bfloat16 pierde parte de la actualizacion (movimiento de log-probabilidades del 77% respecto al adaptador); aunque el resultado es equivalente en el benchmark, el adaptador separado puede ser preferible para reproducir el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B impone sus propios terminos, que conviene verificar.
- Riesgo de alucinacion en la generacion de traducciones y razonamientos: el modelo puede producir reglas gramaticales plausibles pero incorrectas, especialmente en escrituras no latinas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-conlang
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Version v2: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v2
- Version 0.6B: https://huggingface.co/EastonS/qwen3-0.6b-conlang
- Repositorio de codigo RL: https://github.com/EastonSell/conlang-rl
- Demo: https://huggingface.co/spaces/EastonS/read-an-invented-language
- Dataset de trazas: https://huggingface.co/datasets/EastonS/conlang-reasoning-traces
- Dataset de puzles: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
- Pesos SFT (tag): https://huggingface.co/EastonS/qwen3-1.7b-conlang/tree/v1-sft
