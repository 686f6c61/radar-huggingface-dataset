# cipherxsnier/ocean-blue-blue3-gguf

## Resumen

Ocean Blue Blue-3 GGUF es la versión cuantizada en 4 bits (Q4_K_M) del modelo Ocean Blue Blue-3, un ajuste fino de Qwen2.5-7B-Instruct desarrollado por el usuario cipherxsnier. El paquete está pensado para su uso con llama.cpp y ejecución en CPU, lo que permite desplegar un modelo de 7.600 millones de parámetros en hardware sin GPU dedicada. La licencia Apache-2.0 heredada de su base facilita el uso comercial sin restricciones adicionales.

El modelo se presenta como el "seed champion" de la línea Ocean Blue, con un resultado declarado por el autor del 53,3 % en un conjunto de evaluación de razonamiento retenido, frente al 36,9 % de su "teacher" de 72B. Este dato procede únicamente de la model card y no está respaldado por benchmarks públicos verificables, por lo que debe tomarse con cautela.

La relevancia de esta ficha radica en que ofrece una vía práctica para probar un ajuste fino de Qwen2.5-7B en entornos con recursos limitados, con un tamaño de repositorio de 4,7 GB y compatibilidad con el ecosistema llama.cpp y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la base Qwen2.5-7B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (4 bits, variante K-quant de llama.cpp) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only con atención por ventanas deslizantes y RoPE, del que este modelo es un ajuste fino. No se dispone de información sobre el proceso de entrenamiento del ajuste (número de tokens, composición del dataset, uso de RLHF o DPO) más allá de la mención a un "teacher" de 72B y a un conjunto de razonamiento retenido empleado para la evaluación interna.

La innovación declarada por el autor es el resultado de razonamiento del ajuste fino, que según la model card supera a su modelo profesor de 72B en el conjunto de evaluación propio. No se documentan técnicas adicionales como decodificación especulativa o atención lineal. La cuantización Q4_K_M reduce el peso a 4 bits por parámetro manteniendo los bloques K-quant de llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-7B-Instruct.
- Razonamiento multi-paso, según la evaluación interna declarada por el autor.
- Capacidad de código y matemáticas heredada de la base Qwen2.5, aunque no se documenta explícitamente en esta ficha.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este ajuste.
- Soporte de agentes: no confirmado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Inferencia en CPU sin GPU: el formato GGUF Q4_K_M y el tamaño de 4,7 GB permiten ejecutar el modelo con llama.cpp en equipos de escritorio o servidores sin acelerador dedicado, útil para prototipos y pruebas locales.
- Asistente conversacional en inglés: al estar ajustado sobre Qwen2.5-7B-Instruct, puede gestionar diálogos multi-turno en inglés para tareas de soporte o atención al cliente en entornos con recursos limitados.
- Evaluación de ajustes finos: investigadores que quieran comparar el rendimiento del ajuste frente a la base Qwen2.5-7B-Instruct pueden desplegarlo rápidamente con llama.cpp y ejecutar sus propias baterías de razonamiento.
- Generación de texto en pipelines de bajo coste: al caber en memoria de un portátil, puede integrarse en scripts de generación de documentación o resúmenes en inglés sin infraestructura GPU.
- Despliegue en endpoints compatibles: la etiqueta endpoints_compatible sugiere que puede servirse mediante APIs compatibles con el ecosistema de Hugging Face, útil para pruebas de integración.
- Base para experimentos de cuantización: al ser un GGUF de un ajuste fino, sirve como punto de partida para comparar Q4_K_M con otras cuantizaciones (Q5, Q8) en términos de calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato es el 53,3 % frente al 36,9 % en el conjunto de razonamiento retenido del autor, sin especificar la métrica ni el conjunto exacto, por lo que no es comparable con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el peso Q4_K_M de 4,7 GB requiere al menos 6 GB de VRAM para cargar el modelo completo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100 o H100 para serving a escala.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060, RTX 4060, RTX 3070, etc.).
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput: no disponibles; dependerán del hardware y del número de hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ocean Blue Blue-3 GGUF (Q4_K_M) | 7,6B | No disponible | Apache-2.0 | GGUF | Ajuste fino de Qwen2.5-7B-Instruct, solo inglés |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens | Apache-2.0 | Safetensors, GGUF | Base oficial, multilingüe, benchmarks públicos |
| Llama 3.1 8B Instruct | 8B | 128.000 tokens | Llama 3.1 Community License | Safetensors, GGUF | Multilingüe, contexto largo, licencia con restricciones |
| Mistral 7B Instruct | 7,3B | 32.000 tokens | Apache-2.0 | Safetensors, GGUF | Alternativa Apache-2.0 con buen rendimiento general |

## Limitaciones y advertencias

- El único dato de rendimiento procede de la model card del autor, sin benchmark público verificable; el 53,3 % frente al 36,9 % no es reproducible con la información disponible.
- Idioma limitado al inglés según la etiqueta; no se garantiza un buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en tareas de razonamiento abierto.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el ajuste fino.
- El contexto máximo no se confirma en esta ficha; aunque la base soporta 32.768 tokens, el GGUF podría haber sido exportado con una configuración distinta.
- El modelo tiene 0 likes y 320 descargas, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue3-gguf
- Modelo base: https://huggingface.co/cipherxsnier/ocean-blue-blue3
- Linaje declarado: https://aioceanblue.com/weights/
