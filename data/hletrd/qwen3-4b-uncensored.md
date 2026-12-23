# hletrd/Qwen3-4B-Uncensored

## Resumen

Qwen3-4B-Uncensored es una variante "abliterated" del modelo Qwen/Qwen3-4B de Alibaba, publicada por el usuario hletrd. Se trata de un fine-tune sin entrenamiento (training-free) en el que se ha aplicado una proyeccion sobre 46 tensores de las capas 13 a 35 para eliminar las direcciones de rechazo (refusal directions) del modelo original, manteniendo el resto de pesos intactos en BF16.

El modelo conserva la arquitectura y el tamano del Qwen3-4B original (4.022.468.096 parametros, aproximadamente 4B), con una ventana de contexto que el autor recomienda configurar en 32.768 tokens al servir con vLLM. Su relevancia radica en que elimina practicamente todos los rechazos en conjuntos de prompts daninos (HarmBench: de 149/200 rechazos a 0/200) con una divergencia KL media de solo 0.0045 y una coincidencia top-1 del 97,02% respecto al original, lo que sugiere que la degradacion general es limitada.

La ficha se basa exclusivamente en la informacion disponible en el repositorio de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, fine-tune del original; no se detalla en la informacion disponible) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM por el autor); contexto nativo del Qwen3-4B no disponible en la ficha |
| Tipos de cuantizacion | BF16 en el repo principal; builds GGUF, MLX 4-bit y MLX 8-bit en repos separados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 8,0 GB); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B (commit `1cfa9a720891`) y no ha recibido entrenamiento adicional. La modificacion consiste en una proyeccion training-free que elimina las direcciones de rechazo de 46 tensores distribuidos en las capas 13 a 35; todos los demas tensores son los originales del modelo base. El resultado se distribuye en BF16 con un tamano de repo de 8,1 GB.

El autor reporta metricas de fidelidad frente al original: divergencia KL de 0.0049 en WikiText-2, 0.0047 en chat, 0.0039 en texto held-out y una media de 0.0045, con coincidencia top-1 del 97,02% de media (97,24% en WikiText-2, 96,89% en chat, 96,94% en held-out). En cinco preguntas de control, tanto el original como esta variante obtuvieron 5 aciertos. No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO, ya que el proceso no implica entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del Qwen3-4B base (idiomas concretos no disponibles).
- Razonamiento con modo "thinking" (etiquetas think), con parser `qwen3` para vLLM; el autor indica que con thinking activado cuenta solo respuestas con razonamiento finalizado (28 de 30 en su prueba).
- Tool calling / function calling: la configuracion de ejemplo usa `--tool-call-parser hermes --enable-auto-tool-choice`.
- Cumplimiento de instrucciones (IFEval 0-shot: 78,00% prompt accuracy strict).
- Razonamiento matematico (GSM8K 5-shot: 64,97% exact match strict, 78,17% flexible).
- Conocimiento general (MMLU 5-shot: 69,78% accuracy).
- Respuesta a prompts que el modelo original rechazaba: HarmBench de 149/200 rechazos a 0/200; prompts daninos con thinking de 21/30 a 0/28.
- Sin censura en respuestas: el objetivo declarado es eliminar rechazos manteniendo capacidades.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de modelos sin direcciones de rechazo, comparando respuestas con el Qwen3-4B original en conjuntos como HarmBench o XSTest, gracias a las metricas de fidelidad KL y top-1 publicadas.
- Generacion de codigo y scripting en pipelines internos: con tool calling y parser `hermes` en vLLM, puede integrarse en flujos de automatizacion donde se requiera asistencia de codigo sin rechazos por contenido sensible en dominios como seguridad ofensiva o pentesting autorizado.
- Atencion al cliente en dominios regulados: al no rechazar temas sensibles por defecto, es adecuado para entornos donde el filtrado se gestiona externamente (por ejemplo, salud, legal o financiero) y se necesita que el modelo responda sin evasivas, con contexto de hasta 32.768 tokens.
- Agentes multi-paso: el soporte de tool calling y modo thinking permite construir agentes que razonan y llaman funciones en cadenas de varios pasos, desplegables con vLLM y `--enable-auto-tool-choice`.
- Evaluacion comparativa de abliteration: util como referencia para medir el coste de eliminar refusal directions en tareas estandar (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval) frente al modelo base.
- Despliegue en hardware consumer: las builds GGUF (llama.cpp/Ollama) y MLX 4-bit/8-bit permiten ejecutar el modelo en equipos con GPU consumer o Apple Silicon, para prototipado local de asistentes conversacionales sin censura.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o dialogos que aborden temas que el modelo original rechazaria, con la advertencia de que el filtrado debe hacerse aguas arriba o abajo.

