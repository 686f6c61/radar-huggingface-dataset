# bellerofonte/Lexy-2.0-Qwen4-35B-A3B-GGUF

## Resumen

Lexy 2.0 es un ajuste fino (fine-tuning) de Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de paramentos totales y aproximadamente 3.000 millones activos por token. Lo desarrolla el usuario de Hugging Face bellerofonte y se distribuye únicamente en formato GGUF con cuantización mixta UD-Q4_K_XL. Su objetivo es mejorar la calidad del italiano, el razonamiento jurídico y la comprensión documental sin perder la versatilidad del modelo base.

El modelo parte de requisitos prácticos del entorno legal, regulatorio y administrativo italiano. Prioriza la consistencia lingüística (gramática, sintaxis, registro profesional), el razonamiento lógico multi-paso, la distinción entre hechos establecidos e interpretaciones, y la comunicación concisa. Incorpora además soporte de tool calling y de sistemas de recuperación (RAG), lo que lo hace útil en flujos de análisis documental y atención profesional.

Es relevante ahora porque propone una alternativa de código abierto (licencia Apache 2.0) para tareas legales en italiano con un modelo MoE que puede ejecutarse localmente en cuantizaciones de 4 bits. El estado del proyecto es experimental: no se han publicado benchmarks ni validación independiente de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (56.376.690.560 pesos según metadatos del Hub) |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL mixta: F32, F16, BF16, Q8_0, Q6_K, Q5_K, Q4_K, IQ4_NL; proyección de salida en Q8_0 |
| Idiomas soportados | Italiano (principal) e inglés (secundario) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Detalle de la cuantización mixta por recuento de tensores (no de parámetros ni de almacenamiento): 335 tensores F32 (36,73 %), 1 F16 (0,11 %), 24 BF16 (2,63 %), 413 Q8_0 (45,29 %), 24 Q6_K (2,63 %), 65 Q5_K (7,13 %), 48 Q4_K (5,26 %) y 2 IQ4_NL (0,22 %), sobre un total de 912 tensores. El tensor `output.weight` (2048 × 248320, 508.559.360 pesos escalares) se conserva en Q8_0.

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture of Experts procedente de Qwen4-35B-A3B, con 35B parámetros totales y unos 3B activos por token. Se ajustó mediante fine-tuning supervisado con LoRA utilizando Unsloth. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO más allá del fine-tuning supervisado indicado.

El material de entrenamiento cubre italiano y comunicación profesional, razonamiento legal y contractual, inferencia lógica, comprensión de documentos, seguimiento de instrucciones, respuestas concisas e interacción con herramientas. La filosofía de entrenamiento declara cinco principios: entender la petición y su contexto, adquirir el conocimiento necesario, razonar de forma autónoma sobre la información relevante, verificar la corrección de las conclusiones y comunicar de forma clara, precisa y concisa.

La exportación a GGUF preserva el diseño de tensores mixtos original UD-Q4_K_XL, incluida la proyección Q8_0 de salida, destinada a reducir el error de cuantización en la proyección final a logits. La verificación estructural reportada confirma 912 tensores sin discrepancias de nombres, formas o tipos de cuantización. Dicha comprobación valida el layout de tensores, no la equivalencia numérica de los pesos ni la calidad del modelo. El motor de inferencia probado es Gufo.

## Capacidades

- Generación de texto en italiano natural y registro profesional, con reducción de cambios de idioma no deseados.
- Razonamiento jurídico y contractual: interpretación de disposiciones, condiciones acumulativas y alternativas, excepciones, exclusiones y referencias cruzadas.
- Razonamiento lógico multi-paso y deducción a partir de requisitos acumulativos.
- Comprensión e integración de evidencia entre varios documentos.
- Razonamiento basado en evidencia: distingue hechos establecidos, interpretaciones y ausencia de información frente a evidencia negativa.
- Tool calling y function calling para interacción con herramientas y sistemas de recuperación (RAG).
- Capacidades multilingües limitadas a italiano e inglés.
- Capacidades de propósito general heredadas del modelo base Qwen4-35B-A3B.

## Casos de uso

- Revisión de contratos en italiano: el modelo interpreta condiciones, excepciones y referencias cruzadas, y señala cláusulas ambiguas o requisitos acumulativos que deben verificarse contra fuentes autorizadas.
- Análisis de normativa y documentación administrativa: resume expedientes y distingue hechos documentados de interpretaciones, integrando evidencias de varios documentos.
- Búsqueda y respuesta aumentada (RAG) sobre corpus legales: se usa con tool calling para recuperar fragmentos y redactar respuestas citando la evidencia recuperada, útil en entornos donde no se desea depender de un servicio en la nube.
- Asistencia a profesionales con respuestas concisas: genera borradores de correos, dictámenes y resúmenes en registro formal italiano sin system prompts complejos.
- Procesamiento local de documentación sensible: su formato GGUF y su tamaño MoE permiten ejecutarlo en estaciones con GPU de consumo o en servidores propios, manteniendo los datos dentro de la organización.
- Automatización de comprobaciones lógicas: valida si una solicitud cumple requisitos simultáneos o alternativos definidos en un documento, útil en gestión de subvenciones y procedimientos.
- Generación de documentación técnica bilingüe italiano-inglés: redacta y traduce con terminología profesional manteniendo consistencia de registro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 36,4 GB, correspondiente a la cuantización mixta UD-Q4_K_XL.
- VRAM orientativa para inferencia: entre 24 y 32 GB según longitud de contexto y overhead del motor, dado que la mayor parte de tensores están en Q8_0 y Q4_K.
- GPU de gama profesional recomendadas: A100 40 GB, H100 80 GB o L40S para contextos largos y alto throughput.
- GPU de consumo: una RTX 4090 (24 GB) puede ser ajustada pero insuficiente para contextos largos; el modelo completo no cabe en tarjetas de 16 GB sin reducir la cuantización (no se distribuyen otras cuantizaciones en esta información).
- Despliegue: motor probado Gufo; al ser GGUF, también son candidatos llama.cpp y Ollama. No hay datos sobre compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lexy 2.0 (Qwen4-35B-A3B GGUF) | 35B totales, ~3B activos | no disponible | Italiano y razonamiento legal | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Propósito general | no disponible en la información | Hugging Face |
| Alternativas legales en italiano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos comparativos de rendimiento ni modelos de referencia adicionales.

## Limitaciones y advertencias

- El modelo es experimental y carece de benchmarks publicados y validación independiente de calidad.
- La verificación estructural reportada no implica equivalencia numérica de pesos ni garantía de rendimiento.
- No es una base de datos legal estática: para análisis jurídicos fiables deben consultarse fuentes autoritativas y actualizadas.
- Riesgo de alucinación en interpretaciones legales; el propio entrenamiento busca separar hechos de interpretaciones, pero no elimina el riesgo.
- Idiomas limitados a italiano e inglés; el rendimiento en otras lenguas no está soportado.
- No se especifica la longitud de contexto soportada, lo que complica dimensionar documentos largos.
- El inventario de tensores por capa no se ha publicado, por lo que no se conoce la precisión efectiva por bloque.
- La licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones heredadas del modelo base Qwen4-35B-A3B.
- La mayor parte de los tensores está en Q8_0, lo que aumenta el tamaño de despliegue frente a cuantizaciones 4-bit homogéneas.

## Enlaces

- Hugging Face: https://huggingface.co/bellerofonte/Lexy-2.0-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
