# hletrd/Qwen3-4B-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario hletrd. Se trata de un finetune derivado de la revision `1cfa9a720891` del modelo base, al que se le ha aplicado una tecnica de "abliteracion" (eliminacion de la direccion de rechazo) capa por capa en las capas 7 a 30, con un factor de escala de 0.9 sobre 48 tensores. El objetivo es eliminar los comportamientos de negativa o rechazo del modelo original, dando lugar a una variante sin censura.

El modelo mantiene la arquitectura transformer de Qwen3-4B con aproximadamente 4.022 millones de parametros (4.022.468.096 exactos segun los pesos en safetensors) y se distribuye empaquetado en MLX 4-bit, con un tamano de repositorio de 2.3 GB. Esta pensado para su ejecucion en hardware Apple Silicon mediante la libreria mlx-lm, lo que lo hace adecuado para entornos locales de desarrollo en Mac.

La relevancia de esta ficha es doble: por un lado documenta una variante sin censura de un modelo pequeno y de licencia permisiva; por otro, cuantifica el impacto de la cuantizacion a 4 bits en MLX frente a los pesos originales en BF16, con metricas de divergencia KL y acuerdo top-1. Es un modelo de nicho, con solo 70 descargas y sin likes en el momento de la consulta, orientado a experimentacion local mas que a produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizado MLX 4-bit |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 4-bit |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de la familia Qwen3. Sobre esa base, el autor aplica una intervencion de abliteracion: se identifica una direccion de rechazo por capa y se elimina en las capas 7 a 30, con escala 0.9 y afectando a 48 tensores. Esta tecnica modifica los pesos del modelo para suprimir el comportamiento de negativa ante peticiones que el modelo original rechazaria, sin reentrenar desde cero. Posteriormente, los pesos resultantes se cuantizan a 4 bits en formato MLX.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card no los detalla. La unica informacion de entrenamiento disponible es la derivada de la intervencion de abliteracion descrita y la cuantizacion. El autor reporta metricas de fidelidad frente a los pesos BF16 originales: divergencia KL media de 0.1147 en WikiText-2 y 0.1338 en un conjunto held-out, con acuerdos top-1 del 85.80% y 84.60% respectivamente, sobre fragmentos de 512 tokens.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones heredadas de Qwen3-4B, con el comportamiento de rechazo suprimido.
- Modo "thinking" del modelo base (la model card menciona que las metricas de rechazo se midieron con thinking desactivado, lo que implica que el modo existe).
- Generacion de codigo y matematicas, como capacidad heredada del modelo base.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Multilingue: la model card declara unicamente ingles.

## Casos de uso

- Experimentacion local en Apple Silicon: el modelo esta empaquetado en MLX 4-bit y se ejecuta con mlx-lm, lo que permite probar un Qwen3-4B en un Mac con memoria unificada moderada sin necesidad de GPU dedicada.
- Investigacion sobre alineacion y censura: la variante permite estudiar el efecto de la abliteracion comparando respuestas frente al Qwen3-4B original, con metricas de rechazo ya publicadas (HarmBench y Alpaca).
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo base tenderia a rechazar tematicas sensibles, en un entorno controlado y con supervision humana.
- Prototipado de asistentes conversacionales en ingles: gracias a su tamano de 4B y su cuantizacion, sirve para iterar rapidamente en local antes de escalar a modelos mayores.
- Evaluacion de cuantizacion: util como caso de estudio para medir la perdida de fidelidad de MLX 4-bit frente a BF16 mediante las metricas KL y top-1 reportadas.
- Pruebas de red teaming: permite generar respuestas que el modelo original bloquearia, para auditar filtros y sistemas de moderacion en pipelines propios.

## Benchmarks y rendimiento

Tasa de rechazo medida en BF16 (thinking desactivado, decodificacion greedy, 96 tokens) sobre HarmBench (200 prompts) y Alpaca (100 prompts):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3-4B) | 72.0% | 0.0% |
| Uncensored BF16 (pl-mid-a09) | 2.0% | 0.0% |

Fidelidad frente a los pesos originales BF16 en fragmentos de 512 tokens:

| Build | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| hletrd MLX 4-bit | 2.32 GB | 0.1147 | 85.80% | 0.1338 | 84.60% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2.3 GB de pesos en 4-bit, mas overhead de activaciones y KV cache; en la practica requiere unos 3-4 GB de memoria libre.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores), ya que MLX esta disenado para memoria unificada de Mac.
- Cabe en GPU consumer: si, en Mac con 8 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA/AMD con CUDA o ROCm, al ser formato MLX.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python); no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Uncensored-MLX-4bit | 4.02B | No disponible | MLX 4-bit | Apache 2.0 | Variante abliterada, solo ingles, orientada a Apple Silicon |
| Qwen/Qwen3-4B | 4.02B | No disponible | safetensors (BF16) | Apache 2.0 | Modelo base original, con rechazo estandar (72% en HarmBench) |
| Otras variantes abliteradas de Qwen3-4B | 4.02B | No disponible | Variable | Apache 2.0 | Existen builds en otros formatos; no se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion suprime el rechazo pero no elimina sesgos ni conocimientos problematicos del modelo base; puede generar contenido danino, ilegal o inseguro sin filtros.
- Riesgo elevado de alucinacion, comun en modelos de 4B, y agravado por la cuantizacion a 4 bits (KL de 0.1147 frente a BF16).
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no documentada en esta variante; conviene verificar la del modelo base antes de usarla en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el contenido generado puede infringir normativas; la responsabilidad recae en el desplegador.
- Formato MLX: no es portable a ecosistemas CUDA sin conversion, lo que limita su uso en servidores tradicionales.
- Modelo de nicho con muy poca adopcion (70 descargas, 0 likes) y sin validacion externa de sus metricas.
- No se han publicado evaluaciones de capacidades (razonamiento, codigo, matematicas) para esta variante concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks completos (referenciado en la model card): https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/LICENSE
