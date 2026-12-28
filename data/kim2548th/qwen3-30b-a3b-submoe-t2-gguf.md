# kim2548TH/Qwen3-30B-A3B-SubMoE-T2-GGUF

## Resumen

Qwen3-30B-A3B-SubMoE-T2-GGUF es una cuantización experimental en formato GGUF del modelo MoE Qwen3-30B-A3B de Alibaba Qwen, publicada por el usuario kim2548TH. No es un reentrenamiento ni una cuantización convencional: se trata de un "splice" bit-exacto de tensores completos que combina dos GGUF oficiales de Unsloth —la base UD-IQ2_XXS (2,58 bpw en el MoE) y un donante Q4_K_S (4,54 bpw)— sustituyendo 30 de los 96 tensores Gate/Up de los expertos considerados sensibles o de frontera.

El resultado es un único archivo de 12,1 GB con 3,03 bpw efectivos en las capas MoE, que cabe íntegramente en una GPU de 16 GB (y puede ejecutarse con offload de expertos a CPU en equipos de 4 GB de VRAM mediante `-cmoe`). El modelo conserva los 30.532.122.624 parámetros del Qwen3-30B-A3B original y su licencia Apache-2.0.

Su relevancia radica en que mejora simultáneamente a Q2_K y UD-IQ2_XXS en perplejidad sobre inglés, Python y tailandés sin requerir código personalizado: es un GGUF v3 estándar, compatible directamente con llama.cpp, Ollama y LM Studio. La herramienta SubMoE-Splice y los resultados completos están publicados en el repositorio GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas x 128 expertos), derivada de Qwen3-30B-A3B |
| Parametros totales | 30.532.122.624 |
| Parametros activos | No disponible en la informacion proporcionada (el sufijo A3B del modelo base indica ~3B activos) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en los comandos del autor; no se especifica el maximo nativo) |
| Tipos de cuantizacion | GGUF mixto: base UD-IQ2_XXS (2,58 bpw MoE) con 30/96 tensores Gate/Up sustituidos por Q4_K_S (4,54 bpw); 3,03 bpw efectivos en MoE |
| Idiomas soportados | Ingles, tailandes, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (archivo unico de 12,1 GB; repo de 12,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B, un transformer con mezcla de expertos de 48 capas y 128 expertos por capa. Sobre esa base, el autor aplica SubMoE-Splice, una técnica de empalme de tensores completos sin entrenamiento ni recuantización: se copian tensores Gate/Up de 30 de los 96 tensores considerados de frontera o sensibles desde el GGUF Q4_K_S de Unsloth, manteniendo el resto en el formato UD-IQ2_XXS. Todos los tensores resultantes son bit-exactos respecto a sus fuentes, de modo que el archivo no introduce artefactos de recuantización adicionales.

No hay datos de entrenamiento propios: el proceso no implica entrenamiento, RLHF ni DPO. La evaluación publicada por el autor (experimento 24 sobre NVIDIA H200, 57.344 tokens retenidos) muestra que el empalme reduce la perplejidad en inglés de 11,441 (UD-IQ2_XXS) a 10,986, en Python de 2,646 a 2,571 y en Wikipedia en tailandés de 4,035 a 3,952, superando también a Q2_K en los tres corpus. El autor publica además un parche opcional de 60 líneas para llama.cpp (`SUBMOE_SKIP_TAU=0.10`) que activa un gate-skip uniforme del 22,2 % de los expertos, cerrando el 91,1 % de la brecha de perplejidad en inglés entre UD-IQ2_XXS y Q4_K_S.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de modo de razonamiento mediante etiquetas think (heredado del modelo base Qwen3).
- Generacion de codigo, incluyendo Python (evaluado por el autor con perplejidad sobre corpus de codigo).
- Razonamiento multilingue, con cobertura destacada de ingles y tailandes.
- Capacidad de ejecucion con offload parcial de expertos MoE a CPU (`-cmoe`), lo que permite inferencia en equipos con poca VRAM.
- Compatibilidad directa con llama.cpp, Ollama y LM Studio sin codigo personalizado.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de 16 GB: el archivo de 12,1 GB cabe completo en VRAM con `-ngl 99`, dejando espacio para cache KV cuantizado (`-ctk q4_0 -ctv q4_0`) y contexto de 32.768 tokens, adecuado para asistentes conversacionales locales.
- Portatiles con 4 GB de VRAM: mediante `-cmoe`, los expertos MoE se ejecutan en CPU y solo las capas no-MoE residen en GPU, permitiendo servir un modelo de 30B en hardware muy limitado.
- Generacion de codigo asistida en local: el modelo mantiene perplejidad competitiva en Python (2,571 frente a 2,509 del Q4_K_S), por lo que puede usarse como autocompletado o asistente de programacion en entornos sin conexion.
- Atencion al cliente y procesamiento de texto en tailandes: es uno de los pocos GGUF de la familia con evaluacion explicita en tailandes (3,952 de perplejidad), util para pipelines multilingues.
- Experimentacion en cuantizacion MoE: el repo sirve como punto de partida para investigar tecnicas de empalme de tensores y gate-skip sobre arquitecturas MoE, con parche y paper disponibles.
- Servidor local compatible con OpenAI: al usar `llama-server` con endpoints compatibles, puede integrarse como backend de aplicaciones existentes que esperen una API OpenAI sin reescribir clientes.
- Evaluacion comparativa de tecnicas de compresion: el autor publica scripts y resultados en H200, lo que permite reproducir y comparar frente a Q2_K, UD-IQ2_XXS y Q4_K_S.

## Benchmarks y rendimiento

Perplejidad medida por el autor sobre 57.344 tokens retenidos (NVIDIA H200):

| Modelo | MoE bpw (efectivo) | EN 24K PPL | Python 16K PPL | Thai Wiki 16K PPL |
|---|---|---|---|---|
| BF16 (referencia) | 16,00 | 10,396 | 2,498 | 3,791 |
| Unsloth Q4_K_S | 4,54 | 10,571 | 2,509 | 3,787 |
| Unsloth Q2_K (mismo tamano) | 2,90 | 11,446 | 2,655 | 4,055 |
| Unsloth UD-IQ2_XXS | 2,58 | 11,441 | 2,646 | 4,035 |
| SubMoE-T2.gguf (este repo, 0 % skip) | 3,03 | 10,986 | 2,571 | 3,952 |
| SubMoE-T_SKIP (22,2 % gate-skip) | 3,03 (2,82) | 10,648 | 2,549 | 3,943 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,1 GB para residencia completa en GPU con contexto de 32K y cache KV cuantizado; configuracion de 4 GB de VRAM viable con `-cmoe` (offload de expertos a CPU).
- GPU recomendadas: cualquier GPU con 16 GB de VRAM (por ejemplo RTX 4080, RTX 5070 Ti, A4000); en el caso de 4 GB, portatiles con GTX 1650 o RTX 3050 Laptop mediante offload MoE.
- El autor recomienda explicitamente builds CUDA oficiales de llama.cpp en lugar de Vulkan en GPUs NVIDIA, con una mejora medida de entre el 42 % y el 51 % en velocidad de decodificacion en sus pruebas con portatiles de 4 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y LM Studio (GGUF v3 estandar); endpoints compatibles con OpenAI.
- Latencia y throughput: no se proporcionan cifras absolutas de tokens por segundo en la informacion disponible, solo las mejoras relativas CUDA frente a Vulkan.
- Nota: Qwen3-30B-A3B no incluye cabecera MTP de decodificacion especulativa, por lo que no aplica `--spec-draft-n-max`.

## Comparativa con modelos similares

| Modelo | Parametros | bpw MoE | EN PPL | Licencia | Formato |
|---|---|---|---|---|---|
| SubMoE-T2 (este repo) | 30,5B | 3,03 | 10,986 | Apache-2.0 | GGUF unico 12,1 GB |
| Unsloth UD-IQ2_XXS | 30,5B | 2,58 | 11,441 | Apache-2.0 | GGUF |
| Unsloth Q2_K | 30,5B | 2,90 | 11,446 | Apache-2.0 | GGUF |
| Unsloth Q4_K_S | 30,5B | 4,54 | 10,571 | Apache-2.0 | GGUF |

Frente a las cuantizaciones convencionales de Qwen3-30B-A3B, SubMoE-T2 logra una perplejidad en ingles un 4,0 % inferior a Q2_K y UD-IQ2_XXS con un tamano muy cercano (12,1 GB), acercandose a Q4_K_S pese a usar aproximadamente un tercio menos de bits por peso en las capas MoE.

## Limitaciones y advertencias

- La tecnica de empalme de tensores es experimental y el autor publica resultados propios; no se proporciona una evaluacion independiente en la informacion disponible.
- El modelo solo dispone de resultados de perplejidad; no hay evidencia publicada sobre MMLU, HumanEval, GSM8K u otras tareas de razonamiento.
- La cobertura multilingue documentada se limita a ingles, tailandes y multilingue generico; el rendimiento en otros idiomas no se ha evaluado.
- Riesgo de alucinacion inherente al modelo base Qwen3-30B-A3B; la cuantizacion agresiva a 3,03 bpw puede amplificar errores en dominios fuera de los tres corpus evaluados.
- Las configuraciones de 4 GB de VRAM dependen del offload MoE a CPU y rinden muy por debajo de la ejecucion 100 % en GPU; la latencia real no se publica.
- El parche opcional de gate-skip (`SUBMOE_SKIP_TAU=0.10`) requiere compilar una version modificada de llama.cpp y no esta soportado por los runtimes estandar; usar el modelo tal cual exige cero cambios, pero prescinde de esa mejora.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene revisar la licencia del proyecto SubMoE-Splice para el parche y herramientas asociados.

## Enlaces

- Repo Hugging Face: https://huggingface.co/kim2548TH/Qwen3-30B-A3B-SubMoE-T2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Cuantizaciones donantes: https://huggingface.co/unsloth/Qwen3-30B-A3B-GGUF
- Repositorio SubMoE-Splice: https://github.com/KIM2548TH/submoe-splice
- Paper PDF (v3.3): https://github.com/KIM2548TH/submoe-splice/releases/tag/v3.3-arxiv-ready
- Parche llama.cpp: https://github.com/KIM2548TH/submoe-splice/blob/main/patches/llama_cpp_b13385_submoe_skip.patch
- Explorador interactivo: https://kim2548th.github.io/submoe-explorer/
- Repositorio del explorador: https://github.com/KIM2548TH/submoe-explorer
