# axiomorph-research/Axiomorph-Qwen3-32B-Text-v1-MLX-3bit

## Resumen

Axiomorph-Qwen3-32B-Text-v1-MLX-3bit es un empaquetado cuantizado a 3 bits en formato MLX del modelo Qwen/Qwen3-32B, publicado por axiomorph-research el 26 de diciembre de 2026. Su funcion es reducir el peso de un modelo de 32.000 millones de parametros desde 61,0 GiB en bfloat16 hasta 14,23 GiB, un factor de compresion de aproximadamente 4,3x, sin requerir conversion local por parte del usuario. El problema que resuelve es ejecutar modelos de clase 32B en Macs con memoria unificada de 24 GB (M4 Pro) y 32 GB o mas (Mac Studio, MacBook Pro), un rango de hardware donde el modelo original es inviable.

El modelo base es Qwen3-32B, un transformer denso de 32.000 millones de parametros con licencia Apache-2.0, orientado a generacion de codigo, matematicas y chat en ingles, chino y otros idiomas. Este paquete conserva el 95,8% de la puntuacion media de referencia del modelo original (76,20% frente a 79,55% en la media macro de seis benchmarks) y se distribuye como bundle listo para mlx-lm con tres shards safetensors, tokenizer, plantilla de chat y sumas SHA256. Es relevante ahora porque permite uso local de un modelo de codigo y matematicas de gama alta en Apple Silicon sin infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-32B) |
| Parametros totales | 32B (nominal, segun el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits (MLX), con opcion de KV cache a 4 bits (`--kv-bits 4`) |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en tres shards (formato MLX), mas `model.safetensors.index.json` |

Datos adicionales del paquete: tamano del repositorio 15,3 GB; peso indicado de los pesos 14,23 GiB; libreria `mlx`; requiere `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`. El paquete incluye `config.json`, `generation_config.json`, `chat_template.jinja`, `tokenizer.json`, `tokenizer_config.json` y `SHA256SUMS`, sin ficheros Python personalizados.

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen3-32B: un transformer denso de 32.000 millones de parametros con atencion estandar, entrenada por el equipo Qwen. Axiomorph no reentrena el modelo; aplica cuantizacion de precision reducida a 3 bits y la empaqueta en el formato nativo de MLX para Apple Silicon.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base, y tampoco especifica el metodo exacto de cuantizacion utilizado. La innovacion tecnica destacable es de empaquetado: tres shards safetensors directamente consumibles por `mlx-lm`, con soporte de KV cache cuantizada a 4 bits mediante `--kv-bits 4`, que reduce el consumo de memoria durante la inferencia. Se indica que el paquete conserva el 95,8% de la puntuacion media macro de referencia respecto al modelo original en bfloat16, con perdidas entre 1 y 4 puntos por benchmark.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Generacion de codigo, con resultados del 83,54% en HumanEval (pass@1) y 78,21% en MBPP.
- Razonamiento matematico de varios pasos, con 82,71% en GSM8K (exact match). La model card recomienda activar razonamiento paso a paso para aritmetica multi-paso.
- Conocimiento general y respuesta a preguntas academicas: 77,66% en MMLU y 58,02% en ARC-Challenge.
- Razonamiento de sentido comun: 77,07% en HellaSwag.
- Modo de razonamiento con etiquetas think, controlable mediante el parametro `enable_thinking` de la plantilla de chat.
- Capacidades multilingues en ingles, chino y otros idiomas (etiqueta multilingue).
- No se documenta en la informacion disponible soporte especifico de tool calling, function calling, uso de agentes, vision ni audio; dichas capacidades, si existen, dependen del modelo base no descrito aqui.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar funciones completas con tests unitarios desde `mlx_lm.generate` (el ejemplo de la model card pide una funcion Python de fusion de intervalos solapados con tests), apto para desarrolladores que trabajan sin conexion por confidencialidad de codigo.
- Servidor de API compatible con OpenAI en local: con `mlx_lm.server --port 8080` se expone una API local que aplicaciones existentes escritas contra la API de OpenAI pueden consumir sin cambios, util para prototipado y pruebas de integraciones.
- Automatizacion de tareas matematicas de varios pasos: con un 82,71% en GSM8K y razonamiento elementalmente paso a paso, sirve para resolucion de problemas aritmeticos en cuadernos locales o scripts de validacion de ejercicios.
- Evaluacion de modelos en Apple Silicon: el paquete permite reproducir los seis benchmarks declarados (ARC, MMLU, HellaSwag, HumanEval, MBPP, GSM8K) en Mac local sin GPU dedicada, util para experimentos de cuantizacion comparativa.
- Generacion de codigo en pipelines locales de CI: el formato safetensors y la plantilla de chat permiten cargar el modelo desde Python con `mlx_lm.load` para tareas de generacion de codigo o revision asistida en entornos sin acceso a la nube.
- Chat conversacional de dominio general en estaciones de trabajo con 24-32 GB: el modelo cabe en memoria unificada junto con el sistema operativo, herramientas de escritorio y KV cache, por lo que es viable como asistente diario local, siempre con modo de razonamiento desactivado cuando la latencia importe.

## Benchmarks y rendimiento

Resultados publicados por el autor de la model card sobre splits de test publicos (`allenai/ai2_arc`, `cais/mmlu`, `Rowan/hellaswag`, `openai/openai_humaneval`, `google-research-datasets/mbpp`, `openai/gsm8k`), comparando con el modelo base Qwen/Qwen3-32B en bfloat16:

| Benchmark | Metrica | Qwen3-32B (bfloat16) | Axiomorph MLX 3bit |
|---|---|---|---|
| ARC-Challenge (1.172) | Accuracy | 60,84% | 58,02% |
| MMLU (14.042) | Accuracy | 79,37% | 77,66% |
| HellaSwag (10.042) | Accuracy | 81,26% | 77,07% |
| HumanEval (164) | pass@1 | 88,41% | 83,54% |
| MBPP (257) | pass@1 | 83,66% | 78,21% |
| GSM8K (1.319) | Exact Match | 83,78% | 82,71% |
| Media macro de 6 benchmarks | Media | 79,55% | 76,20% |

La caida media es de 3,35 puntos porcentuales (95,8% de la puntuacion original). No hay datos de latencia ni throughput en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada para inferencia: 14,23 GiB de pesos; con KV cache a 4 bits y overhead del sistema, la model card indica que cabe comodamente en 24 GB (M4 Pro) y en 32 GB o mas (Mac Studio, MacBook Pro).
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (serie M). No aplica a A100, H100 o RTX 4090, ya que el formato es MLX y requiere Apple Silicon.
- Caben en consumer GPU: si, en Macs con Apple Silicon M de 24 GB o mas; no se soporta CUDA ni ROCm en este paquete.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI), con requisitos `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`. No se menciona vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Alternativas para ejecucion local en Apple Silicon. Los datos de alternativas no estan en la informacion proporcionada y se indica "no disponible" donde falte informacion verificable:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Qwen3-32B-Text-v1-MLX-3bit | 32B densos, cuantizado a 3 bits en MLX | No disponible | 76,20% media macro (6 benchmarks); 83,54% HumanEval | Apache-2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-32B (bfloat16) | 32B densos | No disponible | 79,55% media macro; 88,41% HumanEval | Apache-2.0 | Hugging Face, 61,0 GiB |
| Otras cuantizaciones de Qwen3-32B (GGUF, AWQ, etc.) | 32B cuantizados | No disponible | No disponible | Apache-2.0 (heredada) | No disponible en esta informacion |

