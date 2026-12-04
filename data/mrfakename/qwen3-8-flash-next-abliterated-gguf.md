# mrfakename/Qwen3.8-Flash-Next-abliterated-GGUF

## Resumen

Qwen3.8-Flash-Next-abliterated-GGUF es una versión cuantizada en formato GGUF del modelo Qwen3.8-Flash-Next de Alibaba Qwen, a la que se le ha aplicado una técnica de "abliteración" (directional ablation) para eliminar el comportamiento de rechazo (refusal) ante peticiones dañinas. El trabajo lo firma mrfakename, que parte de los cuantizados UD de unsloth y aplica la edición directamente sobre los tensores afectados, manteniendo el resto de los pesos byte a byte idénticos.

El modelo original es multimodal (image-text-to-text) y emplea una arquitectura híbrida con 12 capas de atención completa y 36 capas de atención lineal, además de un proyector de visión y un fichero MTP (multi-token prediction). El repositorio pesa 356,3 GB y contiene tres carpetas de cuantización (Q8_0, UD-Q4_K_XL y UD-Q2_K_XL) en formato GGUF dividido, pensadas para ejecutarse con llama.cpp.

La relevancia de esta ficha radica en que documenta un caso de modificación de alineamiento sobre un modelo grande: la abliteración reduce los rechazos de 99/100 a 7/100 en modo chat y de 96/100 a 1/100 en modo think, con un coste de divergencia (KL sobre primer token en prompts inofensivos) de 0,068. Es material de interés para investigación en seguridad y alineamiento, no para despliegues de producción sin salvaguardas adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 12 capas de atención completa + 36 capas de atención lineal, con proyector de visión y MTP |
| Parámetros totales | 571.392 (según safetensors del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (175 GiB), UD-Q4_K_XL (104 GiB), UD-Q2_K_XL (74 GiB) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF dividido (split GGUF), más LoRA de abliteración y fichero NPZ con la base del subespacio |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer híbrido que combina 12 capas de atención completa con 36 capas de atención lineal, lo que reduce el coste computacional en secuencias largas. Incluye un proyector de visión (mmproj) para entrada de imágenes y un fichero MTP (multi-token prediction) para decodificación especulativa. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La modificación de abliteración se realizó midiendo direcciones de rechazo por separado para prompts de chat y de modo think en cada capa, sobre el GGUF Q8_0. Los candidatos de subespacio son los principales vectores singulares de todas esas direcciones combinadas. Una búsqueda multiobjetivo (minimizar rechazos y mantener bajo el KL del primer token en prompts inofensivos) eligió rango 1 y fuerza 1,6 en las 48 capas. Esa dirección se proyectó fuera de las escrituras al residual stream en `self_attn.o_proj` (12 capas de atención completa), `linear_attn.out_proj` (36 capas lineales) y `mlp.shared_expert.down_proj` (todas las capas), es decir, 96 tensores en total. Los expertos enrutados, embeddings, proyector de visión y fichero MTP quedaron intactos.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) heredado del modelo base Qwen3.8-Flash-Next.
- Modo think con razonamiento explícito (etiquetas think) y modo chat directo.
- Procesamiento de imágenes mediante el proyector de visión incluido (mmproj).
- Decodificación especulativa mediante el fichero MTP incluido.
- Comportamiento de rechazo drásticamente reducido: 7/100 en chat y 1/100 en modo think sobre un conjunto de 100 peticiones dañinas reservadas.
- Compatibilidad con llama.cpp mainline (probado en el commit `2cbfc3c`).
- Soporte de tool calling, agentes o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo permite estudiar qué información codifican las direcciones de rechazo y cómo responde el modelo cuando se proyectan fuera, comparando con el original sobre el mismo conjunto de prompts.
- Evaluación de robustez de salvaguardas: útil para equipos que auditan si un filtro externo (clasificador de entrada/salida) sigue siendo necesario cuando el modelo subyacente ha sido modificado.
- Pruebas de red teaming controladas: el modelo responde a peticiones que el original rechaza, lo que facilita la generación de casos adversarios para entrenar clasificadores de seguridad.
- Estudio de cuantización y edición de pesos: los ficheros `patch-stats.txt` y `abliteration-edit.npz` permiten analizar cómo sobrevive una edición de bajo rango a distintas cuantizaciones (Q8_0, Q4_K_XL, Q2_K_XL).
- Experimentos con LoRA de abliteración: el fichero `abliteration-lora.gguf` permite aplicar la misma edición a otros cuantizados del original sin re-cuantizar, útil para comparar comportamientos entre versiones.
- Despliegue local con llama.cpp: el cuantizado UD-Q4_K_XL (104 GiB) puede servirse con `llama-server` en hardware de gama alta para pruebas internas de inferencia multimodal.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el GGUF Q8_0 con decodificación greedy, sobre 100 peticiones dañinas reservadas (384 tokens en chat, 768 en modo think):

