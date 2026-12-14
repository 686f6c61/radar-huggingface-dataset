# KurniaKadir/hrmy

## Resumen

hrmy es un ajuste fino (fine-tuning) del modelo Kimi-K2-Instruct de Moonshot AI, publicado por el usuario KurniaKadir en Hugging Face. Está especializado en derecho laboral y recursos humanos de Malasia: cubre normativa de empleo, directrices del fondo de previsión (KWSP/EPF), prestaciones de la seguridad social (SOCSO) y jurisprudencia del tribunal industrial. El modelo se distribuye con licencia Apache 2.0, aunque el acceso está restringido y requiere aceptar condiciones en la plataforma.

El modelo hereda la arquitectura del modelo base (Kimi-K2-Instruct), un transformer de tipo Mixture of Experts (MoE) de gran escala, y se ha ajustado sobre conjuntos de datos específicos del dominio laboral malasio. Los idiomas declarados son inglés y malasio (ms). Es relevante para equipos que necesitan automatizar consultas de cumplimiento normativo, cálculo de nóminas y detección de disparidades salariales en el contexto regulatorio de Malasia.

La información pública disponible es limitada: no se detallan el número exacto de parámetros, la longitud de contexto ni los volúmenes de entrenamiento. Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Kimi-K2-Instruct) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ms |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato de la libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Kimi-K2-Instruct, un transformer de tipo Mixture of Experts (MoE) desarrollado por Moonshot AI. El ajuste fino se ha realizado sobre datasets específicos del dominio: malaysian-employment-laws-2026, kwsp-epf-guidelines-2026, socso-benefits-2026, industrial-court-cases y wage-disparity-benchmarks. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO durante el ajuste.

La innovación principal es la especialización vertical en normativa laboral malasia, incluyendo guías de prestaciones y jurisprudencia. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto especializada en consultas de cumplimiento normativo laboral (HR compliance QA).
- Respuesta a preguntas sobre legislación de empleo de Malasia, incluyendo KWSP/EPF y SOCSO.
- Detección de disparidades salariales (wage disparity detection) según los benchmarks declarados.
- Comprensión multilingüe en inglés y malasio.
- Procesamiento de casos del tribunal industrial (industrial court cases).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Consultas de cumplimiento normativo: el modelo responde preguntas sobre obligaciones legales de empleadores en Malasia, apoyándose en los datasets de leyes de empleo y jurisprudencia del tribunal industrial.
- Cálculo y revisión de nóminas: puede asistir en la interpretación de directrices de KWSP/EPF y SOCSO para verificar contribuciones y prestaciones.
- Detección de disparidades salariales: útil para auditorías internas de equidad retributiva, usando su capacidad declarada de detección de brechas salariales.
- Atención al departamento de RRHH: responde consultas de empleados y gestores sobre derechos, permisos y beneficios conforme a la normativa malasia.
- Análisis de casos del tribunal industrial: ayuda a redactar resúmenes y a identificar precedentes relevantes en disputas laborales.
- Soporte bilingüe inglés-malasio: permite atender documentación y comunicaciones en ambos idiomas dentro de organizaciones con plantilla mixta.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Tarea | Métrica | Valor |
|---|---|---|---|
| MYHR-QA-2026 | HR Compliance QA | Legal Provision Accuracy | 0,95 |
| MYHR-QA-2026 | HR Compliance QA | Wage Disparity Detection (fairness) | 0,90 |
| MYHR-QA-2026 | HR Compliance QA | Multilingual Understanding (F1) | 0,92 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño del modelo base, no especificado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card incluye la etiqueta "ollama" y "endpoints_compatible", lo que sugiere compatibilidad con Ollama y endpoints de Hugging Face; también es compatible con la librería transformers. No se detallan opciones como vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables especializados en derecho laboral malasio en la información proporcionada. El modelo base Kimi-K2-Instruct podría servir como referencia de rendimiento general, pero no se han facilitado datos comparativos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hrmy | no disponible | no disponible | apache-2.0 | gated en HF |
| Kimi-K2-Instruct (base) | no disponible | no disponible | no disponible | HF |
| Alternativas especializadas en RRHH | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false).
- Riesgo de alucinación en materia legal: las respuestas sobre normativa no deben sustituir el asesoramiento jurídico profesional.
- Sesgos conocidos: no documentados en la información disponible, pero el ajuste sobre un corpus específico de Malasia puede limitar su generalización a otras jurisdicciones.
- Limitaciones de idioma: solo se declaran inglés y malasio; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al modelo está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- La falta de datos sobre parámetros, contexto y entrenamiento dificulta evaluar su idoneidad en producción a gran escala.
- El modelo hereda las limitaciones del modelo base Kimi-K2-Instruct, no detalladas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KurniaKadir/hrmy
- Modelo base: https://huggingface.co/moonshotai/Kimi-K2-Instruct
