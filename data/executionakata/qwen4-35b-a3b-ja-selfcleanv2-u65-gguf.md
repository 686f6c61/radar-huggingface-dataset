# executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF

## Resumen

Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF es una distribucion GGUF de la familia Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado originalmente por Qwen (Alibaba) y adaptado al japones por el usuario executionakata. El autor parte de la cuantizacion oficial `unsloth/Qwen4-35B-A3B-GGUF` (`UD-Q8_K_XL`) y le integra un adaptador LoRA japones propio (denominado "Self Clean v2", rango 16, alpha 32, 1 epoca, 887 ejemplos de entrenamiento y 47 de validacion) fusionado en BF16 con un factor de escala de 0,65. Ademas, sustituye la cabeza de salida (`output.weight`) por una version condicionada al japones con 53.510 filas puestas a cero de forma estricta.

El objetivo declarado es disponer de un modelo listo para usar en japones que no "fugue" hacia chino, un problema habitual en modelos multilingues entrenados mayoritariamente en ingles y chino. La ficha se distribuye en dos perfiles preconstruidos, `Coding/` (prosa tecnica y agentes de codigo) y `Novel/` (ficcion y ensayo en japones), sin necesidad de cargar LoRA, cabezas externas ni vectores de control adicionales. Los pesos completos declarados en los metadatos del Hub suman 56.376.690.560 parametros, el repositorio ocupa 102,8 GB y la licencia es Apache-2.0.

La relevancia actual radica en que demuestra un flujo de trabajo reproducible de adaptacion linguistica sobre un modelo MoE de gran tamano, con verificacion de integridad tensor a tensor y mediciones de perplejidad y de fuga linguistica publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas de atencion y Gated DeltaNet; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la denominacion comercial indica 35B-A3B |
| Parametros activos | No disponible de forma explicita; la nomenclatura A3B sugiere aproximadamente 3B activos |
| Longitud de contexto | 248K tokens (verificacion de 248K sin errores reportada por el autor) |
| Tipos de cuantizacion | `UD-Q8_K_XL` (unica cuantizacion distribuida en este repositorio); `output.weight` y PLE en `Q8_0` |
| Idiomas soportados | Japones (ja) y ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards por perfil, 62,29 GB por perfil) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion y capas Gated DeltaNet, e incluye una capa de embeddings por capa (`per_layer_token_embd.weight`, PLE) distribuida en el segundo shard. Sobre ese base, el autor aplica un LoRA japones propio de rango 16 y alpha 32, entrenado durante 1 epoca con 887 ejemplos de entrenamiento y 47 de validacion, y lo fusiona de forma nativa en BF16 con escala 0,65 mediante el script `merge/merge_lora_gguf.py` del kit `Qwen4-35B-A3B-ja-kit v0.6.0`. Las 130 proyecciones de atencion y Gated DeltaNet se actualizan en BF16 y se restauran a la disposicion original de 911 tensores.

La innovacion principal consiste en la reconstruccion de la cabeza de salida (`output.weight`) mediante una sonda "Paired Loop-Invariant" que pone a cero de forma estricta 53.510 filas asociadas a tokens chinos, mientras preserva intactas 102.605 filas de japones, codigo, Rust y tokens especiales en el perfil `Coding/`, o 60.494 filas de japones, abreviaturas cotidianas y tokens especiales en `Novel/`. En el perfil `Coding/` tambien se atenuan de forma condicionada 92.205 filas de prosa inglesa. Los expertos MoE, las capas auxiliares y la PLE del segundo shard son bit a bit identicas a la distribucion original de Unsloth. El autor no documenta en la informacion disponible el uso de RLHF, DPO ni datos de entrenamiento del modelo base.

## Capacidades

