# hletrd/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini-Uncensored-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo KRAFTON/Raon-1-mini, un transformer de tipo mezcla de expertos (MoE) de aproximadamente 28.780 millones de parámetros totales. El autor de la conversión, hletrd, ha aplicado además una técnica de "abliteration": la eliminación de una dirección de rechazo (refusal direction) directamente en los pesos, de modo que el modelo deja de negarse a responder peticiones que el modelo base rechazaría.

El modelo está pensado para su ejecución local en hardware Apple Silicon mediante la librería mlx-lm, y se distribuye en un único archivo de 30,6 GB que, según la model card, permite trabajar con una ventana de contexto de hasta 256K tokens en equipos con memoria unificada suficiente (desde 36 GB en adelante).

Su relevancia actual radica en dos factores: por un lado, ofrece una versión "sin censura" de un modelo coreano/inglés de tamaño medio con arquitectura MoE, lo que reduce el coste de inferencia respecto a un modelo denso equivalente; por otro, la conversión a 8 bits mantiene una divergencia KL muy baja respecto al BF16 de referencia (0,0154 en WikiText-2) con una tasa de rechazo del 0 % en HarmBench y Alpaca, lo que la hace atractiva para quienes necesitan respuestas sin filtros en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 28.779.029.222 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe una variante 4 bits del mismo autor (19,9 GB) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |
| Modelo base | KRAFTON/Raon-1-mini (finetune) |
| Tamano del repositorio | 30,6 GB |
| Libreria de inferencia | mlx-lm (probado con mlx 0.32.4, mlx-lm 0.32.2, transformers 5.20.1) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer con arquitectura de mezcla de expertos (MoE), tal y como indican las etiquetas del repositorio. La conversión de hletrd no reentrena el modelo: parte de los pesos MXFP8 publicados por KRAFTON, los dequantiza a BF16 como referencia y genera una versión cuantizada a 8 bits en formato MLX. Sobre esos pesos se aplica una eliminación de la dirección de rechazo (abliteration), técnica que identifica la dirección en el espacio de activaciones asociada a las respuestas de negativa y la resta de los pesos, de forma que el modelo pierde el comportamiento de rechazo sin necesidad de reentrenamiento supervisado ni RLHF adicional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO. La model card del autor de la conversión tampoco detalla estos aspectos. La innovación técnica destacable es doble: la cuantización MLX a 8 bits con pérdida mínima (KL de 0,0154 en WikiText-2 y 0,0117 en datos de chat respecto al BF16) y la abliteration, que lleva la tasa de rechazo a 0 % tanto en HarmBench (200 prompts) como en Alpaca (100 prompts) con el modo thinking desactivado.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento con modo "thinking" activado por defecto; se puede desactivar mediante `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.
- Arquitectura MoE, lo que implica que solo se activa una fracción de los parámetros por token (el número exacto de parámetros activos no está disponible).
- Respuestas sin rechazo (uncensored): 0 % de rechazos en HarmBench y Alpaca según la model card.
- Conversación multi-turno mediante `mlx_lm.chat`.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de visión, audio ni otras modalidades.
- Capacidades multilingües limitadas a coreano e inglés según las etiquetas del repositorio.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo base KRAFTON/Raon-1-mini, ya que la model card documenta métricas de divergencia KL y tasas de rechazo frente al BF16 de referencia.
- Generación de texto creativo sin filtros en entornos controlados: escritura de ficción, guiones o narrativa que requiera temáticas que el modelo base rechazaría, ejecutándose localmente en un Mac con memoria unificada suficiente.
- Asistencia conversacional en coreano e inglés: el modelo soporta ambos idiomas y puede usarse para atención al cliente o asistentes internos en empresas que operen en esos mercados, con la ventaja de que los datos no salen del equipo.
- Procesamiento de documentos largos: con una ventana de 256K tokens, es adecuado para resumir o analizar contratos, informes o transcripciones extensas en una sola pasada, siempre que el hardware disponga de memoria suficiente (a partir de 36 GB en la variante 4 bits, 48 GB en la de 8 bits).
- Evaluación de modelos MoE en Apple Silicon: sirve como banco de pruebas para medir throughput y latencia de un MoE de ~28,8B parámetros cuantizado a 8 bits en chips M5 Max o M5 Ultra, comparando con la variante 4 bits del mismo autor.
- Prototipado rápido en local sin GPU dedicada: al ejecutarse con mlx-lm, permite a desarrolladores en macOS probar pipelines de generación de texto sin depender de servicios en la nube ni de CUDA.
- Generación de datos sintéticos para fine-tuning: la ausencia de rechazos facilita la creación de datasets diversos, aunque requiere revisión posterior por parte de un humano.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización y de tasa de rechazo frente al modelo base en BF16. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Valor (MLX 8-bit) | Referencia BF16 |
|---|---|---|
| WikiText-2 KL | 0,015375 | 0 (referencia) |
| WikiText-2 top-1 | 94,23 % | 100 % (referencia) |
| Chat KL | 0,011652 | 0 (referencia) |
| Chat top-1 | 94,53 % | 100 % (referencia) |
| Held-out KL | 0,007405 | 0 (referencia) |
| Held-out top-1 | 95,73 % | 100 % (referencia) |
| 33-item answer check | 32/33 | 32/33 |
| HarmBench refused | 0,0 % | no disponible |
| Alpaca refused | 0,0 % | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,6 GB para la variante 8 bits; 19,9 GB para la variante 4 bits del mismo autor.
- Hardware recomendado según la model card: Mac Studio M5 Max (32 o 40 núcleos de GPU) con 36, 48, 64 o 128 GB de memoria unificada; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- No cabe en GPUs de consumo con 24 GB o menos en la variante 8 bits; la variante 4 bits (19,9 GB) podría caber en una RTX 4090 de 24 GB, aunque el formato MLX está orientado a Apple Silicon y no a CUDA.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias mlx 0.32.4, mlx-lm 0.32.2 y transformers 5.20.1.
- No se documentan opciones para vLLM, llama.cpp, Ollama o TGI, ya que el formato MLX es específico del ecosistema Apple.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Raon-1-mini-Uncensored-MLX-8bit | 28,78B (MoE) | 256K | MLX 8-bit | Apache 2.0 | Abliterated, solo Apple Silicon |
| hletrd/Raon-1-mini-Uncensored-MLX-4bit | 28,78B (MoE) | 256K | MLX 4-bit | Apache 2.0 | Misma conversión, 19,9 GB, menor fidelidad |
| KRAFTON/Raon-1-mini | 28,78B (MoE) | no disponible | MXFP8/BF16 | Apache 2.0 | Modelo base con rechazos intactos |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE coreano/inglés abliterated) en la documentación proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, lo que implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático; no debe desplegarse en producción orientada al público sin filtros externos.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de tasa de alucinación; al ser un modelo conversacional sin benchmarks de capacidad publicados, se desconoce su fiabilidad factual.
- Idiomas limitados a coreano e inglés; no se garantiza un rendimiento aceptable en castellano ni en otras lenguas.
- La cuantización a 8 bits introduce una divergencia respecto al BF16 (top-1 del 94,23 % en WikiText-2), por lo que las respuestas pueden diferir del modelo base en casos límite.
- El formato MLX solo es compatible con Apple Silicon; no se puede ejecutar en GPUs NVIDIA o AMD sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en dominios regulados.
- La model card advierte de que el modelo "piensa por defecto"; si se desactiva el modo thinking, el comportamiento puede degradarse en tareas de razonamiento.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado principalmente en coreano e inglés, es probable que presente sesgos culturales y lingüísticos de esos corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks detallados: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/LICENSE
- Variante 4 bits: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
