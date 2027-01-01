# hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit

## Resumen

GLM-4.7-Flash-Uncensored-MLX-4bit es una versión cuantizada a 4 bits y con ajuste de "abolición" (abliterated/uncensored) del modelo zai-org/GLM-4.7-Flash, publicada por el usuario hletrd en Hugging Face. Se distribuye en formato MLX, pensado para ejecutarse en hardware de Apple (chips de la serie M), y emplea la arquitectura glm4_moe_lite, una variante de mezcla de expertos de la familia GLM-4.

El modelo resuelve el problema de desplegar un LLM conversacional de gran tamaño en equipos locales con memoria unificada, reduciendo el peso de los pesos mediante cuantización de 4 bits y eliminando los mecanismos de rechazo o moderación del modelo base para casos de uso que requieren respuestas sin filtros adicionales. Es relevante para desarrolladores que trabajan con el ecosistema MLX (Apple Silicon) y necesitan inferencia local sin depender de la nube.

El repositorio ocupa 18,4 GB y tiene acceso restringido: requiere aceptar las condiciones en Hugging Face antes de descargar. La licencia declarada es MIT. El número de descargas (317) y likes (0) indica una adopción incipiente en el momento del análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (MoE de la familia GLM-4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible (la ficha del repo no los detalla) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura glm4_moe_lite del modelo base zai-org/GLM-4.7-Flash. Se trata de una arquitectura de mezcla de expertos (MoE) de la familia GLM-4, según las etiquetas del repositorio (glm4, glm4-moe). El modelo ha sido transformado mediante cuantización a 4 bits en el formato MLX y sometido a una técnica de abliteration/uncensoring que modifica los pesos para reducir la probabilidad de respuestas de rechazo.

No hay información detallada en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Tampoco se describe el procedimiento concreto de cuantización ni el método de abliteration aplicado. El paper referenciado en las etiquetas (arXiv:2508.06471) corresponde presumiblemente al modelo base GLM-4.7-Flash, pero su contenido no se detalla aquí.

## Capacidades

- Generación de texto conversacional multi-turno, en línea con la tarea declarada de text-generation y conversational.
- Capacidades de razonamiento y generación de código heredadas del modelo base GLM-4.7-Flash (no se detalla el alcance exacto en el repo).
- Efecto "uncensored": el ajuste de abliteration reduce los rechazos ante consultas consideradas sensibles, lo que amplía el rango de respuestas posibles.
- No se documentan de forma explícita capacidades de tool calling, agentes, vision ni audio en la información disponible.
- Multilingüismo: no confirmado; la ficha no lista idiomas.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización de 4 bits permiten ejecutar el modelo en Mac con chips M mediante el framework MLX, sin GPU dedicada.
- Asistentes conversacionales sin filtros adicionales: para proyectos que requieren respuestas sin moderación sobreañadida, aunque con las advertencias legales correspondientes.
- Desarrollo y prototipado offline: entornos sin acceso a la nube que necesitan un LLM conversacional de la familia GLM-4 en local.
- Investigación en seguridad de LLMs: analizar el efecto de la abliteration comparando este modelo con el base GLM-4.7-Flash.
- Evaluación de cuantización a 4 bits: estudiar la degradación de calidad respecto a versiones de mayor precisión en tareas de razonamiento y código.
- Integración en pipelines MLX: aplicaciones desarrolladas con la librería MLX de Apple que consumen safetensors nativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 18,4 GB; el peso en memoria de los pesos cuantizados será aproximadamente de ese orden, aunque no se confirma el dato exacto (el recuento de parámetros no está verificado).
- El formato MLX requiere hardware Apple Silicon (chips M1/M2/M3/M4) con memoria unificada suficiente; no está pensado para CUDA ni procesos GGUF estándar.
- No cabe en GPUs consumer convencionales vía MLX; para Apple Silicon se necesita un equipo con memoria unificada elevada (estimar según los 18,4 GB del repo).
- Opciones de despliegue: framework MLX de Apple; no se documentan otros formatos (GGUF, vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit | glm4_moe_lite (MoE) | 4-bit | MIT | safetensors MLX | Gated en Hugging Face |
| zai-org/GLM-4.7-Flash (base) | glm4_moe_lite (MoE) | no cuantizado (base) | no disponible en la info | no disponible en la info | público |
| Alternativas 4-bit MLX de otras familias | no disponible | 4-bit | variable | safetensors MLX | no disponible |

La comparativa directa con otros modelos cuantizados no puede detallarse porque no se dispone de sus fichas en esta información.

## Limitaciones y advertencias

- El ajuste "uncensored/abliterated" elimina moderaciones del modelo base; el usuario asume la responsabilidad legal y ética de las salidas generadas.
- Riesgo de alucinación presente, como en todo LLM, y potencialmente acentuado por la cuantización a 4 bits.
- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar.
- Solo compatible con MLX: no es directamente utilizable en entornos CUDA, TensorRT-LLM, vLLM o llama.cpp sin conversión.
- No se especifican idiomas soportados; el rendimiento en castellano no está verificado.
- No hay datos de benchmarks que permitan cuantificar la pérdida de calidad frente al modelo base.
- La licencia MIT del modelo derivado no exime de cumplir las condiciones del modelo base zai-org/GLM-4.7-Flash, que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Paper de referencia (etiqueta): https://arxiv.org/abs/2508.06471
