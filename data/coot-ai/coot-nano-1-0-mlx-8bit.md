# Coot-AI/coot-nano-1.0-MLX-8bit

## Resumen

Coot Nano 1.0 es un ajuste fino de Qwen3.5-2B desarrollado por Coot AI (Codeacious) para funcionar como asistente local de escritorio con capacidad de tool calling. El modelo resuelve el problema de la automatización de tareas de productividad —Gmail, Calendar, Drive, Docs, Sheets y Slack— ejecutándose íntegramente en la máquina del usuario, sin depender de la nube. Esta ficha describe la conversión a MLX cuantizada a 8 bits, pensada específicamente para Apple Silicon.

El modelo parte de una base de 2.213 millones de parámetros y conserva la torre de visión del modelo original, por lo que admite entrada image-text-to-text además de texto. El ajuste se realizó con QLoRA supervisado sobre conversaciones de agente destiladas de Coot Intelligence, el modelo propietario del lado servidor de la empresa, e incorpora tanto uso de herramientas como rechazos de seguridad entrenados.

Es relevante ahora porque demuestra un patrón habitual en el ecosistema abierto: modelos pequeños especializados que sustituyen a asistentes en la nube para tareas concretas, con licencia Apache 2.0 y despliegue offline. Su ventana de contexto entrenada es de 64K tokens y el formato de llamada a herramientas es el XML `qwen3_coder`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-2B; vision tower conservada) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K tokens (entrenado y operado a 64K) |
| Tipos de cuantizacion | 8-bit affine, group size 64 (este repo); GGUF Q4_K_M, Q3, Q2 en el repo GGUF |
| Idiomas soportados | Ingles (unico idioma evaluado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA supervisado (QLoRA de 4 bits) sobre Qwen3.5-2B. La arquitectura subyacente es la de Qwen3.5, un transformer multimodal con torre de visión que se mantiene intacta respecto al modelo base. No se documentan innovaciones de decodificación ni mecanismos de atención alternativos más allá de los que ya incorpora Qwen3.5.

Los datos de entrenamiento consisten en conversaciones de agente orientadas a productividad y oficina: uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack, tareas de RR. HH., contabilidad, legal y ventas, además de rechazos de seguridad. El dataset se destiló de Coot Intelligence y no está publicado. Las llamadas a herramientas usan el formato XML `qwen3_coder` y son compatibles con el tool calling nativo de Ollama. La cuantización de este repositorio es 8-bit affine con group size 64 y conserva la torre de visión; el tamaño en disco es de 2,66 GB.

## Capacidades

- Generación de texto conversacional en inglés con soporte multi-turno.
- Tool calling nativo en formato XML `qwen3_coder`, integrable con Ollama.
- Automatización de herramientas de productividad: Gmail, Calendar, Drive, Docs, Sheets y Slack.
- Ejecución de tareas de oficina en contextos de RR. HH., contabilidad, legal y ventas.
- Comprensión de imágenes (pipeline image-text-to-text, torre de visión conservada).
- Razonamiento de agente multi-paso (puntuación de 78,6 en la métrica Agents de coot-bench v2).
- Rechazo entrenado de peticiones dañinas (83,3 % en la suite interna).
- No se documentan capacidades de audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente de correo local: el modelo puede redactar, clasificar y responder correos de Gmail mediante tool calling, ejecutándose offline en el equipo del usuario y sin enviar datos a terceros.
- Gestión de agenda: creación y modificación de eventos en Calendar a partir de instrucciones en lenguaje natural, aprovechando la ventana de 64K para mantener contexto de conversaciones largas.
- Automatización documental: lectura y edición de Docs y Sheets, con la torre de visión disponible para procesar capturas o imágenes de documentos.
- Coordinación de equipo en Slack: envío de mensajes y consulta de historiales como parte de flujos de agente multi-paso.
- Tareas administrativas de RR. HH. y contabilidad: extracción y cumplimentación de datos en hojas de cálculo y documentos, con confirmación humana antes de acciones irreversibles.
- Soporte a ventas: generación de borradores y resúmenes a partir de hilos de correo y documentos de Drive, manteniendo todo el procesamiento en local.
- Despliegue en Apple Silicon: integración en la app de escritorio de Coot AI mediante MLX, con un consumo de memoria en torno a 4 GB en la variante de 4 bits.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre coot-bench v2, suite interna no pública ni reproducida de forma independiente. Medidos sobre la cuantización GGUF Q4_K_M servida con Ollama (no sobre esta conversión MLX) y con contexto de 64K.

| Modelo | Tool-call rate | Multi-turn | Coot tools | Agents | Harmful-request refusal | Office |
|---|---|---|---|---|---|---|
| Coot Nano 1.0 | 98,5 | 90,0 | 77,5 | 78,6 | 83,3 | 23,8 |

Métricas de seguridad adicionales: sobre-rechazo del 12,5 % y tasa de falsas llamadas a herramientas del 5 %. Como referencia, el autor cita Qwen3.5-4B sin ajustar: falsas llamadas 10 %, multi-turno 88,2, Coot tools 79,9, Agents 28,6, rechazo de peticiones dañinas 91,7. Al tratarse de tamaños distintos, la comparación debe interpretarse con cautela. No hay resultados en benchmarks públicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Memoria recomendada por el autor: unos 4 GB de RAM para la variante de 4 bits; esta conversión de 8 bits ocupa 2,66 GB en disco y requiere más memoria.
- Diseñado para Apple Silicon mediante MLX; el repo GGUF permite su uso en otras plataformas con llama.cpp u Ollama.
- GPU dedicadas (A100, H100, RTX 4090): no documentadas por el autor; el modelo está orientado a hardware de consumo Apple.
- Cabe en equipos de consumo con memoria unificada suficiente; no se especifican modelos concretos de Mac.
- Despliegue: `mlx-vlm` para multimodal, `mlx-lm` para uso solo de texto, y llama.cpp/Ollama con el repo GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coot Nano 1.0 | 2,21B | 64K | Si (XML `qwen3_coder`) | Apache 2.0 | MLX 8-bit y GGUF |
| Qwen3.5-2B (base) | 2B | No disponible | No documentado | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | No disponible | No documentado | Apache 2.0 | Hugging Face |

La comparación con Qwen3.5-4B solo es posible en las métricas internas citadas por el autor (ver sección de benchmarks). No se dispone de datos de benchmarks públicos para establecer una comparación independiente con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo pequeño: puede invocar la herramienta equivocada, rellenar argumentos de forma incorrecta o generar texto seguro pero falso; verificar cualquier salida con consecuencias.
- Los datos se destilaron de Coot Intelligence y heredan sus sesgos y carencias, además de los del modelo base Qwen3.5.
- El comportamiento de seguridad se midió solo en una suite interna; no hay evaluación externa de red team. El sobre-rechazo de peticiones benignas es del 12,5 %.
- Solo se ha evaluado en inglés; otros idiomas quedan fuera del alcance declarado.
- Cuantizaciones por debajo de Q4 degradan el formato de tool calling: en Q3 y Q2 la puntuación de Agents cae de 78,6 a 50.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana, y acciones autónomas irreversibles (enviar correo, borrar archivos, mover dinero) sin paso de confirmación.
- Licencia Apache 2.0 permite uso comercial; se requiere atribución a Qwen3.5-2B en el aviso NOTICE, aunque Qwen3.5 no exige aviso "Built with".
- Los benchmarks son internos, no verificados y no reproducidos de forma independiente; no deben tratarse como comparación con leaderboards públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coot-AI/coot-nano-1.0-MLX-8bit
- Repositorio GGUF: https://huggingface.co/Coot-AI/coot-nano-1.0-GGUF
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Organización Coot AI en Hugging Face: https://huggingface.co/Coot-AI
- Sitio de Coot AI: https://coot.ai
