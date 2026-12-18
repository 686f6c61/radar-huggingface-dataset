# FataLabs/Morgana-Base

## Resumen

Morgana-Base es un modelo de lenguaje de tipo decoder-only entrenado desde cero por Fata Research Labs (FataLabs), con colaboración de Longu Xi y Gabriel-FataLabs. Se publica como pesos abiertos bajo licencia Apache 2.0 y cuenta con 109.529.856 parámetros (~109,5 M), una arquitectura estilo Llama con tamaño oculto de 768, 12 capas, 12 cabezas de atención, vocabulario de 32.000 tokens y una longitud de contexto de 2.048 tokens.

El modelo se entrenó desde inicialización aleatoria sobre 2.000.158.720 tokens (paso final 7.630) en dos GPU Tesla T4, en tres iteraciones documentadas de tipo intentar-evaluar-corregir. Es un modelo base, sin ajuste por instrucciones ni por seguridad: su función es predecir continuaciones de texto, no mantener conversaciones ni servir como asistente.

Su relevancia es principalmente experimental y educativa: ofrece un registro de entrenamiento inusualmente transparente (perplejidades por idioma e iteración, sonda de memorización con umbrales fijados antes de la ejecución, puerta de seguridad y fiabilidad), además de exportaciones en safetensors, GGUF y ONNX, lo que facilita su uso como banco de pruebas para pipelines de inferencia y para estudiar el comportamiento de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama (transformer) |
| Parametros totales | 109.529.856 (~109,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No se publican cuantizaciones; solo FP32 (safetensors, GGUF F32 y ONNX FP32) |
| Idiomas soportados | Inglés (en) y chino mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), GGUF F32, ONNX (FP32 con KV cache) |
| Tamaño oculto | 768 |
| Capas | 12 |
| Cabezas de atención | 12 |
| Vocabulario | 32.000 (tokenizador BPE) |
| Tokens de entrenamiento | 2.000.158.720 (paso final 7.630) |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

Morgana-Base es un transformer decoder-only de arquitectura estilo Llama, con 12 capas, tamaño oculto de 768, 12 cabezas de atención y contexto de 2.048 tokens. El tokenizador es BPE con vocabulario de 32.000 entradas. No se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa, mezcla de expertos, etc.).

El entrenamiento partió de inicialización aleatoria en 2 GPU Tesla T4 y se dividió en tres iteraciones registradas. La iteración 1 alcanzó 0,862B tokens (inglés y mandarín) con perplejidad en held-out de 25,94 en inglés y 125,96 en mandarín; los prompts factuales few-shot fallaban, por lo que se reanudó el entrenamiento añadiendo datos de código. La iteración 2 llegó a 1,674B tokens, con perplejidad de 22,52 en inglés, 106,48 en mandarín y 1,88 en código; el modelo respondió correctamente a la capital de Francia (París) pero falló con la de Japón. La iteración 3 continuó hasta 2,000B tokens, con perplejidad en el log de entrenamiento (paso 7.000) de 21,92 en inglés, 102,11 en mandarín y 1,86 en código; la evaluación final de muestra pequeña (n=16) dio 20,70 en inglés, 151,58 en mandarín y 1,59 en código. El conjunto de datos de entrenamiento es confidencial: no se revelan fuentes, composición ni mezcla.

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, no instructivo).
- Capacidad multilingüe limitada a inglés y chino mandarín, con rendimiento sustancialmente inferior en mandarín.
- Predicción de código, con perplejidad baja en código, aunque el propio autor advierte que parte de esa métrica se debe a la alta repetitividad del código.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de comportamiento de agente ni de razonamiento multi-paso entrenado.
- No dispone de modo de razonamiento explícito ni de capacidades de visión o audio.
- No dispone de ajuste por instrucciones, ajuste conversacional ni ajuste de seguridad.

## Casos de uso

- Investigación sobre entrenamiento de modelos pequeños: reproducir el registro de iteraciones (perplejidades por idioma y paso) para estudiar dinámicas de escalado y olvido catastrófico en modelos de ~110M de parámetros.
- Banco de pruebas de pipelines de inferencia: validar exportaciones safetensors, GGUF F32 y ONNX FP32 contra el modelo original, comprobando que las logits coinciden, antes de aplicar el mismo pipeline a modelos mayores.
- Generación de continuaciones en tareas de lenguaje controladas: completar prefijos en inglés para experimentos de evaluación de perplejidad o de sonda de memorización con semilla fija y decodificación greedy.
- Estudio de memorización y privacidad: usar la sonda documentada (120 prompts, umbral fijado antes de la ejecución) como metodología replicable para medir reproducción literal de texto en modelos pequeños.
- Prototipado educativo de tokenizadores BPE: el modelo incluye tokenizer.json, vocab.json y merges.txt con vocabulario de 32.000, útil para analizar segmentación en inglés y mandarín.
- Evaluación comparativa de cuantización: servir como referencia FP32 en estudios sobre el impacto de la cuantización, ya que el repositorio solo publica pesos sin cuantizar y permite generar las versiones cuantizadas como línea base.
- Experimentos de ajuste fino desde modelo base: partir de pesos Apache 2.0 para probar recetas de instruction tuning o DPO en un modelo de 109,5M que cabe en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son las perplejidades registradas durante el entrenamiento y en evaluaciones de muestra pequeña:

