# hletrd/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd. Se trata de un fine-tune de tipo "abliterated" en el que se ha eliminado la dirección de rechazo (refusal direction) directamente de los pesos, de modo que el modelo no aplica las negativas aprendidas durante el alineamiento del modelo base. La conversión está pensada exclusivamente para `mlx-lm` sobre hardware Apple Silicon, y descarta la torre de visión y la capa MTP del modelo original, por lo que es un modelo solo de texto.

El modelo conserva la arquitectura y el tamaño del base: 26.895.993.856 parámetros (aproximadamente 27B), lo que lo sitúa en la gama de modelos densos de gran tamaño. El repositorio ocupa 28,6 GB y los pesos se distribuyen en safetensors cuantizados a 8 bits. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia actual es doble: por un lado, ofrece una vía para ejecutar un modelo de 27B en equipos Apple con memoria unificada de 48 GB o más manteniendo una fidelidad muy alta respecto a los pesos BF16 (KL de 0,000354 en WikiText-2 y 99,26 % de acuerdo top-1); por otro, el proceso de abliteration lo hace interesante para investigación sobre alineamiento, robustez y comportamiento de modelos sin rechazo, aunque con los riesgos asociados que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`); sin torre de visión ni capa MTP en esta conversión |
| Parametros totales | 26.895.993.856 (≈27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K tokens según memoria disponible; 80K con 48 GB, 121K con 36 GB usando la variante 4-bit |
| Tipos de cuantizacion | 8-bit (este repo); existe variante 4-bit publicada por el mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors cuantizados en MLX (8-bit) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27B parámetros etiquetado con la familia `qwen3_5`. Sobre ese base, el autor aplicó una técnica de abliteration: se calculó la dirección de rechazo en el espacio de activaciones y se restó de los pesos, eliminando el comportamiento de negativa sin necesidad de reentrenamiento supervisado adicional. Posteriormente, los pesos se convirtieron al formato MLX y se cuantizaron a 8 bits. En el proceso se descartaron la torre de visión y la capa MTP (multi-token prediction) del modelo original, de modo que esta conversión es estrictamente de texto.

No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni las etapas de RLHF/DPO aplicadas por Qwen, ya que la model card de esta conversión no las detalla. La innovación técnica destacable de esta publicación es la propia cuantización MLX a 8 bits con una pérdida mínima: el autor reporta una divergencia KL de 0,000354 frente a los pesos BF16 en WikiText-2, 0,000327 en el conjunto de chat y 0,000250 en un conjunto held-out, con un acuerdo top-1 superior al 99 % en los tres casos. La variante 4-bit, en cambio, sube el KL a 0,039687 en WikiText-2 y baja el top-1 al 90,82 %, lo que marca una diferencia de calidad notable entre ambas cuantizaciones.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con `mlx_lm.chat`.
- Modo de razonamiento (thinking) activado por defecto; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.
- Razonamiento multi-paso y resolución de problemas, heredado del modelo base Qwen3.8-27B.
- Generación de código y matemáticas (capacidad esperable del base, aunque no se aportan benchmarks específicos en esta conversión).
- Sin capacidades de visión: la torre de visión fue eliminada en la conversión.
- Sin decodificación multi-token especulativa: la capa MTP fue eliminada.
- Comportamiento sin rechazo (uncensored): no aplica las negativas del alineamiento original.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta conversión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo se comporta un transformer de 27B cuando se elimina la dirección de rechazo, comparando respuestas con el base alineado en experimentos controlados.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas sensibles que el modelo base rechazaría, ejecutándose localmente en un Mac con 48 GB o más de memoria unificada.
- Procesamiento de documentos largos en local: con hasta 256K tokens de contexto en configuraciones de 64 GB o más, permite resumir o extraer información de contratos, informes o expedientes sin enviar datos a la nube.
- Asistente de desarrollo en estación de trabajo Apple: integrado vía `mlx-lm` en flujos de trabajo locales para explicar código, generar parches o redactar documentación técnica, aprovechando el modo thinking para tareas de razonamiento.
- Análisis de datos confidenciales: al ejecutarse íntegramente en hardware local, es adecuado para entornos con requisitos de privacidad donde no se permite el envío de datos a APIs externas.
- Evaluación de cuantizaciones: sirve como referencia práctica para medir el impacto de 8 bits frente a 4 bits en tareas reales, dado que el autor publica métricas de KL y top-1 para ambas variantes.
- Prototipado de chatbots de dominio específico: la ventana de contexto amplia y el modo conversacional permiten construir asistentes especializados con instrucciones extensas y ejemplos few-shot.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor publica únicamente métricas de fidelidad de la cuantización frente a los pesos BF16:

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 28,58 GB | 16,81 GB |
| WikiText-2 KL | 0,000354 | 0,039687 |
| WikiText-2 top-1 | 99,26 % | 90,82 % |
| Chat KL | 0,000327 | 0,045670 |
| Chat top-1 | 99,31 % | 91,76 % |
| Held-out KL | 0,000250 | 0,040544 |
| Held-out top-1 | 99,06 % | 89,25 % |
| Verificación de 7 preguntas | 7/7 (BF16: 7/7) | 7/7 (BF16: 7/7) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,58 GB para los pesos en 8 bits; se recomienda al menos 48 GB de memoria unificada para dejar margen a la caché KV.
- Hardware objetivo: Apple Silicon exclusivamente, dado que el formato es MLX. La model card cita Mac Studio con M5 Max (32 o 40 núcleos de GPU) y M5 Ultra (80 núcleos de GPU).
- Configuraciones validadas por el autor:
  - 36 GB unificados: usar la variante 4-bit (16,81 GB) con contexto de 121K.
  - 48 GB unificados: 8-bit con contexto de 80K.
  - 64 GB o más: 8-bit con contexto completo de 256K.
- No cabe en GPUs consumer NVIDIA ni en tarjetas con menos de 32 GB de VRAM; el formato MLX no es compatible con CUDA.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 o superior, con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-MLX-8bit | ≈27B | Hasta 256K | MLX 8-bit | Apache 2.0 | Solo texto, sin visión ni MTP, sin rechazo |
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | ≈27B | Hasta 121K (36 GB) | MLX 4-bit | Apache 2.0 | Misma base, menor huella (16,81 GB) y mayor pérdida (KL 0,0397) |
| Qwen/Qwen3.8-27B (base) | ≈27B | No disponible en esta ficha | Safetensors BF16 | Apache 2.0 | Modelo original alineado, con visión y MTP; requiere más memoria |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de la dirección de rechazo implica que puede generar contenido dañino, ilegal o sensible sin filtros. No es adecuado para aplicaciones de cara al público sin una capa de moderación externa.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar datos; la ausencia de alineamiento de rechazo no reduce este riesgo y puede agravarlo en dominios sensibles.
- Solo texto: la torre de visión fue eliminada, por lo que no procesa imágenes.
- Sin decodificación especulativa: la capa MTP fue eliminada, lo que puede reducir el throughput respecto al modelo base.
- Contexto dependiente de la memoria: los 256K tokens solo son alcanzables con 64 GB o más de memoria unificada; con 48 GB el contexto baja a 80K.
- Idiomas soportados no documentados: no se especifica qué lenguas cubre esta conversión, lo que añade incertidumbre en despliegues multilingües.
- Compatibilidad limitada: el formato MLX solo funciona en Apple Silicon con `mlx-lm`; no es desplegable en infraestructura NVIDIA ni en la mayoría de servicios cloud estándar.
- Licencia Apache 2.0: permite uso comercial, pero el autor modificó los pesos y añade un aviso `NOTICE`; conviene revisarlo antes de redistribuir.
- Sin benchmarks de capacidad publicados: no hay datos de MMLU, HumanEval o GSM8K para esta conversión, por lo que el rendimiento en tareas concretas debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Gráfico de KL por tamano: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Gráfico de top-1 por tamano: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
