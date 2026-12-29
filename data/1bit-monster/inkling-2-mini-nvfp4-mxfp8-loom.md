# 1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom

## Resumen

Inkling-2-Mini-NVFP4-MXFP8-loom es una tarjeta de despliegue (Loom card) publicada por 1bit-MONSTER para el modelo base thinkingmachines/Inkling-2-Mini, un modelo MoE con bucles ("looped MoE") de 26.000 millones de parametros y licencia Apache-2.0. El objetivo del repositorio no es entrenar un modelo nuevo, sino empaquetar el checkpoint original para ejecutarlo en GPUs HRX de AMD (en concreto Strix Halo) mediante el motor hrx-loom, manteniendo los expertos enrutados en los formatos originales sin reconvertirlos a un cuant formato ggml.

La relevancia tecnica esta en que preserva los pesos publicados por Thinking Machines: las capas 0-19 en NVFP4 y las capas 20-23 en MXFP8, de modo que el decode, el prefill y las operaciones gate/up/down de la MoE se ejecutan sobre kernels nativos NVFP4/MXFP8. Sobre esa base, el resto de la tarjeta se apoya en el GGUF UD-Q4_K_XL de unsloth junto con un drafter DSpark de decodificacion especulativa.

El resultado medido por el autor en Strix Halo con hrx-loom 0.3.0 son 41,7-61,3 tok/s de decode con decodificacion especulativa segun la carga de trabajo, 2.085-2.094 tok/s de prefill en 16k tokens y un KLD medio de 0,004583 frente a la referencia HF en bf16. El repositorio es una tarjeta de inferencia, no un modelo autonomo: los pesos se descargan externamente y se fijan por revision y sha256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE) segun la model card del autor; arquitectura interna detallada no disponible |
| Parametros totales | 26 B (modelo base Inkling-2-Mini) |
| Parametros activos | no disponible |
| Longitud de contexto | 256k tokens por fila en el preset `chat` (4 filas x 256k) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-19), MXFP8 (expertos enrutados, capas 20-23), GGUF UD-Q4_K_XL para el resto, drafter DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta ademas a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (17,6 GB UD-Q4_K_XL + drafter 0,2 GB) y safetensors/tensores MXFP8 (4,2 GB); tarjeta Loom `model.json` |
| Libreria | hrx-loom |
| Tamano del repo | 0,0 GB (los pesos se descargan, no se alojan en el repositorio) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Descargas / likes | 308 descargas, 0 likes |

## Arquitectura y entrenamiento

Segun la model card proporcionada, Inkling-2-Mini es un modelo de tipo "looped MoE" con 26.000 millones de parametros publicado por Thinking Machines bajo Apache-2.0. Esta tarjeta no entrena ni modifica el modelo: construye una ruta de ejecucion sobre el checkpoint original. Los expertos enrutados de las capas 0-19 se leen como NVFP4 tal y como los publico Thinking Machines, y los 16 tensores MXFP8 de las capas 20-23 provienen de 1bit-MONSTER/Inkling-2-Mini-MXFP8-experts, que es byte-identico al checkpoint original (no es la recuantizacion Q8_0 de unsloth). El resto de la tarjeta reutiliza los programas "release r8" de loom-fun, reempaquetados para el layout GGUF mainline de unsloth.

Sobre esa base, la ruta de decode, prefill y las operaciones MoE gate/up/down se ejecutan en kernels nativos NVFP4/MXFP8 de Loom. La inferencia emplea decodificacion especulativa con el drafter DSpark (`dspark-Inkling-2-Mini-Q8_0_Old.gguf`, profundidad de borrador 3), lo que multiplica el throughput de decode. En cuanto a datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO), no estan disponibles en la informacion proporcionada; tampoco innovaciones de arquitectura mas alla de la descripcion "looped MoE". Existe una variante opcional, Inkling-2-Mini-NVFP4-attention, que recuantiza atencion y cabeza de salida a NVFP4 a costa de degradar el KLD (0,018259 frente a 0,004583) y el top-1 (95,07 % frente a 97,99 %).

## Capacidades