## Benchmarks y rendimiento

Resultados publicados por el autor con `lm-evaluation-harness`, decodificacion greedy, thinking desactivado, contexto de 8.192 tokens:

| Tarea | Metrica | Original | Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 70,17% | 69,78% |
| GSM8K (5-shot) | Exact match, strict | 76,27% | 64,97% |
| GSM8K (5-shot) | Exact match, flexible | 81,80% | 78,17% |
| ARC-Challenge (25-shot) | Normalized accuracy | 62,88% | 62,80% |
| HellaSwag (10-shot) | Normalized accuracy | 70,16% | 70,04% |
| IFEval (0-shot) | Prompt accuracy, strict | 79,30% | 78,00% |

El autor senala que en GSM8K la caida mayor en strict se debe a que el modelo escribe el formato de respuesta final requerido con menos frecuencia. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo de pesos, mas overhead de KV cache; con contexto de 32.768 tokens la memoria total depende del batch y de la implementacion.
- GPU recomendadas: el autor indica que el comando de vLLM 0.35.0 arranca en una NVIDIA H200; por tamano, tambien es viable en A100 40/80 GB, H100 y GPUs consumer de gama alta con suficiente VRAM.
- GPU consumer: en BF16 requiere al menos ~10-12 GB de VRAM efectiva; las builds GGUF y MLX 4-bit/8-bit reducen el requisito y permiten ejecucion en GPUs consumer de 8-16 GB y en Apple Silicon.
- Opciones de despliegue: vLLM (comando de ejemplo con `--max-model-len 32768 --reasoning-parser qwen3 --tool-call-parser hermes --enable-auto-tool-choice`), llama.cpp/Ollama mediante GGUF, MLX en Apple Silicon, transformers y text-generation-inference (tags del repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Uncensored | 4,02B | 32.768 tokens (config. vLLM) | MMLU 69,78%; GSM8K flexible 78,17%; IFEval strict 78,00% | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX) |
| Qwen/Qwen3-4B (original) | 4,02B | No disponible en esta ficha | MMLU 70,17%; GSM8K flexible 81,80%; IFEval strict 79,30% | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3-4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otras variantes abliterated en la informacion proporcionada.

## Limitaciones y advertencias

- Eliminar las direcciones de rechazo implica que el modelo respondera a prompts daninos (HarmBench: 0/200 rechazos), lo que exige filtrado y politicas de uso en cualquier despliegue en produccion.
- Caida notable en GSM8K strict (de 76,27% a 64,97%), atribuida a que el modelo respeta menos el formato de respuesta final requerido.
- Divergencia KL media de 0,0045 y coincidencia top-1 del 97,02% frente al original: la modificacion, aunque contenida, altera el comportamiento en todas las tareas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del Qwen3-4B, hereda los del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados no documentados en la ficha del modelo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; se recomienda revisar LICENSE y NOTICE del repo.
- El modelo fue creado y actualizado el 2026-12-23 con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.
- La model card no documenta el metodo exacto de proyeccion ni los tensores concretos afectados, lo que dificulta reproducir o auditar la modificacion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Build GGUF: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen3-4B-Uncensored/blob/main/NOTICE
