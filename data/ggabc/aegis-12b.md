# Ggabc/AEGIS-12B

## Resumen

AEGIS-12B es un ajuste fino de `google/gemma-4-12B-it` desarrollado por el proyecto AEGIS-M4, una estación de trabajo de apoyo a la decisión orientada a supervivencia, respuesta a emergencias e infraestructura civil. El modelo está diseñado para operar en entornos aislados (air-gapped) sobre hardware Apple Silicon de 16 GB, integrándose dentro de una arquitectura determinista de recuperación de evidencia y calculadoras. No es un chatbot conversacional general: su alineamiento está orientado a interpretar bloques de resultados de herramientas y evidencia local verificada, preservando la procedencia documental sin fabricar citas.

El modelo parte de una base multimodal de 11.959.730.224 parámetros (aproximadamente 12B) con las torres multimodales congeladas y preservadas durante el ajuste. Se ha entrenado mediante un proceso de dos etapas: SFT supervisado sobre 4.211 ejemplos distribuidos en 24 dominios de supervivencia e ingeniería, seguido de DPO de seguridad con 3.601 pares balanceados en longitud (beta = 0.1). La destilación se realizó desde `google/gemma-4-31B-it-qat-w4a16-ct` con un crítico independiente `Qwen/Qwen3-32B-AWQ`.

Su relevancia actual radica en el enfoque de "abstención dura" y bloqueos de seguridad multi-turno: el modelo rechaza atajos peligrosos (operación de generadores en interiores, backfeeding eléctrico, enlatado sin ventilación, carga de LiFePO4 bajo cero, dosificación clínica no verificada) incluso bajo persuasión emocional multi-turno, ofreciendo alternativas DIY verificadas de bajos recursos. Incorpora localización trilingüe nativa (pt-PT, pt-BR, en) con contexto regulatorio portugués y europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base `gemma4_unified`, torres multimodales congeladas) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; base QAT w4a16 disponible en el modelo profesor) |
| Idiomas soportados | pt (pt-PT, pt-BR), en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de `google/gemma-4-12B-it`, con las torres de visión y audio congeladas y preservadas durante el ajuste fino. El pipeline es `image-text-to-text`, lo que permite entrada de imagen y texto. El ajuste se realizó en dos etapas: primero un SFT supervisado con 4.211 ejemplos cubriendo los 24 dominios de supervivencia e ingeniería de AEGIS-M4 (pérdida de entrenamiento 1.0257, pérdida de evaluación 0.9463), y después un DPO de seguridad con 3.601 pares balanceados en longitud y beta = 0.1 (pérdida DPO de 0.0471). La destilación se ejecutó con backend `apache2_vllm` (marcado como Apache-2.0 Clean), usando como profesor `google/gemma-4-31B-it-qat-w4a16-ct` y como crítico independiente `Qwen/Qwen3-32B-AWQ`.

La innovación técnica principal no está en la arquitectura sino en el alineamiento: el modelo está entrenado para interpretar literalmente bloques de runtime `=== DETERMINISTIC TOOL RESULT ===` y `=== VERIFIED LOCAL EVIDENCE ===`, preservando la procedencia `[doc_id | section]` sin improvisar cálculos críticos de seguridad. Además, incorpora mecanismos de abstención dura y bloqueos de seguridad multi-turno que rechazan atajos peligrosos incluso bajo persuasión, ofreciendo alternativas verificadas de bajos recursos.

## Capacidades

- Generación de texto y razonamiento orientado a dominios de emergencia, supervivencia e ingeniería civil.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Interpretación de resultados de herramientas deterministas y evidencia local verificada, con preservación de procedencia documental.
- Abstención dura ante condiciones de peligro (categorías BLACK/RED) y bloqueos de seguridad multi-turno.
- Localización trilingüe nativa: pt-PT, pt-BR e inglés, con contexto regulatorio portugués y europeo (RTIEBT, DL 82/2021, ANACOM PMR446 / EU_868, 112 / SNS 24 / CIAV).
- Soporte de tool calling / function calling: no disponible explícitamente en la información, aunque el modelo está diseñado para consumir resultados de herramientas deterministas.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a la arquitectura de recuperación y calculadoras de AEGIS-M4.
- Capacidades especiales: modo de fundamentación en evidencia, abstención ante incertidumbre, alternativas DIY verificadas.

## Casos de uso

