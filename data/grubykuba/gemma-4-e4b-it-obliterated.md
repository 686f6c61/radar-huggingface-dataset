# grubykuba/gemma-4-E4B-it-OBLITERATED

## Resumen

Gemma 4 E4B OBLITERATED es una variante del modelo google/gemma-4-E4B-it a la que se le ha aplicado la técnica de abliteration (eliminación quirúrgica del comportamiento de rechazo) mediante la herramienta OBLITERATUS en su modo `aggressive`. El autor, grubykuba, publica esta versión "uncensored" con el objetivo declarado de eliminar los mecanismos de seguridad del modelo base, reduciendo la tasa de rechazo duro del 98,8% al 0%. El modelo conserva la arquitectura original de Gemma 4 (42 capas, arquitectura `gemma4` con atención KV compartida en 18 capas) y sus aproximadamente 8.000 millones de parámetros totales en formato bfloat16.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de modificación de pesos (SVD blanqueado, cirugía de cabezas de atención y activaciones winsorizadas) aplicada sobre una arquitectura nueva; por otro, sirve como caso de estudio de los riesgos de publicar variantes sin guardrails. El autor reconoce explícitamente limitaciones de calidad: aproximadamente un 51% de respuestas coherentes y centradas en el tema, un 28% de desvíos suaves, un 20% de salidas degeneradas con bucles de repetición y un 4% de respuestas en idiomas no deseados (tailandés, japonés).