- Generacion de texto en japones e ingles con mezcla de codigo y prosa tecnica.
- Razonamiento en modo "thinking" (etiquetas think), con parametros de muestreo recomendados por el autor: temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0.
- Generacion de codigo y conversaciones tecnicas con mezcla de japones y codigo, orientada al perfil `Coding/`.
- Escritura creativa en japones: ficcion, ensayo y chat de formato largo, orientada al perfil `Novel/`.
- Supresion de fuga al chino: 53.510 filas de la cabeza de salida puestas a cero, con 0 coincidencias en la lista Top-64 de palabras prohibidas segun el autor.
- Compatibilidad con endpoints, `llama.cpp`, LM Studio y Ollama.
- Soporte de agentes y razonamiento multi-paso: el autor reporta el uso en OpenCode y mediciones en la tarea `agent`.
- Vision y MTP (decodificacion especulativa): no incluidas en este repositorio; el autor indica que deben tomarse del `unsloth/Qwen4-35B-A3B-GGUF` sin modificar.

## Casos de uso

- Asistencia a desarrolladores japoneses: el perfil `Coding/` mantiene intactas las filas de japones, codigo y Rust mientras pone a cero las de chino, lo que permite generar documentacion tecnica y codigo en japones sin contaminacion linguistica.
- Agentes de codigo en IDE o CLI: el modelo es compatible con `llama-server` y `--jinja`, y el autor lo prueba con OpenCode; su ventana de 248K tokens permite incluir repositorios o ficheros largos en el contexto.
- Escritura creativa y editorial en japones: el perfil `Novel/` reduce la perplejidad en `ja_novel` de 37,584 a 28,392 respecto al base y baja la tasa de palabras inglesas por cada 1000 tokens de 2,62 a 0,33.
- Chat de formato largo en japones: con 248K tokens de contexto se pueden mantener conversaciones extensas o procesar documentos completos sin truncar.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF `UD-Q8_K_XL` con soporte de offload de expertos MoE a CPU, se puede ejecutar con `llama.cpp` en una GPU de consumo mas CPU.
- Evaluacion de tecnicas de adaptacion linguistica: el repositorio y el kit asociado documentan el proceso de fusion LoRA, reconstruccion de cabeza y verificacion de integridad, lo que sirve como referencia reproducible para investigadores.
- Filtrado de fuga linguistica en pipelines multilingues: la cabeza condicionada al japones puede emplearse como base para estudiar o mitigar la mezcla de idiomas en modelos entrenados en ingles y chino.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a la version `v0.5.0` de la cabeza (53.492 filas puestas a cero), no a la `v0.6.0` distribuida en este repositorio. El autor indica explicitamente que la re-evaluacion completa de la version `v0.6.0` y el funcionamiento de MTP no se han realizado.

| Condicion (`UD-Q8_K_XL` + PLE `Q8_0`, lp=1, CVEC OFF) | `ja_novel` PPL | `ja_novel` ingles/1k | `code` PPL | `english` PPL | `agent` PPL | Top-64 palabras prohibidas | KL frente a Unsloth |
|---|---:|---:|---:|---:|---:|---:|---:|
| Unsloth Base sin adaptar (referencia) | 37,584 | 2,62 | 1,961 | 5,534 | 34,040 | 1.341 | 0,00000 |
| Self Clean v2 u65 Coding | 28,837 | 0,77 | 1,881 | 5,167 | 25,697 | 0 | 0,10954 |
| Self Clean v2 u65 Novel | 28,392 | 0,33 | 1,879 | 5,175 | 25,724 | 0 | 0,11285 |

Otras mediciones reportadas por el autor:

- `eval_v060` con multiples semillas (46 pruebas, perfil `Coding`): 35/46 (76,1 %), `JIS-ZH = 0`, 97,6 tok/s.
- `yayugu/hito-bench`, evaluacion ciega doble con 7 modelos (perfil `Coding`): puntuacion total 47,4; 53,4 excluyendo rechazos en 4 tareas; 3,62 en 5 ejes; purity 4,35; 35,3 en los 17 items oficiales de TT.
- Prueba de humo con `llama-server` (CUDA 13, version 2.86.1, GPU unica con offload a CPU): `Coding` 2/2 correctas a 17,2-18,3 tok/s; `Novel` 1/2 correctas (se perdio la palabra designada `Git`) a 17,4-18,6 tok/s, con 0 apariciones de idiomas extranjeros y 0 caracteres `U+FFFD`.

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el perfil completo `UD-Q8_K_XL` pesa 62,29 GB en dos shards, por lo que la inferencia en GPU unica exige al menos 64 GB de VRAM si se carga entero; con offload de expertos MoE a CPU (`--n-cpu-moe 40`) y PLE en CPU (`-ot "per_layer_token_embd=CPU"`) el autor lo ejecuta en una GPU unica con memoria inferior.
- GPUs recomendadas: A100 80 GB, H100 80 GB o GPU de 64 GB o mas para carga completa; el autor no especifica el modelo de GPU empleado en sus pruebas.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 16-24 GB con esta cuantizacion completa; el autor no publica resultados con cuantizaciones menores en este repositorio, aunque enlaza otra version con `UD-Q4_K_S` a `UD-Q8_K_XL` en `executionakata/Qwen4-35B-A3B-ja-coding-GGUF`.
- Opciones de despliegue: `llama.cpp` (`llama-server`), LM Studio y Ollama; compatibilidad con endpoints declarada en los tags.
- Comando de ejemplo del autor: `llama-server.exe -m "...-00001-of-00002.gguf" -ngl 99 --n-cpu-moe 40 -ot "per_layer_token_embd=CPU" -fa on -c 4096 -np 1 --jinja`.
- Latencia y throughput: 17,2-18,3 tok/s en el perfil `Coding` y 17,4-18,6 tok/s en `Novel` con la configuracion de offload descrita; 97,6 tok/s en la evaluacion `eval_v060` del autor (condiciones no detalladas).
- Advertencia de muestreo: es obligatorio activar `top_k=20` (o `min_p >= 0,01`), ya que las filas puestas a cero producen `logit = 0.0` y no `-inf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF (este) | 56,38B totales (metadatos) | 248K | Adaptacion japonesa con LoRA fusionado y cabeza condicionada | Apache-2.0 | Hugging Face, GGUF `UD-Q8_K_XL` |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 56,38B totales | 248K | Modelo base sin adaptacion japonesa | Apache-2.0 | Hugging Face, GGUF |
| executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF | 56,38B totales | 248K | Variante sin censura orientada a creacion y supresion de rechazos | Apache-2.0 | Hugging Face, GGUF |
| executionakata/Qwen4-35B-A3B-ja-coding-GGUF | 56,38B totales | 248K | Version estandar v0.5.0 sin entrenamiento adicional, `UD-Q4_K_S` a `UD-Q8_K_XL` | Apache-2.0 | Hugging Face, GGUF |

No se dispone de comparativas frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a la version `v0.5.0` de la cabeza, no a la `v0.6.0` distribuida; el autor indica que la re-evaluacion completa no se ha realizado.
- El funcionamiento con MTP (decodificacion especulativa) no ha sido verificado en esta version.
- El autor advierte de errores residuales en restricciones estrictas de longitud de texto, palabras designadas y correspondencia de hablante o primera persona entre multiples personajes; en la prueba de humo del perfil `Novel/` se perdio la palabra `Git`.
- La supresion de fuga al chino se basa en poner filas de la cabeza de salida a cero; si no se respeta `top_k=20` o `min_p >= 0,01`, el comportamiento de generacion puede degradarse.
- El modelo solo declara soporte de japones e ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no hay datos especificos publicados; el autor no incluye evaluaciones de factualidad.
- Sesgos conocidos: no se documentan en la informacion disponible; el perfil `Novel/` emplea una "allowlist invertida" que amplia el espacio de generacion en japones, lo que puede aumentar la variabilidad creativa a costa de control.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B y de la distribucion de Unsloth.
- La cuantizacion `UD-Q8_K_XL` exige 62,29 GB por perfil; sin offload a CPU no cabe en GPUs de consumo.
- Los dos shards de un perfil no deben mezclarse con los de otro perfil ni con otras cuantizaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante sin censura SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Kit de herramientas: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Version estandar v0.5.0: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- Repositorio del kit: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Benchmark externo citado: `yayugu/hito-bench` (sin URL proporcionada en la informacion disponible)
