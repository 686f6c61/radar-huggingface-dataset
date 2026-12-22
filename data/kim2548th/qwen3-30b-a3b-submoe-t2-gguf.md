# kim2548TH/Qwen3-30B-A3B-SubMoE-T2-GGUF

## Resumen

Qwen3-30B-A3B-SubMoE-T2-GGUF es una cuantizacion GGUF de un solo archivo del modelo MoE Qwen/Qwen3-30B-A3B, publicada por el usuario kim2548TH. No es un modelo entrenado desde cero, sino un "splice" bit-exacto de dos cuantizaciones oficiales de Unsloth: la base UD-IQ2_XXS (2,58 bpw en MoE) y 30 tensores sensibles Gate/Up de la Q4_K_S (4,54 bpw), dando como resultado un archivo de unos 11,8 GB a 3,03 bpw en las capas MoE.

El objetivo es ofrecer una alternativa de compromiso entre las cuantizaciones de 2 bits y 4 bits: cabe integramente en GPUs de 16 GB con margen para KV cache largo y puede ejecutarse en portatiles de 4 GB mediante offload de MoE a CPU (-cmoe). Segun los datos del autor, supera a Q2_K y UD-IQ2_XXS en perplejidad sobre ingles, Python y tailandes, y con un parche opcional de gate-skip se acerca al 91 % del rendimiento de Q4_K_S en ingles.

