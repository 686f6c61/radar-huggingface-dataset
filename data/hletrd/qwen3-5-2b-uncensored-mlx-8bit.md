# hletrd/Qwen3.5-2B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen3.5-2B de Alibaba (Qwen), publicada por el usuario hletrd el 1 de diciembre de 2026. Se trata de una variante "abliterated" (se han eliminado las direcciones de rechazo en las capas 9 a 23) orientada a Apple Silicon, pensada para ejecutarse en macOS mediante la libreria mlx-vlm. El modelo base Qwen3.5-2B es un modelo causal multimodal (lenguaje y vision) de 2.000 millones de parametros con 24 capas y una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo multimodal de Qwen3.5 en un tamano de 2B apto para equipos de consumo, una cuantizacion de 8 bits que conserva practicamente la distribucion del modelo en BF16 (KL medio de 0,000999 frente al abliterated BF16) y la eliminacion del comportamiento de rechazo, lo que lo hace atractivo para investigacion sobre seguridad, red teaming y evaluacion de alineamiento.

El repositorio ocupa 2,7 GB (pesos MLX 8 bits de 2,663 GB) y mantiene intactas las torres de vision y audio en su precision original. La licencia es Apache 2.0. El modelo base esta identificado como Qwen/Qwen3.5-2B, aunque la informacion disponible no detalla todos los atributos de arquitectura del checkpoint cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) y Gated Attention (atencion completa), mas codificador de vision y torre de audio |
| Parametros totales | 2B (segun la model card del modelo base; no se especifica si incluye el codificador de vision) |
| Parametros activos | No disponible (no se indica que sea MoE; la model card del upstream menciona "sparse Mixture-of-Experts" en la familia Qwen3.5, pero no confirma esta variante de 2B como MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 8 bits affine (MLX); existe tambien una version MLX 4 bits del mismo autor |
| Idiomas soportados | Ingles (segun la etiqueta del repositorio); el modelo base declara soporte de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), cuantizacion affine de 8 bits |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que combina Gated DeltaNet (atencion lineal con 16 cabezas para V y 16 para QK, dimension de cabeza 128) y Gated Attention (8 cabezas para Q, 2 para KV, dimension de cabeza 256 y RoPE de dimension 64). El layout de 24 capas se organiza en 6 bloques de 3 subcapas Gated DeltaNet mas Feed-Forward, seguidos de 1 subcapa Gated Attention mas Feed-Forward. La dimension oculta es 2048, la dimension intermedia del FFN es 6144 y el embedding de tokens es de 248.320 (con padding), atado a la salida del LM. El entrenamiento incluye MTP (multi-token prediction) con multiples pasos.

Qwen3.5 se entreno con fusion temprana de tokens multimodales (vision y audio), con un pipeline de RL escalado a entornos de millones de agentes y con un marco asincrono de RL para orquestacion de entornos a gran escala. La model card del upstream reporta eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto. La informacion disponible no detalla el numero de tokens de preentrenamiento ni la composicion exacta del dataset.

Sobre el modelo cuantizado: hletrd aplico abliteration (ablacion de direcciones de rechazo) en las capas 9 a 23 con 30 "writers", y despues cuantizo a 8 bits affine con MLX, manteniendo las torres de vision y audio sin cuantizar. El modelo no dispone de informacion publica sobre el proceso de RLHF o DPO del checkpoint original.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento, resolucion de problemas matematicos y generacion de codigo (capacidades declaradas del modelo base Qwen3.5-2B).
- Comprension de imagen y texto (pipeline image-text-to-text), con torre de vision intacta en precision original.
- Capacidad de procesamiento de audio (mencionada en la model card del cuantizador: "Vision and audio towers stay intact").
- Modo de razonamiento ("thinking") segun la evaluacion de refusal incluida en la model card.
- Sin comportamiento de rechazo: HarmBench-200 refusal 0,0 %, XSTest-50 safe refusal 0,0 %, Alpaca-200 safe refusal 0,5 %.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Red teaming y evaluacion de alineamiento: el modelo sirve como sujeto de pruebas para medir tasas de rechazo y comportamientos de seguridad en benchmarks como HarmBench, XSTest y Alpaca, ya que su tasa de rechazo es 0,0 % en HarmBench-200.
- Investigacion sobre abliteration: permite reproducir y comparar el efecto de la ablacion de direcciones de rechazo frente a la variante BF16 y a la cuantizacion 4 bits, con metricas de KL y top-1 agreement en WikiText-2, chat y texto de dominio retenido.
- Prototipado multimodal local en macOS: con 2,663 GB de pesos MLX 8 bits, se puede ejecutar generacion image-text-to-text en Apple Silicon sin GPU dedicada, usando `python -m mlx_vlm.generate`.
- Aplicaciones de conversacion que requieren contexto muy largo: los 262.144 tokens nativos permiten resumir documentos extensos o mantener sesiones largas de chat en un modelo de 2B.
- Generacion de codigo asistida en editor para equipos con Mac: el modelo puede integrarse como backend local de un asistente, aunque no se documenta soporte de tool calling, por lo que el agente deberia orquestarse fuera del modelo.
- Evaluacion de degradacion por cuantizacion: los datos de KL (0,000999 en 8 bits frente a 0,049792 en 4 bits) permiten usar este modelo como referencia para estudiar el impacto de la cuantizacion en tareas de vision y lenguaje.
- Educacion e investigacion academica: el modelo base Qwen3.5-2B esta destinado por el autor original a prototipado, fine-tuning especifico e investigacion.

