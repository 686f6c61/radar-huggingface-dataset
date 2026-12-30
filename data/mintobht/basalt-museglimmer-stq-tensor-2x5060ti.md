# MintoBHT/basalt-museglimmer-stq-tensor-2x5060ti

## Resumen

Basalt × Muse-Glimmer 1.5 30B STQ 3.00bpw es un repositorio de configuración, no un modelo con pesos publicados: su autor, MintoBHT, comparte los ajustes, parches y datos de pruebas en crudo necesarios para ejecutar el paquete cuantizado `Muse-Glimmer-1.5-30B-Coder393-EfficientThink-STQ-3.00bpw-Attn3.50.basalt` repartido en paralelismo tensorial entre dos GPU de 16 GB (2× RTX 5060 Ti).

El motivo de la publicación es una limitación del motor upstream: la PR #4358 de Basalt implementa modo tensor para pesos NVFP4, pero rechaza explícitamente los paquetes STQ_PAIR1. El autor publica una rama de parches (`museglimmer-stq-tensor`) que habilita ese camino para el pack STQ, junto con los resultados A/B que lo respaldan.

Las mediciones indican que la configuración STQ + KV int8 alcanza entre el 82,4 % y el 87,4 % de las tasas de decodificación de la alternativa NVFP4 + KV nvfp4 en modo tensor, y entre el 41,8 % y el 47,6 % en prefill, con una brecha atribuida a los kernels del pack STQ y no al enlace PCIe. La relevancia actual es de nicho: sirve a quienes quieran exprimir un modelo de 30B cuantizado a 3,00 bits por peso en dos tarjetas de consumo con Windows 11 y CUDA 12.8, sin hardware de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con GQA (h128 / 32Q / 2KV, GQA 16) y ventana de atención deslizante SWA de 2048; cuantización STQ tipo Trellis con esquema STQ_PAIR1 |
| Parámetros totales | 30B (según el nombre del paquete `Muse-Glimmer-1.5-30B-Coder393-EfficientThink-STQ-3.00bpw-Attn3.50.basalt`) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Ventana de atención SWA 2048; en las pruebas se lanza el motor con `--max-context 524288`; en el README aparece una prueba con prompt de 2232 tokens |
| Tipos de cuantización | STQ_PAIR1 a 3,00 bits por peso (atención 3,50 bpw); caché KV en int8 (también probado nvfp4); el repositorio no incluye los pesos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete `.basalt` (propio del motor Basalt, cuantización STQ); el repositorio no contiene pesos |

## Arquitectura y entrenamiento

La arquitectura del modelo es de transformer con GQA: 128 cabezas (h128), 32 cabezas de consulta y 2 cabezas clave-valor, configuración que el README anota como "GQA 16", además de atención de ventana deslizante de 2048 tokens (SWA 2048). El modelo está empaquetado con cuantización STQ (Trellis) en el formato STQ_PAIR1 a 3,00 bits por peso, con la atención a 3,50 bpw, en un archivo `.basalt` de 30B. No se dispone de datos sobre el entrenamiento del modelo original Muse-Glimmer (número de tokens, composición del dataset, RLHF o DPO), y el repositorio no documenta ninguno.

