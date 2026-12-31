# elhenro/Agent-Venus-35BA3B-Heretic-MLX

## Resumen

Agent-Venus-35BA3B-Heretic-MLX es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el usuario elhenro y distribuido en Hugging Face. Se trata de una variante afinada y "abliterated" (con las capas de rechazo eliminadas) del modelo base Qwen, empaquetada en formato MLX y cuantizada a 4 bits, lo que lo orienta al despliegue en hardware de Apple (chips de la serie M). El identificador sugiere una configuración de aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token, aunque el recuento de parámetros no está verificado.

El modelo destaca por combinar dos características poco habituales: por un lado, la eliminación del comportamiento de rechazo (uncensored/abliterated), que busca reducir las negativas del modelo ante peticiones legítimas; por otro, su orientación a casos de uso de tipo agente ("Agent-Venus"). Su relevancia radica en ofrecer una alternativa local y sin censura para flujos agénticos en equipos Apple, aunque con acceso restringido y datos técnicos escasos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), etiqueta `qwen4_moe` |
| Parametros totales | ~35B (según el identificador; no verificado) |
| Parametros activos | ~3B (según el identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit |
| Idiomas soportados | no disponible |
| Licencia | mitnc-1.1 (license:other) |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts basada en la familia Qwen (etiqueta `qwen4_moe`), con un total estimado de 35B parámetros y aproximadamente 3B activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. La cuantización a 4 bits en formato MLX reduce el peso del repositorio a 35,2 GB, orientado a ejecución en Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La etiqueta "abliterated" indica que se ha realizado una modificación post-entrenamiento para eliminar las capas o direcciones de activación responsables del rechazo de peticiones, técnica habitual en modelos "uncensored". La etiqueta "Heretic" sugiere una variante específica de ese proceso de abliteración, pero no se detalla el método exacto. Tampoco hay datos sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en modo conversacional y de agente.
- Razonamiento multi-paso orientado a tareas agénticas (según el nombre "Agent-Venus").
- Comportamiento sin censura (abliterated/uncensored): menor tasa de rechazo ante peticiones.
- Soporte de cuantización 4-bit para inferencia local en Apple Silicon.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible (no confirmado).
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Asistentes locales en Mac: el modelo, al estar en formato MLX y cuantizado a 4 bits, puede ejecutarse en equipos Apple Silicon mediante la librería MLX, ofreciendo un asistente privado sin dependencia de la nube.
- Flujos agénticos automatizados: su orientación "Agent" lo hace adecuado para pipelines de agentes que requieren múltiples pasos de razonamiento y ejecución de tareas encadenadas en local.
- Generación de contenido sin restricciones editoriales: la variante abliterated reduce los rechazos en tareas creativas o de investigación donde los modelos alineados suelen negarse.
- Prototipado de investigación sobre alineación: permite estudiar el efecto de la abliteración comparando respuestas frente a la versión base de Qwen.
- Procesamiento de documentos privados: al ejecutarse localmente, es apto para resumir o analizar información sensible sin enviarla a servicios externos.
- Evaluación de MoE en hardware consumer: sirve como banco de pruebas para medir el rendimiento de un MoE 35B/3B activos cuantizado a 4 bits en chips M-series.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 35,2 GB en 4 bits; se recomienda al menos 36-40 GB de memoria unificada para cargar los pesos, más margen para el contexto.
- GPU recomendadas: chips Apple Silicon con memoria unificada amplia (M2/M3/M4 Max o Ultra con 48 GB o más). No está pensado para GPUs NVIDIA por su formato MLX.
- Cabe en GPU consumer: sí, en configuraciones Apple con suficiente memoria unificada; no en GPUs consumer NVIDIA estándar sin conversión de formato.
- Opciones de despliegue: librería MLX (mlx-lm) en macOS; requiere conversión si se desea usar con llama.cpp, vLLM u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agent-Venus-35BA3B-Heretic-MLX | ~35B totales / ~3B activos (no verificado) | no disponible | mitnc-1.1 | Gated en HF |
| Qwen MoE base (familia referenciada) | ~30-35B totales / ~3B activos | no disponible | según versión | Pública |
| Modelos abliterated de la comunidad | variable | variable | variable | Pública |

La comparación detallada con alternativas concretas no está disponible en la información proporcionada; el modelo base exacto (versión de Qwen) no se especifica.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- La abliteración puede degradar la calidad general y aumentar la probabilidad de respuestas inapropiadas o inseguras; no se recomienda su uso en producción sin filtros adicionales.
- Riesgo de alucinación estándar en modelos de lenguaje; no hay datos de evaluación que lo cuantifiquen.
- Licencia mitnc-1.1 (license:other): deben revisarse las condiciones de uso comercial antes de desplegarlo.
- Formato MLX: no es directamente compatible con ecosistemas NVIDIA (vLLM, TGI) sin conversión.
- El recuento de parámetros no está verificado y la longitud de contexto no se especifica.
- Idiomas soportados no confirmados; el rendimiento multilingüe es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/elhenro/Agent-Venus-35BA3B-Heretic-MLX
