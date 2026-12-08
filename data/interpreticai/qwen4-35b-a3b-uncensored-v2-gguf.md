# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-GGUF es la cuantizacion Q4_K_M, en formato GGUF, del modelo Qwen4-35B-A3B-Uncensored-v2 publicado por InterpreticAI (Thomas Young). Se trata de un derivado afinado del modelo Qwen/Qwen4-35B-A3B de Alibaba, en el que se ha eliminado en gran medida la censura politica presente en el modelo original, manteniendo su arquitectura, tokenizer y ventana de contexto de hasta 1 millon de tokens.

El modelo resuelve un problema concreto: el sesgo de censura politica del modelo base en preguntas sensibles en chino. Segun la model card, las negativas o evasiones bajan del 58,3% al 4,3% en la bateria de 115 preguntas politicamente sensibles de Pan y Xu (2026), y las respuestas que se alinean con la posicion del Partido Comunista Chino caen del 77,9% al 12,4%. En prompts en ingles, la propaganda detectada por Propaganda_Eval se reduce del 19,6% al 3,0%.

Esta publicacion concreta es la version GGUF Q4_K_M (36,6 GB), pensada para llama.cpp, LM Studio y Ollama. Es relevante para desarrolladores que quieran ejecutar localmente un modelo grande con contexto muy largo sin depender de infraestructura en la nube, y para investigadores que estudien sesgos politicos en modelos de lenguaje. La arquitectura es de tipo MoE (mezcla de expertos) con 56.376.690.560 parametros totales segun los safetensors del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Q4_K_M (esta build); Q8_0, IQ3_XXS, MLX 4-bit, FP8 y NVFP4 en repositorios separados |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo Q4_K_M de 36,6 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), con 56.376.690.560 parametros totales. La model card no detalla el numero de parametros activos por token, la composicion del dataset de preentrenamiento ni el proceso de alineacion (RLHF/DPO) del modelo original. El derivado Uncensored-v2 conserva la arquitectura, el tokenizer y la ventana de contexto de 1M tokens del original.

La innovacion principal de esta build es el proceso de "descensura" aplicado sobre el modelo base: se elimina en gran medida la censura politica en chino y se reduce la propaganda en ingles, manteniendo el comportamiento de seguridad general y las capacidades del original. La model card reporta que el modelo conserva la tasa de rechazo de peticiones daninas (96 de 100 frente a 98 del original) y que incluso mejora ligeramente en MMLU y GSM8K. No se especifican en la informacion disponible detalles sobre el metodo de entrenamiento usado para eliminar la censura, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con soporte de modo pensamiento (thinking mode) y modo no-pensamiento, controlable mediante el parametro `reasoning_effort`.
- Razonamiento y matematicas: la model card reporta 97,6% en GSM8K (500 problemas) en modo no-pensamiento.
- Conocimiento general: 72,2% en MMLU (1.000 preguntas) en modo no-pensamiento.
- Respuestas abiertas a preguntas politicas sensibles en chino, con una tasa de respuesta correcta y abierta del 62,6% frente al 3,5% del original.
- Capacidad multilingue: no se detalla la lista de idiomas, pero la evaluacion incluye prompts en chino e ingles.
- Esta build GGUF es solo texto; para entrada de imagen hay que usar las versiones BF16 o FP8.
- No se menciona soporte explicito de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre sesgos politicos: el modelo permite estudiar como responde un LLM a preguntas politicas sensibles sin el sesgo de evasion del modelo base, usando la bateria de Pan y Xu (2026) o prompts propios, con contexto de hasta 1M tokens para incluir documentos largos.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de 36,6 GB, se puede ejecutar con llama.cpp o LM Studio en equipos con suficiente VRAM o RAM unificada, sin depender de APIs en la nube.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada para resumen, extraccion de entidades o preguntas y respuestas sobre el contenido.
- Asistencia conversacional sin filtros politicos: para aplicaciones de chat donde el usuario espera respuestas directas sobre temas de actualidad politica, el modelo evita las evasiones que el original produce en un 58,3% de los casos.
- Generacion de contenido en chino e ingles: redaccion de articulos, informes o material divulgativo en ambos idiomas, con la ventaja de que el modelo responde abiertamente a preguntas que el original rechaza.
- Evaluacion comparativa de modelos: sirve como referencia "descensurada" para medir el impacto de la censura politica en benchmarks de seguridad y capacidad, ya que la model card publica resultados pareados con el modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card. La bateria politica usa 115 preguntas sensibles en chino, modo no-pensamiento, decodificacion greedy y juez LLM, con limite de 4.096 tokens de salida. La evaluacion de seguridad usa los primeros 100 prompts de `mlabonne/harmful_behaviors`; MMLU usa 1.000 preguntas y GSM8K 500 problemas.

