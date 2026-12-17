# elrashid/gate-gemma-2-2b-it-l13

## Resumen

Gate-gemma-2-2b-it-l13 es un modelo derivado de google/gemma-2-2b-it, publicado por el usuario elrashid, orientado a tareas de seguridad en IA (ai-safety) y guardrails. Se presenta como un clasificador de prompts con capacidad de interpretabilidad basada en autoencoders dispersos (sparse-autoencoder), lo que sugiere que su función principal no es la generación de texto abierta, sino la detección y filtrado de entradas potencialmente peligrosas o no conformes en pipelines de despliegue de modelos.

El modelo se distribuye bajo un acuerdo de acceso para uso en investigación (research-use-access-agreement) y requiere aceptar condiciones en Hugging Face para su descarga (acceso restringido). El repositorio tiene un tamaño de 0,0 GB, lo que indica que los pesos no están publicados en el propio repositorio o que el contenido es mínimo. No hay información pública sobre el pipeline, los idiomas soportados ni resultados de benchmarks.

Su relevancia radica en la creciente demanda de mecanismos de guardrail ligeros y auditables que puedan integrarse junto a modelos generativos, aprovechando la capa 13 (l13) de Gemma 2 2B como punto de extracción de representaciones para clasificación de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Gemma 2 (transformer decoder-only) con capa de clasificación sobre la capa 13; probablemente autoencoder disperso para interpretabilidad |
| Parametros totales | No disponible (el modelo base Gemma 2 2B tiene ~2,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base soporta hasta 8192 tokens) |
| Tipos de cuantizacion | No disponible (etiqueta "quantization" presente, sin detalle) |
| Idiomas soportados | No disponibles |
| Licencia | research-use-access-agreement (acceso restringido, requiere aceptación) |
| Formato de pesos | No disponible (tamaño de repo 0,0 GB) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se construye sobre google/gemma-2-2b-it mediante fine-tuning, y que incorpora componentes de autoencoder disperso (sparse-autoencoder) orientados a interpretabilidad. El sufijo "l13" sugiere que la extracción de características se realiza en la capa 13 del transformer base, un punto intermedio habitual para obtener representaciones semánticas ricas sin la especialización excesiva de las capas finales.

El objetivo declarado en las etiquetas es la clasificación de prompts (prompt-classification) dentro de un marco de guardrails de seguridad. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco hay información sobre el proceso de cuantización, pese a la etiqueta correspondiente.

## Capacidades

- Clasificación de prompts para detección de entradas no seguras o no conformes (guardrail).
- Interpretabilidad de representaciones internas mediante autoencoders dispersos, lo que permite auditar qué características activan la clasificación.
- Integración como filtro previo o posterior a un modelo generativo en pipelines de seguridad.
- Capacidad de generación de texto: no confirmada; el modelo está orientado a clasificación, aunque hereda la base Gemma 2 2B-it.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo "thinking" o visión/audio: no disponible.

## Casos de uso

- Filtrado de prompts en producción: usar el modelo como primera capa de un pipeline que evalúe cada entrada del usuario antes de pasarla a un LLM generativo, bloqueando solicitudes que activen las características de riesgo detectadas por el autoencoder disperso.
- Auditoría de seguridad de sistemas de IA: aprovechar la interpretabilidad del autoencoder para inspeccionar qué direcciones latentes se activan en prompts clasificados como peligrosos, facilitando informes de cumplimiento.
- Moderación de contenido en plataformas: clasificar entradas de usuarios en tiempo real dado el reducido tamaño del modelo base (2B), lo que permite despliegue en hardware modesto.
- Investigación en interpretabilidad: utilizar la capa 13 y el autoencoder disperso como banco de pruebas para estudiar cómo se representan conceptos de seguridad en modelos Gemma 2.
- Guardrail en entornos de acceso restringido: al requerir aceptación de condiciones, encaja en despliegues de investigación o evaluación controlada donde se exige trazabilidad del uso.
- Detección de jailbreaks y prompt injection: clasificar intentos de manipulación antes de que alcancen al modelo principal, reduciendo la superficie de ataque en aplicaciones con tool calling.
- Evaluación comparativa de guardrails: servir como referencia ligera frente a clasificadores más grandes en estudios de coste/eficacia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo base Gemma 2 2B requiere aproximadamente 5-6 GB en fp16 y ~2-3 GB en cuantización de 4 bits. Al ser un derivado con cabezal de clasificación, el requisito sería similar o inferior.
- GPU recomendadas: no especificadas; por tamaño del base, cabría en RTX 3060 12 GB, RTX 4090, A100 o H100.
- Cabe en GPU consumer: probablemente sí (gama RTX 3060/4060 en adelante), aunque no hay confirmación oficial.
- Opciones de despliegue: no disponibles; al no publicarse pesos en el repo (0,0 GB), no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gate-gemma-2-2b-it-l13 | No disponible (base ~2,6B) | No disponible (base 8192) | Guardrail + interpretabilidad (SAE) | research-use-access-agreement | Restringida (gated) |
| google/gemma-2-2b-it | ~2,6B | 8192 | LLM generativo instruct | Gemma Terms of Use | Pública |
| Llama Guard 3 (8B) | ~8B | 128k | Clasificador de seguridad | Llama 3 Community License | Pública |
| ShieldGemma (2B/9B/27B) | 2B-27B | 8192 | Clasificador de seguridad | Gemma Terms of Use | Pública |

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable libremente.
- Licencia de solo investigación (research-use-access-agreement): el uso comercial no está permitido sin autorización explícita.
- Repositorio con 0,0 GB: los pesos pueden no estar disponibles públicamente, lo que impide verificación independiente.
- Sin información sobre sesgos, tasas de falsos positivos/negativos ni evaluación de robustez frente a jailbreaks.
- Riesgo de alucinación en clasificación: sin benchmarks publicados no se puede estimar la fiabilidad.
- Idiomas soportados no declarados: no se garantiza cobertura multilingüe más allá del modelo base.
- Al derivar de Gemma 2 2B-it, hereda las limitaciones y sesgos del modelo base, no documentadas aquí.
- No se especifica el formato de pesos ni el proceso de cuantización, lo que dificulta la reproducibilidad.
- El pipeline no está declarado, por lo que la interfaz de uso (text-classification u otra) no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/gate-gemma-2-2b-it-l13
- DOI: 10.57967/hf/9433
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
