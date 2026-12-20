# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw es una cuantizacion en formato EXL3 a 6,0 bits por peso (bpw) del modelo Muse-Glimmer-1.5-30B-assistant, publicada por Honkware. No es un modelo autonomo: se trata de un drafter de decodificacion especulativa DFlash-2 pensado para emparejarse con un modelo objetivo Muse-Glimmer-1.5-30B ya cuantizado en EXL3, con el fin de acelerar la generacion mediante decodificacion especulativa.

La relevancia de esta pieza radica en que permite obtener la tasa de aceptacion de un drafter en BF16 con menos de la mitad de la VRAM: el fichero ocupa 2,4 GB frente a los 5,5 GB de la referencia sin cuantizar. El repositorio tiene 4,7 GB y los metadatos del Hub declaran 1.175.343.360 parametros de pesos completos, una cifra coherente con un drafter de 5 capas y no con un modelo de 30B, pese al nombre del modelo base.

El modelo subyacente pertenece a la familia Qwen3 segun las etiquetas del Hub, se distribuye bajo licencia Apache 2.0 y requiere ExLlamaV3 1.7.5 o superior, o TabbyAPI con el parametro `draft_model`. Su uso esta orientado exclusivamente a inferencia local acelerada en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (drafter de decodificacion especulativa, 5 capas, block_size=16); modelo base de familia Qwen3 |
| Parametros totales | 1.175.343.360 (metadatos del Hub); el modelo base Muse-Glimmer-1.5-30B-assistant tiene 30B segun su nombre |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bpw con codebook `mul1`; la coleccion del autor ofrece tambien 3,0, 4,0 y 8,0 bpw, ademas de BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun la model card, se rige por la del modelo base) |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |
| Tamano del repositorio | 4,7 GB; fichero del drafter: 2,4 GB |
| Version de ExLlamaV3 requerida | 1.7.5 o superior |
| Herramienta de cuantizacion | BlockQuant (Honkware) |

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificacion especulativa con arquitectura `DFlash2DraftModel`, compuesta por 5 capas y un `block_size` de 16. En decodificacion especulativa, el drafter propone bloques de tokens candidatos que el modelo objetivo verifica en paralelo; si la aceptacion es alta, se reducen las pasos de decodificacion y aumenta el throughput efectivo. La model card indica que la receta de 6,0 bpw iguala la aceptacion de la version BF16 con menos de la mitad de la VRAM.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el proceso de calibracion de la cuantizacion EXL3 mas alla de la receta embebida en `quantization_config.json` (formato EXL3, 6,0 bpw, codebook `mul1`, ExLlamaV3 1.7.5). Las recetas de las variantes de menor precision emplean precision mixta por tipo de capa (por ejemplo, `k/v=6`, `fc/q/o=5`, `up=4`, `gate/down=3.5` y convoluciones en 16 bits en la version de 4,0 bpw).

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa DFlash-2: propone tokens candidatos que el modelo objetivo Muse-Glimmer-1.5-30B valida.
- No genera respuestas por si solo: requiere cargarse junto a un modelo objetivo de la coleccion Base SC o Uncensored SC del mismo autor.
- Compatibilidad con ExLlamaV3 (1.7.5 o superior) y con TabbyAPI mediante el parametro `draft_model`.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingues propias del drafter; dependen del modelo objetivo.
- No se mencionan etiquetas think ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Servidores de inferencia local con ExLlamaV3: cargar el drafter junto al modelo objetivo de 30B para reducir la latencia por token en generacion autoregresiva, aprovechando que el drafter ocupa solo 2,4 GB adicionales de VRAM.
- Despliegue con TabbyAPI en estaciones de trabajo: configurar `draft_model` apuntando a este repositorio para servir una API compatible con OpenAI con mayor throughput que la decodificacion estandar.
- GPUs de 24 GB con modelo objetivo cuantizado: el drafter de 6,0 bpw deja margen para el modelo objetivo y la cache KV, algo inviable con el drafter en BF16 (5,5 GB).
- Ajuste de relacion calidad/velocidad en pipelines de generacion larga: usar esta variante como valor por defecto cuando se busca la aceptacion de BF16 con menor huella, y bajar a 4,0 o 3,0 bpw solo si la VRAM es limitada.
- Evaluacion comparativa de drafters: medir la tasa de aceptacion entre las variantes de 3,0, 4,0, 6,0 y 8,0 bpw sobre el mismo modelo objetivo para elegir el punto de equilibrio en un hardware concreto.
- Entornos de investigacion sobre decodificacion especulativa: reproducir experimentos de aceptacion de bloques con `block_size=16` y 5 capas sobre modelos de la familia Qwen3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa de rendimiento es la afirmacion del autor de que la variante de 6,0 bpw iguala la tasa de aceptacion del drafter en BF16 con menos de la mitad de la VRAM (2,4 GB frente a 5,5 GB).

