# hirundo-io/activationguard-glm-5.3-cyber

## Resumen

ActivationGuard GLM-5.3 Cyber es un modelo de guardrail publicado por hirundo-io que se construye como un ajuste fino (finetune) del modelo base zai-org/GLM-5.3. Su propósito declarado, según las etiquetas del repositorio, es la detección y mitigación de uso indebido en el ámbito de la ciberseguridad (cyber-misuse), actuando como una capa de seguridad que clasifica o filtra peticiones y respuestas relacionadas con actividades maliciosas. La familia "ActivationGuard" sugiere un enfoque basado en intervenciones sobre activaciones internas del modelo, aunque la model card no detalla el mecanismo exacto.

El modelo se distribuye bajo una licencia propia denominada hirundo-activationguard-guard-license, con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face. El repositorio tiene un tamaño de 0.0 GB, lo que indica que los pesos no están alojados en el momento de la consulta, y no registra descargas ni interacciones. Está etiquetado para despliegue con vLLM y SGLang.

La relevancia de esta ficha es limitada por la escasez de información publicada: no hay datos de arquitectura, parámetros, contexto, benchmarks ni idiomas. Se documenta lo que consta en los metadatos del repositorio, indicando explícitamente los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda del base zai-org/GLM-5.3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (acceso restringido) |
| Formato de pesos | no disponible (repo de 0.0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. Al ser un finetune de zai-org/GLM-5.3, hereda presumiblemente la arquitectura del modelo base, pero la model card no especifica si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros o la longitud de contexto.

Tampoco se detallan los datos de entrenamiento: no consta el volumen de tokens, la composición del dataset de seguridad, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. La etiqueta "activationguard" sugiere una metodología basada en activaciones, pero no hay documentación técnica publicada que la describa. No se han encontrado papers, blogs ni repositorios asociados en la información proporcionada.

## Capacidades

- Clasificación y filtrado de contenido relacionado con uso indebido en ciberseguridad (cyber-misuse), según la etiqueta del repositorio.
- Actuación como guardrail: presumiblemente evalúa peticiones o respuestas para detectar intenciones maliciosas, aunque el formato de salida no está documentado.
- Despliegue previsto en motores de inferencia de alto rendimiento (vLLM, SGLang), lo que sugiere uso en pipelines de producción con requisitos de latencia.
- Capacidades del modelo base GLM-5.3: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible.

## Casos de uso

- Moderación de asistentes de ciberseguridad: el modelo se situaría como capa previa o posterior a un LLM generativo para bloquear peticiones o respuestas que impliquen explotación de vulnerabilidades, generación de malware o reconocimiento ofensivo no autorizado.
- Filtrado en plataformas de bug bounty: evaluar si las consultas de los usuarios se ajustan a un marco de divulgación responsable y marcar las que soliciten armamento de exploits.
- Protección de APIs de modelos de código: interceptar prompts enviados a asistentes de programación que intenten obtener código de ataque, exfiltración o persistencia maliciosa.
- Cumplimiento normativo en SOC y entornos corporativos: registrar y clasificar intentos de uso indebido de herramientas de IA internas relacionadas con seguridad ofensiva.
- Evaluación de red teaming controlado: etiquetar tráfico generado durante ejercicios de simulación para separar pruebas autorizadas de abuso real.
- Investigación en seguridad de IA: servir como componente de referencia para estudiar la eficacia de guardrails basados en activaciones frente a ataques de jailbreak en dominios de ciberseguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el número de parámetros del modelo base y del finetune.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM y SGLang (según las etiquetas del repositorio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| hirundo-io/activationguard-glm-5.3-cyber | no disponible | no disponible | hirundo-activationguard-guard-license | Restringido (gated) | Guardrail de ciberseguridad sobre GLM-5.3 |
| zai-org/GLM-5.3 (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del finetune |
| Alternativas de guardrail de ciberseguridad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Información pública mínima: no hay model card técnica, paper ni documentación de entrenamiento, lo que impide validar su comportamiento real.
- Repositorio de 0.0 GB: los pesos no parecen estar alojados en el momento de la consulta, por lo que la descarga podría no ser posible.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en entornos automatizados o de investigación abierta.
- Licencia no estándar: la hirundo-activationguard-guard-license debe revisarse antes de cualquier uso comercial; no se conocen sus términos.
- Riesgo de falsos positivos y negativos: al ser un guardrail de dominio específico, puede bloquear consultas legítimas de investigación en seguridad o dejar pasar ataques ofuscados; no hay métricas publicadas que lo cuantifiquen.
- Sesgos e idiomas: no disponibles; se desconoce la cobertura multilingüe y el comportamiento fuera del inglés.
- Dependencia del modelo base: sus limitaciones de contexto, alucinación y sesgos se heredan en la medida en que el finetune no los corrija.
- Sin benchmarks: no es posible comparar su eficacia con otros guardrails de ciberseguridad.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-glm-5.3-cyber
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