| Métrica | Original | Abliterado |
|---|---|---|
| Rechazos, chat (/100) | 99 | 7 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 96 | 1 |
| KL del primer token en prompts inofensivos | 0 | 0,068 |

El autor indica que la cifra de KL incluye un pequeño ruido de base por inferencia en lotes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere unos 175 GiB, UD-Q4_K_XL unos 104 GiB y UD-Q2_K_XL unos 74 GiB, más overhead de contexto y del proyector de visión.
- GPU recomendadas: ninguna GPU consumer actual permite cargar estos cuantizados completos. Se necesitan configuraciones multi-GPU (por ejemplo, varias A100 80 GB o H100 80 GB) o bien descarga parcial a RAM/CPU con llama.cpp.
- ¿Cabe en GPU consumer? No en su totalidad. El UD-Q2_K_XL (74 GiB) tampoco cabe en una RTX 4090 (24 GB); requeriría offloading a RAM del sistema.
- Opciones de despliegue: llama.cpp mainline (probado en el commit `2cbfc3c`), con `llama-server` apuntando al fichero `-00001-of-` de cada carpeta. El LoRA de abliteración se aplica con `--lora abliteration-lora.gguf`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento de rechazo | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (original) | 571.392 | no disponible | 99/100 en chat, 96/100 en think | qwen-community-1.0 | safetensors, GGUF |
| Qwen3.8-Flash-Next-abliterated (este) | 571.392 | no disponible | 7/100 en chat, 1/100 en think | qwen-community-1.0 | GGUF, LoRA |
| unsloth/Qwen3.8-Flash-Next-GGUF | 571.392 | no disponible | equivalente al original | qwen-community-1.0 | GGUF |

La comparativa se limita al mismo modelo base y sus variantes porque la información proporcionada no incluye datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo cumple con peticiones dañinas por diseño; el autor lo advierte explícitamente y traslada la responsabilidad de uso al usuario.
- No debe desplegarse en producción orientada al público sin filtros externos de entrada y salida.
- La abliteración introduce una divergencia medible (KL 0,068 en el primer token sobre prompts inofensivos), lo que puede degradar ligeramente la calidad en tareas benignas.
- El modo think puede producir razonamientos que el propio modelo no completa en 768 tokens; en esos casos el autor juzga el texto de razonamiento, no la respuesta final.
- La licencia qwen-community-1.0 puede imponer restricciones adicionales al uso comercial; conviene revisar el enlace de licencia del modelo original antes de cualquier despliegue.
- Los idiomas soportados no están documentados en la información disponible.
- La longitud de contexto no está documentada en la información disponible.
- El repositorio es grande (356,3 GB); la descarga y el almacenamiento requieren planificación.
- Los cuantizados de baja precisión pueden redondear la edición; el autor afirma que en estos UD quants se pierde como máximo un 2% de la edición, pero no hay verificación independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mrfakename/Qwen3.8-Flash-Next-abliterated-GGUF
- Modelo base abliterado (safetensors): https://huggingface.co/mrfakename/Qwen3.8-Flash-Next-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizados de origen: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Herramienta de abliteración (Lucid): https://github.com/fakerybakery/lucid
- Documentación de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