El modelo hereda la arquitectura MoE de Qwen3-30B-A3B (30,5 mil millones de parametros totales, aproximadamente 3 mil millones activos) y la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda Qwen3-30B-A3B; 48 capas, 128 expertos) |
| Parametros totales | 30.532.122.624 (30,53 B) |
| Parametros activos | No disponible en la informacion proporcionada (el nombre del modelo base indica ~3B activos) |
| Longitud de contexto | No disponible en los metadatos; los ejemplos de ejecucion usan -c 32768 |
| Tipos de cuantizacion | GGUF de 3,03 bpw en capas MoE (splice de UD-IQ2_XXS + Q4_K_S); imatrix |
| Idiomas soportados | Ingles (en), tailandes (th), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3, archivo unico de ~12,1 GB (tamano del repo 12,1 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion sin entrenamiento ni re-cuantizacion: un splice bit-exacto a nivel de tensor completo construido con la herramienta SubMoE-Splice. Se parte de Qwen3-30B-A3B-UD-IQ2_XXS.gguf (2,58 bpw en MoE) y se sustituyen 30 tensores Gate/Up de frontera o sensibles por sus equivalentes de Qwen3-30B-A3B-Q4_K_S.gguf (4,54 bpw), lo que eleva la media a 3,03 bpw en las capas MoE. El resultado es un GGUF v3 estandar, compatible sin cambios con llama.cpp, Ollama y LM Studio.

El modelo base Qwen3-30B-A3B es un transformer MoE de Qwen con 48 capas y 128 expertos. No se proporcionan en la informacion disponible detalles sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni innovaciones del modelo base. La innovacion de esta publicacion es el propio metodo de splice y un parche opcional de 60 lineas para llama.cpp que activa un gate-skip uniforme del ~22 % (variable SUBMOE_SKIP_TAU=0.10), denominado SubMoE-T_SKIP. El autor indica que Qwen3-30B-A3B no incluye cabecera MTP de decodificacion especulativa, por lo que no se usa el flag --spec-draft-n-max.

## Capacidades

- Generacion de texto conversacional y multilingue (ingles, tailandes y otros idiomas del modelo base).
- Razonamiento y generacion de codigo (los benchmarks del autor incluyen un corpus de Python).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; depende de las capacidades del modelo base Qwen3-30B-A3B.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; depende del modelo base.
- Modo thinking: no disponible en la informacion proporcionada; el modelo base Qwen3 emplea etiquetas think.
- Ejecucion con offload parcial de MoE a CPU (-cmoe) para equipos con poca VRAM.
- Gate-skip dinamico opcional (~22 % de expertos omitidos) mediante parche de llama.cpp.

## Casos de uso

- Despliegue en GPU de 16 GB: el archivo de 12,1 GB cabe al 100 % en VRAM con -ngl 99, dejando espacio para KV cache cuantizado (q4_0) y contexto de hasta 32.768 tokens; adecuado para servicios de generacion de texto en una unica GPU consumer o profesional de gama media.
- Portatiles con 4 GB de VRAM: mediante -cmoe se descargan las capas MoE a CPU y se mantiene el resto en GPU, permitiendo ejecutar un modelo de 30B en hardware muy limitado.
- Sustitucion directa de cuantizaciones de 2 bits: al ser GGUF v3 estandar, puede reemplazar a Q2_K o UD-IQ2_XXS en pipelines existentes de llama.cpp, Ollama o LM Studio con una mejora de perplejidad documentada en ingles, Python y tailandes.
- Procesamiento de codigo en local: el autor reporta PPL de 2,571 en un corpus de Python de 16K tokens, por lo que es util para autocompletado o asistencia de codigo en entornos sin conexion.
- Atencion en tailandes o entornos multilingues: el modelo declara soporte de tailandes y el autor reporta PPL de 3,952 en Wikipedia en tailandes, inferior a las alternativas de 2 bits.
- Experimentacion con gate-skip dinamico: aplicando el parche libggml-cpu.so y SUBMOE_SKIP_TAU=0.10 se reduce el coste de computo en CPU (~22 % de expertos omitidos) con una perdida de perplejidad moderada, util para prototipos de inferencia eficiente en CPU.

## Benchmarks y rendimiento

Datos publicados por el autor (Exp 24, 57.344 tokens held-out, NVIDIA H200). Perplejidad menor es mejor:

| Modelo (Qwen/Qwen3-30B-A3B, 48L x 128E) | MoE almacenado (efectivo) bpw | EN 24K PPL | Python 16K PPL | Thai Wiki 16K PPL |
|---|---|---|---|---|
| BF16 (referencia) | 16,00 | 10,396 | 2,498 | 3,791 |
| Unsloth Q4_K_S | 4,54 | 10,571 | 2,509 | 3,787 |
| Unsloth Q2_K | 2,90 | 11,446 | 2,655 | 4,055 |
| Unsloth UD-IQ2_XXS | 2,58 | 11,441 | 2,646 | 4,035 |
| SubMoE-T2 (este repo, 0 % skip) | 3,03 | 10,986 | 2,571 | 3,952 |
| SubMoE-T_SKIP (22,2 % gate-skip) | 3,03 (2,82) | 10,648 | 2,549 | 3,943 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~12,1 GB para el archivo completo; el autor indica que cabe integramente en GPU de 16 GB con KV cache cuantizado (q4_0) y contexto de 32.768 tokens.
- GPU recomendadas: cualquier GPU de 16 GB o mas (el autor cita 16 GB como objetivo); las pruebas de referencia se realizaron en NVIDIA H200. No se especifican modelos concretos como RTX 4090, A100 o H100.
- Ejecucion en consumer GPU: si, en GPUs de 16 GB (por ejemplo, gama RTX x080/x090 de 16 GB o superior) con -ngl 99; en portatiles de 4 GB mediante -cmoe (offload de MoE a CPU).
- Opciones de despliegue: llama.cpp (llama-server), Ollama y LM Studio, al ser GGUF v3 estandar; no se menciona soporte de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El gate-skip opcional reduce el computo en CPU en torno a un 22 % de expertos omitidos, sin cifras de latencia absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | bpw MoE | EN 24K PPL | Licencia | Formato |
|---|---|---|---|---|---|
| SubMoE-T2 (este repo) | 30,53 B | 3,03 | 10,986 | Apache-2.0 | GGUF unico 12,1 GB |
| Unsloth UD-IQ2_XXS | 30,53 B | 2,58 | 11,441 | Apache-2.0 | GGUF |
| Unsloth Q2_K | 30,53 B | 2,90 | 11,446 | Apache-2.0 | GGUF |
| Unsloth Q4_K_S | 30,53 B | 4,54 | 10,571 | Apache-2.0 | GGUF |

Frente a las alternativas de 2 bits, SubMoE-T2 mejora la perplejidad en las tres lenguas evaluadas con un incremento moderado de tamano; frente a Q4_K_S queda a 0,415 puntos de PPL en ingles con un 33 % menos de bits por peso en MoE. No hay comparativas con modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- Es una cuantizacion agresiva (3,03 bpw en MoE): la perdida frente a BF16 es medible (10,986 frente a 10,396 en EN PPL), por lo que no es adecuada para tareas que exijan maxima fidelidad numerica.
- Riesgo de alucinacion: inherente al modelo base; no se aportan evaluaciones de factualidad.
- Los unicos idiomas declarados son ingles, tailandes y multilingue generico; el rendimiento en castellano no esta evaluado.
- El gate-skip de ~22 % requiere un parche de llama.cpp (libggml-cpu.so) no incluido en el repositorio; sin el parche solo funciona el modo estandar sin skip.
- El modelo no incluye cabecera MTP de decodificacion especulativa, por lo que no se beneficia de esa tecnica en llama.cpp.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la atribucion al modelo base Qwen/Qwen3-30B-A3B y a las cuantizaciones de Unsloth.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es limitada.
- Los benchmarks son responsabilidad del autor y no han sido verificados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kim2548TH/Qwen3-30B-A3B-SubMoE-T2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Cuantizaciones donantes (Unsloth): https://huggingface.co/unsloth/Qwen3-30B-A3B-GGUF
- Herramienta SubMoE-Splice (GitHub): https://github.com/KIM2548TH/submoe-splice
- Paper (PDF, release v3.3-arxiv-ready): https://github.com/KIM2548TH/submoe-splice/releases/tag/v3.3-arxiv-ready
- Parche gate-skip para llama.cpp: https://github.com/KIM2548TH/submoe-splice/blob/main/patches/llama_cpp_b13385_submoe_skip.patch
