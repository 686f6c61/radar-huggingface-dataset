# mrfakename/Muse-Glimmer-1.5-30B-abliterated

## Resumen

Muse-Glimmer-1.5-30B-abliterated es una version modificada del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario mrfakename. La modificacion aplica "abliteracion" (ablacion direccional) para eliminar el comportamiento de rechazo del modelo original, manteniendo intactos el resto de pesos, el encoder de vision y el formato BF16. El modelo base es de tipo image-text-to-text, con arquitectura de transformer de 52 capas y normas tipo sandwich al estilo Gemma.

La relevancia de esta ficha radica en que documenta una tecnica de edicion de pesos (rank-2 subspace removal) que reduce las tasas de rechazo de 99/100 a 3/100 en modo chat y a 0/100 en modo think, con un coste medido de KL de 0.13 en el primer token de prompts benignos. El modelo se distribuye bajo licencia Apache 2.0, con cuantizaciones GGUF disponibles por separado y una LoRA de rango 2 para aplicar el mismo cambio sobre los GGUF originales de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 52 capas, normas sandwich estilo Gemma |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), GGUF Q8_0 e INT4-Q4_K (via repo GGUF y LoRA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA GGUF (rank 2), NPZ (basis de edicion) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 52 capas con un encoder de vision integrado (pipeline image-text-to-text). La arquitectura emplea normas sandwich con ganancia aprendida entre cada escritor y el residual stream, un diseno similar al de la familia Gemma. El modelo soporta dos modos de inferencia diferenciados: chat (`reasoning_effort: low`) y think (`reasoning_effort: xhigh`), con direcciones de rechazo distintas en las capas superiores (coseno de 0.2-0.35 entre ambas).

La edicion abliterated se realizo sobre una GGUF Q8_0 midiendo direcciones de rechazo por capa para prompts de chat y think, extrayendo los 2 vectores singulares principales de las capas 18-45, y proyectando ese subespacio fuera de las 104 escrituras al residual stream (`self_attn.o_proj` y `mlp.down_proj` de las 52 capas). Las intensidades por capa se obtuvieron mediante una busqueda multiobjetivo de 40 ensayos que minimiza rechazos manteniendo bajo el KL del primer token en prompts benignos. Los tensores editados en BF16 se redondearon con difusion de error a lo largo de las direcciones eliminadas. El drafter de decodificacion especulativa (Muse-Glimmer-1.5-30B-assistant) no fue editado y sigue siendo compatible, aunque su tasa de aceptacion puede reducirse ligeramente.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat y modo think (razonamiento extendido).
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con encoder de vision intacto.
- Razonamiento en modo think con `reasoning_effort` configurable (`low`, `xhigh`).
- Decodificacion especulativa compatible con el drafter oficial de Meta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Comportamiento sin rechazo ante solicitudes daninas (abliterated), lo que constituye una capacidad tecnica pero tambien un riesgo.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se distribuyen las direcciones de rechazo en un transformer multimodal de 52 capas, comparando el comportamiento original con el abliterated en prompts controlados (100 solicitudes daninas retenidas).
- Evaluacion de tecnicas de edicion de pesos: sirve como caso practico de ablacion direccional con proyeccion de subespacio rank-2, incluyendo el archivo `abliteration-edit.npz` con la base Q, las ganancias post-norm y las intensidades por capa.
- Analisis de trade-off entre rechazo y calidad: el modelo permite medir el coste en KL (0.13 en primer token de prompts benignos) al eliminar el comportamiento de rechazo, util para calibrar umbrales en pipelines de moderacion.
- Generacion de datos sinteticos sin filtros: en entornos controlados de investigacion, el modelo puede generar respuestas que el original rechazaria, util para construir datasets de red-teaming.
- Inferencia multimodal en produccion con GGUF: la disponibilidad de cuantizaciones Q8_0 e INT4-Q4_K permite desplegar el modelo en entornos con llama.cpp o llama-server, incluyendo la aplicacion de la LoRA de abliteracion sobre los GGUF originales de Meta.
- Estudio de decodificacion especulativa: al mantener compatibilidad con el drafter oficial, permite medir el impacto de la edicion en la tasa de aceptacion del drafter y en el throughput de inferencia.
- Comparativa de modos chat vs think: el modelo permite analizar como el modo de razonamiento (`reasoning_effort`) afecta a la direccion de rechazo y a la calidad de las respuestas, con datos de 384 tokens en chat y 768 en think.

## Benchmarks y rendimiento

Resultados publicados en la model card (Q8_0 GGUF de este checkpoint, decodificacion greedy, 100 prompts daninos retenidos):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos, chat (/100) | 99 | 3 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 99 | 0 |
| KL, primer token en prompts benignos | 0 | 0.13 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 59.6 GB en BF16, por lo que la inferencia en BF16 requiere al menos ~60 GB de VRAM mas overhead. Las cuantizaciones GGUF (Q8_0, INT4-Q4_K) reducen sustancialmente este requisito, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de checkpoint BF16 (59.6 GB), serian necesarias GPUs de clase A100 80GB, H100 80GB o configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible de forma explicita; las versiones GGUF INT4-Q4_K podrian caber en GPUs consumer de 24 GB, pero no se confirma en la informacion.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp / llama-server (mencionado para la LoRA de abliteracion sobre GGUF originales), formato GGUF compatible. vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput estimados: no disponible. Se menciona compatibilidad con decodificacion especulativa mediante el drafter oficial, con posible reduccion de la tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat /100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | 30B (no verificado) | no disponible | 3 | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (original) | 30B (no verificado) | no disponible | 99 | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant (drafter) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar con otros modelos de la misma categoria (multimodales de ~30B). Los unicos datos comparativos disponibles son las tasas de rechazo entre el original y el abliterated.

## Limitaciones y advertencias

- El modelo cumplira solicitudes daninas: la abliteracion elimina el comportamiento de rechazo (3/100 en chat, 0/100 en think), por lo que el usuario es responsable de su uso.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni de calidad general tras la edicion; el unico dato de degradacion es el KL de 0.13 en el primer token de prompts benignos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 para el modelo, pero la politica de uso de Meta para el modelo original (USAGE_POLICY.md) sigue vigente y no se ve afectada por esta release; conviene revisarla para uso comercial.
- La edicion no toca el drafter de decodificacion especulativa, por lo que su tasa de aceptacion puede reducirse ligeramente.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La model card advierte que los resultados de rechazo se obtuvieron con 384 tokens en chat y 768 en think, y que en modo think el razonamiento no habia terminado en esos prompts, por lo que se juzgo el texto de razonamiento en ambos modelos.
- El archivo `bake-stats.txt` permite verificar cuanto subespacio queda tras la edicion por tensor, pero no se ofrecen garantias de que el comportamiento de rechazo no reaparezca en otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter de decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantizaciones GGUF: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Politica de uso del modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Repositorio de la herramienta Lucid: https://github.com/fakerybakery/lucid
- Sitio de Lucid: https://lucid-toolkit.org
- Discord: https://discord.com/invite/foss
