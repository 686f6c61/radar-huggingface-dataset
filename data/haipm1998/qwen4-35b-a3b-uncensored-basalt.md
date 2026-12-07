# haipm1998/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un pack de inferencia listo para ejecutar del modelo Qwen4-35B-A3B-Uncensored-NVFP4, empaquetado en formato `.basalt` para el motor Basalt sobre GPUs NVIDIA Blackwell (arquitectura `sm_120`). Lo publica el usuario haipm1998 en Hugging Face y deriva de la familia Qwen4, concretamente de una variante MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, afinada para eliminar restricciones de contenido (uncensored). El pack incluye ademas el drafter especulativo DFlash 2, un drafter MTP con vocabulario de borrador, el codificador de vision de Qwen3-VL y un perfil de enrutamiento de expertos (`qwen4exp-40x256.prof`).

La relevancia del artefacto es practica: no es un checkpoint en safetensors ni un GGUF, sino un contenedor optimizado con pesos cuantizados en NVFP4 (expertos enrutados) y Q6_K (proyecciones densas) que cabe en 46,17 GB y permite servir un modelo de 35B con ventana nativa de 1.048.576 tokens en una sola GPU de consumo de 16 GiB, apoyandose en cache de expertos en RAM y KV cache en int8. Esto lo convierte en una opcion atractiva para despliegues locales de razonamiento, codigo y vision de contexto largo en hardware Blackwell de gama media.

La licencia declarada es Apache 2.0. El repositorio tiene 91,5 GB (incluye el pack, perfiles y artefactos auxiliares) y acumula 38.444 descargas con solo 2 likes, lo que sugiere un uso instrumental mas que una adopcion comunitaria amplia. La model card esta redactada en ingles y no declara idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`): 40 capas, 256 expertos por capa, hidden size 2048 |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 recomendado en 16 GiB de VRAM; ampliable a 524.288 |
| Tipos de cuantizacion | Expertos enrutados en NVFP4; proyecciones densas en Q6_K (250 tensores); normas y tensores pequenos en BF16/F32; tabla PLE (`per_layer_token_embd`) F8_E4M3 convertida a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor propietario del motor Basalt); no se distribuyen safetensors ni GGUF en este repo |
| Tamano del pack | 46,17 GB (43,00 GiB) |
| Tamano del repositorio | 91,5 GB |
| Modelo base | Qwen4-35B-A3B-Uncensored-NVFP4 |
| Motor de inferencia | Basalt v0.7.0+ / main (NVIDIA Blackwell `sm_120`) |
| Extras incluidos | DFlash 2 drafter, MTP drafter con `mtp/draft_vocab`, codificador de vision Qwen3-VL, perfil de expertos `qwen4exp-40x256.prof` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 40 capas, 256 expertos por capa y un tamano oculto de 2048, del que se activan aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. El pack no re-cuantiza: los expertos enrutados se reempaquetan bit a bit desde el checkpoint fuente en NVFP4, mientras que las proyecciones densas se almacenan en Q6_K y las normas y tensores pequenos se mantienen en BF16/F32. La tabla de embeddings por capa (PLE) pasa de F8_E4M3 a Q8_0. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; tampoco detalla el proceso de "uncensoring" aplicado al modelo original.

La innovacion tecnica del pack esta en el motor y en los artefactos de aceleracion. Incluye el drafter especulativo DFlash 2 (`RadixArk/Qwen4-35B-A3B-Dflash2`), que acelera la decodificacion con bloques borrador y alcanza tasas de aceptacion del 69-100 % segun la carga, y un drafter MTP con vocabulario de borrador propio como respaldo. El codificador de vision de Qwen3-VL (unos 864 MiB) se mantiene en RAM fijada y solo toma prestados expertos cuando se usa vision dinamica. El perfil de expertos `qwen4exp-40x256.prof` guia la cache de expertos para maximizar el hit rate en GPU (91-98 % en las pruebas del autor). El KV cache se puede fijar en int8, que el autor describe como sin perdida frente a FP16 y con solo 100-220 MiB extra a 256K-512K de contexto.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning-budget-tokens`, hasta 24.576 tokens en la configuracion recomendada).
- Generacion de codigo y resolucion de problemas algoritmicos: el autor reporta 30/30 en 15 tareas dificiles con tests unitarios (LeetCode Hard, DP, grafos, SQL, JSON estricto).
- Razonamiento matematico: problemas de CRT, derangements, coin change y logica tipo Zebra en la evaluacion del autor.
- Vision: codificador Qwen3-VL integrado, con modo `dynamic` que mantiene el encoder en RAM fijada.
- Tool calling y flujos agenticos: la configuracion recomendada incluye `presence-penalty: 0.3` para evitar bucles repetitivos de pensamiento en workflows de herramientas.
- Contexto largo: ventana nativa de 1M tokens, con 256K recomendado en 16 GiB y 512K ampliable con streaming de KV a RAM del sistema.
- Decodificacion especulativa con DFlash 2 y fallback MTP, con tasas de aceptacion medidas del 69-100 %.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la evaluacion menciona matematicas multi-paso en vietnamita, pero no se declara cobertura de idiomas).
- Modo "uncensored": el modelo base elimina restricciones de contenido, lo que afecta a la politica de seguridad en produccion.

