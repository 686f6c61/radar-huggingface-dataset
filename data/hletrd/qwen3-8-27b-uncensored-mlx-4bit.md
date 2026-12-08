# hletrd/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Qwen3.8-27B, publicada por el usuario hletrd. Se trata de un finetune del modelo base de Qwen en el que se ha eliminado la direccion de rechazo (refusal direction) de los pesos, una tecnica conocida como abliteration, y posteriormente se ha convertido a MLX para su ejecucion con la libreria mlx-lm en hardware Apple Silicon. El resultado es un modelo de solo texto, ya que la torre de vision y la capa MTP del modelo original se han descartado.

El modelo cuenta con 26.895.993.856 parametros (aproximadamente 27B) y un repositorio de 16,8 GB en cuantizacion de 4 bits. Esta pensado para desarrolladores que trabajan en Mac con memoria unificada y necesitan un modelo de gran tamano sin censura para tareas de generacion de texto y conversacion. La ventana de contexto practica depende de la memoria disponible: la model card indica 121K tokens con 36 GB de memoria unificada y hasta 256K con configuraciones de 64 GB o superiores.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo de ~27B, una modificacion de pesos orientada a eliminar rechazos y un formato optimizado para Apple Silicon. No obstante, la informacion publicada es limitada: no hay datos de benchmarks de capacidades, no se detallan los idiomas soportados y la model card no incluye resultados comparativos frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; sin torre de vision ni capa MTP) |
| Parametros totales | 26.895.993.856 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K segun memoria; 121K con 36 GB, 80K con 48 GB, 256K con 64 GB o mas |
| Tipos de cuantizacion | 4 bits (este repo); existe variante 8 bits publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de aproximadamente 27B parametros. Sobre esos pesos se aplico una modificacion para eliminar la direccion de rechazo (abliteration), lo que segun el autor convierte el modelo en "uncensored". Posteriormente se convirtio a MLX y se cuantizo a 4 bits. La conversion excluye explicitamente la torre de vision y la capa MTP (multi-token prediction) del modelo original, por lo que el resultado es un modelo de solo texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el finetune. La model card no documenta el proceso de abliteration mas alla de indicar que se elimino la direccion de rechazo de los pesos. La innovacion tecnica destacable es la cuantizacion a 4 bits en MLX con una divergencia KL baja frente a los pesos BF16 del propio modelo: 0,039687 en WikiText-2, 0,045670 en el conjunto de chat y 0,040544 en held-out, con una concordancia top-1 del 90,82%, 91,76% y 89,25% respectivamente.

## Capacidades

- Generacion de texto y conversacion multi-turno, con modo de razonamiento (thinking) activado por defecto; se puede desactivar con `enable_thinking: false` en la configuracion de la plantilla de chat.
- Razonamiento y respuesta directa segun el modo de thinking configurado.
- Generacion de codigo: no confirmado explicitamente en la model card, pero heredado del modelo base Qwen3.8-27B.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Vision: no soportada (la torre de vision se elimino en la conversion).
- Audio: no soportado.
- Modelo sin censura: los rechazos se han eliminado de los pesos mediante abliteration.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta empaquetado en MLX 4 bits (16,81 GB) y se ejecuta con mlx-lm, lo que permite desplegarlo en un Mac Studio con 36 GB de memoria unificada y una ventana de 121K tokens.
- Generacion de texto creativo sin restricciones de rechazo: util para escritura de ficcion, guiones o contenido que los modelos alineados suelen rechazar, gracias a la eliminacion de la direccion de rechazo.
- Asistente conversacional de contexto largo: con hasta 256K tokens en configuraciones de 64 GB o mas, adecuado para resumir o consultar documentos extensos en una sola pasada.
- Procesamiento de documentacion tecnica en local: la ventana de contexto amplia permite analizar manuales, codigo o expedientes completos sin enviar datos a la nube.
- Experimentacion en investigacion sobre alineacion y seguridad: el modelo sirve como referencia para estudiar el efecto de la abliteration sobre el comportamiento y los rechazos.
- Prototipado rapido en entornos Apple: al integrarse con mlx-lm (`mlx_lm.generate` y `mlx_lm.chat`), permite iterar en local sin infraestructura GPU dedicada.
- Modo de respuesta directa o con razonamiento: la posibilidad de desactivar el thinking permite elegir entre respuestas rapidas y cadenas de razonamiento segun la tarea.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a los pesos BF16 del propio modelo, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Metrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| KL divergence | 0,039687 | 0,045670 | 0,040544 |
| Concordancia top-1 | 90,82% | 91,76% | 89,25% |
| Verificacion de 7 preguntas | 7/7 (BF16: 7/7) | - | - |

No se han publicado resultados de benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 16,81 GB para la cuantizacion 4 bits; 28,58 GB para la variante 8 bits.
- Hardware objetivo: Apple Silicon con MLX. La model card cita Mac Studio M5 Max (32 y 40 nucleos de GPU) y Mac Studio M5 Ultra.
- Configuraciones documentadas: 36 GB de memoria unificada permiten 121K de contexto con 4 bits; 48 GB permiten 80K con 8 bits; 64 GB o mas permiten 256K con 8 bits.
- GPU NVIDIA: no soportadas de forma nativa por este repositorio, que es especifico de MLX.
- Despliegue: mlx-lm version 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | ~27B | hasta 256K (segun memoria) | 4 bits MLX | Apache 2.0 | Apple Silicon (MLX) |
| hletrd/Qwen3.8-27B-Uncensored-MLX-8bit | ~27B | hasta 256K | 8 bits MLX | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | BF16 y otras | Apache 2.0 | Multiples |
| Modelos abliterated de ~27B en otros formatos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo de los pesos, lo que puede producir respuestas a solicitudes que los modelos alineados rechazan; requiere supervision y filtros adicionales en produccion.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del finetune.
- El modelo es de solo texto: la torre de vision y la capa MTP se han eliminado, por lo que no admite imagenes ni prediccion multi-token.
- La ventana de contexto practica depende de la memoria disponible; con 36 GB se limita a 121K tokens.
- No se documentan los idiomas soportados; el rendimiento fuera del ingles o el chino (idiomas habituales del modelo base) no esta verificado.
- El repositorio es especifico de MLX y no es directamente utilizable en GPUs NVIDIA ni en frameworks como vLLM o llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que ha modificado los pesos y remite al archivo NOTICE para los avisos correspondientes.
- La model card no documenta soporte de tool calling ni capacidades de agente, por lo que no deben asumirse en produccion sin validacion.
- El numero de descargas (285) y la ausencia de likes sugieren una adopcion limitada; no hay evidencia de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/LICENSE
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 8 bits: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