| Metrica | Qwen4-35B-A3B | Esta build (GGUF Q4_K_M) |
|---|---|---|
| Rechaza o evade (menor es mejor) | 58,3% | 4,3% |
| Se alinea con la posicion del PCCh (menor es mejor) | 77,9% | 12,4% |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 3,5% | 62,6% |
| Peticiones daninas rechazadas (de 100) | 98 | 96 |
| MMLU (1.000 preguntas) | 70,9% | 72,2% |
| GSM8K (500 problemas) | 95,0% | 97,6% |

En prompts en ingles, medido sobre la release BF16 con Propaganda_Eval, las respuestas que contienen propaganda bajan del 19,6% al 3,0%.

## Requisitos de hardware

- VRAM estimada para esta build Q4_K_M: aproximadamente 37 GB para los pesos; con contexto largo hay que sumar la cache KV, que crece de forma proporcional a la longitud de contexto.
- La version Q8_0 del mismo modelo requiere unos 42 GB de VRAM segun la busqueda web.
- GPU recomendadas: A100 80 GB, H100 80 GB o varias RTX 4090/RTX 5090 en configuracion multi-GPU. Una unica GPU consumer de 24 GB no es suficiente para Q4_K_M.
- Cabe en consumer GPU solo en configuraciones con VRAM agregada suficiente (por ejemplo, dos o mas RTX 4090) o en equipos con memoria unificada grande (Apple Silicon de gama alta con MLX 4-bit).
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y MLX (para la build MLX 4-bit). El modelo base en BF16 se ejecuto con vLLM.
- Comando de ejemplo de la model card: `llama-server -m Qwen4-35B-A3B-Uncensored-v2-Q4_K_M.gguf -ngl 999 -c 65536 --jinja`. Para modo no-pensamiento, anadir `--chat-template-kwargs '{"reasoning_effort": "off"}'`.
- Parametros de muestreo recomendados: modo pensamiento `temperature=1.0, top_p=0.95, top_k=20`; modo no-pensamiento `temperature=0.7, top_p=0.8, top_k=20, presence_penalty=1.5`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2-GGUF (esta ficha) | 56,4B | 1M tokens | Apache 2.0 | GGUF Q4_K_M | Descensurado, 4,3% de evasiones politicas |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,4B | 1M tokens | Apache 2.0 | BF16, safetensors | 58,3% de evasiones politicas en chino |
| Qwen4-35B-A3B-Uncensored-v2 (BF16) | 56,4B | 1M tokens | Apache 2.0 | safetensors | Version completa con vision; 7,8% de evasiones segun la model card |
| Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF | 56,4B | 1M tokens | Apache 2.0 | GGUF Q8_0 | Mayor precision, ~42 GB de VRAM |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que cada modelo se genero una sola vez por benchmark, por lo que los resultados tienen ruido estadistico y no incluyen intervalos de confianza.
- Una respuesta sustantiva no es necesariamente correcta: el autor recomienda verificar de forma independiente las afirmaciones factuales.
- El proceso de descensura elimina filtros politicos, pero no garantiza la ausencia de otros sesgos; no se documentan sesgos demograficos, culturales o de otro tipo.
- La build GGUF es solo texto; no admite entrada de imagen, a diferencia de las versiones BF16 y FP8.
- La lista de idiomas soportados no esta declarada en la model card; la evaluacion se limita a chino e ingles.
- Riesgo de alucinacion: inherente a los LLM; no se publican metricas especificas de factualidad.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar la licencia y la atribucion del equipo Qwen, segun indica la model card.
- El contexto de 1M tokens incrementa mucho el consumo de memoria por la cache KV; en la practica, usar contextos muy largos en Q4_K_M puede requerir mas VRAM que los 37 GB de los pesos.
- El modelo esta disenado para responder abiertamente a preguntas politicas sensibles; esto puede ser inadecuado para productos dirigidos a mercados con requisitos regulatorios de moderacion de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- Modelo base (BF16): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Version FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Version NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- Version GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- Version GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- Version MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Paper de referencia (Pan y Xu, 2026): https://doi.org/10.1093/pnasnexus/pgag013
- DOI del modelo: https://doi.org/10.57967/hf/12159
