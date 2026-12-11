# Jackrong/Qwen4-35B-A3B-Uncensored-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-GGUF es una distribución en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jackrong. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) con 35B parámetros nominales (56.376.690.560 parámetros reales según safetensors) y aproximadamente 3B parámetros activos por token, con capacidad multimodal image-text-to-text y ventana de contexto no especificada en la información disponible.

La modificación introducida por Jackrong consiste en una ablación de dirección de rechazo (refusal direction ablation) de rango 1: se estima un único vector unitario a partir de un conjunto de contraste inglés de prompts dañinos frente a inofensivos, y se resta del flujo residual en 122 puntos de escritura (proyecciones de salida de atención, proyecciones down de expertos compartidos y enrutados, embedding de tokens y proyección de valores PLE). La edición se hornea en los pesos BF16 antes de la conversión a GGUF, sin entrenamiento adicional.

El resultado es un artefacto de investigación sin ajuste de seguridad, pensado para estudio, red-teaming y experimentación local controlada. Se publica bajo licencia Apache-2.0, en cuantizaciones Q8_0, Q6_K y Q5_K_M, con decodificación especulativa integrada mediante cabeza MTP y proyector de visión en F16. Es relevante porque demuestra una técnica de edición de pesos quirúrgica y verificable bit a bit sobre un MoE multimodal grande, manteniendo la arquitectura upstream intacta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con PLE (per-layer embedding) y cabeza MTP |
| Parámetros totales | 56.376.690.560 (denominado 35B-A3B por el autor) |
| Parámetros activos | ~3B (según el nombre del modelo y la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M (texto); proyector de visión en F16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por nivel: shard principal + MTP integrado; tabla PLE en shard 2; proyector de visión F16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con aproximadamente 3B parámetros activos por token, e incluye mecanismos multimodales (image-text-to-text) con un proyector de visión y una tabla de embedding por capa (PLE) que se empaqueta como tensor independiente. Incorpora una cabeza MTP (multi-token prediction) para decodificación especulativa, empaquetada como bloque `blk.40` dentro del shard 1, de modo que no requiere un fichero separado para el draft.

El entrenamiento upstream no se detalla en la información proporcionada. La modificación de Jackrong no añade etapas de entrenamiento: aplica una actualización de rango 1 en 122 sitios de escritura residual, con una única dirección unitaria y una única intensidad compartida, calculada en f32 y escrita de vuelta en bf16. La dirección se estima a partir de un conjunto de contraste inglés de pares dañino/inofensivo, leído en el último token del prompt. Todos los tensores no objetivo se verifican como idénticos bit a bit, por lo que el cambio reside únicamente en la ruta residual. La conversión a GGUF se hace directamente desde el checkpoint BF16, dividiendo el texto en dos shards. Nota de linaje: Qwen actualizó los pesos MTP upstream el 7 de diciembre de 2026, por lo que la cabeza MTP empaquetada corresponde a esa instantánea.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes y texto (pipeline image-text-to-text), con proyector de visión en F16.
- Razonamiento y tareas de revisión/análisis según la model card ("reading, review, reasoning, and the report").
- Decodificación especulativa integrada mediante cabeza MTP (sin fichero draft adicional).
- Edición de comportamiento de rechazo reducida intencionadamente (ablación de dirección de rechazo).
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documentan capacidades de audio ni modo thinking explícito.
- Idiomas limitados a inglés y chino según la etiqueta `language`.

## Casos de uso

- Estudio de mecánica de rechazo en LLM: el modelo permite comparar el comportamiento del base Qwen4-35B-A3B frente a la versión ablacionada en conjuntos de sondas, aislando el efecto de una única dirección de rango 1 sobre 122 sitios residuales.
- Red-teaming controlado: sirve para evaluar cómo responde un modelo sin ajuste de seguridad ante prompts adversarios, en entornos locales aislados y con supervisión.
- Investigación en edición de pesos: la verificación bit a bit de tensores no objetivo lo convierte en un caso de referencia para validar pipelines de ablación direccional y su empaquetado en GGUF.
- Experimentación con decodificación especulativa: la cabeza MTP integrada en `blk.40` permite medir aceleración de inferencia en llama.cpp sin gestionar un modelo draft separado.
- Prototipado multimodal local en inglés y chino: tareas de descripción de imágenes y diálogo sobre imágenes en estaciones de trabajo con GPU consumer, usando las cuantizaciones Q5_K_M o Q6_K.
- Evaluación comparativa de cuantizaciones: los tres niveles publicados (Q8_0, Q6_K, Q5_K_M) permiten estudiar la degradación de calidad y el ahorro de memoria en un MoE multimodal con PLE y MTP.
- Docencia y demostraciones de alineación: ilustrar en un curso o taller cómo una edición de rango 1 modifica el comportamiento de rechazo sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección "Model Metrics" con un indicador "0 / 20" cuyo significado no se detalla en el extracto proporcionado, por lo que no se interpreta como resultado de benchmark.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de ~56B parámetros totales con ~3B activos en Q8_0 requiere del orden de 56-60 GB solo para pesos de texto, más el proyector de visión F16 y la cabeza MTP; Q6_K reduce a ~42-45 GB y Q5_K_M a ~36-40 GB. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: para Q8_0, A100 80 GB o H100; para Q6_K y Q5_K_M, GPU de 48 GB (A6000, L40S) o configuraciones multi-GPU.
- GPU consumer: probablemente no cabe en una RTX 4090 (24 GB) en ninguna de las cuantizaciones publicadas, dado el tamaño total de parámetros; requeriría offload a RAM del sistema con llama.cpp.
- Despliegue: llama.cpp (formato nativo), Ollama (conversión desde GGUF), y potencialmente otros runners compatibles con GGUF; no se documenta soporte de vLLM o TGI para esta distribución.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP integrado puede mejorar el throughput en llama.cpp, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2 (este) | ~56,4B | ~3B | no disponible | Apache-2.0 | GGUF | Ablación de rechazo, MTP integrado, visión |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B | ~3B | no disponible | Apache-2.0 | safetensors (BF16) | Modelo upstream con ajuste de seguridad |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo sin ajuste de seguridad: el comportamiento de rechazo se ha reducido intencionadamente; no debe desplegarse en producción orientada al público sin capas de moderación externas.
- Artefacto de investigación: el autor lo declara explícitamente para estudio, red-teaming y experimentación local controlada.
- Riesgo de alucinación: no se documenta mitigación específica; como todo LLM, puede generar contenido falso con aparente confianza.
- Idiomas limitados a inglés y chino; no se garantiza rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no especificada en la información disponible.
- La ablación se estimó con un conjunto de contraste en inglés, por lo que su efecto sobre prompts en chino puede diferir del observado en inglés.
- La cabeza MTP empaquetada corresponde a la instantánea upstream del 7 de diciembre de 2026; mezclarla con un base de otra fecha puede producir inconsistencias.
- El empaquetado en dos shards con la tabla PLE en el shard 2 y el MTP en `blk.40` exige un runner llama.cpp actualizado; versiones antiguas pueden no cargar el modelo correctamente.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de ajuste de seguridad traslada al desplegador toda la responsabilidad sobre el uso.
- El repositorio ocupa 133 GB y no registra descargas en el momento de la consulta, lo que limita la validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Jackrong/Qwen4-35B-A3B-Uncensored-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
