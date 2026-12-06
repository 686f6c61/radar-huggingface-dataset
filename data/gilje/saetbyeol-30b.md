# gilje/Saetbyeol-30B

## Resumen

Saetbyeol-30B (샛별-30B) es un modelo de lenguaje de solo texto de 29,95 mil millones de parámetros, desarrollado por el usuario gilje y publicado en Hugging Face bajo licencia Apache-2.0. Está construido sobre la arquitectura Gemma 4 de Google, tomando como referencia `google/gemma-4-31B-it` y los modelos derivados `JGOS-Model/JGOS-31B-Citizen` y `FINAL-Bench/JGOS-31B-Citizen-R`. Su objetivo declarado es el ajuste para comprensión, razonamiento y seguimiento de instrucciones en coreano, complementado con capacidades en inglés.

El modelo se distribuye en precisión BF16 con 60 capas y un `intermediate_size` de 20736, y declara una ventana de contexto de 256K tokens, lo que lo sitúa en la gama de modelos de contexto largo orientados a tareas de recuperación y razonamiento sobre documentos extensos. La plantilla de chat por defecto desactiva el modo de razonamiento (`enable_thinking=false`), lo que sugiere la presencia de un modo de pensamiento opcional heredado de la familia Gemma.

Su relevancia actual radica en ser una de las pocas variantes afinadas específicamente para coreano sobre la arquitectura Gemma 4 de 31B, un nicho con oferta limitada en modelos abiertos de ese tamaño. No obstante, se trata de un modelo recién publicado (diciembre de 2026) sin descargas ni validación externa registrada en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (transformer decoder-only, solo texto, 60 capas, intermediate_size=20736) |
| Parametros totales | 29.954.167.040 (29,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BF16 nativo; version FP8 publicada aparte (gilje/Saetbyeol-30B-FP8); no se detallan otras cuantizaciones |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato estandar de transformers; no se especifica explicitamente en la model card) |

## Arquitectura y entrenamiento

El modelo emplea la clase `Gemma4ForCausalLM`, un transformer decoder-only de 60 capas con `intermediate_size=20736` y un total de 29.954.167.040 parámetros en BF16. Se trata de un modelo de solo texto (sin torre de visión ni audio) construido sobre la arquitectura Gemma 4 de Google, concretamente sobre la variante instruct `google/gemma-4-31B-it`, con ajuste posterior a partir de los checkpoints `JGOS-Model/JGOS-31B-Citizen` y `FINAL-Bench/JGOS-31B-Citizen-R`.

La model card no aporta información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado más allá del linaje de modelos base indicado. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal u otras). La única indicación sobre el comportamiento de inferencia es que la plantilla de chat por defecto fija `enable_thinking=false`, lo que implica la existencia de un modo de razonamiento opcional que el autor no describe en detalle.

## Capacidades

- Generación de texto en coreano e inglés, con énfasis declarado en comprensión, razonamiento y seguimiento de instrucciones en coreano.
- Razonamiento multi-paso mediante un modo de pensamiento opcional (la plantilla por defecto lo desactiva con `enable_thinking=false`).
- Conversación multi-turno a través de la plantilla de chat de transformers.
- Manejo de contexto largo: ventana declarada de 256K tokens, adecuada para documentos extensos y recuperación de información.
- Generación determinista disponible (`do_sample=False` en el ejemplo de la model card).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente autónomo: no documentadas en la información disponible.
- Visión, audio o multimodalidad: no disponibles (modelo de solo texto).
- Capacidades de código y matemáticas: no documentadas explícitamente en la información disponible.

## Casos de uso

- Procesamiento de documentos legales o administrativos en coreano: la ventana de 256K tokens permite cargar contratos, expedientes o normativa extensa en una sola pasada y formular preguntas sobre su contenido sin fragmentación.
- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con historial largo gracias al contexto extendido, manteniendo coherencia en consultas de soporte técnico o comercial.
- Resumen y extracción de información de informes extensos: útil para condensar documentación corporativa o académica en coreano preservando detalles distribuidos a lo largo de decenas de miles de tokens.
- Asistente de investigación bilingüe coreano-inglés: traducción asistida y reformulación de contenido técnico entre ambos idiomas, con el matiz de que el ajuste está orientado al coreano.
- Generación de contenido editorial en coreano: redacción de borradores, corrección de estilo y adaptación de tono en publicaciones o materiales de marketing.
- Razonamiento sobre bases de conocimiento internas: combinado con un sistema de recuperación (RAG), el contexto largo permite inyectar múltiples fragmentos recuperados y razonar sobre ellos en una sola llamada.
- Despliegue en infraestructura propia con vLLM: el ejemplo oficial de servicio (`vllm serve ... --dtype bfloat16 --max-model-len 8192`) facilita la integración en entornos de producción con control total sobre los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,95B × 2 bytes), más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para contexto moderado.
- VRAM estimada en FP8: aproximadamente 30 GB para pesos, disponible a través de la versión `gilje/Saetbyeol-30B-FP8`.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 con contexto largo; A100 40GB o L40S 48GB en FP8 con contexto reducido.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) en BF16 ni en FP8 sin cuantización adicional; requeriría cuantizaciones de 4 bits no publicadas por el autor para intentar encajar en 24 GB, con degradación de calidad no evaluada.
- Opciones de despliegue: vLLM (documentado oficialmente con `--dtype bfloat16 --max-model-len 8192`) y transformers con `device_map="auto"`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saetbyeol-30B | 29,95B | 256K | ko, en | Apache-2.0 | Hugging Face (gilje/Saetbyeol-30B) |
| google/gemma-4-31B-it | ~31B (no confirmado) | no disponible | multilingüe (no detallado) | términos de Gemma (no confirmado) | Hugging Face (modelo base) |
| JGOS-31B-Citizen-R | ~31B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto declarado, licencia y disponibilidad. No se han identificado alternativas externas de la misma categoría (modelos abiertos de ~30B afinados para coreano) en la información disponible.

## Limitaciones y advertencias

- Modelo sin validación externa: cero descargas y cero likes en el momento de la ficha, sin evaluaciones independientes publicadas.
- Idiomas limitados a coreano e inglés; el rendimiento en otros idiomas, incluido el español, no está documentado y probablemente sea deficiente.
- La model card no documenta el dataset de entrenamiento ni el proceso de alineación, lo que impide evaluar sesgos conocidos o contaminación de datos.
- Riesgo de alucinación no cuantificado: al no haber benchmarks publicados, no es posible estimar la tasa de errores factuales.
- El modo de razonamiento está desactivado por defecto (`enable_thinking=false`); su comportamiento al activarlo no está descrito ni evaluado.
- Aunque la licencia es Apache-2.0, el modelo deriva de `google/gemma-4-31B-it`, cuyos términos de uso podrían imponer condiciones adicionales sobre los modelos derivados; conviene verificar la compatibilidad antes de un uso comercial.
- El contexto declarado de 256K no está respaldado por pruebas de recuperación publicadas; el ejemplo oficial de vLLM limita `--max-model-len` a 8192, lo que sugiere que el autor no ha validado el contexto completo en producción.
- No se documenta soporte para tool calling ni para flujos de agente, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gilje/Saetbyeol-30B
- Versión FP8: https://huggingface.co/gilje/Saetbyeol-30B-FP8
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo base intermedio: https://huggingface.co/JGOS-Model/JGOS-31B-Citizen
- Modelo base intermedio: https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
