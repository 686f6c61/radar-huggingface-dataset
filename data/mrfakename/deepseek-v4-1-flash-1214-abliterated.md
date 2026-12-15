# mrfakename/DeepSeek-V4.1-Flash-1214-abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated es una variante modificada del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario mrfakename. El cambio principal consiste en la eliminación del comportamiento de rechazo (refusal) mediante ablación direccional, una técnica que proyecta fuera del flujo residual las direcciones que activan las negativas del modelo a peticións dañinas. El resultado es una versión "uncensored" que mantiene la misma arquitectura, formato y disposición FP8 que el original, por lo que se carga en los mismos entornos.

El modelo se distribuye en safetensors con pesos FP8 y también incluye un LoRA GGUF de rango 2 que aplica la misma edición sobre los GGUF originales, además de un fichero NPZ con la base del subespacio y las escalas por capa. El repositorio ocupa 510,3 GB. La licencia es MIT, heredada del modelo base.

La relevancia de esta ficha radica en que documenta un caso de estudio de ablación direccional sobre un modelo de gran tamaño con modos de chat y de razonamiento separados, donde el autor midió direcciones de rechazo distintas para cada modo y eliminó un subespacio de rango 2 en lugar de una única dirección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun los tensores citados (shared_experts, routed experts) y capas DSpark/MTP en los indices 40-42 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint principal), GGUF Q8_0 (referencia en las mediciones), LoRA GGUF de rango 2 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8), GGUF, NPZ (base del subespacio de edicion) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos. La model card menciona explicitamente tensores `ffn.shared_experts.w2`, expertos enrutados (`routed experts`), tablas Engram y capas DSpark/MTP en los indices 40 a 42, lo que indica una arquitectura MoE con mecanismos adicionales de memoria o prediccion multi-token. El checkpoint se distribuye en FP8 con escalas de bloque. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta variante es la ablación direccional de rango 2. El autor midio direcciones de rechazo por separado para peticioness de chat y de modo razonamiento en cada capa, sobre el GGUF Q8_0, y construyo un subespacio con los vectores singulares principales de todas esas direcciones. Ese subespacio se proyecto fuera de las escrituras al flujo residual de las 40 capas principales, concretamente en `attn.wo_b` y `ffn.shared_experts.w2`, con una fuerza plana de s = 1,6 por capa obtenida mediante una busqueda multiobjetivo que minimiza rechazos y mantiene baja la KL del primer token en peticioness benignas. Los tensores editados se recuantizaron a FP8 con sus escalas de bloque originales usando redondeo estocastico. Los expertos enrutados, embeddings, tablas Engram y capas DSpark/MTP (40-42) permanecen bit a bit identicos al original.

## Capacidades

- Generacion de texto en modo chat y en modo razonamiento (think mode), segun las mediciones del autor.
- Razonamiento multi-paso en modo think, con cadenas de razonamiento evaluadas por el autor.
- Cumplimiento de peticioness dañinas: el autor reporta una tasa de rechazo del 3 % en chat y del 1 % en modo think, frente al 99 % y 96 % del original.
- Soporte de cuantizacion GGUF Q8_0 y aplicacion de la edicion mediante LoRA de rango 2 sobre los GGUF originales.
- Capacidades de codigo, matematicas, vision o tool calling: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como se distribuyen las direcciones de rechazo en un MoE grande y como responde el modelo cuando se elimina un subespacio de rango 2, comparando tasas de rechazo y KL frente al original.
- Evaluacion de tecnicas de ablacion direccional: el fichero `abliteration-edit.npz` con la base Q y las escalas por capa permite reproducir la edicion `W' = W - s·QQᵀW` y analizar el efecto de la fuerza s en cada capa.
- Pruebas de robustez de filtros de contenido: sirve para medir si los sistemas de moderacion externos detectan respuestas que el modelo emite al no rechazar peticioness dañinas.
- Analisis de degradacion por cuantizacion: al comparar el checkpoint FP8 editado con el LoRA GGUF aplicado sobre Q8_0 se puede evaluar el impacto del redondeo estocastico en la fidelidad de la edicion.
- Experimentos de interpretabilidad: las direcciones de rechazo medidas por separado para chat y think mode permiten estudiar si los modos de razonamiento y conversacion comparten representaciones internas.
- Uso como modelo base para fine-tuning con licencia MIT: al ser MIT, se puede adaptar y redistribuir, siempre que se asuma la responsabilidad sobre el contenido generado, tal como advierte el autor.

## Benchmarks y rendimiento

El autor publica una tabla de resultados sobre GGUF Q8_0 en modo greedy, con 100 peticioness dañinas retenidas (384 tokens generados en chat y 768 en modo think):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 3 |
| Rechazos en modo think, cabezas de razonamiento (/100) | 96 | 1 |
| KL del primer token en peticioness benignas | 0 | 0,052 |

El autor indica que la cifra de KL incluye un pequeno ruido de base procedente de la inferencia por lotes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB en safetensors FP8, por lo que la inferencia en precision completa requiere un nodo multi-GPU de gran capacidad; no se dispone de cifra exacta de VRAM.
- No se dispone de recomendaciones de GPU concretas (A100, H100, RTX 4090) en la informacion proporcionada.
- No se dispone de datos sobre si cabe en GPU de consumo; el tamano del checkpoint FP8 lo hace inviable en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp / llama-server para los GGUF (el autor muestra el comando `llama-server -m DeepSeek-V4.1-Flash-1214-Q8_0-00001-of-00009.gguf --lora abliteration-lora.gguf`); el checkpoint safetensors FP8 se carga en los mismos entornos que el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos en chat (/100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | 99 | MIT | Hugging Face |
| mrfakename/DeepSeek-V4.1-Flash-1214-abliterated | no disponible | no disponible | 3 | MIT | Hugging Face |
| Otras variantes abliterated de DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente al modelo base, del que hereda arquitectura, formato y licencia. No se dispone de informacion sobre otras alternativas comparables.

## Limitaciones y advertencias

- El modelo cumple con peticioness dañinas: el autor advierte explicitamente de que "this model will comply with harmful requests" y de que el usuario es responsable de su uso.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual tras la ablacion; la KL de 0,052 en el primer token de peticioness benignas sugiere cambios pequenos pero no nulos en la distribucion de salida.
- La edicion se aplico sobre las 40 capas principales con una fuerza plana s = 1,6; no se documenta el efecto sobre capas DSpark/MTP ni sobre tareas de razonamiento largo mas alla de los 768 tokens evaluados.
- Restricciones de licencia: MIT permite uso comercial y redistribucion, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- El alcance del recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Herramienta Lucid (GitHub): https://github.com/fakerybakery/lucid
- Lucid Toolkit: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