- Generacion de texto en un contexto de hasta 256k tokens por fila (preset `chat`: 4 filas x 256k).
- Inferencia en GPU AMD (HRX / Strix Halo) con kernels nativos NVFP4 y MXFP8 para los expertos enrutados.
- Decodificacion especulativa con drafter DSpark (profundidad 3), que multiplica el throughput de decode.
- Prefill de 2.085-2.094 tok/s a 16k tokens (medida en el gate del 27 de noviembre; solo comparable dentro de un mismo `serve`).
- Ejecucion sobre el motor hrx-loom 0.3.0 y, como capa superior, sobre 1bit OS (`1bit serve`, preset `Inkling-2-Mini-1bit` en Lemonade).
- Razonamiento, codigo, matematicas, vision, tool calling, capacidades de agentes o soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Servir un modelo de 26 B en un equipo con Strix Halo: el preset `chat` arranca 4 filas con 256k de contexto a profundidad 3 de borrador, optimizado para una sola GPU integrada AMD. Es el caso de uso principal de esta tarjeta.
- Evaluacion de cuantizacion frente a la referencia bf16: el autor publica KLD medio (0,004583) y top-1 (97,99 %) frente a la referencia HF en bf16, lo que permite comparar objetivamente la ruta NVFP4/MXFP8 frente al GGUF Q8_0 o a la variante NVFP4-attention.
- Despliegue local de codigo y chat en el flujo de 1bit OS: seleccionando `Inkling-2-Mini-1bit` en Lemonade, `1bit serve` empareja el GGUF por sha256 y lo sirve en la GPU con esta tarjeta, sin configuracion manual de pesos.
- Benchmarks y pruebas de regresion de kernels AMD: esta tarjeta es el "default" del motor para Inkling-2-Mini, por lo que sirve como linea base para validar kernel NVFP4/MXFP8 y decodificacion especulativa.
- Investigacion sobre cuantizacion mixta por capas: el repo expone capas 0-19 en NVFP4 y 20-23 en MXFP8 sin conversion, lo que permite estudiar el efecto de la precision por capa en modelos MoE grandes sin datos de calibracion extra.
- Integracion en pipelines de inferencia que requieran contexto extremadamente largo (hasta 256k por fila): con 4 filas concurrentes a 256k el preset `chat` cubre casos de documentos extensos o historial conversacional largo.
- Comparativa entre motores con y sin kernels nativos: el repo hermano `Inkling-2-Mini-loom` (sin kernels nativos, capas 20-23 en Q8_0 del GGUF) reporta el mismo decode y prefill con KLD 0,004571, por lo que el par permite aislar el efecto de los kernels nativos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Decode (tokens/s) | 41,7-61,3 | Loom, con drafter, Strix Halo, hrx-loom 0.3.0 (tabla matched-window; rango segun carga) |
| Prefill (tokens/s) | 2.085-2.094 | A 16k tokens; fila de gate del 27 de noviembre, comparable solo dentro de un `serve` |
| KLD medio | 0,004583 | Frente a referencia HF en bf16 |
| Top-1 | 97,99 % | Frente a referencia HF en bf16 |
| KLD variante NVFP4-attention | 0,018259 (top-1 95,07 %) | Opt-in, empeora ligeramente la calidad |
| KLD variante ninguna nativa | 0,004571 | Repo `Inkling-2-Mini-loom` (capas 20-23 en Q8_0) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- GPU: AMD HRX / Strix Halo (GPU integrada AMD). No se indica compatibilidad con GPUs NVIDIA.
- VRAM estimada: no disponible de forma explicita; el preset `chat` con 4 filas x 256k contexto y profundidad 3 necesita mas espacio del que se detalla (la descripcion queda truncada en la model card). Los pesos ocupan 17,6 GB (GGUF UD-Q4_K_XL) + 4,2 GB (MXFP8 experts) + el drafter; no cabe en consumer GPU NVIDIA de 8-16 GB, pero si en un equipo Strix Halo con memoria unificada.
- Opciones de despliegue: hrx-loom 0.3.0 (`loom-serve`), 1bit OS (`1bit serve`, Lemonade), instalacion de la tarjeta con `loom-fetch`.
- Compatibilidad con llama.cpp/Ollama: el repo hermano GGUF-quants existe, pero en HRX la colocacion para esta arquitectura aun no esta completa (issue engine#3491).
- Latencia/throughput: 41,7-61,3 tok/s decode y ~2.090 tok/s prefill a 16k (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-NVFP4-MXFP8-loom (esta) | 26 B (MoE con bucles) | 256k (4 filas en preset chat) | NVFP4/MXFP8 experts + GGUF Q4_K_XL | Apache-2.0 | Tarjeta Loom para hrx-loom / AMD Strix Halo |
| Inkling-2-Mini-loom | 26 B | 256k | Idem pero capas 20-23 en Q8_0 (sin kernels nativos) | Apache-2.0 | Tarjeta Loom; mismo decode/prefill que la nativa, KLD 0,004571 |
| Inkling-2-Mini-NVFP4-attention | 26 B | 256k | NVFP4 atencion + salida; experts iguales | Apache-2.0 | Archivo de datos opt-in; KLD 0,018259, top-1 95,07 % |
| Inkling-2-Mini-GGUF-quants | 26 B | no disponible | Q8_0, Q5_K, Q4_K_M y mixta | Apache-2.0 | GGUF plano para llama.cpp-style; colocacion en HRX incompleta |

No hay datos de benchmarks tipo MMLU/HumanEval para comparar calidad frente a modelos de otras familias. Dentro de la propia familia 1bit-MONSTER, la comparativa se reduce a precision, KLD y compatibilidad de motor.

## Limitaciones y advertencias

- El repositorio es una tarjeta de despliegue, no un modelo autonomo: requiere las dependencias `unsloth/Inkling-2-Mini-GGUF` @ `8078d149` y `1bit-MONSTER/Inkling-2-Mini-MXFP8-experts` @ `a9955ddd`, fijadas por revision y sha256 en `model.json.lock`.
- Solo se ha probado en AMD HRX / Strix Halo con hrx-loom 0.3.0. No hay informacion de funcionamiento en NVIDIA ni en otras GPUs.
- Los numeros de KLD y top-1 son frente a una referencia HF en bf16; no se han publicado metricas de calidad tipo MMLU, HumanEval o GSM8K.
- La variante NVFP4-attention degrada la calidad (KLD 0,018259, top-1 95,07 % frente a 0,004583 y 97,99 %): se contempla solo como opt-in y no se usa sola.
- Los idiomas soportados no se indican en la informacion proporcionada; no se puede asumir multilingue.
- Uso comercial bajo Apache-2.0, pero sujeto adicionalmente a la Model Acceptable Use Policy de Thinking Machines (https://thinkingmachines.ai/model-acceptable-use-policy/).
- `1bit serve` empareja el GGUF por sha256: si el archivo no coincide exactamente con la revision fijada, el despliegue falla.
- En HRX, la colocacion de esta arquitectura para los GGUF planos aun no esta completa (issue engine#3491), por lo que la ruta recomendada es esta tarjeta Loom, no el GGUF directo.
- El preset `chat` (4 filas x 256k) consume memoria unificada considerable y su requisito exacto queda truncado en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion Inkling 2 (Thinking Machines): https://huggingface.co/collections/thinkingmachines/inkling-2
- Coleccion Inkling 2 variants (1bit-MONSTER): https://huggingface.co/collections/1bit-MONSTER/inkling-2-variants-1bit-monster
- Repo hermano sin kernels nativos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Repo GGUF planos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Variante NVFP4-attention: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Datos MXFP8 experts: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- GGUF de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio hrx-system / Loom: https://github.com/ROCm/hrx-system
- Issue del motor (gate 27 nov): https://github.com/1bit-MONSTER/engine/issues/3158
- Issue del motor (colocacion GGUF): https://github.com/1bit-MONSTER/engine/issues/3491
- Issue del motor (NVFP4-attention): https://github.com/1bit-MONSTER/engine/issues/3333
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Pagina del autor: https://huggingface.co/1bit-MONSTER#families