## Requisitos de hardware

- VRAM del drafter: 2,4 GB en la variante de 6,0 bpw; 1,4 GB a 3,0 bpw, 1,7 GB a 4,0 bpw y 3,0 GB a 8,0 bpw; 5,5 GB en BF16.
- VRAM total: debe sumarse la del modelo objetivo Muse-Glimmer-1.5-30B cuantizado en EXL3 mas la cache KV; no se dispone de cifras concretas del modelo objetivo en la informacion proporcionada.
- GPUs recomendadas: el autor orienta las variantes de 3,0 y 4,0 bpw a GPUs de 12-16 GB y 16 GB respectivamente, y la de 8,0 bpw a GPUs de 24-32 GB o superiores; la de 6,0 bpw es la recomendada por defecto.
- Cabe en GPU de consumo: si, siempre que el modelo objetivo y la cache KV quepan en la misma GPU; el drafter por si solo ocupa 2,4 GB.
- Opciones de despliegue: ExLlamaV3 (1.7.5 o superior) y TabbyAPI (parametro `draft_model`). No se mencionan llama.cpp, Ollama, vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles; dependen del modelo objetivo, la cuantizacion y el hardware.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Tamano | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw | Drafter DFlash-2 | 1.175.343.360 | 2,4 GB | EXL3 6,0 bpw | Apache 2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw | Drafter DFlash-2 | no disponible | 1,7 GB | EXL3 4,0 bpw | Apache 2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw | Drafter DFlash-2 | no disponible | 1,4 GB | EXL3 3,0 bpw | Apache 2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B-assistant (BF16) | Drafter DFlash-2 de referencia | no disponible | 5,5 GB | BF16 | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw | Drafter DFlash-2 | no disponible | 3,0 GB | EXL3 8,0 bpw | Apache 2.0 | Hugging Face (Honkware) |

No se dispone de datos de otros drafters comparables (por ejemplo, de otras familias de modelos) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo objetivo Muse-Glimmer-1.5-30B cargado en ExLlamaV3 o TabbyAPI, el artefacto no produce respuestas.
- Dependencia estricta de version: requiere ExLlamaV3 1.7.5 o superior; versiones anteriores pueden no cargar el formato EXL3 o la arquitectura DFlash2DraftModel.
- El nombre del repositorio menciona 30B, pero los metadatos del Hub declaran 1.175.343.360 parametros; conviene no confundir el tamano del drafter con el del modelo base.
- No se documentan idiomas soportados, sesgos, riesgos de alucinacion ni evaluaciones de seguridad propias; estos aspectos heredan del modelo base y deben consultarse en su repositorio.
- La licencia Apache 2.0 se aplica segun la model card siguiendo la del modelo base; la cuantizacion no anade restricciones, pero el uso comercial debe verificar los terminos y la documentacion de seguridad del modelo upstream.
- El repositorio tiene muy pocas descargas (12) y ningun like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- La fecha de creacion del repositorio (2026-12-20) y los datos de metadatos deben contrastarse con el estado actual del Hub antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Uncensored SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Variante 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Variante 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- BlockQuant: https://github.com/Honkware/blockquant
