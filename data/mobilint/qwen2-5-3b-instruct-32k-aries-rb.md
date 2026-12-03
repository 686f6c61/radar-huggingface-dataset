# mobilint/Qwen2.5-3B-Instruct-32k-aries-rb

## Resumen

Qwen2.5-3B-Instruct-32k-aries-rb es una compilación del modelo Qwen2.5-3B-Instruct de Alibaba Qwen, empaquetada por Mobilint para su despliegue sobre aceleradores NPU propios mediante su stack de compilación y optimización. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales se cuantizan (receta W4V8) y se compilan para el hardware de Mobilint, con modos de ejecución específicos (prefill y decode separados, modo `global8`, chunk de prefill de 512).

Esta variante concreta es la build de contexto largo: extiende `max_position_embeddings` hasta 32.768 tokens, con la caché KV gestionada en cortes de 4k, frente a la release estándar de 16k del mismo autor. El modelo base es un transformer denso de aproximadamente 3.100 millones de parámetros nominales, aunque el checkpoint safetensors del repositorio pesa 311 millones de parámetros, lo que refleja el empaquetado cuantizado y compilado, no los pesos en coma flotante completos.

Su relevancia es acotada y muy específica: sirve para equipos que ya operan hardware NPU de Mobilint y necesitan ejecutar un modelo conversacional de 3B con ventana extendida. La propia model card advierte de una limitación medida importante: por encima de unos 22k tokens la calidad se degrada severamente, y entre 16k y 20k la precisión de recuperación es inferior a la del modelo en coma flotante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), compilado para NPU Mobilint |
| Parametros totales | 311.164.928 (checkpoint safetensors empaquetado); modelo base nominal de ~3B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (`max_position_embeddings` 32768), cache KV en cortes de 4k |
| Tipos de cuantizacion | W4V8 (pesos 4 bits, activaciones 8 bits) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | qwen-research (licencia del modelo base Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors, con codigo custom (`mobilint-qwen2`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer denso decoder-only de la familia Qwen2.5, ajustado por instrucciones por Alibaba Qwen. Mobilint no reentrena el modelo: toma los pesos publicados, los cuantiza con su receta W4V8 calibrada sobre el dataset `mobilint/Qwen2.5-3B-Instruct_CalibrationDataset` y los compila para su NPU con modo `global8`, separando las fases de prefill (chunks de 512 tokens) y decode.

La innovación técnica de este artefacto no está en el modelado sino en el despliegue: la compilación específica para hardware permite ejecutar un 3B conversacional con contexto extendido en un acelerador dedicado. La extensión a 32k se implementa ampliando las posiciones máximas y gestionando la caché KV por segmentos de 4k, lo que impone restricciones prácticas de calidad en la parte alta de la ventana.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni detalles de RLHF o DPO en la información proporcionada; esos datos corresponden a la model card original de Qwen2.5-3B-Instruct, no incluida aquí.

## Capacidades

- Generación de texto conversacional en inglés, heredada del ajuste por instrucciones de Qwen2.5-3B-Instruct.
- Razonamiento de propósito general y respuesta a instrucciones multi-turno.
- Generación de código y resolución de problemas matemáticos básicos, dentro de las capacidades del modelo base de 3B.
- Ventana de contexto extendida a 32.768 tokens, útil para documentos largos aunque con degradación documentada por encima de ~22k tokens.
- Ejecución optimizada sobre NPU Mobilint con fases de prefill y decode separadas.
- No se documenta soporte de tool calling, function calling ni modo thinking específico en esta build.
- No se documenta soporte de visión, audio ni otras modalidades.
- Capacidad multilingüe limitada: la model card declara únicamente inglés.

## Casos de uso

- Despliegue en hardware Mobilint: equipos que ya operan NPU de este fabricante pueden servir un modelo conversacional de 3B sin recompilar, usando directamente este artefacto con su stack de aceleración.
- Asistentes conversacionales de dominio acotado en inglés: chat multi-turno con prompts moderados donde la latencia y el consumo energético del NPU importan más que la calidad punta.
- Procesamiento de documentos de longitud media (hasta ~16k tokens): resumen y extracción sobre informes o contratos, aprovechando la ventana extendida pero manteniéndose por debajo del umbral de degradación.
- Clasificación y etiquetado de texto por lotes en entornos edge: tareas de extracción de entidades o categorización ejecutadas localmente en el acelerador.
- Generación de borradores de código y explicaciones técnicas en pipelines internos, aceptando la calidad propia de un modelo de 3B cuantizado a 4 bits.
- Prototipado y evaluación de la plataforma: validar el rendimiento real de la NPU con un modelo conocido antes de migrar a modelos mayores del mismo ecosistema.
- Sustitución de la build de 16k cuando se necesita algo más de contexto: si el caso de uso cabe entre 16k y 20k tokens, esta variante aporta margen adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una medición cualitativa sobre recuperación sintética en documentos largos con decodificación greedy: comportamiento normal en prompts cortos, salida fluida pero con menor precisión de recuperación que el modelo en coma flotante hasta ~20k tokens, y degradación severa por encima de ~22k tokens.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint con el stack de aceleración del fabricante; el modelo está compilado para modo `global8` y no está pensado para ejecución genérica en GPU.
- VRAM estimada: no aplica en el sentido habitual; el consumo depende de la memoria del NPU y del tamaño del repositorio (3,0 GB), con pesos en W4 y caché KV segmentada en cortes de 4k.
- GPU recomendadas: no disponibles para esta build; el artefacto no está orientado a A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no documentada; requiere el entorno de ejecución de Mobilint.
- Opciones de despliegue: librería `transformers` con código custom (`mobilint-qwen2`) dentro del ecosistema Mobilint; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del modelo concreto de NPU y de la longitud de prefill (chunks de 512).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-3B-Instruct-32k-aries-rb | ~3B (checkpoint 311M empaquetado) | 32.768 (calidad fiable hasta ~16-20k) | W4V8 | qwen-research | Solo NPU Mobilint |
| mobilint/Qwen2.5-3B-Instruct-aries-rb | ~3B | 16.384 | W4V8 | qwen-research | Solo NPU Mobilint |
| Qwen/Qwen2.5-3B-Instruct | ~3B | 32.768 | BF16 y otras | qwen-research | GPU/CPU estándar |

La comparación directa con el modelo base en coma flotante es la más relevante: misma arquitectura y licencia, pero esta build sacrifica precisión numérica y portabilidad a cambio de ejecución nativa en NPU. Frente a la variante de 16k del mismo autor, gana ventana nominal pero añade el riesgo de degradación documentado. No se dispone de datos de benchmarks para comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- Degradación de calidad medida: por encima de ~22k tokens la salida se deteriora severamente; no debe asumirse calidad plena a 32k.
- Precisión de recuperación inferior al modelo en coma flotante incluso en el rango de 16k a 20k tokens.
- Cuantización W4V8: la reducción a 4 bits en pesos puede afectar a tareas sensibles a precisión numérica.
- Idioma: solo inglés declarado; el uso en castellano no está soportado oficialmente.
- Dependencia de hardware: el modelo solo funciona dentro del stack de Mobilint; no es portable a GPU convencional sin el entorno del fabricante.
- Licencia qwen-research: conviene revisar los términos del modelo base antes de cualquier uso comercial, ya que impone restricciones específicas.
- Riesgo de alucinación inherente a un modelo de 3B, agravado por la cuantización en tareas de recuperación factual.
- Sin datos publicados de sesgos; se heredan los del modelo base Qwen2.5-3B-Instruct.
- Repositorio con cero descargas y cero likes: ecosistema y validación comunitaria prácticamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/Qwen2.5-3B-Instruct-32k-aries-rb
- Build de 16k del mismo autor: https://huggingface.co/mobilint/Qwen2.5-3B-Instruct-aries-rb
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen2.5-3B-Instruct_CalibrationDataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Sitio del fabricante: https://mobilint.com
