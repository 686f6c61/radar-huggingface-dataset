# DarioSynAbdula/qwen2.5-0.5b-maze-base

## Resumen

`qwen2.5-0.5b-maze-base` es una copia sin modificar de `Qwen/Qwen2.5-0.5B-Instruct` (494.032.768 parametros) publicada por DarioSynAbdula como linea base de una tesis de ingenieria de la Universidad Tecnologica de Varsovia sobre representaciones internas en tareas de navegacion espacial. No ha sido entrenado con laberintos: los pesos son identicos byte a byte al modelo original de Qwen, y solo se han vuelto a guardar los ficheros de configuracion y tokenizer con `transformers`.

Su relevancia es metodologica mas que de rendimiento: sirve como punto de referencia para comparar, mediante sondas lineales entrenadas sobre los estados ocultos, como el entrenamiento en tareas de laberinto altera las representaciones internas de modelos pequenos. Es, por tanto, un artefacto de investigacion en interpretabilidad, no un modelo pensado para despliegue en produccion.

Al tratarse de un fine-tune del Qwen2.5-0.5B-Instruct, hereda la arquitectura Qwen2, el contexto de 32.768 tokens y la licencia Apache 2.0 del modelo base, con soporte unicamente para ingles segun los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con cuantizacion estandar de transformers/GGUF por derivar de Qwen2.5) |
| Idiomas soportados | ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 494 millones de parametros, sin mezcla de expertos. Al ser una copia exacta de `Qwen/Qwen2.5-0.5B-Instruct`, su arquitectura, datos de preentrenamiento y proceso de alineacion (instruccion y preferencias) son los del modelo original de Qwen; la model card no aporta detalles adicionales sobre tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO.

La unica diferencia respecto al original es administrativa: los ficheros de configuracion y tokenizer se regeneraron con `transformers`, manteniendo el mismo contenido. El autor indica explicitamente que el modelo no fue entrenado con laberintos y que los pesos son identicos byte a byte a los de Qwen2.5-0.5B-Instruct. Las sondas lineales entrenadas sobre sus estados ocultos se publican en un repositorio aparte llamado `latent-maze-probes`.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-0.5B-Instruct.
- Razonamiento basico y resolucion de tareas sencillas de matematicas y codigo, limitadas por el tamano de 0,5B parametros.
- Soporte de instrucciones y formato de chat (es un modelo Instruct).
- Capacidad de servir como linea base para experimentos de interpretabilidad: extraccion de estados ocultos y entrenamiento de sondas lineales.
- No dispone de vision, audio ni modo de razonamiento extendido (etiquetas think) documentado en la informacion disponible.
- Soporte de tool calling y agentes: no documentado en la informacion proporcionada.

## Casos de uso

- Linea base en experimentos de interpretabilidad: el modelo se usa para entrenar sondas lineales sobre estados ocultos en tareas de navegacion espacial y comparar sus representaciones con las de versiones fine-tuneadas en laberintos, controlando que las diferencias observadas se deben al entrenamiento y no al modelo de partida.
- Evaluacion de metodologias de probing: al ser una copia exacta de un modelo publico y ampliamente estudiado, permite reproducir resultados de terceros y validar que las sondas no dependen de artefactos de tokenizer o configuracion.
- Prototipado rapido de chatbots en ingles: con 494 millones de parametros cabe en GPU de consumo y sirve para validar pipelines de generacion de texto antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos muy limitados: su tamano permite ejecucion en CPU o en GPUs de gama baja para tareas de resumen, reescritura o respuesta a preguntas simples.
- Docencia y formacion: util como ejemplo practico de fine-tuning, extraccion de activaciones y analisis de representaciones internas en cursos de aprendizaje profundo.
- Comparativa controlada de tecnicas de cuantizacion: al ser un modelo pequeno y bien conocido, permite medir el impacto de cuantizaciones (por ejemplo, 4 y 8 bits) sobre la calidad de las representaciones sin la variabilidad de un modelo propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al ser una copia sin cambios de `Qwen/Qwen2.5-0.5B-Instruct`, su rendimiento coincide con el de ese modelo, pero la model card no incluye tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1 GB para los pesos (494 millones de parametros) mas overhead de activaciones y cache KV, en torno a 1,5-2 GB en contextos cortos.
- En cuantizacion de 8 bits: alrededor de 0,5-0,7 GB de pesos; en 4 bits, en torno a 0,3-0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe holgadamente en GPU de consumo e incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: `transformers`, vLLM, TGI (el tag `text-generation-inference` y `endpoints_compatible` aparece en los metadatos), llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen2.5-0.5b-maze-base | 494 M | 32.768 | Apache 2.0 | Copia exacta de Qwen2.5-0.5B-Instruct para tesis de interpretabilidad |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 | Apache 2.0 | Modelo original; mismo rendimiento y pesos |
| Qwen/Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 | Apache 2.0 | Version mayor de la misma familia, mayor calidad a cambio de mas recursos |
| SmolLM2-360M-Instruct | 360 M | 8.192 | Apache 2.0 | Alternativa pequena de Hugging Face, contexto menor |

## Limitaciones y advertencias

- No es un modelo entrenado para laberintos ni para navegacion espacial: su uso previsto es como linea base experimental.
- El conocimiento y las capacidades estan limitados por el tamano de 0,5B parametros; el riesgo de alucinacion es alto en tareas factuales o de razonamiento complejo.
- Soporte de idiomas limitado al ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene conservar los avisos de atribucion correspondientes.
- Al ser un artefacto de investigacion con 0 descargas y 0 likes en el Hub, no hay evidencia de uso en produccion ni mantenimiento continuado.
- La model card no documenta soporte de tool calling, agentes ni modo de razonamiento extendido; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSynAbdula/qwen2.5-0.5b-maze-base
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de sondas lineales asociado (mencionado en la model card): `latent-maze-probes` (no se proporciona URL en la informacion disponible)
- Tesis asociada: *Analiza wewnetrznych reprezentacji modeli w zadaniach nawigacji przestrzennej*, Universidad Tecnologica de Varsovia (sin URL en la informacion disponible)
