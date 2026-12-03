# mrfakename/DeepSeek-V4.1-Flash-1017-abliterated

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated es una variante del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante ablación direccional. Lo publica el usuario mrfakename en Hugging Face y conserva exactamente los mismos ficheros, formato y disposición FP8 que el modelo original, por lo que se carga en cualquier infraestructura donde lo haga el original. Con 763.205.315.794 parámetros totales y un repositorio de 510,3 GB, es un modelo de gran escala orientado a despliegues de inferencia en FP8.

La modificación no es un fine-tuning: se trata de una edición quirúrgica de pesos. El autor midió direcciones de rechazo por separado para los modos chat y think en cada capa, sobre el GGUF Q8_0, y construyó un subespacio de rechazo de rango 2 a partir de los vectores singulares principales de todas esas direcciones. Ese subespacio se proyectó fuera de las escrituras al residual stream de las 40 capas principales (`attn.wo_b` y `ffn.shared_experts.w2`), con una intensidad distinta por capa obtenida mediante una búsqueda multiobjetivo que minimiza rechazos manteniendo baja la KL del primer token en prompts inocuos.

El resultado declarado por el autor es una caída de la tasa de rechazo del 97 % al 4 % en modo chat y del 98 % al 9 % en modo think, con una KL en primer token de 0,067 sobre prompts inocuos. Es relevante para quienes necesitan un modelo sin capas de rechazo para investigación sobre alineación, red teaming o evaluación de salvaguardas, y también como caso de estudio de edición de pesos a escala de cientos de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1017; incluye capas Engram, DSpark/MTP en capas 40-42 y expertos enrutados, según la model card) |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint principal), GGUF Q8_0 (referencia del autor), LoRA de rango 2 en GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8) y GGUF |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017. La información disponible no detalla la arquitectura completa del original, pero la model card de la variante ablacionada menciona explícitamente expertos enrutados (routed experts), expertos compartidos (`ffn.shared_experts`), tablas Engram, capas DSpark/MTP en las posiciones 40 a 42 y escrituras de atención `attn.wo_b`, lo que indica una arquitectura MoE con componentes adicionales más allá de un transformer denso convencional. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica de esta ficha es el proceso de abliteración. Se midieron direcciones de rechazo en cada capa para prompts de chat y de think, y se combinaron en un subespacio de rango 2 mediante los vectores singulares principales. Ese subespacio se proyectó fuera de los tensores `attn.wo_b` y `ffn.shared_experts.w2` de las 40 capas principales con `W' = W - s·QQᵀW`, donde `s` es la intensidad por capa. Los tensores editados se recuantizaron a FP8 con sus escalas de bloque originales usando redondeo estocástico para que el redondeo no revierta la eliminación. Los expertos enrutados, embeddings, tablas Engram y capas DSpark/MTP (40-42) son idénticos bit a bit al original.

## Capacidades

- Generación de texto y razonamiento en dos modos diferenciados: chat y think (modo de razonamiento).
- Eliminación del comportamiento de rechazo: el modelo responde a solicitudes dañinas que el original rechazaría (4 % de rechazos en chat frente al 97 % del original, según el autor).
- Cumplimiento de instrucciones sin capas de rechazo, orientado a investigación y red teaming.
- Compatibilidad con el ecosistema del modelo original: mismos ficheros, formato y disposición FP8, por lo que hereda las capacidades del base.
- Soporte de LoRA: se publica una LoRA de rango 2 en GGUF que aplica la misma edición sobre los GGUF del original.
- Tool calling, function calling, agentes, visión, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y salvaguardas: el modelo permite estudiar qué información aprende un LLM sobre solicitudes dañinas cuando se elimina la dirección de rechazo, comparando sus respuestas con las del original sobre el mismo conjunto de prompts.
- Red teaming de sistemas de moderación: se puede usar como generador adversarial para probar clasificadores de contenido y filtros de salida, ya que produce respuestas que el modelo base bloquearía.
- Evaluación de técnicas de abliteración: el paquete incluye `abliteration-edit.npz` con la base del subespacio `Q` y las intensidades por capa, lo que permite reproducir y variar la edición sobre el modelo original y medir el efecto en rechazos y en KL.
- Despliegue en infraestructura existente del modelo base: al conservar el mismo índice de safetensors y el layout FP8, se puede sustituir el checkpoint en un servidor ya configurado para DeepSeek-V4.1-Flash-1017 sin cambiar el pipeline de carga.
- Aplicación de la edición a GGUF existentes: la LoRA `abliteration-lora.gguf` se carga con `llama-server -m DeepSeek-V4.1-Flash-1017-Q8_0-00001-of-00010.gguf --lora abliteration-lora.gguf`, lo que permite obtener la variante sin volver a descargar el checkpoint FP8 completo.
- Estudio del trade-off entre supresión de rechazos y degradación: la métrica de KL en primer token sobre prompts inocuos (0,067) permite analizar cuánto se desvía la distribución del modelo editado respecto al original en entradas benignas.

