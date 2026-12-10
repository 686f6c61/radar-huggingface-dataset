# gyuyeongkim/Qwen3-8B-quantized.w8a8

## Resumen

Qwen3-8B-quantized.w8a8 es una version cuantizada a INT8 en pesos y activaciones (esquema W8A8) del modelo Qwen3-8B de Alibaba Qwen. La publica el investigador Gyuyeongkim como artefacto de evaluacion para su trabajo TileKV, un rediseno de la cache KV orientado a servir LLMs en CPU con motores matriciales (Intel AMX). No es un modelo nuevo: es el checkpoint base de Qwen3-8B con las capas lineales cuantizadas y guardado en formato compressed-tensors para su uso directo en vLLM.

El modelo conserva la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parametros, y mantiene la plantilla de chat original, incluido el modo de razonamiento (thinking) que puede desactivarse por peticion. Su interes practico esta en reducir la huella de memoria y acelerar la inferencia en entornos donde el hardware no permite FP16/BF16, especialmente en despliegues sobre CPU con AMX o en GPUs con VRAM ajustada.

La relevancia es doble: por un lado ofrece una receta de cuantizacion reproducible (SmoothQuant + GPTQ W8A8) publicada por Red Hat y aplicada con llm-compressor; por otro, sirve como referencia para reproducir los resultados del paper de TileKV sobre gestion de cache KV en CPU. La licencia Apache 2.0 y el formato compatible con vLLM facilitan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos y activaciones INT8 (W8A8) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de uso con `--max-model-len 32768`) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones), formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con atencion por cabezas y sin mezcla de expertos. La unica modificacion respecto al checkpoint original es la cuantizacion: se aplica SmoothQuant con fuerza de suavizado 0.8 y despues GPTQ en esquema W8A8 sobre todas las capas lineales excepto `lm_head`, con fraccion de amortiguamiento 0.01. La receta esta registrada en `recipe.yaml` y coincide con la que Red Hat publico para sus checkpoints W8A8, ejecutada mediante llm-compressor. El `config.json` es identico al del modelo base en la revision `b968826d9c46dd6066d109eabc6255188de91218`, mas los ajustes de cuantizacion.

No se detallan en la informacion disponible los datos de entrenamiento originales de Qwen3-8B (numero de tokens, composicion del dataset, fases de RLHF/DPO), por lo que se remite al modelo base. La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el empaquetado: el formato compressed-tensors permite que vLLM sirva el modelo como W8A8 INT8, y el backend de CPU ejecuta las capas cuantizadas sobre Intel AMX, lo que habilita inferencia acelerada sin GPU.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, activable o desactivable por peticion con `chat_template_kwargs: {"enable_thinking": false}`.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen3-8B.
- Soporte de plantilla de chat de Qwen3, con conversaciones multi-turno.
- Capacidades multilingues del modelo base (los idiomas concretos no estan detallados en la informacion disponible).
- Inferencia en CPU con aceleracion AMX a traves del backend de vLLM, ademas de despliegue en GPU.
- No se documentan en la informacion disponible capacidades de vision, audio ni tool calling especificas de esta cuantizacion.

## Casos de uso

- Servicio de inferencia en CPU con Intel AMX: el modelo esta disenado para ejecutarse en el backend de CPU de vLLM, aprovechando las capas INT8 para servir chat y generacion en servidores sin GPU dedicada.
- Evaluacion de tecnicas de cache KV: sirve como checkpoint de referencia para reproducir los experimentos de TileKV sobre gestion de cache en CPU.
- Despliegue con VRAM limitada en GPU: al ocupar aproximadamente la mitad que un checkpoint FP16 del mismo tamano, cabe en GPUs de gama media donde Qwen3-8B en BF16 no entraria.
- Asistentes conversacionales multi-turno: la ventana de 32.768 tokens permite mantener contexto largo en dialogos de atencion al cliente o soporte interno.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en herramientas de autocompletado o revision siempre que el entorno de ejecucion sea vLLM.
- Razonamiento con modo thinking controlable: util en tareas de analisis donde se quiere activar el razonamiento paso a paso solo en peticiones complejas y desactivarlo en las simples para ahorrar latencia.
- Base para experimentacion en cuantizacion: la receta SmoothQuant + GPTQ W8A8 documentada permite reproducir y comparar variantes de cuantizacion sobre el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 9,5 GB en safetensors INT8, por lo que la inferencia requiere del orden de 10-12 GB de memoria para pesos, mas la cache KV segun la longitud de contexto.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para despliegue en GPU con vLLM; el modelo tambien esta pensado para CPU con Intel AMX.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5070 Ti y superiores), siempre que se limite la longitud de contexto.
- Opciones de despliegue: vLLM es el soporte principal (`vllm serve <repo> --max-model-len 32768`); el formato compressed-tensors esta integrado en vLLM. No se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el paper de TileKV es la referencia para medir el rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyuyeongkim/Qwen3-8B-quantized.w8a8 | 8,19 B | 32.768 | INT8 W8A8 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-8B (base) | 8,19 B | 32.768 | BF16/FP16 | Apache 2.0 | Hugging Face, amplio soporte |
| RedHatAI/Qwen2.5-7B-Instruct-quantized.w8a8 | ~7,6 B | 32.768 (Qwen2.5) | INT8 W8A8 | Apache 2.0 | Hugging Face, vLLM |

La comparativa con otros checkpoints W8A8 de la familia Qwen3 no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia es la cuantizacion INT8 (menor huella y aceleracion en CPU/GPU compatible); frente al checkpoint de Red Hat, cambia la generacion del modelo (Qwen3 frente a Qwen2.5) y el tamano.

## Limitaciones y advertencias

- La cuantizacion INT8 puede introducir una perdida de calidad respecto al modelo base en tareas sensibles; no se publican metricas de degradacion en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base Qwen3-8B; la cuantizacion no lo corrige y podria amplificarlo en casos limite.
- El modelo esta pensado y validado para vLLM con compressed-tensors; otros runtimes no estan documentados y pueden no cargar los pesos correctamente.
- El ejemplo de uso limita el contexto a 32.768 tokens; no se confirma en la informacion disponible si la ventana nativa del modelo base es mayor.
- Los idiomas soportados no estan detallados; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Al ser un artefacto de evaluacion de un paper, no hay garantias de mantenimiento ni actualizaciones por parte del autor.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar los avisos de licencia y citar el paper si se usa en investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyuyeongkim/Qwen3-8B-quantized.w8a8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper TileKV: https://arxiv.org/abs/2612.12029
- Codigo TileKV: https://github.com/GyuyeongKim/TileKV-public
- Checkpoint de referencia de Red Hat: https://huggingface.co/RedHatAI/Qwen2.5-7B-Instruct-quantized.w8a8
- llm-compressor: https://github.com/vllm-project/llm-compressor