Respecto al modelo base, la alternativa directa es descartar la cuantizacion: recupera 3,35 puntos de media macro pero necesita 61,0 GiB, inviable en 24-32 GB de memoria unificada. No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision: la cuantizacion a 3 bits cuesta de media 3,35 puntos porcentuales respecto a bfloat16, con caidas notables en HumanEval (83,54% frente a 88,41%) y MBPP (78,21% frente a 83,66%), lo que puede afectar a tareas de codigo de alta exigencia.
- Aritmetica directa: la model card advierte explicitamente de que para operaciones matematicas multi-paso se debe activar el razonamiento paso a paso; el modo directo puede fallar.
- Alucinacion: no se publican tasas de alucinacion; el modelo hereda las limitaciones generales del base Qwen3-32B, que la card no detalla.
- Contexto e idioma: la longitud de contexto no se indica en la informacion proporcionada, por lo que debe verificarse en `config.json` antes de planificar tareas de contexto largo. Los idiomas garantizados son ingles y chino; el soporte de espanol no se declara de forma especifica.
- Compatibilidad de hardware: solo Apple Silicon con MLX; no funciona en CUDA ni en CPU convencional con este paquete.
- Licencia: Apache-2.0, sin restricciones conocidas para uso comercial, aunque se hereda la del modelo base; la atomizacion y sumas SHA256 estan incluidas para verificar integridad.
- Validacion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y la evaluacion la publica el propio autor; conviene revisar la reproducibilidad de los benchmarks antes de depender de ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-32B-Text-v1-MLX-3bit
- Modelo base Qwen/Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Contacto de evaluacion: evals@axiomorph-research.org
- Contacto de feedback: feedback@axiomorph-research.org
- X del autor: https://x.com/Axiomorph_AI
- Bluesky del autor: https://bsky.app/profile/axiomorph-research.bsky.social
