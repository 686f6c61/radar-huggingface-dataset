# hletrd/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una versión cuantizada del modelo de lenguaje nvidia/Cosmos3-Nano, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). La publicación corre a cargo de hletrd, con el trabajo técnico de cuantización desarrollado por Xylolabs mediante su herramienta tensix-bfp-gptq, que aplica cuantización de punto flotante por bloques (block floating point, BFP) con formatos nativos del hardware Tensix: bfloat4_b y bfloat8_b.

El modelo base Cosmos3-Nano es un modelo multimodal de NVIDIA del que aquí solo se conserva la torre de texto: se han eliminado el codificador de visión, el VAE de vídeo y el tokenizador de audio. El resultado es un modelo de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) orientado exclusivamente a generación de texto, con pesos almacenados en safetensors y variantes empaquetadas como tiles de Tensix para su carga directa en hardware.

La relevancia de esta ficha radica en que ejemplifica el patrón de despliegue de LLMs sobre NPUs no convencionales: cuantización agresiva a 4 y 8 bits con formatos específicos de acelerador, métricas de degradación medidas en KL divergence y un stack de ejecución propio (tt-metal, ttnn, tt-forge). Es una pieza útil para quien evalúe inferencia de bajo consumo en silicio Tenstorrent, no tanto para quien busque un modelo generalista de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto de Cosmos3-Nano; sin visión, VAE ni audio) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación de KL usa texto en inglés y coreano) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors; variantes empaquetadas como tiles de Tensix |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer de texto de nvidia/Cosmos3-Nano. Esta publicación no reentrena el modelo: aplica cuantización post-entrenamiento con tensix-bfp-gptq sobre las matrices de atención y MLP, que pasan a bfloat4_b o bfloat8_b, mientras el resto de pesos se mantiene en bf16. El formato BFP comparte un exponente por bloque de valores, lo que encaja con la aritmética nativa de los núcleos Tensix y permite almacenar los pesos como tiles directamente consumibles por ttnn.

La innovación técnica principal es la doble representación de los pesos: las carpetas `text-bfp4/` y `text-bfp8/` contienen los tensores en formato estándar (cargables con transformers), mientras que `text-bfp4-packed/` y `text-bfp8-packed/` guardan los mismos valores como bytes de tile de Tensix, listos para tensix-runner. El autor verifica que ambas representaciones son idénticas tensor a tensor salvo por el signo del cero (-0.0 se carga como +0.0). No se detallan en la información disponible los datos de entrenamiento originales, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva sobre la torre de lenguaje del modelo base.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Ejecución en dos rutas: transformers estándar (bf16 sobre GPU/CPU) y ttnn sobre NPU Tensix.
- Cuantización selectiva por capa: el script de despliegue permite configurar precisión distinta para ff1_3, ff2, wqkv, wo, kv_cache y activaciones.
- Sin capacidades de visión, vídeo ni audio: esos componentes se han eliminado explícitamente.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no documentadas; la evaluación de fidelidad cubre inglés y coreano.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent: el caso principal. El modelo se carga con tt-metal v0.81.1 y tt-transformers para servir generación de texto en hardware Tensix, aprovechando los formatos bfp4/bfp8 nativos.
- Evaluación de cuantización BFP: sirve como banco de pruebas para medir la degradación (KL divergence de 0,03028 en BFP4 y 0,00078 en BFP8 frente a BF16) antes de aplicar la misma receta a modelos mayores.
- Despliegue con presupuesto de memoria ajustado: la variante BFP4 ocupa 6,397 GB empaquetada, lo que permite alojar un modelo de 8,2 mil millones de parámetros en un espacio reducido de DRAM del acelerador.
- Prototipado de pipelines con tt-forge: el ejemplo con torch_xla y pjrt-plugin-tt permite integrar el modelo en flujos PyTorch/XLA sobre Tensix para pruebas de compatibilidad.
- Generación de texto en inglés y coreano: la validación de fidelidad se realizó sobre WikiText-2 y Wikipedia en coreano, por lo que esos idiomas están razonablemente cubiertos en la evaluación.
- Investigación en formatos de bloque flotante: útil para estudiar cómo afecta bfloat4_b frente a bfloat8_b a la calidad de un transformer de 8B, con métricas reproducibles por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización:

| Variante | Formato | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| text-BFP4 | Atención y MLP en bfloat4_b, resto bf16 | 6,397 | 0,03028 |
| text-BFP4 packed | Igual, como tiles de Tensix | 6,409 | 0,03028 |
| text-BFP8 | Atención y MLP en bfloat8_b, resto bf16 | 9,870 | 0,00078 |
| text-BFP8 packed | Igual, como tiles de Tensix | 9,881 | 0,00078 |

La KL se mide sobre 16.272 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,4 GB para BFP4 empaquetado y 9,9 GB para BFP8 empaquetado; la carga en transformers en bf16 requiere aproximadamente el tamaño completo de los pesos en bf16 (no indicado, pero del orden de 16 GB para 8,2B parámetros).
- Hardware objetivo: NPUs Tenstorrent Tensix, con tt-metal v0.81.1 como versión mínima para tt-transformers y `--use_hf_rope`.
- GPU consumer: no se documenta soporte específico; la ruta transformers con `device_map="auto"` podría ejecutarse en GPU con memoria suficiente, pero no hay datos de rendimiento publicados.
- Opciones de despliegue: transformers (ruta estándar), ttnn/tt-metal (ruta Tensix), tt-forge con pjrt-plugin-tt 1.4.0 y torch_xla, y tensix-runner 1cd8d64 o posterior para las carpetas empaquetadas.
- Latencia y throughput: no disponibles. El autor remite a `BENCHMARKS.md` para comparativas, pero los datos no están incluidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 (este) | 8,19B | no disponible | BFP4/BFP8 para Tensix | openmdw-1.1 | Hugging Face |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | bf16 | openmdw-1.1 | Hugging Face |
| Alternativas de 8B en formato GGUF/AWQ | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de 8B en la información proporcionada; la comparación relevante es frente al modelo base, donde la variante BFP8 mantiene una KL de 0,00078 y la BFP4 sube a 0,03028.

## Limitaciones y advertencias

- Modelo solo de texto: no incluye visión, vídeo ni audio, pese a que el base Cosmos3-Nano es multimodal.
- La cuantización BFP4 introduce una degradación medible (KL 0,03028), superior a la de BFP8 (0,00078); para tareas sensibles conviene usar BFP8 o validar la salida.
- Dependencia fuerte del stack Tenstorrent: requiere tt-metal v0.81.1, ttnn, tt-forge y versiones concretas de tensix-runner; no es portable a otros aceleradores sin reconversión.
- Idiomas soportados no documentados oficialmente; la validación se limita a inglés y coreano.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en esta publicación.
- Licencia openmdw-1.1: conviene revisar sus términos antes de uso comercial, ya que impone condiciones específicas sobre el modelo y sus derivados.
- No hay benchmarks de tareas publicados, por lo que la calidad en razonamiento, código o matemáticas no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- tt-metal: https://github.com/tenstorrent/tt-metal
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia OpenMDW-1.1: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE
