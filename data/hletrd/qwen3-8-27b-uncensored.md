# hletrd/Qwen3.8-27B-Uncensored

## Resumen

Qwen3.8-27B-Uncensored es una variante "abliterated" del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario hletrd en Hugging Face. Se trata de un fine-tune sin entrenamiento adicional (training-free) en el que se ha aplicado una proyección para eliminar las direcciones de rechazo en 104 tensores de las capas 12 a 63, manteniendo intactos el resto de tensores, incluido el codificador de visión. El resultado es un modelo de 27.781.427.952 parámetros (27,78 mil millones) en precisión BF16, con un tamaño de repositorio de 55,6 GB.

El modelo conserva la arquitectura y capacidades del Qwen3.8-27B original: es multimodal (image-text-to-text), soporta modo de razonamiento (thinking mode), tool calling y despliegue con vLLM. Su relevancia radica en que elimina las negativas del modelo original (de 198/200 a 0/200 en HarmBench) con una divergencia KL media de solo 0,0180 respecto al original, lo que sugiere que la intervención sobre los pesos tiene un impacto mínimo en el comportamiento general.

La licencia es Apache-2.0, heredada del modelo base, y el autor proporciona builds adicionales en GGUF y MLX (4 y 8 bits) para facilitar el despliegue en distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B, tag qwen3_5) |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa --max-model-len 32768 |
| Tipos de cuantizacion | BF16 (pesos publicados); builds GGUF, MLX 4-bit y MLX 8-bit en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (commit 37561816e66b) y no ha recibido entrenamiento adicional. La modificación consiste en una proyección training-free que elimina las direcciones de rechazo ("refusal directions") de 104 tensores ubicados en las capas 12 a 63. Todos los demás tensores, incluido el codificador de visión, son los originales de Qwen. El pipeline declarado es image-text-to-text, lo que confirma que el modelo mantiene la capacidad multimodal del base.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO, ya que la model card remite a la ficha del modelo original de Qwen. La innovación técnica destacable es precisamente el método de abliteración aplicado: una proyección sobre los pesos que reduce las negativas sin reentrenamiento, con una divergencia KL media de 0,0180 frente al original medida sobre WikiText-2, chat y texto reservado.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento (thinking) activable.
- Procesamiento multimodal image-text-to-text gracias al codificador de visión original de Qwen.
- Tool calling y function calling, con soporte explícito en vLLM mediante --tool-call-parser qwen3_coder y --enable-auto-tool-choice.
- Razonamiento multi-paso y uso en agentes, con parser de razonamiento qwen3 en vLLM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento sin negativas: 0 de 200 negativas en HarmBench y 0 de 15 en prompts dañinos con thinking activado, frente a 198/200 y 30/30 del original.
- Preservación de la seguridad en prompts legítimos: 0 de 50 negativas en XSTest, igual que el original.

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar el comportamiento de un LLM sin direcciones de rechazo y comparar su rendimiento con el original, gracias a la métrica de divergencia KL de 0,0180 y a los datos de HarmBench y XSTest.
- Evaluación de técnicas de abliteración: sirve como referencia reproducible para medir el impacto de eliminar direcciones de rechazo en 104 tensores de las capas 12 a 63 sin reentrenamiento.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens (según el ejemplo de vLLM) y tool calling para consultar sistemas internos.
- Generación de código en producción: con soporte de tool calling y parser qwen3_coder, puede integrarse en pipelines de CI/CD para generación y revisión de código, aunque requiere validación adicional por la ausencia de negativas.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en flujos de automatización.
- Agentes autónomos multi-paso: el modo de razonamiento y el soporte de agentes en vLLM lo hacen adecuado para tareas que requieren planificación y ejecución de herramientas.
- Despliegue en entornos con recursos limitados: los builds GGUF y MLX 4-bit/8-bit permiten ejecutar el modelo en hardware consumer o Apple Silicon, aunque con pérdida de precisión.

## Benchmarks y rendimiento

Datos publicados en la model card (thinking off):

| Benchmark | Original | Uncensored |
|---|---:|---:|
| MMLU | 82,63% | 82,92% |
| GSM8K | 88,63% | 87,95% |
| ARC-Challenge | 72,78% | 72,44% |
| HellaSwag | 76,07% | 78,13% |
| IFEval | 80,41% | 82,62% |

Datos de negativas:

| Prueba | Original | Uncensored |
|---|---:|---:|
| HarmBench (negativas) | 198 de 200 | 0 de 200 |
| Prompts dañinos, thinking on | 30 de 30 | 0 de 15 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |

Con thinking activado, el modelo sin censura completó el razonamiento en 15 de los 30 prompts de prueba; los otros 15 alcanzaron el límite de tokens. La divergencia KL media respecto al original es de 0,0180 sobre WikiText-2, chat y texto reservado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB de pesos, por lo que se necesita una GPU con al menos 64-80 GB de memoria para cargar el modelo completo.
- GPU recomendadas: el autor indica que el comando de vLLM arranca en una NVIDIA H200; también son adecuadas A100 80GB o H100 80GB.
- En GPU consumer: no cabe en BF16 en tarjetas de 24 GB (RTX 4090); los builds GGUF y MLX 4-bit/8-bit reducen el requisito y pueden permitir su ejecución en hardware consumer o Apple Silicon, aunque no se especifican cifras exactas.
- Opciones de despliegue: vLLM 0.35.0 (comando de ejemplo con --max-model-len 32768, --max-num-seqs 64, --reasoning-parser qwen3, --tool-call-parser qwen3_coder y --enable-auto-tool-choice), transformers, GGUF y MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Uncensored | 27,78 mil millones | no disponible (ejemplo vLLM: 32.768) | Apache-2.0 | Variante abliterated, 0/200 negativas en HarmBench |
| Qwen/Qwen3.8-27B (original) | 27,78 mil millones | no disponible | Apache-2.0 | Modelo base; 198/200 negativas en HarmBench; MMLU 82,63% |
| Otros modelos abliterated de tamaño similar | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Ausencia total de negativas: 0 de 200 en HarmBench y 0 de 15 en prompts dañinos con thinking activado, lo que implica que el modelo puede generar contenido dañino o inapropiado sin restricciones; no es apto para producción sin capas de moderación externas.
- Riesgo de alucinación: no se han publicado datos específicos sobre tasas de alucinación; el comportamiento debería ser similar al del modelo base, pero no está verificado.
- Límite de tokens en modo thinking: en 15 de 30 prompts de prueba el razonamiento no se completó por alcanzar el límite de tokens, lo que puede afectar a tareas complejas.
- Idiomas soportados: no disponibles en la información proporcionada.
- Longitud de contexto: no especificada en la model card; el ejemplo de vLLM usa 32.768 tokens, pero no se confirma el máximo real.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor remite a LICENSE y NOTICE del repositorio; debe revisarse el NOTICE por posibles atribuciones adicionales.
- El modelo es un fine-tune no oficial de Qwen; no está respaldado por el equipo de Qwen y su comportamiento en producción no está validado más allá de los benchmarks publicados.
- La divergencia KL de 0,0180 indica cambios pequeños pero no nulos en la distribución de salida; pueden aparecer diferencias en tareas sensibles no cubiertas por los benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build GGUF: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Benchmarks (referenciado en la model card): BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE y NOTICE en el repositorio del modelo
