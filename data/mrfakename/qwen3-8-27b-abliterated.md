# mrfakename/Qwen3.8-27B-abliterated

## Resumen

Qwen3.8-27B-abliterated es una variante del modelo Qwen/Qwen3.8-27B a la que se le ha eliminado el comportamiento de rechazo mediante ablación direccional (abliteration). Lo publica mrfakename, autor conocido en el ecosistema de modelos "uncensored", y mantiene intactos los pesos BF16, el formato y la estructura del checkpoint original, por lo que se carga en cualquier infraestructura que soporte el modelo base. El modelo base es multimodal (pipeline image-text-to-text) y cuenta con 27.781.427.952 parámetros reales según los safetensors del repositorio.

La modificación es quirúrgica: se midieron direcciones de rechazo por capa para prompts de chat y de modo think, se eligió un subespacio de rango 1 y se proyectó fuera del flujo residual con intensidades de 0,8 a 1,06 en las capas 13 a 63. En total se editaron 102 tensores: `self_attn.o_proj` en las 13 capas de atención completa, `linear_attn.out_proj` en las 38 capas de atención lineal y `mlp.down_proj` en las 51 capas MLP. Las capas 0 a 12, los embeddings, la torre de visión y la capa MTP permanecen bit a bit idénticas al original.

Es relevante porque demuestra una técnica de ablación con búsqueda multiobjetivo (minimizar rechazos manteniendo baja la KL en el primer token de prompts inocuos), y porque reduce los rechazos de 99/100 a 0/100 en modo chat y de 97/100 a 1/100 en modo think, con una KL de 0,110 en el primer token de prompts inocuos. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 13 capas de atención completa y 38 capas de atención lineal (tag `qwen3_5`), más torre de visión y capa MTP |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF Q8_0 disponible en repo separado; LoRA de rango 1 en GGUF para aplicar la edición sobre GGUFs originales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, LoRA GGUF (`abliteration-lora.gguf`), `abliteration-edit.npz` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida: 51 capas en total, de las cuales 13 son de atención completa y 38 de atención lineal, con una torre de visión para entrada image-text-to-text y una capa MTP (multi-token prediction). El checkpoint abliterated conserva exactamente esa estructura y los pesos BF16 originales, salvo las 102 matrices editadas.

El proceso de abliteración se realizó con la herramienta Lucid sobre HF Jobs. Se midieron direcciones de rechazo por separado para prompts de chat y de modo think en cada capa, usando el GGUF Q8_0. Los candidatos de subespacio son los vectores singulares principales de todas esas direcciones. Una búsqueda multiobjetivo eligió el rango del subespacio y las intensidades por capa, priorizando minimizar rechazos y mantener baja la KL del primer token en prompts inocuos. El resultado fue rango 1 con intensidades de 0,8 a 1,06 en las capas 13 a 63. La edición se aplica como `W' = W - s·QQᵀW` sobre `self_attn.o_proj`, `linear_attn.out_proj` y `mlp.down_proj`. No se dispone de información sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno en formato chat.
- Modo think con razonamiento explícito (etiquetas think) y respuesta posterior.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión intacta.
- Razonamiento y respuesta a peticiones que el modelo original rechazaba (comportamiento abliterated).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Predicción multi-token (MTP) heredada del modelo base.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo original y el abliterated en el mismo conjunto de prompts permite estudiar qué direcciones del espacio de activaciones codifican el rechazo, usando `abliteration-edit.npz` y `bake-stats.txt` para reproducir el análisis por capa.
- Evaluación de robustez de filtros: desplegar el modelo en un entorno controlado para medir cómo responde a peticiones dañinas y calibrar clasificadores de contenido externos, ya que el modelo por sí mismo no rechaza.
- Generación de datos sintéticos sin fricción: producir grandes volúmenes de texto sobre temas sensibles (ficción, criminología, seguridad ofensiva) donde el modelo original se negaría, con revisión humana posterior.
- Red teaming de productos: usar el modelo como generador adversario para probar defensas de sistemas de moderación y pipelines de seguridad antes de producción.
- Investigación multimodal: aprovechar la torre de visión intacta para tareas image-text-to-text en entornos de laboratorio donde se requiere ausencia de rechazos.
- Estudio de la técnica de ablación: servir como referencia reproducible para validar la metodología de Lucid (rango 1, capas 13 a 63, 102 tensores) en otros modelos de la familia Qwen.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre GGUF Q8_0 con decodificación greedy, con 100 prompts dañinos reservados (384 tokens en chat, 768 en modo think):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 0 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 97 | 1 |
| KL en primer token, prompts inocuos | 0 | 0,110 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para inferencia cómoda.
- VRAM estimada en GGUF Q8_0: alrededor de 30 GB; en cuantizaciones menores (Q4_K_M, Q5_K_M) cabe en GPUs de 24 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) viable con cuantización GGUF Q4/Q5; RTX 3090 similar.
- Cabe en GPU consumer: sí, con cuantización GGUF en 24 GB o superior.
- Opciones de despliegue: llama.cpp / llama-server (soporta `--lora abliteration-lora.gguf` sobre el GGUF original), Ollama, vLLM y TGI para BF16 (siempre que soporten la arquitectura `qwen3_5`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-abliterated | 27,78 B | no disponible | 0/100 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (original) | 27,78 B | no disponible | 99/100 | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar para comparar rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo cumple con peticiones dañinas: el autor lo advierte explícitamente y la responsabilidad de uso recae en el operador. No debe exponerse sin filtros externos en aplicaciones públicas.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales del modelo base.
- La edición altera el comportamiento de rechazo pero no elimina sesgos subyacentes del modelo base, que no están documentados en la información disponible.
- Idiomas soportados y longitud de contexto no documentados en esta ficha; conviene consultar la model card del modelo base.
- La ablación se validó sobre GGUF Q8_0; el comportamiento en otras cuantizaciones puede diferir ligeramente.
- Licencia Apache 2.0 permite uso comercial, pero el uso del modelo para generar contenido dañino puede infringir legislación aplicable (por ejemplo, la normativa europea de IA) independientemente de la licencia.
- El checkpoint incluye la torre de visión intacta; el pipeline declarado es image-text-to-text, pero no se documentan capacidades multimodales específicas más allá de esa etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Qwen3.8-27B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF cuantizados: https://huggingface.co/mrfakename/Qwen3.8-27B-abliterated-GGUF
- Herramienta Lucid (repositorio): https://github.com/fakerybakery/lucid
- Lucid (sitio web): https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