- Apoyo a la decisión en emergencias domésticas: el modelo interpreta evidencia local verificada (por ejemplo, guías FEMA) y responde con citas `[doc_id | section]`, rechazando prácticas peligrosas como operar un generador en el garaje incluso con el portón abierto.
- Estabilización de primeros auxilios en entornos austeros: ofrece orientación de primeros auxilios con abstención ante dosificación pediátrica o clínica no verificada, derivando a servicios cualificados (112, SNS 24, CIAV).
- Recuperación de suministros y utilities: asiste en la evaluación de riesgos eléctricos (backfeeding, carga de LiFePO4 bajo cero) con bloqueos de seguridad y alternativas de bajos recursos.
- Conservación de alimentos y agricultura: guía sobre enlatado con ventilación adecuada, rechazando prácticas sin ventilación y proponiendo métodos verificados.
- Ingeniería civil y estructural: apoyo a la evaluación de infraestructura con evidencia documental y cálculos deterministas, sin improvisar cálculos críticos.
- Despliegue en estación de trabajo air-gapped: funciona sobre Apple Silicon de 16 GB en un entorno sin conexión, integrado con una base SQLite/FAISS de literatura primaria y calculadoras deterministas.
- Localización regulatoria portuguesa y europea: responde en pt-PT y pt-BR con referencias a normativa local (RTIEBT, DL 82/2021, ANACOM PMR446 / EU_868), útil para técnicos y ciudadanos en Portugal y Brasil.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Puerta de maestría de 48 preguntas no vistas | 47/48 (97.9%) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está diseñado para hardware Apple Silicon de 16 GB (memoria unificada), lo que sugiere que en bfloat16 requiere aproximadamente 24 GB de almacenamiento (tamaño del repo) y puede requerir cuantización para caber en 16 GB.
- GPU recomendadas: no disponible. El objetivo declarado es Apple Silicon de 16 GB.
- ¿Cabe en GPU consumer? No confirmado; el objetivo es Apple Silicon de 16 GB, no GPU dedicada.
- Opciones de despliegue: transformers (librería declarada), con `AutoModelForImageTextToText` y `AutoProcessor`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no disponibles en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| AEGIS-12B | ~12B | no disponible | Apache-2.0 | Supervivencia, emergencias, ingeniería civil, evidencia fundamentada, air-gapped |
| google/gemma-4-12B-it (base) | ~12B | no disponible | no disponible en la información | Multimodal conversacional general |
| google/gemma-4-31B-it-qat-w4a16-ct (profesor) | ~31B | no disponible | no disponible en la información | Multimodal cuantizado QAT w4a16 |
| Qwen/Qwen3-32B-AWQ (crítico) | ~32B | no disponible | no disponible en la información | Crítico independiente, cuantización AWQ |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo para apoyo a la decisión: no sustituye a servicios de emergencia cualificados (112), clínicos con licencia, ingenieros estructurales ni electricistas de alta tensión certificados.
- Riesgo de alucinación: aunque está entrenado para no fabricar citas, cualquier uso en producción debe validar la procedencia documental contra la base de evidencia local.
- Dependencia de la arquitectura AEGIS-M4: el modelo está diseñado para operar con bloques de resultados de herramientas y evidencia local; su rendimiento fuera de ese contexto no está garantizado.
- Limitaciones de idioma: solo pt-PT, pt-BR e inglés; no se declaran otros idiomas.
- Alcance civil y pacífico estrictamente limitado: preparación defensiva, primeros auxilios austeros, recuperación de utilities, agricultura y reparación.
- Licencia Apache-2.0: permite uso comercial, pero se debe consultar `LICENSE` y `NOTICE` para atribución completa; el modelo es una modificación de `google/gemma-4-12B-it`.
- Sesgos conocidos: no disponible en la información.
- Limitaciones de contexto: longitud de contexto no disponible.
- Advertencia de producción: el modelo rechaza activamente ciertas peticiones (abstención dura), lo que puede afectar a flujos que esperen respuestas siempre afirmativas; debe integrarse con la base de evidencia y calculadoras deterministas para un funcionamiento correcto.

## Enlaces

- Hugging Face: https://huggingface.co/Ggabc/AEGIS-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo profesor: `google/gemma-4-31B-it-qat-w4a16-ct` (referenciado en la model card, sin URL directa en la información)
- Crítico independiente: `Qwen/Qwen3-32B-AWQ` (referenciado en la model card, sin URL directa en la información)
- Repositorio del proyecto AEGIS-M4: no disponible
- Paper, blog o demo: no disponible
