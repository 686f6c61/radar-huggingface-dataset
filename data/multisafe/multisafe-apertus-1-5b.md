# multisafe/multisafe-apertus-1.5b

## Resumen

MultiSafe · Apertus 1.5B es una colección de checkpoints de investigación publicada por el usuario multisafe sobre el modelo base swiss-ai/Apertus-v1.1-1.5B. El repositorio no contiene un único modelo, sino un conjunto de variantes que comparan dos estrategias de continuación de entrenamiento bilingüe (inglés y francés): "Plain", que predice texto ordinario, y "Reflections", que aprende a predecir reflexiones insertadas guiadas por una constitución sobre documentos seleccionados, manteniendo la predicción de texto ordinario en el resto del flujo empaquetado. Adicionalmente incluye una variante "Base" que omite el midtraining del proyecto.

El interés del repositorio es metodológico: permite estudiar el efecto del midtraining con reflexiones constitucionales y de la retención tras SFT a distintas tasas de aprendizaje. El SFT se realiza sobre 28.000 pares de prompt y respuesta citados de WildChat, repartidos a partes iguales entre inglés y francés, con la pérdida calculada únicamente sobre la respuesta del asistente.

El repositorio contiene 66 archivos de pesos verificados, con un tamaño total de 199,3 GB, e incluye un índice legible por máquina (checkpoints.json) con la carpeta, etapa de entrenamiento, número de actualizaciones, tasa de aprendizaje máxima de SFT, tamaño de archivo y SHA-256 de cada peso. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de swiss-ai/Apertus-v1.1-1.5B; detalles internos no disponibles) |
| Parametros totales | 1,5B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés y francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Swiss AI Apertus v1.1 1.5B (commit dbe8919) y se somete a dos fases adicionales. Primero, un midtraining con dos variantes: "Plain" entrena sobre texto ordinario, mientras que "Reflections" inserta reflexiones guiadas por una constitución en documentos seleccionados y aprende a predecirlas junto con el texto ordinario del flujo empaquetado. El repositorio publica checkpoints de midtraining en los pasos 1.717, 2.289, 2.862, 3.400 y 3.434, lo que permite trazar la evolución de ambas variantes.

Después, todas las variantes se someten a SFT supervisado con 28.000 pares de WildChat (14.000 en inglés y 14.000 en francés por época), con la pérdida limitada a la respuesta del asistente. Cada época equivale a 1.750 actualizaciones con tamaño de lote efectivo 16. La tasa de aprendizaje máxima estándar es 6e-5; el experimento de retención repite el SFT a 3e-5 desde los dos checkpoints finales de midtraining. La semilla de entrenamiento es 42. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés y francés.
- Aprendizaje de reflexiones guiadas por constitución en la variante "Reflections" (capacidad de investigación, no necesariamente orientada a producción).
- SFT sobre pares de conversación de WildChat, lo que aporta cierta capacidad de diálogo asistente.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión, audio ni modo de pensamiento.
- No se documentan capacidades de código o matemáticas específicas más allá de lo que herede del modelo base.

## Casos de uso

- Investigación sobre midtraining con reflexiones constitucionales: comparar los checkpoints "Plain" y "Reflections" en los distintos pasos de midtraining (1.717 a 3.434) para medir el efecto de insertar reflexiones guiadas por constitución sobre el comportamiento del modelo.
- Estudio de retención tras SFT: utilizar los checkpoints entrenados a 6e-5 y 3e-5 desde los dos estados finales de midtraining para analizar cómo la tasa de aprendizaje afecta a la retención de capacidades.
- Evaluación de SFT bilingüe inglés-francés: emplear las épocas 1, 2 y 3 (actualizaciones 1.750, 3.500 y 5.250) para estudiar la evolución del ajuste conversacional en ambos idiomas.
- Reproducibilidad de experimentos: el índice checkpoints.json con SHA-256 de cada peso permite verificar la integridad de los checkpoints y reproducir comparativas entre variantes.
- Generación de texto bilingüe de bajo coste: el tamaño de 1,5B permite desplegar el modelo en hardware modesto para tareas de generación de texto en inglés y francés.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato transformers/safetensors, los checkpoints pueden servir como punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; para un modelo de 1,5B en safetensors se requiere aproximadamente el tamaño de los pesos en precisión nativa (no confirmado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de parámetros (1,5B) es compatible con GPU de consumo, pero no se documenta.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| multisafe/multisafe-apertus-1.5b | 1,5B | No disponible | Apache 2.0 | Checkpoints de investigación con variantes Plain/Reflections y SFT bilingüe |
| swiss-ai/Apertus-v1.1-1.5B | 1,5B | No disponible | No disponible en la información proporcionada | Modelo base del que derivan estos checkpoints |
| Alternativas de 1,5B | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El repositorio es de investigación: los checkpoints están pensados para comparar estrategias de entrenamiento, no como modelos listos para producción.
- Solo se documentan inglés y francés; no hay soporte declarado de español ni de otros idiomas.
- No se documentan benchmarks, por lo que no es posible evaluar su rendimiento frente a alternativas.
- La variante "Reflections" inserta reflexiones guiadas por constitución; su comportamiento en producción no está caracterizado.
- El repositorio ocupa 199,3 GB por contener 66 archivos de pesos; no es un único modelo ligero, sino una colección completa.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo base conviene revisar las condiciones del modelo base swiss-ai/Apertus-v1.1-1.5B, no disponibles en la información proporcionada.
- No se documentan restricciones de contexto ni longitud máxima de secuencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/multisafe/multisafe-apertus-1.5b
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.1-1.5B/tree/dbe8919b2f0389888bada6b3a19e81e0ef4286c1
- Índice de checkpoints: https://huggingface.co/multisafe/multisafe-apertus-1.5b/blob/main/checkpoints.json
