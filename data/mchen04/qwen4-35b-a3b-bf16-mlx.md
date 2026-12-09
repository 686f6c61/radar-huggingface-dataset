# mchen04/Qwen4-35B-A3B-BF16-MLX

## Resumen

Qwen4-35B-A3B-BF16-MLX es una conversión lossless a formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, orientada a la inferencia en Apple Silicon mediante la librería `mlx-vlm`. El modelo original es un transformer de tipo mixture-of-experts (MoE) con capacidades de visión y lenguaje (pipeline `image-text-to-text`), y esta edición preserva bit a bit los 1.466 tensores lógicos BF16 originales repartidos en 33 shards, sin poda de expertos ni cuantización adicional. El autor de la conversión es el usuario `mchen04`, no el desarrollador del modelo base.

La relevancia de esta edición concreta reside en su estrategia de despliegue: mantiene los pesos en BF16 (16 bits por peso) pero permite ejecutarlos en Macs con solo 24 GiB de RAM unificada mediante streaming por HTTP Range de los shards, con una caché configurable en memoria y en disco. Esto permite ejecutar un modelo cuyo tamaño en disco es de 105,84 GiB en hardware de consumo Apple sin degradar la precisión de los pesos. El checkpoint está pensado para el stack `mlx` 0.32.5 y `mlx-vlm` 0.8.2.

El repositorio tiene 237 descargas y 0 likes en el momento de la consulta, fue creado el 5 de diciembre de 2026 y actualizado el 7 de diciembre de 2026. La licencia declarada es Apache-2.0, heredada del modelo base. Forma parte de una colección de 9 builds MLX del mismo modelo base (BF16, 8/6/4 bits sin poda y variantes REAP128/REAP192).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capacidades vision-language (tipo `qwen4_moe`, segun tags) |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (16 bits); la coleccion incluye ademas 8, 6 y 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 33 shards, 1.506 tensores almacenados / 1.466 logicos |
| Tamano en disco | 105,84 GiB |
| Bits efectivos por peso | 16.000 (residente y con PLE incluido) |
| Biblioteca | mlx (mlx-vlm) |
| Modelo base | Qwen/Qwen4-35B-A3B (revision 849378c8db0d) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con torre de visión, segun los tags `qwen4_moe`, `moe` y `vision-language`. Esta edición MLX no modifica la arquitectura: es una conversión lossless que conserva los 1.466 tensores lógicos BF16 bit a bit, incluyendo 31 tensores `mtp.*` (multi-token prediction / decodificacion especulativa) que `mlx-vlm 0.8.2` elimina en tiempo de ejecucion. Tambien conserva la tabla PLE (probablemente positional/lookup embedding) dentro de los propios shards, sin fichero externo `ple-store.json`, y la corta bajo demanda mediante HTTP Range.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento. La unica innovacion tecnica documentada en esta ficha es la del propio checkpoint: streaming de pesos por HTTP Range con cache en memoria (`--cache-gib`) y en disco (`--disk-cache-gib`), lo que permite inferencia acotada en Macs de 24 GiB. El autor indica que no se aplico poda (todos los expertos base retenidos) y que la reconstruccion es verificable con `reproduce.py --mode verify-rebuild`.

## Capacidades

- Generacion de texto y respuesta a preguntas: el benchmark del autor reporta 9/10 en QA de texto held-out.
- Razonamiento visual y respuesta a preguntas sobre imagenes: 4/4 en QA de vision held-out; pipeline `image-text-to-text`.
- Procesamiento de imagenes junto a texto en un unico prompt (flag `--image` en el runner).
- Decodificacion greedy reproducible (`temperature=0.0`).
- Tensores de decodificacion especulativa (`mtp.*`) presentes en los shards, aunque no explotados por `mlx-vlm` 0.8.2.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.

## Casos de uso

- Evaluacion de modelos Qwen4 en Apple Silicon: investigadores que quieran medir el comportamiento del modelo base en BF16 sobre un Mac sin GPU dedicada, usando el runner de streaming para no exigir 128 GiB de RAM.
- Pruebas de calidad de referencia (baseline) frente a las variantes cuantizadas de la coleccion: al ser lossless, sirve para comparar la degradacion de las ediciones 8/6/4 bits y REAP con el original.
- Desarrollo de pipelines vision-language en local: prototipado de tareas de image-text-to-text (descripcion de imagenes, QA visual) en un M4 Mac mini de 24 GiB con `--disk-cache-gib 36`.
- Verificacion de reconstruccion de checkpoints: el `reproduce.py --mode verify-rebuild` permite auditar que la conversion MLX reproduce exactamente los tensores BF16 del modelo base.
- Inferencia por lotes de baja frecuencia en estaciones de trabajo Mac: con throughput de decodificacion bajo (0,025-0,058 tok/s medidos), es adecuado para tareas asincronas o de validacion, no para interactividad.
- Investigacion sobre decodificacion especulativa: los tensores `mtp.*` conservados permiten experimentar con implementaciones propias que los aprovechen, ya que `mlx-vlm` los descarta.
- Reproducibilidad de resultados cientificos: al fijar revision de pesos (`b8bfbeaac592381d149368100210d998f0317ffa`) y receta exacta de dependencias, facilita la replicacion de experimentos.

