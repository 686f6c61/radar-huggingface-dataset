# MoriyaResearchInstitute/Miracle-1.5-FlashNano

## Resumen

Miracle-1.5-FlashNano es un modelo de lenguaje de tipo transformer denso desarrollado por MoriyaResearchInstitute, publicado en Hugging Face bajo el identificador `MoriyaResearchInstitute/Miracle-1.5-FlashNano`. Con 123.305.600 parametros totales (aproximadamente 123 millones), se situa en la categoria de modelos ultraligeros, disenados para inferencia en hardware modesto o entornos con fuertes restricciones de memoria.

El modelo se distribuye como un checkpoint base de generacion de texto, sin ajuste por instrucciones ni alineamiento RLHF declarado en la informacion disponible. Emplea un tokenizador SentencePiece propio (denominado "FlashNano SentencePiece" en la model card) y pesos en formato safetensors con la etiqueta de arquitectura `miracle_flashnano_tpu`, lo que sugiere un diseno orientado a aceleradores TPU.

Su relevancia actual radica en su tamano reducido y su licencia CC BY-NC-SA 4.0, que lo hacen util para experimentacion academica, prototipado rapido y evaluacion de pipelines de inferencia en entornos con recursos limitados. No obstante, sus resultados en benchmarks estandar (MMLU 22,8 %, ARC-Challenge 21,3 %) indican un rendimiento claramente por debajo de modelos de mayor escala, por lo que su uso en produccion seria muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `miracle_flashnano_tpu`; detalles internos no disponibles) |
| Parametros totales | 123.305.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los benchmarks usan ventanas de 1024 tokens) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY-NC-SA 4.0 (no comercial, compartir igual) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Tokenizador | FlashNano SentencePiece |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `miracle_flashnano_tpu` y del hecho de que se trata de un modelo denso de 123 millones de parametros. No se especifica el numero de capas, dimensiones ocultas, cabezas de atencion ni si emplea tecnicas como atencion lineal, decodificacion especulativa o mezcla de expertos. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

Los unicos datos verificables sobre el entrenamiento y la evaluacion provienen del bloque `model-index` de la model card, que describe un protocolo de evaluacion denominado `release-v1` con evaluacion zero-shot (num_fewshot: 0) y puntuacion mediante log-verosimilitud condicional de cada continuacion, con y sin normalizacion por bytes UTF-8. Este nivel de detalle en el protocolo sugiere un esfuerzo de reproducibilidad, pero no aporta informacion sobre los datos de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles, con un checkpoint base sin ajuste por instrucciones.
- Razonamiento basico de sentido comun y respuesta a preguntas de opcion multiple (evaluado en ARC, HellaSwag, WinoGrande, BoolQ, PIQA).
- Capacidad diagnostica limitada en chino (evaluado en CMMLU), aunque el modelo solo declara soporte para ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision, audio ni capacidades multimodales.
- Capacidades multilingues: solo ingles declarado; el rendimiento en chino es meramente diagnostico.

## Casos de uso

- Experimentacion academica con modelos ultraligeros: el checkpoint de 123 M de parametros cabe en cualquier GPU consumer y permite estudiar dinamicas de preentrenamiento, tokenizacion SentencePiece o protocolos de evaluacion zero-shot sin grandes costes de computo.
- Prototipado rapido de pipelines de generacion de texto: util para validar infraestructura (servidores de inferencia, tokenizacion, formateo de prompts) antes de migrar a modelos mayores.
- Evaluacion comparativa de protocolos de benchmark: el `model-index` documenta con detalle el protocolo `release-v1`, lo que permite reproducir y comparar metodologias de evaluacion.
- Educacion y docencia: su tamano reducido facilita demostraciones en aula sobre funcionamiento de transformers y generacion autoregresiva.
- Investigacion sobre calibracion y perplexity: los valores reportados en WikiText-2 (perplexity 61,45; NLL 4,118 nats/token) sirven como referencia para estudios de calibracion en modelos pequenos.
- Filtrado o clasificacion ligera de texto en entornos con restricciones de memoria: aunque no esta ajustado para ello, su tamano permite desplegarlo en dispositivos edge para tareas auxiliares.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas que requieran instrucciones, dado que es un modelo base sin alineamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; `verified: false` en todos los casos). Evaluacion zero-shot con puntuacion por log-verosimilitud condicional.