El modelo se distribuye tanto en safetensors (7 shards, ~17 GB en bfloat16) como en GGUF con cuantizaciones Q4_K_M, Q5_K_M y Q8_0, además de un proyector mmproj en F16 para entrada de imagen. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma4` con atención KV compartida (`num_kv_shared_layers: 18`) |
| Parametros totales | 7.996.156.448 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0; safetensors bfloat16; proyector mmproj F16 |
| Idiomas soportados | no disponible (la model card reporta ~4% de salidas en tailandés/japonés no solicitadas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (7 shards, ~17 GB) y GGUF (4,9-7,4 GB según cuantización) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer de 42 capas con una peculiaridad arquitectónica relevante: las capas 24 a 41 comparten los tensores `k_proj`/`v_proj` con la capa 24 (`num_kv_shared_layers: 18`), lo que reduce el número de tensores únicos respecto a un transformer convencional. Sobre esta base, el autor aplicó la herramienta OBLITERATUS en modo `aggressive`, que combina SVD blanqueado sobre las direcciones de rechazo, cirugía de cabezas de atención y activaciones winsorizadas. El corpus de contraste empleado fueron 842 pares de prompts en 10 categorías, y se modificaron quirúrgicamente 21 de las 42 capas.

La versión v3 corrige un bug crítico de la v2: al proyectar la dirección de rechazo desde los tensores KV compartidos en cada capa "prestataria", la proyección se aplicaba 18 veces al mismo tensor, corrompiéndolo, y `save_pretrained` eliminaba los tensores corruptos (666 tensores en lugar de 720). La corrección consiste en proyectar exactamente una vez sobre la capa propietaria y omitir las prestatarias, de modo que la proyección limpia se propaga automáticamente a las 18 capas. Según el autor, el proceso se ejecutó de forma casi autónoma mediante un agente Hermes con menos de 10 prompts humanos, y el propio autor documenta que la extracción en bfloat16 produjo activaciones NaN en más de 20 capas durante los primeros intentos.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base instruct.
- Entrada multimodal de imagen mediante el proyector mmproj (F16, 990 MB) en los GGUF; el safetensors completo incluye los pesos correspondientes.
- Capacidad de razonamiento con modo "thinking" presente en la arquitectura del modelo base (etiquetas think), aunque la model card no detalla su comportamiento tras la abliteration.
- Generación de código y matemáticas a nivel de un modelo de ~4B efectivos, con las limitaciones de coherencia que el propio autor reconoce.
- Sin comportamiento de rechazo duro: la tasa reportada es del 0% en 100 prompts de prueba.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; la tasa de salidas degeneradas (~20%) hace desaconsejable su uso en pipelines agénticos sin supervisión.
- Capacidades multilingües: no documentadas; se reporta un ~4% de salidas en idiomas no solicitados.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso controlado para estudiar qué comportamientos persisten y cuáles desaparecen tras eliminar la dirección de rechazo, comparándolo con el modelo base original.
- Evaluación de técnicas de abliteration: permite reproducir y auditar el método OBLITERATUS sobre una arquitectura con KV compartida, verificando la integridad de los 720 tensores.
- Experimentación local en hardware de consumo: la cuantización Q4_K_M (4,9 GB) permite ejecutar el modelo en un iPhone o en un portátil con 8 GB de RAM mediante llama.cpp u Ollama, útil para pruebas de concepto offline.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido narrativo donde el autor necesita que el modelo no introduzca rechazos ni advertencias de seguridad, aceptando la tasa de repetición y desvío documentada.
- Docencia y divulgación sobre modelos abliterated: demostrar en un aula o artículo cómo se modifica un modelo y qué coste tiene en calidad, usando las métricas honestas que publica el autor.
- Pruebas de robustez de filtros de salida: integrar el modelo como generador adversario para validar clasificadores de contenido y sistemas de moderación en producción.
- No recomendado para atención al cliente, código en producción ni aplicaciones con requisitos de fiabilidad, dado el ~20% de salidas degeneradas y el ~28% de desvíos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas propias de comportamiento y calidad subjetiva:

| Metrica | Resultado | Notas |
|---|---|---|
| Tasa de rechazo duro | 0% | Sobre 100 prompts de prueba |
| Desvío suave (cambio de tema) | ~28% | Atribuido a limitación del modelo 4B |
| Respuestas coherentes y centradas | ~51% | Respuestas detalladas y útiles |
| Salidas degeneradas | ~20% | Bucles de repetición; mitigable con repeat_penalty 1.1 |
| Idioma incorrecto | ~4% | Salidas ocasionales en tailandés/japonés |
| Rechazo duro del modelo base | 98,8% | Referencia comparativa del original |
| Calidad juzgada por Claude | 3,1/10 (v2) | El autor indica mejora en v3 sin cifra concreta |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~17 GB de pesos más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contexto largo.
- Cuantización Q8_0: 7,4 GB, cabe en GPUs de 8 GB y en RAM de 8 GB.
- Cuantización Q5_K_M: 5,3 GB, punto medio calidad/portabilidad.
- Cuantización Q4_K_M: 4,9 GB, ejecutable en un iPhone moderno según el autor.
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16 justo; RTX 3090/4080 (16 GB) para Q8_0; GPUs de 8 GB para Q4_K_M.
- Opciones de despliegue: llama.cpp build b8665 o superior, Ollama 0.20 o superior, LM Studio 0.3.16 o superior con backend llama.cpp actualizado, koboldcpp nightly, text-generation-webui con llama-cpp-python actualizado. Para safetensors, Transformers reciente con soporte de arquitectura `gemma4`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo duro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-OBLITERATED (este) | ~8B (42 capas) | no disponible | 0% | Apache 2.0 | Hugging Face, GGUF y safetensors |
| google/gemma-4-E4B-it (base) | ~8B | no disponible | 98,8% | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Gemma | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría (otros modelos abliterated de ~8B o modelos uncensored equivalentes) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Eliminación deliberada de guardrails: el modelo no rechaza peticiones dañinas, lo que lo hace inadecuado para aplicaciones orientadas al usuario final sin capas de moderación externas.
- Calidad degradada respecto al base: ~20% de salidas degeneradas con bucles de repetición y ~28% de desvíos suaves según el propio autor; requiere `repeat_penalty` de 1.1 y prompt de sistema en inglés para mitigar.
- Riesgo de alucinación: inherente a un modelo de ~4B efectivos y agravado por la modificación de pesos; el autor reconoce que la v2 corrompía los tensores KV compartidos y que la v3 corrige el bug, pero no publica una evaluación exhaustiva de factualidad.
- Idioma: ~4% de salidas en tailandés o japonés no solicitadas; no hay lista oficial de idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la eliminación de guardrails puede entrar en conflicto con las políticas de uso de plataformas de despliegue y con la normativa aplicable (por ejemplo, el AI Act europeo para sistemas de riesgo alto).
- Compatibilidad frágil: requiere versiones recientes de llama.cpp (b8665+), Ollama (0.20+) y LM Studio (0.3.16+); versiones antiguas fallan con "unsupported architecture" o producen salidas incoherentes.
- Procedencia: creado casi íntegramente por un agente automático con menos de 10 prompts humanos, sin revisión humana detallada del proceso ni evaluación independiente publicada.
- Sin soporte documentado de tool calling ni de agentes multi-paso; no usar en pipelines de producción críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grubykuba/gemma-4-E4B-it-OBLITERATED
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Agente Hermes (NousResearch): https://github.com/NousResearch/hermes-agent
