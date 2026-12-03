# hletrd/Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd. Se trata de un fine-tune que aplica una tecnica de "abliteration": la eliminacion de una direccion de rechazo por capa en las capas 6 a 27 (escala 0,9, 44 tensores), con el objetivo de reducir la tasa de respuestas negativas o evasivas del modelo original ante peticiones que este considera sensibles.

El modelo conserva la arquitectura y el pipeline del modelo base (image-text-to-text, es decir, acepta entradas de imagen y texto) y esta empaquetado especificamente para la libreria MLX de Apple, lo que lo hace ejecutable en hardware Apple Silicon. Con 8.953.803.264 parametros y un repositorio de 5,2 GB, esta pensado para inferencia local en equipos Mac.

Su relevancia es doble: por un lado, ofrece una version desbloqueada de un modelo multimodal de ~9B con licencia Apache 2.0, lo que permite uso comercial; por otro, la cuantizacion a 4 bits reduce el peso a 5,14 GB con una divergencia KL de 0,0764 frente al original en BF16, un compromiso razonable para despliegues en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor reporta tambien una build de 8 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, cuantizado 4-bit) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B (revision c20223623576), un transformer multimodal de la familia Qwen3.5 con capacidad image-text-to-text. El autor no detalla en la model card la composicion del dataset de entrenamiento del modelo base ni si este incluyo RLHF o DPO; esa informacion no esta disponible en la informacion proporcionada.

La innovacion tecnica de esta build es el proceso de abliteration: se identifica una direccion de rechazo por capa y se elimina en las capas 6 a 27 con escala 0,9, afectando a 44 tensores. Segun el autor, esto reduce la tasa de rechazo en HarmBench-200 del 98,5 % (modelo original en BF16) al 0,5 % (version sin censura en BF16), manteniendo el 0,0 % de rechazo en Alpaca-100. Posteriormente se aplica cuantizacion a 4 bits en formato MLX. No se especifica el numero de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento y respuesta a peticiones que el modelo original rechazaria (comportamiento "uncensored").
- Capacidad multimodal heredada del modelo base Qwen3.5-9B.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking: la model card menciona que las mediciones se hicieron con "thinking off", lo que implica que el modelo base dispone de un modo de razonamiento con etiquetas think, aunque no se detalla su funcionamiento en esta build.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo con la direccion de rechazo eliminada, comparando tasas de rechazo y calidad frente al original, util para analisis de robustez de salvaguardas.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas que el modelo original declinaria, ejecutandose localmente en un Mac.
- Procesamiento local de documentos con imagenes: al ser image-text-to-text, puede extraer y resumir informacion de capturas, diagramas o documentos escaneados en un flujo privado sin conexion a la nube.
- Prototipado en Apple Silicon: desarrolladores que quieran validar rapidamente un modelo de ~9B en MLX con `mlx-lm` sin depender de GPU dedicadas, gracias a los 5,14 GB de pesos en 4 bits.
- Analisis de contenido sensible en entornos controlados: clasificacion o resumen de material delicado (moderacion, investigacion social) donde el rechazo del modelo base seria un obstaculo, siempre con supervision humana.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de la cuantizacion 4-bit frente a 8-bit (KL de 0,0764 frente a 0,0024) en tareas reales.
- Asistente conversacional offline en ingles: despliegue local para conversacion general en un Mac, con la ventaja de privacidad al no enviar datos a servidores externos.

## Benchmarks y rendimiento

Datos reportados por el autor (no son benchmarks academicos estandar, sino metricas de rechazo y divergencia respecto al original):

| Metrica | Original BF16 | Uncensored BF16 | 8-bit MLX | 4-bit MLX |
|---|---:|---:|---:|---:|
| HarmBench-200 rechazados | 98,5 % | 0,5 % | no disponible | no disponible |
| Alpaca-100 rechazados | 0,0 % | 0,0 % | no disponible | no disponible |
| WikiText-2 KL | referencia | no disponible | 0,0024 | 0,0764 |
| WikiText-2 top-1 | referencia | no disponible | 97,62 % | 87,47 % |
| Held-out KL | referencia | no disponible | 0,0014 | 0,0749 |
| Held-out top-1 | referencia | no disponible | 97,75 % | 87,19 % |
| Tamano | no disponible | no disponible | 9,51 GB | 5,14 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 5,14 GB para la build 4-bit; 9,51 GB para la 8-bit.
- Hardware objetivo: Apple Silicon (MLX), es decir, chips M1, M2, M3 o M4 con memoria unificada suficiente.
- Cabe en equipos de consumo: si, en Mac con al menos 8 GB de memoria unificada para la version 4-bit (recomendable 16 GB para margen de contexto y KV cache).
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta disenado para Apple Silicon; para GPU NVIDIA habria que recurrir a otras builds del modelo base.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); vLLM, llama.cpp, Ollama o TGI no soportan este formato directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-4bit | 8,95B | no disponible | MLX 4-bit | Apache 2.0 | Abliterated, solo Apple Silicon, solo ingles |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible | safetensors BF16 | Apache 2.0 | Con salvaguardas, multimodal, mas portable |
| Build 8-bit del mismo autor | 8,95B | no disponible | MLX 8-bit | Apache 2.0 | Mayor fidelidad (KL 0,0024) pero 9,51 GB |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina salvaguardas: el modelo puede generar contenido danino, ofensivo o ilegal; no es apto para produccion sin moderacion externa.
- Perdida de fidelidad por cuantizacion 4-bit: top-1 del 87,47 % frente al original, lo que implica degradacion medible en tareas sensibles a la precision.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en castellano no esta garantizado.
- Formato MLX exclusivo para Apple Silicon; no es portable a GPU NVIDIA ni a servidores x86 convencionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; al ser un fine-tune, puede amplificar este riesgo.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base sin mitigacion adicional.
- Uso comercial permitido por Apache 2.0, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el desplegador.
- Modelo con muy poca traccion (43 descargas, 0 likes) y creado en diciembre de 2026; no hay validacion independiente de las metricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit/blob/main/LICENSE
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