## Casos de uso

- Asistencia de codigo en local con contexto de repositorio: con 256K-512K tokens de ventana y un hit rate de expertos del 91-98 %, se puede cargar un monorepo mediano y mantener conversaciones de refactorizacion sin perder contexto entre archivos.
- Razonamiento algoritmico y resolucion de problemas con tests: el pack esta validado en tareas tipo LeetCode Hard con verificacion unitaria, por lo que encaja en pipelines de generacion de soluciones evaluadas automaticamente.
- Agentes con tool calling en bucle: la combinacion de `presence-penalty: 0.3`, `reasoning-budget-tokens: 24576` y decodificacion especulativa permite cadenas largas de llamadas a herramientas sin caer en repeticiones, con latencias de 140-285 tok/s en decodificacion.
- Procesamiento de documentos largos con vision: el codificador Qwen3-VL en modo dinamico permite extraer informacion de PDFs o capturas junto a texto de contexto largo, manteniendo el encoder en RAM fijada para no competir por VRAM.
- Analisis de codigo sobre contextos de ~200K tokens: la prueba del autor con 206.389 tokens de prompt y 9.800 de generacion a 277 tok/s demuestra viabilidad para revision de seguridad o auditoria de dependencias en un solo paso.
- Despliegue local en estacion de trabajo Blackwell: con una RTX 5060 Ti de 16 GiB, 80 GiB de DDR4 y el perfil de expertos, se sirve un modelo de 35B MoE con vision y 256K de contexto sin infraestructura cloud.
- Generacion de prosa y conversacion de baja latencia: 171-177 tok/s en decodificacion con prompts cortos, adecuado para chat interactivo o generacion de contenido en local.
- Experimentacion con modelos sin censura: util para investigacion sobre comportamiento de modelos sin alineacion, con la advertencia de que requiere filtros externos en cualquier despliegue publico.

## Benchmarks y rendimiento

Resultados publicados por el autor en `basalt-bench` (`-t conv,struct,prose -p 16384 -r 2 --seed 42`) sobre RTX 5060 Ti 16 GiB, i5-12400F, 80 GiB DDR4-3200, Windows x64, CUDA 13.4:

| Test | Este pack (Uncensored-NVFP4 + DFlash 2) | Pack oficial (jesdga/Qwen4-35B-A3B-Basalt) |
|---|---:|---:|
| `tg conv` (media / run 2) | 116 ± 13 tok/s (run 2: 125,3; 73,2 % acc) | 111 ± 5 tok/s (run 2: 115,0; 65,9 % acc) |
| `tg struct` (media / run 2) | 341 ± 24 tok/s (run 2: 357,9; 95,3 % acc) | 355 ± 20 tok/s (run 2: 369,4; 93,7 % acc) |
| `tg prose` (media / run 2) | 97 ± 2 tok/s (run 2: 98,4; 61,8 % acc) | 92 ± 5 tok/s (run 2: 95,6; 59,6 % acc) |
| `pp16384` (run 1 / run 2) | 1.385 / 4.809 tok/s | 1.579 / 7.822 tok/s |

Evaluacion de codigo y razonamiento (15 tareas dificiles con tests unitarios, 2 semillas = 30 ensayos, `temperature=0.6, top_p=0.95, top_k=20, presence_penalty=0.3, reasoning_effort="high"`):

| Metrica | Este pack | Pack oficial |
|---|---:|---:|
| Pass@1 (30 ensayos) | 30/30 (100,0 %) | 29/30 (96,7 %) |
| Pass@2 (15 tareas) | 15/15 (100,0 %) | 15/15 (100,0 %) |
| Velocidad media de decodificacion | 178,9 tok/s | 182,8 tok/s |

Throughput en servicio real con contexto de 256K:

| Carga | Tokens de prompt | Prefill | Decodificacion (DFlash 2) | Aceptacion del drafter | Hit rate de expertos en GPU |
|---|---:|---:|---:|---:|---:|
| Conversacion | 78 | 319,3 tok/s | 171,5 tok/s (512 tok) | 69 % (`dl=2.4`) | 97,8 % |
| Estructurado | 138 | 438,8 tok/s | 285,3 tok/s (512 tok) | 100 % (`dl=5.4`) | 95,4 % |
| Prosa | 59 | 334,7 tok/s | 177,6 tok/s (512 tok) | 70 % (`dl=2.5`) | 98,2 % |
| Generacion larga (prompt 13,7K) | 13.682 | 2.405 tok/s (5,7 s) | 140,1 tok/s (41.116 tok) | 82 % (`dl=2.5`) | 97,3 % |
| Codigo/estructurado (~206K ctx) | 206.389 | 3.046 tok/s (5,2 s, 190K en cache) | 277,2 tok/s (9.800 tok) | 98 % (`dl=7.4`) | 91,6 % |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son mediciones del autor sobre su propio arnes.

