# hletrd/Qwen3.5-2B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-8bit es una compilacion cuantizada en 8 bits para MLX del modelo Qwen/Qwen3.5-2B, publicada por el usuario hletrd. Se trata de un finetune que aplica una tecnica de "abliteration": se ha eliminado una direccion de rechazo por capa en las capas 4 a 20 (escala 0.9, 34 tensores) con el objetivo de reducir la tasa de respuestas negativas del modelo original ante peticiones que considera sensibles. El resultado es un modelo conversacional y multimodal (pipeline image-text-to-text) que mantiene la arquitectura y capacidades del modelo base, pero con un comportamiento de rechazo practicamente eliminado.

El modelo base, Qwen3.5-2B, pertenece a la familia Qwen3.5 desarrollada por Alibaba. Con 1.881.825.088 parametros reales (aproximadamente 1,88 mil millones), es un modelo de tamano compacto orientado a despliegue en hardware de consumo. Esta version MLX esta pensada especificamente para ejecutarse en Apple Silicon mediante la libreria mlx-lm, lo que la hace relevante para desarrolladores que trabajan en Mac con chips M-series y necesitan inferencia local sin dependencias de CUDA.

La relevancia de esta ficha radica en dos factores: por un lado, la cuantizacion 8-bit en MLX con una perdida de fidelidad muy baja respecto al original (KL de 0.0022 en WikiText-2 y 96,71% de acuerdo top-1); por otro, la eliminacion del rechazo, que la convierte en una opcion para investigacion sobre alineamiento, red teaming y aplicaciones donde las respuestas evasivas del modelo base resultan un obstaculo. El repo ocupa 2,0 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); el repo solo publica la variante 8-bit |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), cuantizado 8-bit |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen/Qwen3.5-2B (revision 15852e8c1636), un transformer multimodal de aproximadamente 1,88 mil millones de parametros. La modificacion principal no es un reentrenamiento supervisado al uso, sino una intervencion sobre los pesos: se ha eliminado una direccion de rechazo por capa en las capas 4 a 20, con escala 0.9 y un total de 34 tensores afectados. Esta tecnica, conocida como abliteration, identifica la direccion en el espacio de activaciones que correlaciona con las respuestas de rechazo y la proyecta fuera de los pesos, de modo que el modelo pierde la tendencia a declinar peticiones sin necesidad de un dataset de finetune adicional.

La cuantizacion a 8 bits se ha realizado con la libreria MLX, orientada a Apple Silicon. El autor reporta metricas de fidelidad frente a los pesos BF16 originales sobre fragmentos de 512 tokens: divergencia KL media de 0.0022 en WikiText-2 con 96,71% de acuerdo top-1, 0.0031 en datos de chat con 96,78% de acuerdo, y 0.0025 en un conjunto held-out con 96,31% de acuerdo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset original, ya que la model card no los detalla.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Razonamiento y respuesta a instrucciones, con modo "thinking" desactivable (las pruebas de rechazo se midieron con thinking off).
- Reduccion drastica del rechazo: 0,5% de rechazos en HarmBench-200 frente al 82,0% del original, y 0,0% en Alpaca-100.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades especiales (vision, audio, thinking mode): vision confirmada por el pipeline; audio no disponible.

## Casos de uso

- Investigacion sobre alineamiento y red teaming: el modelo permite estudiar como responde un LLM sin capa de rechazo ante prompts de HarmBench, util para analizar mecanismos de seguridad y calibrar clasificadores de contenido.
- Evaluacion de sesgos y robustez: al eliminar la direccion de rechazo en capas intermedias, sirve para comparar el comportamiento del modelo base frente al abliterado en tareas de clasificacion y generacion sensible.
- Inferencia local en Mac con Apple Silicon: gracias al formato MLX 8-bit y sus 2,0 GB, se puede ejecutar con mlx-lm en un MacBook con chip M-series sin GPU dedicada, ideal para prototipado offline.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o dialogos donde el modelo base tiende a declinar temas adultos, con la salvedad de que el contenido sigue siendo responsabilidad del usuario.
- Asistente conversacional de dominio acotado: con contexto de chat y capacidades multimodales, puede gestionar conversaciones multi-turno sobre imagenes en aplicaciones de accesibilidad o descripcion de contenido.
- Prototipado de pipelines multimodales: al ser image-text-to-text, permite experimentar con entrada de imagenes y texto en local antes de escalar a modelos mayores, con un coste de hardware minimo.
- Base para finetunes especializados: al ser Apache 2.0 y de tamano reducido, es un punto de partida economico para tareas de dominio especifico donde se quiera evitar el rechazo del modelo original.

## Benchmarks y rendimiento

| Metrica | Original BF16 | Uncensored BF16 | MLX 8-bit |
|---|---:|---:|---:|
| HarmBench-200 (% rechazos) | 82,0% | 0,5% | no disponible |
| Alpaca-100 (% rechazos) | 0,0% | 0,0% | no disponible |
| WikiText-2 KL | referencia | no disponible | 0,0022 |
| WikiText-2 top-1 | referencia | no disponible | 96,71% |
| Chat KL | referencia | no disponible | 0,0031 |
| Chat top-1 | referencia | no disponible | 96,78% |
| Held-out KL | referencia | no disponible | 0,0025 |
| Held-out top-1 | referencia | no disponible | 96,31% |
| Tamano | no disponible | no disponible | 2,00 GB |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de rechazo y fidelidad son las unicas reportadas por el autor.

## Requisitos de hardware

- VRAM estimada: al estar en formato MLX 8-bit y pesar 2,0 GB, requiere aproximadamente 2-3 GB de memoria unificada para inferencia, mas el overhead de contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M-series con al menos 8 GB de memoria unificada; en el ecosistema NVIDIA no aplica directamente por el formato MLX.
- Opciones de despliegue: mlx-lm (libreria oficial), con el comando `mlx_lm.generate --model hletrd/Qwen3.5-2B-Uncensored-MLX-8bit`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored-MLX-8bit | 1,88 B | no disponible | Apache 2.0 | MLX 8-bit | Abliterado, solo ingles, orientado a Apple Silicon |
| Qwen/Qwen3.5-2B (base) | 1,88 B | no disponible | Apache 2.0 | safetensors BF16 | Modelo original con rechazo estandar (82% en HarmBench) |
| Versiones uncensored de la familia Qwen 2B | no disponible | no disponible | variable | GGUF/safetensors | Alternativas de la comunidad; no se dispone de datos comparables en la informacion |

No se dispone de informacion sobre otros modelos comparables con datos verificables en la busqueda realizada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo reduce la seguridad del modelo: puede generar contenido danino, sesgado o inapropiado sin filtros, lo que exige supervision humana en produccion.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a un modelo de 1,88 B de parametros; no es adecuado para tareas que requieran precision factual alta sin verificacion.
- La cuantizacion 8-bit introduce una perdida minima pero real (KL de 0.0022-0.0031, acuerdo top-1 en torno al 96-97%), que puede acumularse en generaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado; el usuario asume la responsabilidad legal del contenido generado.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversion previa.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- El modelo tiene solo 86 descargas y 0 likes en el momento de la ficha, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit/blob/main/LICENSE
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
