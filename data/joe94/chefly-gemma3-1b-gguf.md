# joe94/chefly-gemma3-1b-gguf

## Resumen

Chefly es un ajuste fino de Gemma 3 1B Instruct (base `unsloth/gemma-3-1b-it`) orientado a asistencia culinaria bilingüe inglés y árabe egipcio, pensado para funcionar de forma totalmente offline dentro de la aplicación Flutter Chefly mediante `llamadart` sobre `llama.cpp`. El modelo se distribuye como GGUF cuantizado en Q4_K_M con una matriz de importancia (imatrix) bilingüe, con un tamaño de fichero de 768,72 MB.

El ajuste se realizó con LoRA (`r=16`, `alpha=32`, `dropout=0.05`, `lr=1e-4`, dos épocas con decaimiento coseno) sobre 3.000 ejemplos curados con reparto 50/50 entre inglés y árabe, empleando enmascarado de pérdida solo en turnos del asistente y validación con recetas disjuntas a nivel global. Además de chat culinario, el modelo cubre tareas de grounding RAG, rechazo de consultas fuera de dominio y cuatro tareas JSON estrictas de tipo `AiRecipe` (`generateRecipe`, `optimizeRecipe`, `suggestFromIngredients`, `trendyRecipes`).

Su relevancia radica en que demuestra un caso de uso muy concreto: un asistente de cocina en dispositivo con ventana de contexto corta (`n_ctx=2048`), baja latencia (1.111 ms de media tras la cuantización) y mejora sustancial en árabe egipcio (puntuación de fluidez de 32,32 a 95,0) respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3 1B Instruct) |
| Parametros totales | no disponible (modelo base de 1B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en el runtime de la app (`n_ctx=2048`); el modelo base Gemma 3 1B soporta más, pero no se especifica en la ficha |
| Tipos de cuantizacion | Q4_K_M con imatrix bilingüe |
| Idiomas soportados | inglés (`en`) y árabe egipcio (`ar`) |
| Licencia | Gemma |
| Formato de pesos | GGUF (`chefly-gemma3-1b-q4_k_m.gguf`, 768,72 MB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 en su variante de 1.000 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA de rango 16, alpha 32 y dropout 0,05, con tasa de aprendizaje 1e-4 y dos épocas completas con decaimiento coseno. El conjunto de entrenamiento consta de 3.000 ejemplos curados, repartidos al 50% entre inglés y árabe egipcio, con lotes de tareas mixtas (chat culinario, grounding RAG, rechazos fuera de dominio y las cuatro tareas JSON).

Dos decisiones técnicas destacan en el proceso: el enmascarado de pérdida solo en los turnos del asistente (assistant-only loss masking), que evita que el modelo aprenda a reproducir las instrucciones del usuario, y una validación con recetas disjuntas globalmente entre entrenamiento y test, lo que reduce el riesgo de fuga de datos en la evaluación. La cuantización final a Q4_K_M emplea una imatrix calculada con datos bilingües, lo que preserva mejor el comportamiento en árabe que una cuantización genérica. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés y árabe egipcio con registro culinario.
- Generación de recetas estructuradas en JSON estricto conforme al esquema `AiRecipe` (sin bloques de código ni texto adicional).
- Cuatro tareas JSON específicas: `generateRecipe`, `optimizeRecipe`, `suggestFromIngredients` y `trendyRecipes`.
- Grounding sobre contexto RAG: el modelo está entrenado para responder apoyándose en información recuperada.
- Rechazo explícito de consultas fuera del dominio culinario (precisión del 94,74% en el conjunto de test).
- Cumplimiento estricto de listas con longitud exacta (3 o 5 elementos) en las respuestas estructuradas.
- Parada limpia de secuencia (EOS) en el 100% de las generaciones evaluadas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni modo de razonamiento extendido.

## Casos de uso

- Asistente de cocina offline en móvil: integrado en la app Flutter Chefly mediante `llamadart` y `llama.cpp`, el modelo funciona sin conexión con un fichero GGUF de 768,72 MB y una ventana de 2048 tokens, suficiente para conversaciones de varias rondas sobre una receta.
- Generación de recetas estructuradas para la interfaz: la tarea `generateRecipe` devuelve JSON conforme al esquema `AiRecipe` con una tasa de cumplimiento del 86,44% en el conjunto de test, lo que permite renderizar directamente la receta en la UI sin parseo defensivo complejo.
- Sugerencia de platos a partir de ingredientes disponibles: la tarea `suggestFromIngredients` aprovecha el ajuste específico para devolver listas exactas de 3 o 5 opciones (75,93% de acierto en el recuento exacto), adecuado para un flujo de "qué tengo en la nevera".
- Optimización de recetas existentes: la tarea `optimizeRecipe` permite reescribir una receta del usuario para reducir ingredientes, calorías o tiempo de preparación manteniendo el formato JSON esperado por la app.
- Recomendación de recetas de tendencia: la tarea `trendyRecipes` cubre la sección de descubrimiento de la app con propuestas culinarias actuales en inglés o árabe egipcio.
- Atención al cliente culinaria en árabe egipcio: con una tasa de aprobación del 82,46% en árabe frente al 11,4% del modelo base, el ajuste es apto para usuarios que escriben en dialecto egipcio, un caso poco cubierto por modelos generalistas de 1B.
- Filtrado de consultas fuera de dominio: con un 94,74% de precisión en rechazos, el modelo puede actuar como primera capa de un asistente que solo debe responder sobre cocina, derivando el resto de consultas a otro sistema.
- Funcionamiento en dispositivos sin GPU dedicada: la cuantización Q4_K_M y el tamaño reducido permiten ejecutar el modelo en CPU de móvil o portátil con una latencia media de 1.111 ms por respuesta en el entorno de evaluación del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test reservado (`test.jsonl`, sin solapamiento de prompts con entrenamiento):

| Metrica | Modelo base | GGUF 4 bits | Delta |
|---|---|---|---|
| Tasa de aprobación global de tareas | 48,92% | 90,04% | +41,12% |
| Tasa de JSON válido | 99,15% | 87,29% | -11,86% |
| JSON estricto sin bloques de código | 0,0% | 87,29% | +87,29% |
| Cumplimiento del esquema `AiRecipe` | 99,15% | 86,44% | -12,71% |
| Recuento exacto de lista (3 / 5) | 85,19% | 75,93% | -9,26% |
| Precisión de rechazo fuera de dominio | 10,53% | 94,74% | +84,21% |
| Aprobación de chat culinario | 54,26% | 93,62% | +39,36% |
| Tasa de parada EOS limpia | 95,67% | 100,0% | +4,33% |
| Puntuación de fluidez en árabe | 32,32 | 95,0 | +62,68 |
| Latencia media | 1984,13 ms | 1111,36 ms | -872,77 ms |

Desglose por idioma:

| Idioma | Modelo base | GGUF 4 bits |
|---|---|---|
| `ar` | 11,4% | 82,46% |
| `en` | 85,47% | 97,44% |

La evaluación adicional de la puerta GGUF reporta chat 6/8, JSON 85,0%, EOS limpia 100,0% y fluidez en árabe 93,08. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa 768,72 MB; con la ventana de 2048 tokens y buffers de KV, la huella en memoria se sitúa en torno a 1 GB, aunque el autor no publica una cifra de VRAM exacta.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está orientado a ejecución en CPU mediante `llama.cpp`.
- Cabe en GPU de consumo: por tamaño (menos de 1 GB de pesos), es compatible con cualquier GPU de consumo con al menos 2 GB de VRAM, aunque no hay pruebas publicadas en GPU concretas.
- Opciones de despliegue: `llama.cpp` y `llamadart` (integrado en la app Flutter Chefly). No se documenta compatibilidad explícita con vLLM, Ollama o TGI, aunque al ser GGUF estándar debería poder cargarse en Ollama y en `llama.cpp` genérico.
- Latencia y throughput: latencia media de 1.111,36 ms en el entorno de evaluación del autor, frente a 1.984,13 ms del modelo base. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chefly Gemma 3 1B Q4_K_M | base de 1B (no verificado) | 2048 tokens en runtime | 90,04% de aprobación global en su test culinario; 82,46% en árabe | Gemma | GGUF en Hugging Face |
| Gemma 3 1B Instruct (base) | 1B | mayor que 2048 en el modelo original (no especificado) | 48,92% de aprobación global en el mismo test; 11,4% en árabe | Gemma | Hugging Face |
| Modelos generalistas de 1B a 3B (por ejemplo, Llama 3.2 1B o Qwen 2.5 1.5B) | 1B a 1,5B | 8K a 128K según modelo | no disponible para la tarea culinaria bilingüe | licencias respectivas | Hugging Face |

La comparación directa con alternativas generalistas no está respaldada por datos del autor: el único punto de referencia medido es el modelo base Gemma 3 1B Instruct, sobre el que Chefly mejora en todas las métricas de tarea salvo en la tasa de JSON válido y en el cumplimiento estricto del esquema, donde la cuantización introduce una pérdida de entre 9 y 13 puntos porcentuales.

## Limitaciones y advertencias

- La cuantización Q4_K_M reduce la tasa de JSON válido del 99,15% al 87,29% y el cumplimiento del esquema `AiRecipe` del 99,15% al 86,44%, por lo que en producción conviene validar y reparar el JSON en el cliente.
- El recuento exacto de elementos en listas cae al 75,93%, de modo que respuestas que exigen exactamente 3 o 5 ítems fallarán aproximadamente una de cada cuatro veces.
- El modelo está especializado exclusivamente en dominio culinario: fuera de ese ámbito responde con rechazos, lo que lo inutiliza para otras tareas.
- Cobertura lingüística limitada a inglés y árabe egipcio; no hay datos sobre otros dialectos árabes ni sobre castellano.
- La ventana de contexto efectiva en la app es de 2048 tokens, insuficiente para recetas muy largas o conversaciones prolongadas sin resumen.
- Riesgo de alucinación en ingredientes, cantidades y tiempos de cocción: no se han publicado evaluaciones de factualidad culinaria más allá de las métricas de tarea.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar sus términos antes de distribuir el modelo en un producto.
- El repositorio no tiene descargas ni likes en el momento de la consulta y el autor no publica información sobre sesgos, composición detallada del dataset ni evaluación de seguridad.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/joe94/chefly-gemma3-1b-gguf
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
