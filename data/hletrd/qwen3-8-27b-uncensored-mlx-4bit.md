# hletrd/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una conversion al formato MLX, cuantizada a 4 bits, del modelo Qwen/Qwen3.8-27B, publicado por el usuario hletrd. El autor ha eliminado la direccion de rechazo (refusal direction) de los pesos mediante una tecnica de abliteration, de modo que el modelo deja de negarse a responder a peticiones que el modelo base rechazaria. Ademas, la conversion es solo de texto: se han descartado el torre de vision y la capa MTP del modelo original.

El modelo cuenta con 26.895.993.856 parametros (aproximadamente 26,9 mil millones) y se distribuye en un repositorio de 16,8 GB en safetensors, pensado para ejecutarse con la libreria mlx-lm en hardware Apple Silicon. La arquitectura subyacente es la del Qwen3.8-27B original, etiquetada como qwen3_5, con una ventana de contexto que la model card situa hasta 256K tokens en funcion de la memoria unificada disponible.

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo de ~27B ejecutable en local con una huella de memoria moderada (16,81 GB en 4 bits), a costa de una perdida de fidelidad respecto a los pesos BF16 (KL de 0,0397 en WikiText-2 y 90,82% de acuerdo top-1). La licencia es Apache 2.0, aunque el autor advierte de que los pesos han sido modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, tag qwen3_5); sin torre de vision ni capa MTP en esta conversion |
| Parametros totales | 26.895.993.856 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens segun memoria disponible; 121K en 36 GB con 4 bits, 80K en 48 GB con 8 bits |
| Tipos de cuantizacion | MLX 4-bit (este repo, 16,81 GB); MLX 8-bit disponible en repo hermano (28,58 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de la etiqueta qwen3_5 y de la mencion a una torre de vision y una capa MTP (multi-token prediction) que esta conversion omite deliberadamente, quedando como modelo solo de texto. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada es el proceso de abliteration: se elimina la direccion de rechazo de los pesos del modelo base Qwen/Qwen3.8-27B antes de convertirlo a MLX y cuantizarlo. La model card incluye metricas de fidelidad de la cuantizacion frente a los pesos BF16 del propio modelo abliterado: para 4 bits, KL de 0,039687 en WikiText-2, 0,045670 en el conjunto de chat y 0,040544 en held-out, con acuerdos top-1 de 90,82%, 91,76% y 89,25% respectivamente. Para 8 bits las divergencias son mucho menores (KL de 0,000354, 0,000327 y 0,000250). En la comprobacion de 7 preguntas ambas cuantizaciones aciertan 7/7, igual que BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat.
- Modo de razonamiento (thinking) activado por defecto; se puede desactivar con `enable_thinking: false` en la configuracion de la plantilla de chat.
- Respuestas sin rechazo a peticiones que el modelo base filtraria, gracias a la eliminacion de la direccion de rechazo.
- Soporte de contexto largo, hasta 256K tokens en funcion de la memoria unificada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no disponible en esta conversion (la torre de vision fue descartada).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explicita en la model card.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta pensado para `mlx-lm` y encaja en equipos con 36 GB de memoria unificada o mas, lo que permite ejecutar un modelo de ~27B en un portatil o sobremesa de gama alta sin GPU dedicada.
- Prototipado de asistentes conversacionales con contexto largo: la ventana de hasta 256K tokens permite mantener conversaciones o documentos extensos en memoria sin truncar, util para resumir contratos, informes o hilos de correo largos.
- Analisis de documentos de texto: al ser solo texto y con contexto amplio, sirve para extraer informacion, clasificar y resumir corpus extensos en local, evitando enviar datos a la nube.
- Investigacion sobre alineacion y seguridad: al estar abliterado, es util para estudiar el comportamiento de modelos sin direccion de rechazo, comparar respuestas frente al modelo base y analizar sesgos o riesgos.
- Generacion creativa y roleplay: la ausencia de rechazo facilita narrativa, ficcion y dialogos sin filtros, aunque requiere revision humana por los riesgos asociados.
- Desarrollo de pipelines offline y privados: al ejecutarse en local con MLX, se puede integrar en herramientas de escritorio o scripts de automatizacion donde la confidencialidad y la ausencia de coste por token son prioritarias.
- Evaluacion de tecnicas de cuantizacion: las metricas KL y top-1 publicadas permiten usar este repo como referencia para comparar 4 bits frente a 8 bits en tareas de texto y chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo aporta metricas de fidelidad de cuantizacion frente a BF16:

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 16,81 GB | 28,58 GB |
| WikiText-2 KL | 0,039687 | 0,000354 |
| WikiText-2 top-1 | 90,82% | 99,26% |
| Chat KL | 0,045670 | 0,000327 |
| Chat top-1 | 91,76% | 99,31% |
| Held-out KL | 0,040544 | 0,000250 |
| Held-out top-1 | 89,25% | 99,06% |
| Comprobacion de 7 preguntas | 7/7 | 7/7 |

## Requisitos de hardware

- VRAM / memoria unificada estimada: 16,81 GB para la version 4-bit; 28,58 GB para la 8-bit.
- Hardware de referencia en la model card: Mac Studio con M5 Max (32 o 40 nucleos de GPU) y M5 Ultra, con 36, 48, 64, 96, 128, 256 o 512 GB de memoria unificada.
- Cabe en consumer GPU de Apple Silicon con al menos 36 GB de memoria unificada para 4 bits; para 8 bits se recomienda 48 GB o mas.
- Contexto maximo segun memoria: 121K en 36 GB con 4 bits; 80K en 48 GB con 8 bits; 256K a partir de 64 GB con 8 bits.
- Opciones de despliegue: `mlx-lm` version 0.32.2 o superior (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que los pesos estan en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | ~26,9B | hasta 256K (segun memoria) | MLX 4-bit | Apache 2.0 | safetensors MLX |
| hletrd/Qwen3.8-27B-Uncensored-MLX-8bit | ~26,9B | hasta 256K (segun memoria) | MLX 8-bit | Apache 2.0 | safetensors MLX |
| Qwen/Qwen3.8-27B (modelo base) | ~26,9B | no disponible | BF16 | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada; la unica comparacion documentada es la fidelidad de cuantizacion frente a BF16 mostrada en la seccion anterior.

## Limitaciones y advertencias

- El modelo ha sido abliterado: se ha eliminado la direccion de rechazo, por lo que puede generar contenido que el modelo base rechazaria. Requiere moderacion externa en produccion.
- La cuantizacion 4-bit introduce una perdida medible de fidelidad (KL de ~0,04 y top-1 de ~90% frente a BF16); para tareas sensibles a la precision se recomienda la version 8-bit.
- Es una conversion solo de texto: no conserva la torre de vision ni la capa MTP del modelo base.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion especifica.
- El modelo esta empaquetado para MLX y hardware Apple Silicon; no es directamente desplegable en stacks CUDA sin reconversion.
- Aunque la licencia es Apache 2.0, el autor indica que los pesos han sido modificados y remite al archivo NOTICE; conviene revisar las obligaciones de atribucion antes de uso comercial.
- No se documentan capacidades de tool calling ni de agente; no asumir su disponibilidad sin verificacion empirica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio hermano 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Grafico de KL por tamano: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Grafico de top-1 por tamano: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png
