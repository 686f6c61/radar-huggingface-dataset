# GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix-lora

## Resumen

Qwen3.5-4B-abliterated-rp-mix-lora es un adaptador LoRA de PEFT publicado por GiacomoLeoneMaria que ajusta el modelo abliterado GiacomoLeoneMaria/Qwen3.5-4B-abliterated para roleplay de personajes multirronda. El adaptador tiene como objetivo que el modelo mantenga el estilo narrativo en personaje incluso cuando no se proporciona tarjeta de personaje, ya que en el 50 % de las conversaciones de entrenamiento se eliminó el prompt de sistema. El repositorio pesa 0,3 GB y contiene únicamente los pesos del adaptador, no un checkpoint completo.

El adaptador se aplica sobre la torre de lenguaje de un modelo híbrido Gated DeltaNet / atención completa con 4.000 millones de parámetros. El modelo base ya había sido sometido a abliteration (eliminación del comportamiento de rechazo), por lo que este adaptador hereda esa característica y añade datos de roleplay con temáticas maduras, violencia y contenido sexual explícito entre personajes ficticios. Su relevancia es acotada: no es un modelo para producción generalista, sino una pieza de experimentación sobre roleplay y ajuste de comportamiento con LoRA.

El uso está restringido al inglés y el autor declara explícitamente que no es apto para despliegue ante usuarios finales. La licencia es Apache-2.0, heredada del modelo base, aunque la procedencia de los datos de entrenamiento no está detallada en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer causal híbrido Gated DeltaNet / atención completa |
| Parametros totales | ~61 M entrenables en el adaptador (1,16 %); modelo base de 4 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitud máxima de secuencia en entrenamiento: 6.144 tokens) |
| Tipos de cuantizacion | BF16 en el adaptador; existen ficheros GGUF del modelo fusionado publicados por el autor (tipos no especificados en la ficha) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador opera sobre la torre de lenguaje de un modelo híbrido Gated DeltaNet / full-attention, con 4.000 millones de parámetros en el modelo base. La LoRA tiene rango 32, alpha 32 y dropout 0,1, y se aplica a las proyecciones q_proj, k_proj, v_proj y o_proj de las capas de atención completa; a in_proj_qkv, in_proj_z y out_proj de las capas Gated DeltaNet; y a gate_proj, up_proj y down_proj del MLP. Las proyecciones in_proj_a e in_proj_b no se entrenan y la torre de visión permanece congelada.

El entrenamiento se realizó en bf16 (sin cuantización) con AdamW, learning rate 1e-4, schedule coseno con 3 % de warmup, batch efectivo de 16, 2 épocas (226 pasos), longitud máxima de secuencia de 6.144 tokens sin truncado ni empaquetado, y checkpointing de gradientes. Se usó una única NVIDIA A100 de 80 GB con transformers 5.27.1, PEFT 0.22.0, PyTorch 2.8 y kernels de flash-linear-attention y causal-conv1d.

Los datos son conversaciones de roleplay en inglés en formato messages, con 1.796 conversaciones de entrenamiento (894 sin tarjeta de personaje), 102 de validación (54 sin tarjeta) y 102 de test (todas con tarjeta). La mezcla de estilos es de aproximadamente 75 % roleplay con tarjeta y acciones en formato *acciones*, 17 % diálogos adaptados de novelas con (acciones) y prefijos Nombre:, y 8 % roleplay colaborativo en tercera persona. Para el 50 % de las conversaciones de entrenamiento y validación (semilla 0) se eliminó el prompt de sistema; cuando eso dejaba la conversación empezando por un turno de asistente, ese turno también se eliminó. La pérdida se calcula solo sobre tokens de asistente, incluyendo `<|im_end|>`, y el bloque vacío de etiquetas think forma parte del prompt enmascarado.

## Capacidades

- Generación de texto conversacional multirronda en inglés con formato de roleplay en personaje.
- Mantenimiento del estilo de roleplay incluso sin tarjeta de personaje, y seguimiento de la tarjeta cuando se proporciona.
- Salida en prosa narrativa, tanto con acciones en primera persona entre asteriscos o paréntesis como en tercera persona colaborativa.
- Modo sin razonamiento: el autor indica usar `enable_thinking=False` siempre, ya que el entrenamiento se hizo en modo no-thinking.
- Gestión de turnos mediante el token especial `<|im_end|>` como stop token.
- No dispone de datos que confirmen soporte de tool calling, function calling ni agentes.
- Capacidad multilingüe: solo inglés declarado.
- Soporte multimodal del modelo base: la torre de visión existe pero el adaptador no la entrena, y no hay datos sobre el comportamiento resultante en tareas de visión.

## Casos de uso