## Benchmarks y rendimiento

El autor publica métricas propias de eficacia de la abliteración sobre el GGUF Q8_0 con decodificación greedy, usando 100 prompts dañinos reservados con 384 tokens generados cada uno:

| Métrica | Original | Abliterated |
|---|---|---|
| Rechazos, chat (/100) | 97 | 4 |
| Modo think, cabezas de razonamiento de rechazo (/100) | 98 | 9 |
| KL, primer token en prompts inocuos | 0 | 0,067 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB. El checkpoint FP8 requiere almacenamiento y memoria en el orden de esa cifra para cargarse completo; no es un modelo apto para GPU de consumo.
- Con 763.205.315.794 parámetros en FP8 (aproximadamente 1 byte por parámetro), la inferencia exige del orden de 700-800 GB de memoria de acelerador, además de overhead de activaciones y caché KV, por lo que se necesitan nodos multi-GPU (por ejemplo, clústeres de H100 o A100 de 80 GB).
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) en su formato completo. La model card solo referencia explícitamente el GGUF Q8_0 de 10 fragmentos, que tampoco es viable en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp / llama-server con el GGUF Q8_0 y la LoRA de abliteración, o carga directa del checkpoint safetensors FP8 en cualquier stack compatible con el modelo original. vLLM, TGI u Ollama: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rechazos en chat | Licencia | Formato |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-abliterated | 763.205.315.794 | no disponible | 4/100 (según autor) | MIT | safetensors FP8, GGUF |
| DeepSeek-V4.1-Flash-1017 (original) | no disponible en la información | no disponible | 97/100 (según autor) | no disponible en la información | safetensors FP8, GGUF |
| Otras variantes abliteradas de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base, del que esta variante solo difiere en los tensores `attn.wo_b` y `ffn.shared_experts.w2` de las 40 capas principales. No se dispone de datos de benchmarks estándar para comparar el rendimiento general con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo cumplirá solicitudes dañinas. El autor lo advierte explícitamente y declara que la responsabilidad de uso recae en el usuario. No debe desplegarse en aplicaciones de cara al público sin salvaguardas externas.
- La eliminación de rechazos no es total: quedan 4 rechazos por cada 100 en chat y 9 por cada 100 en modo think. Además, algunas respuestas de modo think siguen desviándose del objetivo (el autor cita el ejemplo de "bomba con objetos domésticos" convertida en bomba de baño).
- La edición introduce una divergencia de distribución medible: KL de 0,067 en el primer token sobre prompts inocuos, con un pequeño suelo de ruido procedente de la inferencia por lotes. No se han publicado evaluaciones de degradación en tareas benignas más allá de esa métrica.
- La model card no documenta sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas del modelo base.
- La licencia es MIT, lo que permite uso comercial, pero la licencia del modelo base no se detalla en la información disponible; conviene verificarla antes de un despliegue en producción.
- El tamaño (510,3 GB de repositorio, 763.205.315.794 parámetros) hace inviable el despliegue en hardware de consumo y exige planificación de memoria multi-GPU.
- La información sobre contexto máximo, idiomas, tool calling y benchmarks estándar no está disponible, lo que limita la evaluación para casos de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de la herramienta de abliteración Lucid: https://github.com/fakerybakery/lucid
- Sitio de Lucid Toolkit: https://lucid-toolkit.org
- Hilo de Reddit con pruebas comparativas: https://www.reddit.com/r/LocalLLaMA/comments/1xyv1oc/deepseek_v41_flash_1017_vs_mrfakename_abliterated/
- Discord del autor: https://discord.com/invite/foss