## Benchmarks y rendimiento

Resultados publicados por el autor en M4 Mac mini (24 GiB, macOS 26.2, `mlx 0.32.5`, `mlx-vlm 0.8.2`, `transformers 5.26.0`):

| Metrica | Valor |
|---|---|
| Perplejidad held-out (seed 42) | 3,632 |
| QA de texto held-out | 9/10 (90,0%) |
| QA de vision held-out | 4/4 (100,0%) |
| Pico de memoria MLX | 14,03 GiB |
| Tamano en disco | 105,84 GiB |

Velocidad por longitud de contexto (decodificacion greedy, `max_tokens=16`, 1 warmup + 3 runs):

| Contexto | Tokens de prompt | Prompt tok/s (mediana) | Decode tok/s (mediana) | Tokens generados | Pico MLX | Errores |
|---|---|---|---|---|---|---|
| 128 | 153 | 0,263 (0,257-0,277) | 0,058 (0,056-0,059) | 16 | 13,76 GiB | 0 |
| 512 | 517 | 0,210 (0,180-0,354) | 0,025 (0,022-0,044) | 16 | 14,03 GiB | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El throughput medido es muy bajo (decenas de milisegundos por token), consecuencia del streaming de pesos desde disco/red.

## Requisitos de hardware

- VRAM/RAM estimada: 128 GiB o mas de memoria unificada para cargar los pesos residentes con `mlx-vlm` estandar; 24 GiB es suficiente en modo streaming con cache (`--cache-gib 6 --disk-cache-gib 16`, o 36 para vision).
- Pico de memoria medido: 14,03 GiB en M4 de 24 GiB con streaming.
- GPU recomendadas: Apple Silicon (M4 Mac mini validado); no se documenta soporte en A100, H100 ni RTX 4090 para este checkpoint MLX.
- Cabe en GPU de consumo: si, en Apple Silicon de 24 GiB o mas mediante streaming; en GPUs NVIDIA no es el formato objetivo.
- Opciones de despliegue: `mlx-vlm` 0.8.2 (stock) en Macs de 128 GiB o mas; runner `qwen4_mlx.lossless_remote` incluido en `recipe/` para Macs de 24 GiB; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prompt 0,21-0,26 tok/s y decodificacion 0,025-0,058 tok/s en M4 de 24 GiB con streaming; no disponible para el modo residente en 128 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BF16-MLX (esta ficha) | 56,8B (safetensors) | no disponible | BF16 | Apache-2.0 | Lossless, streaming en 24 GiB |
| Qwen4-35B-A3B-8bit-MLX (misma coleccion) | mismo base | no disponible | 8 bits | Apache-2.0 | 56,99 GiB disco, 9,36 GiB pico |
| Qwen4-35B-A3B-4bit-MLX (misma coleccion) | mismo base | no disponible | 4 bits | Apache-2.0 | 31,15 GiB disco, 9,70 GiB pico |
| Qwen4-35B-A3B-REAP192-4bit-MLX | mismo base, podado | no disponible | 4 bits | Apache-2.0 | 26,92 GiB disco, modo residente |

No se dispone de datos de rendimiento de modelos de otros desarrolladores (Llama, Mistral, Gemma, etc.) en la informacion proporcionada, por lo que no se puede establecer una comparativa cruzada fiable.

## Limitaciones y advertencias

- Repeticion en decodificacion greedy con vision: el autor documenta que, aunque la identificacion de formas paso el fixture visual, la decodificacion greedy (`temperature=0.0`) repitio hasta el limite de 256 tokens.
- Throughput muy bajo: 0,025-0,058 tok/s de decodificacion en M4 de 24 GiB con streaming; no apto para uso interactivo en ese hardware.
- Requisito de 128 GiB de RAM para el modo residente con `mlx-vlm` estandar; el modo streaming exige descarga continua de shards por red.
- Tensores `mtp.*` (decodificacion especulativa) preservados pero descartados por `mlx-vlm` 0.8.2; su potencial no se aprovecha en el stack actual.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue ni evaluar sesgos por idioma.
- Riesgo de alucinacion: no cuantificado en la informacion; el benchmark de QA held-out es de solo 10 preguntas de texto y 4 de vision, muestra demasiado pequena para conclusiones robustas.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones y posibles avisos del modelo base Qwen4-35B-A3B; conviene revisar la model card original.
- Dependencias muy especificas y fijadas (commit concreto de `mlx-vlm`, `transformers==5.26.0`, `huggingface_hub==2.5.0`); la reproducibilidad fuera de ese stack no esta garantizada.
- El checkpoint es una conversion de terceros (`mchen04`), no una publicacion oficial de Qwen; el soporte y las actualizaciones dependen del autor de la conversion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Qwen4-35B-A3B (MLX): https://huggingface.co/collections/mchen04/qwen4-35b-a3b-mlx-6b16ecd034f32c704f590b79
- Variante 8 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Variante 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Variante 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Variante REAP192 8 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Variante REAP192 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Variante REAP192 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Variante REAP128 6 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Variante REAP128 4 bits: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
