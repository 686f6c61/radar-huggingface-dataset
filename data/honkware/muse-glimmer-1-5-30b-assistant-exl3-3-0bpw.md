# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw es una cuantizacion EXL3 de 3.0 bits por peso del modelo meta-models/Muse-Glimmer-1.5-30B-assistant, publicada por Honkware. No es un modelo autonomo: se trata de un drafter de decodificacion especulativa DFlash-2 que debe cargarse junto a un modelo objetivo Muse-Glimmer-1.5-30B cuantizado en ExLlamaV3.

El artefacto ocupa 1.4 GB en disco y esta pensado para GPUs con poca memoria (12-16 GB), donde el modelo objetivo completo no cabe con margen suficiente. La receta de cuantizacion es mixta: capas k/v a 5 bits, fc/q/o a 4 bits, up a 3 bits, gate/down a 2.5 bits y convoluciones en 16 bits, con codebook `mul1`.

Su relevancia practica es acotada pero concreta: permite acelerar la inferencia del modelo base mediante decodificacion especulativa en entornos con VRAM limitada, sin renunciar a un drafter de calidad razonable. El repo tiene 13 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (5 capas, block_size=16) |
| Parametros totales | 693.981.440 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 3.0 bpw, codebook `mul1` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta a la del modelo base) |
| Formato de pesos | safetensors (ExLlamaV3, libreria `exllamav3`) |

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificacion especulativa con arquitectura `DFlash2DraftModel`, compuesta por 5 capas y un `block_size` de 16. Se utiliza junto a un modelo objetivo Muse-Glimmer-1.5-30B para proponer tokens candidatos que el modelo grande verifica, acelerando la generacion sin cambiar la distribucion de salida.

La cuantizacion se ha realizado con BlockQuant (Honkware) en formato EXL3, con una receta mixta por tipo de capa: k/v a 5 bits, fc/q/o a 4 bits, up a 3 bits, gate/down a 2.5 bits y convoluciones en 16 bits. El resultado son 3.0 bits por peso de media y un tamano de 1.4 GB. No se dispone de informacion sobre datos de entrenamiento, regimen de RLHF/DPO ni innovaciones adicionales del drafter.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos para que el modelo objetivo los verifique, reduciendo la latencia de generacion.
- Integracion con ExLlamaV3 (>= 1.7.5) y TabbyAPI mediante el parametro `draft_model`.
- Uso conjunto con cuantizaciones del modelo base de las colecciones Base SC y Uncensored SC.
- No es un modelo de generacion autonomo: no debe usarse solo.
- No se dispone de informacion sobre capacidades multilingues, tool calling, agentes ni modos de razonamiento propios del drafter.

## Casos de uso

- Aceleracion de inferencia en GPUs de 12-16 GB: cargar este drafter junto a un cuantizado del modelo objetivo para reducir la latencia de generacion en entornos donde el modelo completo apenas cabe.
- Servidores TabbyAPI con VRAM ajustada: configurar `draft_model` apuntando a este repo para obtener decodificacion especulativa con un coste de memoria minimo (1.4 GB).
- Despliegue en estaciones de trabajo con RTX 3060/4060 Ti de 12-16 GB: el drafter deja margen suficiente para el modelo objetivo cuantizado y el contexto KV.
- Evaluacion comparativa de drafters: usar este 3.0 bpw frente a las variantes 4.0, 6.0 y 8.0 bpw del mismo autor para medir la relacion entre tasa de aceptacion y memoria consumida.
- Pipelines de generacion de codigo o texto en produccion con requisitos de latencia estrictos: la decodificacion especulativa reduce el tiempo por token sin modificar la salida del modelo objetivo.
- Experimentacion en investigacion sobre decodificacion especulativa: el drafter permite reproducir configuraciones DFlash-2 con block_size=16 y 5 capas en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: 1.4 GB en disco; en memoria, aproximadamente 1.4-2 GB segun overhead de ExLlamaV3.
- VRAM total recomendada: 12-16 GB sumando drafter y modelo objetivo cuantizado (la model card indica que esta receta esta pensada para GPUs de 12-16 GB).
- GPUs objetivo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti 12 GB, RTX 4080 16 GB; tambien cabe en A100/H100 pero no es su nicho.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.5) y TabbyAPI (parametro `draft_model`). No es compatible con llama.cpp, Ollama ni TGI al ser formato EXL3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw | 693.981.440 | no disponible | EXL3 3.0 bpw | apache-2.0 | Drafter ultra-compacto para 12-16 GB |
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw | no disponible | no disponible | EXL3 4.0 bpw | apache-2.0 | Drafter compacto para 16 GB (1.7 GB) |
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw | no disponible | no disponible | EXL3 6.0 bpw | apache-2.0 | Recomendado por defecto (2.4 GB) |
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw | no disponible | no disponible | EXL3 8.0 bpw | apache-2.0 | Casi sin perdida para 24-32 GB (3.0 GB) |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | BF16 | apache-2.0 | Referencia sin cuantizar (5.5 GB) |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargarse junto a un modelo objetivo Muse-Glimmer-1.5-30B en ExLlamaV3 o TabbyAPI.
- Solo es compatible con ExLlamaV3 >= 1.7.5 y TabbyAPI; no funciona en llama.cpp, Ollama, TGI ni vLLM.
- Al ser una cuantizacion de 3.0 bpw, la tasa de aceptacion del drafter sera inferior a la de las variantes 6.0 y 8.0 bpw; el autor recomienda 6.0 bpw como opcion por defecto.
- La licencia apache-2.0 se hereda del modelo base; cualquier restriccion adicional del modelo base aplica tambien a este artefacto.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma especificas del drafter; estas dependen del modelo objetivo.
- Repo con muy poca traccion (13 descargas, 1 like): no hay evidencia comunitaria de calidad ni de estabilidad en produccion.
- El campo `inference: false` en la model card indica que no debe usarse como modelo de inferencia independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- BlockQuant: https://github.com/Honkware/blockquant
- Variante 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Variante 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Variante 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Uncensored SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