La innovación técnica del repositorio no está en el modelo, sino en la ruta de ejecución: sobre Basalt v0.11.0 (rama derivada de `jesdga95/basalt` PR #4358, rebasada sobre el head del autor `47926217ce227e336016a66546c712e989493561` el 28 de diciembre de 2026), el autor añade cuatro commits que permiten ejecutar packs STQ en modo tensor entre dos GPU. Los commit incluyen parches de `tree_window` (revisión de la PR #4358), una ruta de prompt STQ con dos trozos en vuelo, solapamiento de transferencias PCIe de los parciales de O y down, y la integración de las optimizaciones `draft_reaches` y `kv_only`. Se apoya además en decodificación especulativa (`--spec 16`), caché KV int8 y modo `--max-running 8` para concurrencia. El author-matched matrix se ejecutó con `--gpu-mode tensor`, `--max-context 524288`, `--vram-reserve-mib 1024` y `--vision`, lo que indica que el paquete soporta entrada visual según la bandera expuesta.

## Capacidades

- Generación de texto y razonamiento en modo "EfficientThink" (según el nombre del paquete del modelo).
- Orientación a código, a juzgar por el sufijo "Coder393" del paquete.
- Soporte de decodificación especulativa (`--spec 16`) y caché KV cuantizada (int8, con nvfp4 como alternativa).
- Soporte de vision, activado mediante la bandera `--vision` usada en las pruebas del autor.
- Requisitos de gramática GBNF: las pruebas de verificación cubren salida con GBNF.
- Logprobs y top-k con semilla: las pruebas cubren top-k (20/100) y logprobs.
- Concurrencia: probado con `--max-running 2` y configurado hasta `--max-running 8`.
- Multi-step reasoning y tool calling: no disponible (no se documenta en la información proporcionada).
- Idiomas: no disponible.

## Casos de uso

- Inferencia de un modelo de 30B en hardware de consumo: el paquete STQ a 3,00 bpw cabe repartido entre dos RTX 5060 Ti de 16 GB en modo tensor, lo que permite ejecutar un modelo que no entraría en una sola tarjeta de 16 GB.
- Evaluación de cuantización STQ frente a NVFP4: los datos A/B del repositorio (tok/s de decodificación y prefill, latencia por ventana) sirven para decidir qué cuantización desplegar en un entorno dado.
- Servicio de texto con contexto largo: el motor se lanza con `--max-context 524288` y se ha probado con prompts de 16 384 y 65 536 tokens, adecuado para tareas de recuperación y resumen de documentos extensos.
- Generación de código asistida: el paquete es de tipo "Coder" y soporta GBNF y decodificación especulativa, útil para rellenar plantillas estructuradas o código con formato restringido.
- Ajuste y parcheo del motor Basalt: la rama y los scripts de `bench/` sirven a quienes quieran reproducir la ejecución STQ en tensor en su propia máquina con Windows y CUDA 12.8.
- Validación de regresión del motor: la batería `ctest -L cpu` (169/169) y las pruebas de paridad de atención, glue, STQ y KV sirven como base para verificar cambios en el motor sin necesitar el modelo completo en GPU.
- Investigación sobre concurrencia y batching: la configuración `--max-running 8` y `--kv int8` con 27,6 KiB/token permite experimentar con batching y estado KV en dos tarjetas.

## Benchmarks y rendimiento

Los datos proceden de la matriz `basalt-bench` con `--seed 7 -t conv,struct,prose -p 16384,65536 --gpu 0,1 --gpu-mode tensor --max-context 524288 --max-running 8 --spec 16 --vram-reserve-mib 1024 --vision`, pack STQ y `--kv int8`, comparando la versión P1 con el port `ac0dfbb0`:

| Tarea / prueba | P1 | Port `ac0dfbb0` | Cambio |
|---|---:|---:|---:|
| conv (tok/s) | 116,25 | 118,15 | +1,64 % |
| struct (tok/s) | 443,12 | 448,89 | +1,30 % |
| prose (tok/s) | 83,03 | 84,50 | +1,77 % |
| pp16384 (tok/s) | 2042 | 2013 | −1,43 % |
| pp65536 (tok/s) | 1794 | 1816 | +1,22 % |

Comparativa frente a la PR #4358 (NVFP4 + `--kv nvfp4` en modo tensor):

| Configuración | conv | struct | prose | pp16k | pp65k |
|---|---:|---:|---:|---:|---:|
| NVFP4 + kv nvfp4 (tensor) | 137,85 tok/s | 513,75 tok/s | 102,55 tok/s | 4815 tok/s | 3812 tok/s |
| STQ + kv int8 (tensor) | 85,7 % del anterior | 87,4 % | 82,4 % | 41,8 % | 47,6 % |

Latencia por ventana (STQ vs NVFP4): 33,41 / 34,49 / 33,25 ms frente a 29,21 / 30,12 / 29,02 ms, una diferencia consistente de +14,4–14,6 %. El enlace 2× Gen5 x8 arroja un all-reduce de 41 µs, por lo que el autor atribuye la brecha a los kernels STQ y no al paralelismo tensorial.

Otros resultados A/B documentados:

| Prueba | Medición |
|---|---|
| ABBA rebasado (base `8b7222076` vs cand `63e6b93ef`) | conv +3,09 %, struct +2,57 %, prose +2,63 %; prefill plano |
| Prompt ABBA prose/code (mismo par) | +2,44 % / +2,62 % |
| Split vs tensor (mismo exe `8b7222076`) | conv +27,53 %, struct +30,45 %, prose +29,20 %; pp16384 +13,92 %, pp65536 +20,73 % |
| Prompt ABBA prose/code (split vs tensor) | +44,98 % / +27,48 % |
| Lanes STQ + #3687 (`7b4b17ad8` vs `63e6b93ef`) | prompt largo +7,89 % (~8,7k tokens) / +8,80 % (~17,2k tokens); decodificación con caché sin cambios |
| Memoria KV | int8 27,6 KiB/token frente a nvfp4 42,7 KiB/token |
| Pruebas CPU upstream | 169/169 correctas |
| Paridad tensor `museglimmer_tensor_parity` | 38 comprobaciones correctas, incluido `--bench` |
| Verificación bit-exacta | 3 hashes greedy; 8/8 comprobaciones campo a campo, incluido prompt de 2232 tokens en varios trozos |

Todas las pruebas ABBA se ejecutaron con límite de potencia de 180 W en ambas GPU.

## Requisitos de hardware

- VRAM: dos GPU de 16 GB (2 × RTX 5060 Ti 16 GB) en modo tensor; reserva de VRAM configurada de 1024 MiB (`--vram-reserve-mib 1024`). Un modelo de 30B a 3,00 bpw ocupa aproximadamente 11,3 GB en pesos, más caché KV int8 de 27,6 KiB/token.
- GPU recomendadas: el autor solo ha probado 2 × RTX 5060 Ti 16 GB; no hay datos de otros modelos de GPU.
- En tarjeta de consumo: sí, cabe en dos RTX 5060 Ti de 16 GB; en una sola tarjeta de 16 GB no se reporta la configuración.
- Enlace: PCIe 5.0 x8 en ambas ranuras; all-reduce de 41 µs.
- Plataforma de software: Windows 11 Pro, driver 610.88, CUDA 12.8, Basalt v0.11.0 compilado desde fuente. El build local requiere tres parches de la rama para CUDA 12.8.
- CPU/placa de la prueba: Ryzen 7 9700X, MAXSUN MS-iCraft B850 AIGA (BIOS E2.4D).
- Opciones de despliegue: motores basados en Basalt (`basalt`, `basalt-bench`, `basalt-stq-lanes.exe`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: por ventana 33,25–34,49 ms en STQ frente a 29,02–30,12 ms en NVFP4; throughput de decodificación 83–448 tok/s según tarea y 1794–2042 tok/s en prefill.

## Comparativa con modelos similares

| Aspecto | STQ + kv int8 (este repo) | NVFP4 + kv nvfp4 (PR #4358) |
|---|---|---|
| Paquete | `Muse-Glimmer-1.5-30B-…-STQ-3.00bpw-Attn3.50.basalt` | Paquete NVFP4 del modelo base |
| Modo | Tensor entre 2 GPU, parcheado por el autor | Tensor entre 2 GPU, soportado upstream |
| Decodificación | 116,25 / 443,12 / 83,03 tok/s (conv/struct/prose) | 137,85 / 513,75 / 102,55 tok/s |
| Prefill | 2042 / 1794 tok/s (16k / 65k) | 4815 / 3812 tok/s |
| Caché KV | 27,6 KiB/token (int8) | 42,7 KiB/token (nvfp4) |
| Licencia del repositorio | MIT | no disponible (PR upstream) |
| Disponibilidad | Repositorio de configuración y parches | Upstream PR #4358 |

No se dispone de comparaciones con otros modelos de 30B fuera del ecosistema Basalt: no disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin descargar el paquete `.basalt` del modelo Muse-Glimmer no se puede ejecutar nada.
- Toda la configuración probada es Windows 11 + CUDA 12.8 + Basalt compilado desde una rama de parches; el build local exige tres parches específicos de CUDA 12.8 y no se ha validado en Linux ni en otros drivers.
- La rama se rebasa con frecuencia (del 28 y 29 de diciembre de 2026): el head del autor y los commits cambian, y las tablas A/B se midieron en instantáneas distintas (`ec81fa82`, `b9128949`, `8b7222076`, `63e6b93ef`, `7b4b17ad8`), lo que exige reproducir la verificación antes de desplegar.
- Basalt v0.12.0 se evaluó y no se adoptó porque no soporta Muse tensor en main; solo se absorbió la idea #3687.
- Las tasas de decodificación STQ son entre un 12 % y un 18 % inferiores a las de NVFP4 en el modo tensor, y la brecha se atribuye a los kernels STQ: no se espera cerrar con mejor enlace.
- No hay informe de sesgos, alucinación, idiomas ni calidad de salida del modelo más allá de las pruebas de paridad y bit-exactitud; la evaluación es de rendimiento del motor, no de calidad de generación.
- Licencia MIT en el repositorio de configuración, pero la licencia y términos de uso del modelo subyacente Muse-Glimmer no se indican en la información disponible: verificar antes de uso comercial.
- Requiere dos GPU de 16 GB; el paquete STQ_PAIR1 no funciona en la PR #4358 sin los parches del autor.

## Enlaces

- Hugging Face: https://huggingface.co/MintoBHT/basalt-museglimmer-stq-tensor-2x5060ti
- Rama de código en GitHub: https://github.com/MintoBHT1/basalt/tree/museglimmer-stq-tensor
- Repositorio de configuración y parches: https://github.com/MintoBHT1/basalt-museglimmer-stq-2x5060ti
- PR de origen upstream: `jesdga95/basalt` PR #4358 (`glimmer-tensor-exchange`)
- Informe de benchmarks citado en la model card: `bench/STANDARD_MATRIX_REPORT.md` y carpetas `bench/rebase_abba/`, `bench/pr1_split_tensor_abba/`, `bench/stq_lanes/` del repositorio de GitHub
- Paper, blog, demo oficial: no disponibles
