# mensaprodigy/Qwen4-35B-A3B-oQ5e-BF16-PLE-BF16-MTP

## Resumen

MensaProdigy Qwen4-35B-A3B-oQ5e-BF16-PLE-BF16-MTP es una cuantizacion mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario mensaprodigy. Se trata de un derivado orientado al runtime oMLX (implementacion de MLX para Apple Silicon) que reduce el peso del modelo original mediante una cuantizacion de 5 bits "enhanced oQe" con tamano de grupo 64, manteniendo en BF16 los tensores mas sensibles: los de PLE (probablemente positional/length embedding o componente equivalente), el predictor MTP (multi-token prediction) y los tensores de vision.

El modelo base es un Mixture of Experts de 35.000 millones de parametros totales y 3.000 millones activos (la nomenclatura A3B lo indica), con capacidad multimodal image-text-to-text. Esta version cuantizada ocupa aproximadamente 68,6 GB en disco, lo que la hace viable en equipos Apple Silicon de gama alta con memoria unificada amplia, un segmento donde las alternativas de 70B en BF16 no caben.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion mixta concreta (5 bits en el nucleo, BF16 en componentes criticos) y, por otro, advierte de que se trata de una publicacion de terceros sin benchmarks de inferencia ni validacion independiente, con cero descargas y creada en diciembre de 2026. El autor no proporciona datos de rendimiento, idiomas ni evaluaciones, por lo que buena parte de las especificaciones tecnicas quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, segun el modelo base Qwen4-35B-A3B; detalles finos no disponibles |
| Parametros totales | 35B (heredado del nombre del modelo base) |
| Parametros activos | 3B (heredado del sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Nucleo en 5 bits oQe (group size 64, calibracion enhanced); PLE, MTP y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Shards indexados para transformers/oMLX (peso total aproximado 68,6 GB), con sidecars BF16 separados para PLE y MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token, con capacidad multimodal (pipeline image-text-to-text). Incluye componentes MTP (multi-token prediction) y PLE, que el autor de la cuantizacion preserva en BF16 por su sensibilidad a la precision reducida. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original dentro de la informacion proporcionada.

La innovacion tecnica de esta publicacion es la receta de cuantizacion: cuantizacion de 5 bits con tamano de grupo 64 y calibracion "enhanced" en el nucleo de pesos, mientras que los tensores de PLE, el predictor MTP y los tensores de vision se mantienen en BF16 en shards sidecar dedicados. El repositorio incluye indice del modelo, configuracion, tokenizer y ficheros de processor, ademas de un BUILD-MANIFEST.txt con detalles de build y validacion de tensores (sin rutas locales). El autor indica que el modelo debe usarse con oMLX 0.8.5 o superior y que no incluye benchmark de inferencia en esta release.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no verificadas en esta cuantizacion.
- Procesamiento multimodal image-text-to-text: el pipeline declarado es image-text-to-text y los tensores de vision se conservan en BF16.
- Prediccion multi-token (MTP): el predictor MTP se mantiene en BF16 como sidecar, lo que sugiere soporte de decodificacion especulativa o multi-token en el runtime.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, audio, etc.): no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el payload de aproximadamente 68,6 GB encaja en equipos con memoria unificada de 96 GB o superior, permitiendo ejecutar un MoE de 35B en local mediante oMLX 0.8.5 o superior.
- Prototipado multimodal en estacion de trabajo: al conservar los tensores de vision en BF16, sirve para experimentar con tareas image-text-to-text en local sin depender de APIs externas.
- Evaluacion de recetas de cuantizacion mixta: util para investigadores que quieran comparar la perdida de calidad de una cuantizacion 5-bit oQe con sidecars BF16 frente al modelo original en BF16.
- Desarrollo de asistentes con contexto largo (si el modelo base lo soporta): el MoE con 3B activos reduce el coste por token frente a un denso de 35B, adecuado para conversaciones multi-turno en local.
- Generacion de codigo asistida en local: si el modelo base conserva sus capacidades de codigo, esta version permite integrarlo en editores o pipelines sin enviar codigo a la nube.
- Fine-tuning ligero o adaptadores sobre la version cuantizada: para experimentos de bajo coste donde no se requiera precision completa, aunque la cuantizacion puede limitar la calidad del ajuste.
- Educacion e investigacion: como ejemplo practico de publicacion de pesos cuantizados con manifiesto de build y validacion de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que esta release no incluye benchmark de inferencia, y no se proporcionan datos del modelo base Qwen4-35B-A3B en la informacion recibida. Cualquier cifra de MMLU, HumanEval, GSM8K u otras no puede atribuirse a esta cuantizacion sin validacion independiente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 68,6 GB solo para pesos; con overhead de runtime, KV cache y contexto, se recomienda un minimo de 80-96 GB de memoria.
- GPU recomendadas: en el ecosistema oMLX, equipos Apple Silicon con memoria unificada de 96 GB o mas (por ejemplo, Mac Studio M2 Ultra o M3 Ultra). En CUDA no se garantiza compatibilidad con este formato concreto.
- Cabe en consumer GPU: improbable en GPUs consumer de 24 GB (RTX 4090) o 32 GB; requeriria descarga parcial o cuantizacion adicional no incluida.
- Opciones de despliegue: oMLX 0.8.5 o superior (runtime objetivo declarado); transformers como libreria declarada. vLLM, llama.cpp, Ollama o TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MensaProdigy Qwen4-35B-A3B-oQ5e-BF16-PLE-BF16-MTP | 35B | 3B | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | Hugging Face (modelo original) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta cuantizacion y el modelo base ni con otros MoE de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion de terceros: no es una release oficial de Qwen; la calidad de la cuantizacion no ha sido validada de forma independiente.
- Sin benchmarks: el autor no incluye evaluacion de inferencia, por lo que se desconoce la degradacion respecto al modelo base en BF16.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni retroalimentacion de la comunidad.
- Compatibilidad limitada: disenado para oMLX 0.8.5 o superior; no se garantiza funcionamiento en vLLM, llama.cpp, Ollama, TGI u otros runtimes.
- Requisitos de memoria elevados: 68,6 GB de pesos mas overhead hacen inviable su ejecucion en GPUs consumer convencionales.
- Idiomas, contexto y capacidades especiales no documentados: no se puede confirmar el comportamiento multilingue ni el soporte de tool calling sin pruebas propias.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion puede amplificarlo en tareas de razonamiento o matematicas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia y los terminos del modelo base Qwen4-35B-A3B y citar correctamente la procedencia.
- Fecha de creacion futura (2026-12-04): conviene verificar la integridad del repositorio y la revision del modelo base referenciada (849378c8db0d4537b7c6731738147378729d8920) antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mensaprodigy/Qwen4-35B-A3B-oQ5e-BF16-PLE-BF16-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