| Metrica | Iteracion 1 (0,862B) | Iteracion 2 (1,674B) | Iteracion 3 (2,000B) | Evaluacion final (n=16) |
|---|---|---|---|---|
| Perplejidad ingles | 25,94 | 22,52 | 21,92 (paso 7.000) | 20,70 |
| Perplejidad mandarin | 125,96 | 106,48 | 102,11 (paso 7.000) | 151,58 |
| Perplejidad codigo | No disponible | 1,88 | 1,86 (paso 7.000) | 1,59 |

Sonda de memorización (120 prompts: 50 inglés, 50 mandarín, 20 código; semilla 20261213; continuaciones greedy de 50 tokens; umbral de mediana de texto único <25/50 por idioma, fijado antes de la ejecución):

| Idioma | Mediana | p90 | Maximo | Casos >=25/50 |
|---|---|---|---|---|
| Ingles | 1,0 | 4 | 8 | 0/50 |
| Mandarin | 1 | 4 | 49 | 1/45 |
| Codigo | 14,0 | 39 | 49 | 4/20 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 438 MB solo para los pesos (model.safetensors ocupa 438.131.648 bytes), más overhead de activaciones y KV cache; el repositorio completo ocupa 1,3 GB.
- GPU recomendadas: el entrenamiento se realizó en 2x Tesla T4; para inferencia cualquier GPU con al menos ~1 GB de VRAM libre en FP32 es suficiente, incluidas GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna, y también en CPU mediante llama.cpp con el GGUF F32.
- Opciones de despliegue: transformers (referencia), llama.cpp y runtimes compatibles con GGUF, ONNX Runtime con el export ONNX FP32 (text-generation-with-past con KV cache), y text-generation-inference según los tags del repositorio.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos publicados para Morgana-Base, por lo que la comparación se limita a especificaciones de arquitectura y licencia.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Morgana-Base | 109,5 M | 2.048 | en, zh | Apache 2.0 | Base, sin instruction tuning; pesos FP32, GGUF y ONNX |
| GPT-2 (small) | 124 M | 1.024 | en | MIT | Base en inglés; referencia clásica de tamaño similar |
| Pythia-160M | 160 M | 2.048 | en | Apache 2.0 | Base con suite de checkpoints de entrenamiento pública |
| SmolLM-135M | 135 M | 2.048 | en | Apache 2.0 | Base/instructivo según variante; entrenado con más tokens |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene conversaciones y no tiene ajuste de seguridad. No debe desplegarse como asistente sin evaluación y salvaguardas propias.
- Recuerdo factual débil en few-shot: la capital de Japón no se responde como "Tokio" y, en formato de preguntas y respuestas, el modelo puede copiar una respuesta anterior ("Seúl").
- El mandarín es sustancialmente más débil que el inglés, con perplejidades muy superiores (102-151 frente a ~21 en inglés).
- La perplejidad baja en código no es evidencia de buena generación de código, ya que el código es altamente repetitivo.
- Riesgo de memorización: aunque la mediana de texto único es baja (1/50 en inglés y mandarín), puede reproducir literalmente texto duplicado o muy repetitivo (avisos legales, marcas de tiempo de foros, código estructurado como DWARF o listas de enum).
- La sonda de memorización inicial falló (35/50 tokens coincidentes con un umbral de <25/50) debido a texto duplicado; la sonda ampliada pasó con umbrales fijados previamente.
- Ante prompts de contenido dañino, la puerta de lanzamiento observó repetición de prompt y texto repetitivo en lugar de instrucciones accionables; esto es una observación sobre un modelo base pequeño, no una garantía de seguridad.
- El conjunto de datos de entrenamiento es confidencial: no se revelan fuentes, composición ni mezcla, lo que limita el análisis de sesgos y de procedencia de datos.
- La licencia Apache 2.0 cubre los pesos y archivos liberados por FataLabs; no se incluye ningún dato de entrenamiento en el repositorio.
- El contexto de 2.048 tokens limita tareas que requieran ventanas más largas.

## Enlaces

- Hugging Face: https://huggingface.co/FataLabs/Morgana-Base
- Perfil de FataLabs: https://huggingface.co/Fata-Labs
- Perfil de Longu Xi: https://huggingface.co/Longu
- Perfil de Gabriel-FataLabs: https://huggingface.co/Gabriel-FataLabs
