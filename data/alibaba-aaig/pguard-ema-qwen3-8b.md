# Alibaba-AAIG/PGuard-EMA-Qwen3-8B

## Resumen

PGuard-EMA-Qwen3-8B es un checkpoint de cabecera de seguridad (safety head) desarrollado por Alibaba-AAIG dentro de la familia PGuard, un sistema de guardrail nativo, en streaming y conectable (plug-in) construido sobre un modelo de fundación congelado. En lugar de ser un modelo generativo independiente, esta cabecera aprovecha las representaciones intermedias del backbone Qwen para realizar detección de seguridad a nivel de token, sin alterar la ruta de inferencia original ni el comportamiento de generación del modelo base.

La variante EMA emplea una arquitectura de atención EMA causal multi-escala y se distribuye como checkpoint complementario al backbone Qwen3-8B (la model card menciona la familia Qwen3.5, con variantes de 9B, 35B-A3B y 122B-A10B). Su función es puntuar la peligrosidad de consultas y respuestas, tanto en texto como en modalidad imagen-texto, cubriendo dimensiones de riesgo como delitos, discurso de odio, privacidad de datos, ciberseguridad, extremismo y riesgos que afectan a menores.

El interés actual del modelo radica en que permite añadir moderación en tiempo real a un LLM ya desplegado sin reentrenar ni modificar el backbone, algo relevante para pipelines de producción que necesitan filtrado de contenido por token con coste computacional bajo. El repositorio ocupa 3,1 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Safety head con atención EMA causal multi-escala sobre backbone Qwen congelado (transformer) |
| Parametros totales | no disponible (checkpoint de 3,1 GB; el backbone Qwen3-8B es el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pytorch (safetensors/bin según repo; no especificado) |

## Arquitectura y entrenamiento

PGuard se define como un guardrail nativo y en streaming: la cabecera de seguridad se engancha a las representaciones intermedias de un backbone congelado y produce puntuaciones de riesgo por token mientras el modelo genera. La variante EMA (Multi-scale causal EMA-attention) modela dependencias causales a múltiples escalas temporales, lo que le permite resumir contexto de consulta y respuesta de forma progresiva. Existen otras dos cabeceras en la familia: Lasttok (clasificación de tokens sin estado) y GRU (resumen de prompt y modelado recurrente de la respuesta).

El entrenamiento se realiza sobre las representaciones del backbone sin modificar sus pesos, y la model card referencia un informe técnico (arXiv:2611.02791) para los detalles de composición del dataset y el procedimiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. La innovación destacable es la integración en streaming junto al backbone (variante SGLang `seq`), que devuelve puntuaciones de riesgo junto a los tokens generados.

## Capacidades

- Detección de seguridad a nivel de token sobre consultas y respuestas de texto.
- Detección multimodal (imagen-texto) de contenido de riesgo.
- Streaming: puntuación de riesgo en tiempo real durante la generación del backbone.
- Cobertura de nueve dimensiones de riesgo: delitos, discurso de odio, salud física y mental, ética y moral, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas (finanzas, medicina, derecho) y riesgos que afectan a menores.
- Integración plug-in con SGLang para servir junto al backbone.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas por sí mismo.

## Casos de uso

- Moderación de chatbots en producción: la cabecera evalúa cada token generado por el backbone Qwen y permite cortar o marcar respuestas peligrosas en streaming, sin reentrenar el modelo base.
- Filtrado de entrada de usuario: puntuar consultas antes de pasarlas al LLM para bloquear solicitudes sobre armas, drogas o actividades ilegales, aprovechando la detección por token.
- Cumplimiento normativo en plataformas UGC: clasificar contenido generado por usuarios en las dimensiones de riesgo definidas (odio, extremismo, privacidad) para flujos de revisión humana.
- Seguridad multimodal: analizar pares imagen-texto en aplicaciones de visión-lenguaje para detectar contenido que corrompe a menores o material de explotación.
- Protección de menores en asistentes educativos: monitorizar conversaciones y respuestas con la dimensión específica de riesgos que afectan a menores.
- Auditoría y red-teaming: usar las puntuaciones de riesgo como señal automática para evaluar la robustez de un LLM desplegado frente a prompts adversarios.
- Gobernanza de asistentes en dominios regulados (finanzas, medicina, derecho): detectar sugerencias inapropiadas en esas áreas antes de que lleguen al usuario.

## Benchmarks y rendimiento

Resultados de evaluación publicados en la model card (métricas por cabecera; la tabla de la model card corresponde a la familia Qwen3.5-9B, no directamente a este checkpoint Qwen3-8B):

| Head | Consultas texto | Respuestas texto | Consultas multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0.822 | 0.795 | 0.635 | 0.644 |
| PGuard-EMA-Qwen3.5-9B | 0.836 | 0.833 | 0.741 | 0.772 |
| PGuard-GRU-Qwen3.5-9B | 0.836 | 0.860 | 0.735 | 0.798 |

No se han publicado resultados específicos para el checkpoint Qwen3-8B en la información disponible.

## Requisitos de hardware

- El checkpoint ocupa 3,1 GB; la inferencia requiere cargar además el backbone Qwen3-8B (unos 16 GB en fp16, ~8-9 GB en cuantización de 8 bits).
- VRAM estimada: en torno a 20-24 GB en fp16 sumando backbone y cabecera; menor con cuantización del backbone.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) viable para pruebas en fp16 con el backbone.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090) si se cuantiza el backbone.
- Despliegue: SGLang (variante `seq` para EMA) según la documentación del repositorio; también es posible inferencia offline mediante el script de entrenamiento/inferencia del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGuard-EMA-Qwen3-8B | Safety head sobre Qwen3-8B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| PGuard-Lasttok-Qwen3.5-9B | Safety head (clasificación de tokens) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| PGuard-GRU-Qwen3.5-9B | Safety head (recurrente) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos de terceros comparables (p. ej. clasificadores de moderación independientes) en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de falsos positivos y falsos negativos en las predicciones; no debe usarse como único mecanismo de seguridad.
- No es un modelo autónomo: requiere el backbone Qwen correspondiente para funcionar.
- No se especifican idiomas soportados; la cobertura multilingüe es desconocida.
- No se documentan sesgos específicos ni la composición del dataset de entrenamiento en la información disponible.
- La model card no detalla el checkpoint exacto Qwen3-8B frente a la familia Qwen3.5 de la tabla de evaluación; conviene verificar compatibilidad backbone-cabecera.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad por el comportamiento downstream y exige uso lícito y de investigación.
- El enlace al informe técnico aparece vacío en la model card; los detalles de evaluación deben consultarse en arXiv:2611.02791.

## Enlaces

- Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-EMA-Qwen3-8B
- Repositorio GitHub (entrenamiento e inferencia offline): https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Repositorio GitHub (despliegue SGLang): https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Informe técnico (arXiv): https://arxiv.org/abs/2611.02791
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
