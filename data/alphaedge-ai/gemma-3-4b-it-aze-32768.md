# alphaedge-ai/gemma-3-4b-it-aze-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-aze-32768` es una variante "trimmed" (podada en vocabulario) de `google/gemma-3-4b-it`, publicada por el usuario alphaedge-ai. La modificacion consiste en reducir el vocabulario del tokenizador de 262.144 a 32.768 tokens mediante la tecnica de trimming descrita por Hugging Face, lo que reduce el numero de parametros de 4.300.079.472 a 3.712.713.072 (un 13,66% menos) y el peso en disco hasta un repositorio de 7,4 GB.

El objetivo declarado es optimizar el modelo para el idioma azerbaiyano (codigo `az`), eliminando los tokens poco frecuentes en ese idioma. Al conservar solo 32.768 tokens, el modelo mantiene la arquitectura y el comportamiento esperado de Gemma 3 4B Instruct para azerbaiyano, pero pierde cobertura en otros idiomas cuyos tokens fueron eliminados.

Es relevante porque demuestra una tecnica de eficiencia sencilla y reproducible (reduccion de vocabulario) aplicada a un modelo multimodal de Google, util para despliegues en produccion con restricciones de memoria y foco en un idioma concreto. El modelo conserva la licencia Gemma y se distribuye en formato `safetensors` con soporte para `transformers` y `text-generation-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, multimodal image-text-to-text) |
| Parametros totales | 3.712.713.072 (original: 4.300.079.472) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del modelo indica 32.768 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a cargo del usuario) |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-4b-it`, un transformer multimodal de la familia Gemma 3 capaz de procesar imagen y texto (pipeline `image-text-to-text`). No se ha realizado un reentrenamiento completo: la modificacion es una poda del vocabulario del tokenizador, pasando de 262.144 a 32.768 tokens (una reduccion del 87,50%). Como consecuencia, la matriz de embeddings y la capa de salida se reducen, lo que explica la bajada de parametros totales del 13,66%.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientada al azerbaiyano. No se dispone de informacion sobre el proceso de ajuste posterior (si hubo fine-tuning tras la poda), ni sobre datos de RLHF/DPO especificos de esta variante; se asume que conserva el ajuste instructivo del modelo base Gemma 3 4B IT. La model card no detalla innovaciones tecnicas adicionales mas alla del propio metodo de trimming.

## Capacidades

- Generacion de texto conversacional en azerbaiyano, con plantilla de chat (`apply_chat_template`).
- Capacidad multimodal heredada de Gemma 3 (entrada imagen-texto), aunque la model card no detalla el rendimiento tras la poda.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas en la model card para esta variante.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al azerbaiyano; el propio autor advierte que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- Modo "thinking": no disponible (no documentado).

## Casos de uso

- Atencion al cliente en azerbaiyano: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat, con un peso reducido (7,4 GB en el repositorio) que facilita el despliegue en infraestructura modesta.
- Clasificacion y etiquetado de textos en azerbaiyano: al estar optimizado para ese idioma, es adecuado para tareas de procesamiento de lenguaje natural en corpus azerbaiyanos donde el vocabulario reducido no penaliza.
- Generacion de resumenes y respuestas en azerbaiyano: util en pipelines de contenido editorial o soporte interno con requisitos de memoria bajos.
- Despliegue en entornos con restricciones de VRAM: la reduccion del 13,66% en parametros permite ejecutar el modelo en GPUs consumer con cuantizacion adicional, algo mas ajustado que el modelo base.
- Prototipado de aplicaciones conversacionales regionales: con soporte para `transformers` y `text-generation-inference`, se integra rapidamente en endpoints compatibles.
- Evaluacion de tecnicas de trimming: sirve como referencia reproducible para equipos que quieran aplicar poda de vocabulario a otros modelos e idiomas.
- Procesamiento de imagenes con texto en azerbaiyano: aunque no documentado en detalle, hereda el pipeline `image-text-to-text` de Gemma 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.712.713.072 parametros, en `float16`/`bfloat16` se situaria en torno a 7-8 GB de VRAM, y con cuantizacion de 8 bits o 4 bits podria reducirse a rangos de 4-5 GB y 2-3 GB respectivamente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la model card; por tamano, GPUs con 8-16 GB de VRAM serian suficientes en precision reducida.
- Cabe en GPU consumer: probablemente en GPUs con 8 GB o mas en cuantizacion (no confirmado).
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-aze-32768 | 3.712.713.072 | no disponible (nombre sugiere 32.768) | azerbaiyano | Gemma Terms of Use | Hugging Face |
| google/gemma-3-4b-it | 4.300.079.472 | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 | no disponible | no disponible | segun idioma | Gemma Terms of Use | Hugging Face |

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens poco frecuentes; el rendimiento en idiomas distintos del azerbaiyano puede degradarse notablemente, segun advierte el propio autor.
- No se han publicado benchmarks que validen la calidad tras el trimming; el rendimiento se asume similar al modelo base pero no esta verificado.
- Riesgo de alucinacion: heredado de Gemma 3 4B IT; no hay evaluacion especifica para esta variante.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y requiere aceptar dichos terminos; el modelo no esta afiliado ni respaldado por Google.
- El modelo tiene muy poca traccion en el Hub (70 descargas, 0 likes) y fue creado en 2026; no hay evidencia de uso en produccion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido en esta variante.
- El nombre del modelo sugiere una longitud de contexto de 32.768 tokens, pero la model card no lo confirma explicitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-aze-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
