# eliehabib/qwen3-1.7b-localscribe-autocomplete-q4

## Resumen

`eliehabib/qwen3-1.7b-localscribe-autocomplete-q4` es una exportación cuantizada a 4 bits de Qwen3-1.7B, publicada por el usuario eliehabib, destinada a la función de autocompletado en línea (ghost autocomplete) de la aplicación Local Scribe sobre Apple Silicon. El modelo no es un fine-tuning genérico, sino una conversión específica al formato de tensores Metal de Local Scribe, pensada para ejecutarse en el dispositivo con baja latencia.

El modelo base, Qwen/Qwen3-1.7B, es un transformer denso de 1.700 millones de parámetros con soporte de razonamiento y etiquetas think, publicado por el equipo Qwen bajo licencia Apache 2.0. Esta exportación conserva esa licencia y se distribuye como un paquete de tres ficheros verificados por SHA-256 (index.json, tokenizer.json y weights.bin) que la aplicación descarga y valida antes de activarlo.

Su relevancia es acotada pero clara: demuestra un patrón de distribución de modelos para aplicaciones de escritorio en Apple Silicon, con cuantización 4-bit y un layout de pesos adaptado a Metal, en lugar de depender de APIs en la nube. No obstante, la información pública disponible es muy limitada: sin pipeline declarado, sin idiomas documentados y sin benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 1.700 millones (modelo base); no se detalla el recuento tras cuantizacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (formato propietario Local Scribe Metal, fichero weights.bin) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | weights.bin (layout de tensores Metal de Local Scribe) + index.json + tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros. No se ha realizado un entrenamiento adicional documentado: se trata de una conversión de pesos a 4 bits con un layout de tensores específico para Metal, el backend de GPU de Apple. El proceso de cuantización concreto (algoritmo, grupo de cuantización, calibración) no está detallado en la model card.

El paquete se distribuye como tres ficheros con digests SHA-256 publicados: `index.json` (bd0d2f93…), `tokenizer.json` (3f404d1a…) y `weights.bin` (9712d903…). Local Scribe descarga los tres y verifica cada digest antes de la activación, lo que constituye un mecanismo de integridad de pesos poco habitual en repositorios de Hugging Face y relevante para despliegues en escritorio. El tamaño total del repositorio es de 1,1 GB.

## Capacidades

- Autocompletado en línea (ghost text) para escritura: es el uso declarado del modelo en Local Scribe.
- Generación de texto corto condicionada por contexto previo, orientada a sugerencias inline.
- Hereda del modelo base Qwen3-1.7B la capacidad potencial de razonamiento con etiquetas think, aunque la model card no documenta su uso en esta exportación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta exportación.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles; la model card indica que AI Writing, Ask y los resúmenes de reuniones usan un modelo separado.

## Casos de uso

- Autocompletado inline en editores de texto en macOS: el modelo genera sugerencias de continuación mientras el usuario escribe, aprovechando la cuantización 4-bit y el layout Metal para mantener la latencia baja en Apple Silicon.
- Integración en aplicaciones de escritorio con procesamiento local: al ejecutarse en el dispositivo, permite autocompletado sin enviar el texto del usuario a servicios externos, lo que resulta adecuado para contextos con requisitos de privacidad.
- Distribución verificada de pesos: el patrón de tres ficheros con SHA-256 publicado sirve como referencia para aplicaciones que necesitan garantizar la integridad de los modelos descargados.
- Prototipado de asistentes de escritura en Apple Silicon: al ser una exportación de 1,1 GB, permite probar flujos de autocompletado en portátiles con memoria unificada sin depender de GPUs dedicadas.
- Evaluación de cuantización 4-bit en modelos pequeños: útil para medir la degradación de calidad de Qwen3-1.7B tras cuantizar a 4 bits en tareas de continuación de texto.
- Referencia para pipelines de conversión Metal: el layout de tensores documentado por el autor puede servir de base para exportar otros modelos Qwen3 al mismo formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,1 GB en disco; en memoria unificada de Apple Silicon se espera una huella del orden de 1-2 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: Apple Silicon con soporte Metal (la model card menciona Apple Silicon de forma explícita); no se especifican modelos concretos de chip.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier Mac con Apple Silicon; no hay datos para GPUs NVIDIA/AMD porque el formato es específico de Metal.
- Opciones de despliegue: la aplicación Local Scribe (descarga y verificación SHA-256 integradas). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario weights.bin.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eliehabib/qwen3-1.7b-localscribe-autocomplete-q4 | 1.700 M (base) | no disponible | 4 bits (Metal) | Apache 2.0 | Hugging Face, formato Local Scribe |
| Qwen/Qwen3-1.7B | 1.700 M | no disponible en esta ficha | safetensors en BF16/FP16 | Apache 2.0 | Hugging Face, formato estándar |
| Exportaciones GGUF de Qwen3-1.7B (p. ej. Q4_K_M) | 1.700 M | no disponible | 4 bits GGUF | Apache 2.0 | Hugging Face, compatible con llama.cpp/Ollama |

La diferencia principal frente al modelo base y a las exportaciones GGUF es el formato de pesos: weights.bin con layout Metal y verificación SHA-256, orientado a una aplicación concreta, frente a formatos estándar con mayor compatibilidad de herramientas.

## Limitaciones y advertencias

- Modelo especializado: la model card indica explícitamente que es un modelo dedicado a autocompletado; AI Writing, Ask y resúmenes de reuniones usan un modelo separado.
- Formato propietario: weights.bin con layout Metal no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso fuera de Local Scribe.
- Sin benchmarks ni evaluación de calidad publicada: no hay datos sobre la degradación introducida por la cuantización 4-bit.
- Idiomas no documentados: no se especifica qué lenguas soporta la exportación.
- Riesgo de alucinación: no evaluado en la información disponible; en autocompletado, las sugerencias incorrectas son un riesgo inherente.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución del modelo base Qwen3-1.7B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrado.
- Fecha de creación registrada como 2026-12-16: conviene verificar la procedencia y el autor antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eliehabib/qwen3-1.7b-localscribe-autocomplete-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