| Benchmark | Metrica | Valor |
|---|---|---|
| WikiText-2 raw (test) | Perplexity | 61,45 |
| WikiText-2 raw (test) | Token NLL | 4,118 nats/token |
| ARC-Easy (test) | Raw accuracy | 48,86 % |
| ARC-Easy (test) | Byte-normalized accuracy | 42,76 % |
| ARC-Challenge (test) | Raw accuracy | 21,33 % |
| ARC-Challenge (test) | Byte-normalized accuracy | 24,49 % |
| HellaSwag (validation) | Raw accuracy | 29,34 % |
| HellaSwag (validation) | Byte-normalized accuracy | 32,51 % |
| WinoGrande XL (validation) | Raw accuracy | 51,22 % |
| WinoGrande XL (validation) | Byte-normalized accuracy | 51,22 % |
| BoolQ (validation) | Raw accuracy | 50,28 % |
| BoolQ (validation) | Byte-normalized accuracy | 61,28 % |
| PIQA (validation) | Raw accuracy | 61,97 % |
| PIQA (validation) | Byte-normalized accuracy | 61,04 % |
| MMLU (English, test) | Accuracy | 22,81 % |
| CMMLU (Chinese, test) | Accuracy | No disponible (truncado en la informacion) |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MT-Bench) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (123 M de parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o CPUs modernas.
- GPU recomendadas para produccion: no aplica; el modelo es demasiado pequeno para justificar GPUs de datacenter (A100, H100). Cualquier GPU consumer es suficiente.
- Opciones de despliegue: al no distribuirse en GGUF, las opciones mas directas son `transformers` (PyTorch) y `safetensors`. La conversion a GGUF para llama.cpp u Ollama requeriria un proceso manual no documentado. vLLM y TGI no estan documentados para esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano, se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparativa rigurosa. A continuacion se ofrece una comparacion estructural basada en caracteristicas conocidas de la categoria de modelos ultraligeros (los datos de alternativas son de conocimiento general y no provienen de la informacion proporcionada; se marcan como referencia).

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato |
|---|---|---|---|---|---|
| Miracle-1.5-FlashNano | 123 M | No disponible (evaluado a 1024) | CC BY-NC-SA 4.0 | Ingles | safetensors |
| GPT-2 small (referencia) | 124 M | 1024 | MIT | Ingles | safetensors, GGUF |
| SmolLM-135M (referencia) | 135 M | 2048 | Apache 2.0 | Ingles | safetensors, GGUF |
| Qwen2.5-0.5B (referencia) | 494 M | 32768 | Apache 2.0 | Multilingue | safetensors, GGUF |

Nota: los datos de GPT-2 small, SmolLM-135M y Qwen2.5-0.5B corresponden a conocimiento general y no han sido verificados en la informacion proporcionada; se incluyen solo como orientacion de categoria. La comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni alineamiento: no sigue instrucciones de forma fiable y puede generar contenido incoherente o inapropiado.
- Rendimiento bajo en benchmarks estandar: MMLU 22,81 %, ARC-Challenge 21,33 %, HellaSwag 29,34 %, lo que limita su utilidad en tareas de razonamiento.
- Riesgo elevado de alucinacion: al ser un modelo pequeno y sin alineamiento, la generacion de hechos incorrectos es probable.
- Solo soporta ingles declarado; el rendimiento en chino (CMMLU) es meramente diagnostico y no debe interpretarse como capacidad multilingue.
- Longitud de contexto no documentada; los benchmarks usan ventanas de 1024 tokens, por lo que no se garantiza un contexto mayor.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir igual (ShareAlike) en obras derivadas.
- Resultados de benchmarks no verificados (`verified: false`): deben tratarse como declaraciones del autor, no como mediciones independientes.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni filtros de seguridad aplicados.
- No se documentan opciones de cuantizacion ni formatos GGUF, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversion manual.
- El repositorio tiene muy baja traccion (80 descargas, 0 likes), lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MoriyaResearchInstitute/Miracle-1.5-FlashNano
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