## Requisitos de hardware

- VRAM: el pack ocupa 46,17 GB en disco, pero el diseno permite ejecutarlo en 16 GiB de VRAM con `--kv int8`, `--kv-resident 163840`, `--max-context 262144`, `--expert-cache auto` y `--vram-reserve-mib 450`, apoyandose en cache de expertos en RAM del sistema.
- GPU recomendadas: el autor valida en RTX 5060 Ti 16 GiB (`sm_120`). El motor Basalt exige NVIDIA Blackwell (`sm_120`), por lo que GPUs anteriores (Ampere, Ada) no estan soportadas por este pack. Para contexto de 512K o mas conviene una GPU con mas VRAM (por ejemplo, RTX 5090 o profesionales Blackwell).
- RAM del sistema: el autor usa 80 GiB DDR4-3200; el codificador de vision (unos 864 MiB) y los expertos no residentes viven en RAM, por lo que 64-80 GiB es un minimo practico para 256K-512K de contexto.
- CPU: se probo con Intel Core i5-12400F (AVX2); no se documentan requisitos de AVX-512.
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16 GiB y superiores de la generacion Blackwell.
- Opciones de despliegue: motor Basalt oficial (`v0.7.0+` o `main`), con `basalt serve` o `basalt_config.json`; existe un fork opcional para Windows WDDM en `pmhaidn/basalt` (rama `qwen4-35b-a3b-fork`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario.
- Latencia y throughput: prefill de 1.385-4.809 tok/s a 16K de prompt y 2.405-3.046 tok/s en prompts de 13,7K-206K; decodificacion de 97-341 tok/s en `basalt-bench` y 140-285 tok/s en servicio real con DFlash 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Basalt (este pack) | 35B totales / 3B activos (MoE) | 1M nativo | `.basalt` / Basalt (Blackwell) | Apache 2.0 | Incluye DFlash 2, MTP, vision Qwen3-VL y perfil de expertos |
| jesdga/Qwen4-35B-A3B-Basalt (pack oficial) | 35B totales / 3B activos (MoE) | 1M nativo | `.basalt` / Basalt | no disponible | Referencia de comparacion del autor; mejor prefill (7.822 tok/s en run 2) y `tg struct` (355 tok/s), peor `tg conv` y `tg prose` |
| Qwen4-35B-A3B-Uncensored-NVFP4 (modelo base) | 35B totales / 3B activos (MoE) | 1M nativo | NVFP4 (checkpoint fuente) | Apache 2.0 (segun este repo) | Origen del pack; requiere empaquetado para Basalt |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (drafter) | no disponible | no disponible | no disponible | Drafter especulativo incluido en el pack, no es un modelo completo |

No se dispone de datos para comparar con alternativas de otros fabricantes (por ejemplo, modelos MoE de 30-40B en GGUF) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored": se ha eliminado total o parcialmente la alineacion de seguridad, por lo que puede generar contenido danino, ilegal o sesgado. Cualquier despliegue publico necesita filtros externos y moderacion.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de veracidad ni de calibracion en la informacion disponible.
- Dependencia de hardware: el motor Basalt exige NVIDIA Blackwell (`sm_120`); no funciona en Ampere, Ada ni GPUs de otros fabricantes con este pack.
- Formato propietario: `.basalt` no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- Rendimiento sensible a la configuracion: el autor recomienda `presence-penalty: 0.3` y `reasoning-budget-tokens: 24576` para evitar bucles de pensamiento; sin estos ajustes, los flujos agenticos pueden degradarse.
- Contexto efectivo menor que el nativo: 1M tokens es el maximo nativo, pero en 16 GiB se recomienda 256K y el rendimiento de prefill cae con prompts muy largos (1.385 tok/s en el primer run a 16K, frente a 4.809 en el segundo).
- Idiomas no declarados: no hay lista oficial de idiomas soportados; la evaluacion incluye una tarea en vietnamita, pero no se puede inferir cobertura multilingue amplia.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no detalla las obligaciones de atribucion ni si el modelo base impone restricciones adicionales; conviene verificar la licencia del checkpoint Qwen4 original.
- Trazabilidad limitada: solo 2 likes y una model card en ingles sin datos de entrenamiento ni evaluaciones academicas; la mayoria de las cifras provienen del propio autor y no han sido replicadas de forma independiente.
- Windows x64 es el unico entorno validado en la model card; el soporte en Linux se asume por el motor Basalt, pero no se documenta en el repo.

## Enlaces

- Hugging Face del pack: https://huggingface.co/haipm1998/Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base: https://huggingface.co/haipm1998/Qwen4-35B-A3B-Uncensored-NVFP4 (referenciado como `Qwen4-35B-A3B-Uncensored-NVFP4`)
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Fork opcional para Windows WDDM: https://github.com/pmhaidn/basalt/tree/qwen4-35b-a3b-fork
- Pack oficial de comparacion: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt (referenciado en la model card)