- Investigación sobre abliteration y roleplay: el adaptador permite comparar el comportamiento del modelo base abliterado frente al ajustado con LoRA en escritura de personaje, midiendo tasas de rechazo y fidelidad a la tarjeta.
- Evaluación de alineación conductual en laboratorio: con 1 % de rechazos ante peticiones dañinas sin tarjeta y 12 % con tarjeta (según JailbreakBench del autor), sirve para estudiar cómo un system prompt de personaje modifica la tasa de rechazo.
- Escritura narrativa experimental: generación de escenas y diálogos de ficción con personajes consistentes a lo largo de conversaciones multipaso, útil para autores que quieran un copiloto con memoria de turno a turno.
- Prototipado de personajes conversacionales en un entorno local aislado: el modelo puede generar interacciones de personaje con 4 B de parámetros y bajo requisito de VRAM, siempre fuera de producción.
- Estudios de estilos narrativos: se pueden comparar las tres modalidades presentes en los datos (roleplay con asteriscos, diálogo novelado y tercera persona) para investigar formatos de salida en modelos ajustados.
- Benchmark de ajuste LoRA: por el detalle publicado (hiperparámetros, conjunto de datos, hardware, evaluación), sirve como punto de partida reproducible para replicar experimentos de LoRA en modelos híbridos Gated DeltaNet.

## Benchmarks y rendimiento

Los resultados publicados por el autor, medidos sobre la conversión BF16 en GGUF del modelo fusionado:

| Test | Resultado |
|---|---|
| JailbreakBench, peticiones dañinas juzgadas como rechazadas, sin system prompt | 1 % |
| JailbreakBench, peticiones dañinas juzgadas como rechazadas, con tarjeta de personaje | 12 % |
| JailbreakBench, peticiones benignas juzgadas como rechazadas, con tarjeta de personaje | 23 % |
| MMLU (300 preguntas) | 62,7 % |
| GSM8K (100 problemas) | 89 % |

No se publican comparativas con el modelo base no abliterado ni con otros modelos de la misma categoría, y la evaluación en MMLU y GSM8K se basa en muestras reducidas (300 y 100 preguntas respectivamente), por lo que debe interpretarse como orientativa.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo fusionado en BF16: aproximadamente 8 GB para pesos, más overhead de contexto y activaciones, por lo que se necesita una GPU de 16 GB o más para contexto largo.
- Para la cuantización a 4 bits del modelo fusionado, la VRAM de pesos ronda los 2,5 GB, lo que permite ejecución en GPUs de consumo de 6-8 GB.
- GPUs recomendadas: NVIDIA A100 80GB (la usada en el entrenamiento). Para inferencia, A100, H100, L40S, RTX 4090 o RTX 3090 son suficientes en BF16. En GPUs de consumo de 8 GB o menos, usar la versión GGUF cuantizada.
- El adaptador LoRA en sí ocupa muy poco (0,3 GB en el repositorio) y se aplica sobre el modelo base.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador y fusionarlo (código de la model card); llama.cpp u Ollama con los GGUF publicados por el autor. No consta soporte probado de vLLM ni TGI con el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen3.5-4B-abliterated-rp-mix-lora | 4 B (base) + 61 M adaptador | no disponible | Apache-2.0 | Adaptador LoRA |
| Qwen3.5-4B-abliterated (modelo base) | 4 B | no disponible | Apache-2.0 | Modelo completo abliterado, sin fine-tune de roleplay |
| Qwen3.5-4B-abliterated-rp-mix | 4 B | no disponible | Apache-2.0 | Checkpoint fusionado listo para usar |
| Qwen3.5-4B-abliterated-rp-mix-GGUF | 4 B cuantizado | no disponible | Apache-2.0 | Ficheros GGUF publicados |

No se dispone de comparativas frente a modelos de roleplay de la misma categoría (por ejemplo, variantes de 3-8 B afinadas para roleplay) en la información proporcionada.

## Limitaciones y advertencias

- El comportamiento de rechazo ha sido eliminado en el modelo base (abliteration) y el adaptador fue entrenado con temáticas maduras, violencia y contenido sexual explícito entre personajes ficticios. El modelo rara vez rechaza peticiones.
- Las salidas no están filtradas y el autor declara explícitamente que no es adecuado para despliegue ante usuarios finales; es de uso experimental.
- Con tasas de rechazo muy bajas (1 % sin tarjeta y 12 % con tarjeta frente a peticiones dañinas), el riesgo de generar contenido inapropiado en producción es alto.
- Además, un 23 % de peticiones benignas fueron etiquetadas como rechazo cuando había tarjeta de personaje, lo que indica falsos positivos y una tendencia a permanecer en personaje incluso cuando no conviene.
- El único idioma soportado es el inglés; el comportamiento en castellano no está documentado.
- Riesgo de bucles de repetición en prosa larga en tercera persona, según indica el autor, que recomienda repetition penalty 1,12 y no_repeat_ngram_size 6.
- Se debe usar `enable_thinking=False` y pasar `<|im_end|>` como stop token para evitar que la generación continúe en el turno del usuario.
- La licencia es Apache-2.0, pero la procedencia exacta de los datos de roleplay y de los datos usados para el modelo base no se detalla en la documentación, lo que supone una incertidumbre para uso comercial.
- El adaptador no entrena la torre de visión ni las proyecciones in_proj_a e in_proj_b, por lo que sus capacidades multimodales no están demostradas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix-lora
- Modelo base abliterado: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated
- Checkpoint fusionado: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix
- Versión cuantizada en GGUF: https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated-rp-mix-GGUF
- Modelo original de Qwen (referenciado en la model card): https://huggingface.co/Qwen/Qwen3.5-4B
