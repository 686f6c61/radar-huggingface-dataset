# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw es una cuantizacion en formato EXL3 a 8,0 bits por peso (bpw) del modelo Muse-Glimmer-1.5-30B-assistant, publicada por Honkware. No se trata de un modelo autonomo: es un **drafter de decodificacion especulativa DFlash-2** que debe cargarse junto a un modelo objetivo Muse-Glimmer-1.5-30B (en version cuantizada de la coleccion Base SC o Uncensored SC, o en BF16) para acelerar la generacion mediante decodificacion especulativa.

El repositorio ocupa 3,0 GB y utiliza un codebook `mul1` con ExLlamaV3 1.7.5. La arquitectura del drafter es `DFlash2DraftModel`, con `block_size=16` y 5 capas. Los metadatos del Hub indican 1.494.831.360 parametros de pesos completos, coherente con un modelo auxiliar ligero disenado para proponer tokens que el modelo objetivo verifica.

Su relevancia practica radica en que permite reducir la latencia de inferencia de modelos de 30B en GPUs de 24-32 GB o superiores sin sacrificar la tasa de aceptacion respecto a BF16, segun afirma el autor. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (drafter de decodificacion especulativa, block_size=16, 5 capas) |
| Parametros totales | 1.494.831.360 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 8,0 bpw, codebook `mul1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente un drafter DFlash-2 para decodificacion especulativa, no un modelo generativo completo. La arquitectura declarada es `DFlash2DraftModel` con `block_size=16` y 5 capas, cuantizada a 8,0 bpw en formato EXL3 con codebook `mul1` mediante la herramienta BlockQuant de Honkware. El drafter propone bloques de hasta 16 tokens que el modelo objetivo Muse-Glimmer-1.5-30B verifica en paralelo, lo que reduce el numero de pasos autorregresivos efectivos.

No se dispone de informacion sobre el entrenamiento del modelo base Muse-Glimmer-1.5-30B-assistant (datos, tokens, RLHF/DPO) ni sobre el proceso de entrenamiento del drafter. El autor indica que la version de 6,0 bpw iguala la tasa de aceptacion de BF16 con menos de la mitad de VRAM, pero no se publican cifras concretas de aceptacion ni de speedup para la version de 8,0 bpw.

## Capacidades

- Decodificacion especulativa como drafter DFlash-2: propone bloques de 16 tokens para verificacion por el modelo objetivo.
- Integracion con ExLlamaV3 (>= 1.7.5) y TabbyAPI mediante el parametro `draft_model`.
- Compatible con cualquier cuantizacion de las colecciones Base SC y Uncensored SC del mismo modelo base.
- No genera texto de forma autonoma: requiere un modelo objetivo Muse-Glimmer-1.5-30B cargado simultaneamente.
- No dispone de capacidades propias de tool calling, agentes, vision o audio; estas dependen del modelo objetivo.
- Idiomas soportados: no disponible (dependen del modelo base).

## Casos de uso

- Servicio de chat de baja latencia con modelos Muse-Glimmer-1.5-30B: cargar el drafter de 8,0 bpw junto al modelo objetivo en ExLlamaV3 o TabbyAPI para reducir el tiempo por token en GPUs de 24-32 GB con margen de VRAM.
- Despliegue en produccion con TabbyAPI: configurar el drafter como `draft_model` en el servidor para acelerar peticiones concurrentes sin cambiar el modelo servido.
- Evaluacion comparativa de cuantizaciones: usar la version de 8,0 bpw como referencia casi sin perdidas frente a BF16 al medir tasas de aceptacion de las variantes de 3,0, 4,0 y 6,0 bpw.
- Inferencia interactiva en estaciones de trabajo con RTX 4090 o A6000: combinar el drafter con un objetivo cuantizado a 4-6 bpw para mantener el conjunto dentro de 24 GB.
- Pipelines de generacion de codigo o texto largo: la decodificacion especulativa reduce el coste por token en salidas extensas, donde el ahorro acumulado es mayor.
- Experimentacion con decodificacion especulativa: servir como punto de partida para medir speedup y tasa de aceptacion con distintos `block_size` y modelos objetivo de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo afirma cualitativamente que la variante de 6,0 bpw iguala la aceptacion de BF16 y que la de 8,0 bpw es "casi sin perdidas", sin cifras de speedup ni de tasa de aceptacion.

## Requisitos de hardware

- VRAM del drafter: 3,0 GB en 8,0 bpw; alternativas de 1,4 GB (3,0 bpw), 1,7 GB (4,0 bpw), 2,4 GB (6,0 bpw) y 5,5 GB (BF16).
- VRAM total: debe sumarse la del modelo objetivo Muse-Glimmer-1.5-30B cuantizado; el autor recomienda la version de 8,0 bpw para GPUs de 24-32 GB o superiores con margen.
- GPUs recomendadas: RTX 4090 (24 GB), RTX 5090, A6000, A100 y H100; para GPUs de 12-16 GB el autor sugiere las variantes de 3,0 o 4,0 bpw.
- Despliegue: ExLlamaV3 (>= 1.7.5) o TabbyAPI con `draft_model`. No es compatible con llama.cpp, Ollama ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput: no disponibles; dependen del modelo objetivo, la GPU y la tasa de aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw | 1,49B (drafter) | no disponible | EXL3 8,0 bpw, 3,0 GB | Apache 2.0 | Drafter DFlash-2, casi sin perdidas |
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw | 1,49B (drafter) | no disponible | EXL3 6,0 bpw, 2,4 GB | Apache 2.0 | Recomendado por el autor; iguala aceptacion BF16 |
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw | 1,49B (drafter) | no disponible | EXL3 4,0 bpw, 1,7 GB | Apache 2.0 | Para GPUs de 16 GB |
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw | 1,49B (drafter) | no disponible | EXL3 3,0 bpw, 1,4 GB | Apache 2.0 | Para GPUs de 12-16 GB |
| meta-models/Muse-Glimmer-1.5-30B-assistant (BF16) | no disponible | no disponible | safetensors BF16, 5,5 GB | Apache 2.0 | Referencia sin cuantizar del drafter |

No se dispone de comparativas con drafters de otras familias (por ejemplo, EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo objetivo Muse-Glimmer-1.5-30B cargado, no produce salida util.
- Dependencia estricta de ExLlamaV3 >= 1.7.5 o TabbyAPI; no funciona en otros runtimes.
- El rendimiento real (speedup, tasa de aceptacion) no esta cuantificado en la model card; debe medirse en el entorno concreto.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar los terminos, la documentacion de seguridad y la citacion del repositorio upstream.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del drafter; estos dependen del modelo objetivo.
- El repositorio tiene muy pocas descargas (4) y ningun like en el momento de la consulta, por lo que no hay validacion comunitaria extensa.
- El campo `inference: false` en los metadatos indica que el repositorio no esta pensado para inferencia directa aislada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Uncensored SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Variante 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- BlockQuant: https://github.com/Honkware/blockquant
