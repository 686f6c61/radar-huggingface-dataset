# eigensmith/Qwen3-8B-Base-GPTQ-2bit-wikitext-calib

## Resumen

Qwen3-8B-Base-GPTQ-2bit-wikitext-calib es una cuantización experimental de 2 bits del modelo base Qwen/Qwen3-8B-Base, publicada por el usuario eigensmith. Se ha generado con la librería GPTQModel 7.15.0 aplicando GPTQ simétrico con group size 64, usando WikiText como texto de calibración (128 muestras de 2048 tokens, semilla 0). El repositorio ocupa 4,5 GB y los pesos están en formato safetensors.

El propio autor advierte de que el modelo no es apto para uso: falla en matemáticas de primaria (GSM8K estricto 0,0 %, flexible 0,8 %) y su capacidad lingüística general está gravemente degradada (perplejidad WikiText-2 de 24,64). El interés de la publicación es documental: permite verificar un resultado negativo al comprimir un modelo de 8B a 2 bits, no ofrecer un artefacto listo para producción.

La relevancia actual radica en su valor como referencia metodológica sobre los límites de la cuantización agresiva a 2 bits en modelos base de la familia Qwen3, así como por la trazabilidad experimental: el autor publica los logs y el código del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3-8B-Base); detalles de capas y cabezas no disponibles |
| Parametros totales | No disponible (modelo base de 8B por nomenclatura; el recuento del repo es de 4,47 GB según bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GPTQ 2 bits, simétrico, group size 64 |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere GPTQModel 7.15.0 para la carga) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-8B-Base, un transformer decoder-only de la familia Qwen3. No se proporciona información sobre datos de preentrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO del modelo base original.

La cuantización se realizó con GPTQModel 7.15.0 aplicando GPTQ a 2 bits con group size 64 y cuantización simétrica (valor por defecto de la librería). La calibración se llevó a cabo con WikiText: 128 muestras de 2048 tokens con semilla 0. El tamaño resultante en disco es de 4,47 GB calculado a partir de los recuentos de bits. Las evaluaciones se midieron sobre los pesos expandidos de vuelta a 16 bits.

## Capacidades

- Generación de texto básica en inglés, muy degradada según los resultados del autor.
- Razonamiento matemático elemental: falla de forma sistemática (GSM8K estricto 0,0 %).
- Comprensión de sentido común y lectura: ARC-easy 31,4 %, ARC-challenge 26,5 %, PIQA 54,7 %.
- Soporte de tool calling o function calling: no documentado.
- Capacidades de agentes: no documentado.
- Multilingüismo: solo inglés etiquetado.
- Modo de razonamiento o visión: no documentado.

## Casos de uso

- Reproducibilidad de investigaciones sobre cuantización: el modelo sirve para validar protocolos experimentales y comprobar si la degradación a 2 bits se reproduce con las mismas condiciones (GPTQModel 7.15.0, WikiText, semilla 0).
- Línea base de estudios de compresión: útil como punto de referencia extremo (2 bits) frente a cuantizaciones de 4 u 8 bits en trabajos sobre trade-off tamaño-calidad.
- Análisis de perplejidad: el valor de 24,64 en WikiText-2 permite comparar curvas de degradación entre métodos de cuantización.
- Conjunto de pruebas para pipelines de evaluación: los resultados publicados (GSM8K, ARC, PIQA, perplejidad) sirven de fixture para validar LM Evaluation Harness 0.4.13 en entornos reproducibles.
- Docencia sobre límites de la cuantización: ejemplo didáctico de qué ocurre cuando la compresión supera el umbral razonable de un modelo de 8B.
- No se recomienda su uso en aplicaciones de producción, atención al cliente, generación de código ni ninguna tarea que requiera calidad del lenguaje, según la propia advertencia del autor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GSM8K (estricto) | 0,0 % | 5 ejemplos few-shot |
| GSM8K (flexible) | 0,8 % | 5 ejemplos few-shot |
| ARC-easy | 31,4 % | Zero-shot, accuracy normalizada |
| ARC-challenge | 26,5 % | Zero-shot, accuracy normalizada |
| PIQA | 54,7 % | Zero-shot, accuracy normalizada |
| WikiText-2 perplexity | 24,64 | Ventanas de 2048 tokens sobre test split |

Evaluado con lm_eval 0.4.13. El propio autor señala que con otra semilla algunos ajustes movieron GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos. No se publican comparativas con otros modelos cuantizados en la información disponible.

## Requisitos de hardware

- El tamaño en disco del repo es de 4,5 GB; el autor indica 4,47 GB calculados a partir de los bits. No se estima VRAM de forma independiente.
- Para la carga debe usarse GPTQModel 7.15.0; las puntuaciones se midieron tras expandir los pesos a 16 bits, lo que implica un requisito de memoria mayor que el tamaño del repo durante la evaluación.
- GPU recomendadas y cabida en GPU de consumo: no disponible.
- Opciones de despliegue: GPTQModel 7.15.0 (documentado); vLLM, llama.cpp, Ollama o TGI no están verificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Base-GPTQ-2bit-wikitext-calib | ~4,47 GB (2 bits) | no disponible | GSM8K 0,0 %; PPL 24,64 | Apache 2.0 | Hugging Face (eigensmith) |
| Qwen/Qwen3-8B-Base | 8B (16 bits) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) |
| Otras cuantizaciones GPTQ de Qwen3-8B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de benchmarks comparativos publicados para alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo falla en matemáticas de primaria y está gravemente degradado en lenguaje general; se publica para verificación, no para uso.
- Riesgo de alucinación y respuestas incoherentes elevado, coherente con la perplejidad de 24,64 en WikiText-2.
- Los resultados se obtuvieron con una única semilla; otra semilla alteró GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos.
- No se guardaron las respuestas por pregunta; verificar una puntuación exige repetir la evaluación.
- La calibración con GSM8K, si se usa en comparaciones, recurre al split de entrenamiento con el formato de las preguntas de test, lo que introduce riesgo de contaminación si se compara con GSM8K de test.
- Solo se etiqueta inglés.
- Aunque la licencia es Apache 2.0, las condiciones de uso comercial no están desarrolladas en la model card; dado que el autor desaconseja su uso, no es un artefacto apto para producción.
- El código del experimento enlazado puede no estar disponible aún según advierte el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-GPTQ-2bit-wikitext-calib
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Código del experimento: https://github.com/eigensmith/bits-vs-brains (el autor advierte que puede no estar publicado todavía)
- Logs del experimento: carpeta `logs/` del repositorio
