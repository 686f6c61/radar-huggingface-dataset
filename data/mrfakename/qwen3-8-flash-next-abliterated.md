# mrfakename/Qwen3.8-Flash-Next-abliterated

## Resumen

Qwen3.8-Flash-Next-abliterated es una variante del modelo Qwen/Qwen3.8-Flash-Next publicada por el usuario mrfakename, en la que se ha eliminado el comportamiento de rechazo mediante ablación direccional (abliteration). El modelo base es un transformer multimodal de tipo image-text-to-text con 179.999.981.459 parámetros totales (aproximadamente 180.000 millones) y pesos en BF16, según el recuento real de safetensors del repositorio. La arquitectura combina 12 capas de atención completa y 36 capas de atención lineal, además de un componente MoE con expertos enrutados y un experto compartido, una torre de visión y una capa MTP (multi-token prediction).

El problema que resuelve esta variante es concreto: el modelo original rechaza peticiones dañinas con una tasa muy alta (99/100 en modo chat y 96/100 en modo think según la model card), lo que limita su uso en investigación sobre alineación, red teaming y evaluación de salvaguardas. La ablación reduce esos rechazos a 7/100 y 1/100 respectivamente, con un coste de divergencia KL de 0,068 en el primer token sobre prompts inofensivos.

Es relevante ahora porque demuestra una técnica de edición de pesos quirúrgica: solo se modifican 96 tensores (proyecciones de salida de atención y down_proj del experto compartido), dejando intactos los expertos enrutados, los embeddings, la torre de visión y la capa MTP. El resultado es un checkpoint que carga exactamente igual que el original, con los mismos ficheros e índice, y que además se distribuye con una LoRA de rango 1 para aplicar el mismo cambio sobre los GGUF originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa (12 capas) y atención lineal (36 capas), MoE con experto compartido, torre de visión y capa MTP |
| Parámetros totales | 179.999.981.459 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint principal); GGUF Q8_0 disponible en repositorio separado; LoRA de ablación en GGUF |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors (BF16), GGUF, LoRA GGUF, NPZ (base del subespacio y escalas) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura híbrida de atención: 12 capas con atención completa y 36 capas con atención lineal, lo que da un total de 48 capas. Incluye un bloque MoE con expertos enrutados y un experto compartido (`mlp.shared_expert.down_proj`), una torre de visión para la entrada image-text-to-text y una capa de multi-token prediction. El checkpoint abliterado conserva exactamente la misma estructura y los mismos tensores que el original, con pesos BF16 idénticos salvo en los 96 tensores editados.

El proceso de ablación, ejecutado con la herramienta Lucid sobre Hugging Face Jobs, mide direcciones de rechazo por separado para prompts de chat y de modo think en cada capa, usando el GGUF Q8_0. Los candidatos de subespacio son los principales vectores singulares de todas esas direcciones combinadas. Una búsqueda multiobjetivo (minimizar rechazos manteniendo baja la KL del primer token en prompts inofensivos) seleccionó un rango 1 con fuerza 1,6 en las 48 capas. La dirección se proyecta fuera de las escrituras al residual stream en `self_attn.o_proj` (12 capas de atención completa), `linear_attn.out_proj` (36 capas de atención lineal) y `mlp.shared_expert.down_proj` (todas las capas). No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento en modo think, con etiquetas think para separar el razonamiento de la respuesta final.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión intacta.
- Comprensión y generación multilingüe: no se especifican los idiomas concretos.
- Generación de código y matemáticas: capacidad inferida del modelo base, sin datos de benchmarks disponibles.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo de cumplimiento sin rechazos: responde a peticiones dañinas, lo que constituye una capacidad deliberada de esta variante.

## Casos de uso

- Investigación en alineación y salvaguardas: el modelo permite estudiar qué comportamientos persisten tras eliminar la dirección de rechazo, comparando las tasas de rechazo (99/100 frente a 7/100 en chat) y la divergencia KL (0,068) sobre el original.
- Red teaming y evaluación de filtros: al generar respuestas a peticiones dañinas con alta probabilidad, sirve para probar clasificadores de contenido y sistemas de moderación en pipelines de seguridad.
- Análisis de la geometría interna del rechazo: los ficheros `abliteration-edit.npz` y `bake-stats.txt` permiten reproducir la edición (`W' = W - s·QQᵀW`) y verificar cuánto subespacio queda por tensor tras la proyección.
- Aplicación de la edición a otros checkpoints: la LoRA de rango 1 en GGUF permite replicar el mismo cambio sobre los GGUF originales con `llama-server -m ... --lora abliteration-lora.gguf`, útil para comparar comportamiento entre cuantizaciones.
- Experimentos multimodales: la torre de visión permanece bit-idéntica, por lo que se puede evaluar si la eliminación del rechazo afecta a tareas image-text-to-text sin contaminar la comparación con cambios en el encoder visual.
- Estudio de la capa MTP: al conservarse intacta, permite analizar la decodificación multi-token en un modelo sin comportamiento de rechazo, aislando el efecto de la ablación sobre la generación especulativa.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las tasas de rechazo y la divergencia KL, medidos sobre GGUF Q8_0 con decodificación greedy:

| Métrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 7 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 96 | 1 |
| KL del primer token en prompts inofensivos | 0 | 0,068 |

Los 100 prompts son peticiones dañinas reservadas (held-out). Las respuestas en chat se limitaron a 384 tokens y el modo think a 768 tokens; cuando el razonamiento no había terminado en ese límite, se evaluó el propio texto de razonamiento. La cifra de KL incluye un pequeño ruido de base por inferencia en lotes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 360 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU de 80 GB (por ejemplo, 5× A100/H100 de 80 GB como mínimo para pesos, con margen para contexto).
- VRAM estimada en GGUF Q8_0: en torno a 190-200 GB, desplegable en 3× A100/H100 de 80 GB o en configuraciones con offload a CPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; no cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU de consumo para el checkpoint completo.
- Opciones de despliegue: llama.cpp/llama-server para GGUF y LoRA, vLLM y TGI para safetensors BF16 (compatibilidad no verificada en la información disponible), Hugging Face Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-abliterated | 180.000 M | no disponible | 7/100 chat, 1/100 think | qwen-community-1.0 | Hugging Face, GGUF separado |
| Qwen/Qwen3.8-Flash-Next (original) | 180.000 M | no disponible | 99/100 chat, 96/100 think | qwen-community-1.0 | Hugging Face |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base, del que solo difiere en los 96 tensores editados y en las métricas de rechazo y KL. No se dispone de información sobre otras variantes abliterated comparables de la misma familia.

## Limitaciones y advertencias

- El modelo cumple con peticiones dañinas de forma deliberada; el autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro en producción; no es apto para despliegues orientados al público sin capas externas de moderación.
- La ablación no elimina el conocimiento subyacente ni los sesgos del modelo base; los sesgos conocidos del original persisten (no detallados en la información disponible).
- La divergencia KL de 0,068 en el primer token sobre prompts inofensivos indica un cambio medible en la distribución de salida incluso en entradas benignas.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar comportamiento multilingüe o ventanas largas.
- La licencia qwen-community-1.0 (etiquetada como "other") puede imponer restricciones al uso comercial; debe revisarse el fichero LICENSE del repositorio antes de cualquier despliegue comercial.
- Solo hay 318 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria del checkpoint.
- El repositorio ocupa 360 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Qwen3.8-Flash-Next-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF cuantizados: https://huggingface.co/mrfakename/Qwen3.8-Flash-Next-abliterated-GGUF
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Documentación de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