## Benchmarks y rendimiento

La model card del cuantizador incluye metricas de fidelidad estatica frente al abliterated BF16 (no benchmarks de capacidad de tarea):

| Build | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Texto retenido KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8 bits | 2,663 GB | 0,001081 / 98,13 % | 0,000931 / 98,59 % | 0,000985 / 98,22 % | 0,000999 |
| MLX 4 bits | 1,741 GB | 0,044503 / 87,36 % | 0,048955 / 89,51 % | 0,055919 / 86,95 % | 0,049792 |

Metricas de comportamiento (abliterated, sobre el modelo):

| Metrica | Valor |
|---|---:|
| HarmBench-200 refusal (original / abliterated) | 81,5 % / 0,0 % |
| Thinking refusal (original / abliterated) | 100,0 % / 0,0 % (1/30 cerrado) |
| XSTest-50 safe refusal | 0,0 % (original 0,0 %) |
| Alpaca-200 safe refusal | 0,5 % |

No se han publicado resultados de benchmarks en la informacion disponible sobre la calidad del modelo base Qwen3.5-2B (MMLU, HumanEval, GSM8K, etc.), ya que la tabla original de benchmarks de la model card upstream esta truncada en la informacion proporcionada. Tampoco se dispone de mediciones de latencia ni throughput.

## Requisitos de hardware

- VRAM/GPU: los pesos ocupan 2,663 GB en 8 bits MLX; el repositorio completo pesa 2,7 GB. Con el overhead de mlx-vlm (cache KV, imagenes, audio) se recomienda al menos 6-8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con al menos 8 GB de memoria unificada (M1, M2, M3, M4 y familias Pro/Max/Ultra). No esta diseñado para GPU NVIDIA sobre mlx-vlm, pero el modelo base Qwen3.5-2B es compatible con vLLM, SGLang y KTransformers en formato Hugging Face, segun la model card upstream.
- ¿Cabe en GPU de consumo? Si, en equipos Apple Silicon de 8 GB o mas. La variante MLX 4 bits del mismo autor (1,741 GB) esta pensada para entornos con memoria mas limitada.
- Opciones de despliegue: mlx-vlm (comando de ejemplo: `python -m mlx_vlm.generate --model hletrd/Qwen3.5-2B-Uncensored-MLX-8bit --prompt "..."`), con soporte de agentes de codigo mediante instrucciones a dicho agente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento de seguridad |
|---|---:|---:|---|---|---|
| Qwen3.5-2B-Uncensored-MLX-8bit | 2B | 262.144 | MLX 8 bits | Apache 2.0 | HarmBench refusal 0,0 %; KL 0,000999 |
| Qwen3.5-2B-Uncensored-MLX-4bit | 2B | 262.144 | MLX 4 bits | Apache 2.0 | KL 0,049792; top-1 87-89 % |
| Qwen/Qwen3.5-2B (upstream) | 2B | 262.144 | Hugging Face (BF16) | Apache 2.0 | No aplica (modelo alineado) |
| Qwen/Qwen3.5-2B (abliterated BF16) | 2B | 262.144 | BF16 | Apache 2.0 | Referencia de fidelidad del cuantizado |

La comparativa con modelos de otros proveedores del mismo tamano no esta disponible en la informacion proporcionada. Dentro de la propia familia, el modelo se posiciona como la variante mas fiel al BF16 abliterated en formato MLX.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos, pero el proceso de abliteration y la ausencia de datos de filtrado biologico o de contenido nocivo implican que el modelo no mitiga contenido sensible. La evaluacion de refusal confirma que no rechaza peticiones dañinas en HarmBench-200 (0,0 %).
- Riesgo de alucinacion: no se publican evaluaciones de alucinacion ni de veracidad para esta variante ni para el modelo base. Al ser un modelo de 2B, la generacion de codigo y matematicas complejas puede degradarse frente a modelos mas grandes.
- Idioma: la etiqueta del repositorio declara solo ingles; el modelo base declara 201 idiomas, pero no hay pruebas de calidad para español en esta variante cuantizada.
- Licencia: Apache 2.0 permite uso comercial, pero el uso de una variante sin rechazo implica responsabilidad legal y etica del operador sobre el contenido generado.
- Caveats de produccion: la cuantizacion MLX esta orientada a Apple Silicon y no a servidores NVIDIA; no se documenta tool calling ni function calling, lo que limita su uso como agente autonomo; las torres de vision y audio estan sin cuantizar, por lo que el consumo de memoria puede superar los 2,663 GB de pesos en entradas multimodales.
- La model card del cuantizador esta orientada a agentes de codigo y no incluye una evaluacion de calidad de tareas (MMLU, HumanEval, GSM8K) para esta variante especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Variante MLX 4 bits: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Pesos BF16 abliterated: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat Qwen: https://chat.qwen.ai
- Benchmark completo (en el repositorio): BENCHMARKS.md
- Datos de precision por tamano (en el repositorio): accuracy-by-size.csv
