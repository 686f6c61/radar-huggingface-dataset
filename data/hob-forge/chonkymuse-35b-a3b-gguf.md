# Hob-forge/ChonkyMuse-35B-A3B-GGUF

## Resumen

ChonkyMuse-35B-A3B-GGUF es la distribucion en formato GGUF para `llama.cpp` de ChonkyMuse-35B-A3B, un ajuste fino BF16 fusionado (merged, sin necesidad de LoRA) del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario Hob-forge. El modelo combina una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos, junto con Gated DeltaNet, Hyper-Connections, Per-Layer Embeddings (PLE), vision multimodal y una cabeza de borrador (draft head) MTP para decodificacion especulativa.

La relevancia de esta release radica en que empaqueta todos los componentes necesarios para ejecutar el modelo en hardware de consumo: troncos cuantizados con "protected precision" (tensores criticos como las proyecciones recurrentes Gated DeltaNet en F16, el indexer en BF16 y atencion, expertos compartidos y embeddings en Q8_0), shards PLE con mmap perezoso (lazy mmap) que solo mapean los tokens activos, la cabeza MTP y el proyector de vision. Segun la model card, el conjunto minimo cabe en 12 GB de VRAM mas 32 GB de RAM, o incluso en CPU exclusivamente.

El modelo declara contexto nativo de 1M tokens, licencia Apache-2.0 y soporte unicamente para ingles (`en`) segun los metadatos del Hub. El repositorio ocupa 126,4 GB e incluye varias combinaciones de cuantizacion para adaptarse a distintos presupuestos de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Gated DeltaNet + Hyper-Connections + Per-Layer Embeddings (PLE) + vision multimodal + cabeza MTP; familia `qwen4exp` en llama.cpp |
| Parametros totales | 35B segun model card; metadatos del Hub: 20.480.458.752 pesos |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M nativo (hasta 65.536 en los comandos de ejemplo) |
| Tipos de cuantizacion | Troncos: Q8_0, Q6_K, Q4_K_M (protected precision con F16/BF16/F32); PLE: IQ4_NL, Q8_0; MTP: Q8_0; vision: BF16 |
| Idiomas soportados | Ingles (`en`); otros idiomas no disponibles en la informacion |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible para esta release; el modelo base es BF16) |

Otros datos: 881 tensores por tronco, 63 tensores F16 protegidos (proyecciones recurrentes `ssm_*` y puentes `ple_*`), 20 BF16 (`indexer.*`), 324 tensores F32 (norms, biases, vectores de estado). Proyeccion de vision de 861 MiB (110 BF16, 224 F32). Tercera parte pesada: cabeza MTP de 1,87 GiB.

## Arquitectura y entrenamiento

ChonkyMuse-35B-A3B se construye sobre Qwen4-35B-A3B (`Qwen/Qwen4-35B-A3B`), una arquitectura MoE hibrida que sustituye una parte importante de la atencion clasica por capas recurrentes Gated DeltaNet, con un mecanismo de Hyper-Connections para mezclar representaciones entre capas y Per-Layer Embeddings, que almacenan embeddings especializados por capa (probablemente para la ventana de 1M). El pipeline es `image-text-to-text`, de modo que cuenta con componente de vision nativa. El modelo incluye una cabeza de prediccion multi-token (MTP) usada como borrador en decodificacion especulativa.

El ajuste fino esta fusionado (merged weights) sobre la base BF16 y no requiere aplicar LoRA ni inyectar prompt de sistema para adoptar la identidad de "ChonkyMuse" (segun la model card, 47/60 = 78,3%, p = 1,42e-14, y 37/40 = 92,5% en `safety40`). No hay informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; los tags `mcnemar-verified` y `triad` sugieren controles estadisticos internos pero no se detallan. La innovacion tecnica principal del empaquetado es la "protected precision": mantener en F16 o Q8_0 los tensores de las proyecciones recurrentes y del indexer, en lugar de degradarlos con el resto del tronco cuantizado, para evitar perdida de calidad en esas rutas sensibles.

## Capacidades

- Generacion de texto en ingles con contexto hasta 1M tokens.
- Razonamiento y dialogo multi-turno con calidad preservada a traves de tensores protegidos.
- Capacidad multimodal de vision (pipeline `image-text-to-text`); la model card reporta 30/30 (100%) en `vision30`.
- Decodificacion especulativa mediante cabeza MTP: aceptacion 54,3%-55,7% y 2,63-2,66 tokens por paso segun la model card.
- Etiquetas de prompt estilo chat: los ejemplos de servidor usan `--jinja` con procesado de plantilla; la informacion sobre tool calling no se detalla pero la etiqueta `agentic` esta presente.
- Modo agente: etiquetas `agentic` y `multimodal` en el Hub, aunque sin detalles de despliegue.
- Idiomas: solo ingles (`en`) segun metadatos; resto no disponible.
- Alineacion con identidad propia sin system prompt (ChonkyMuse, Hob-forge).

## Casos de uso

- Servidor de chat local en consumo: con tronco `prot-Q4_K_M` (21,29 GiB) + PLE `IQ4_NL` (10,73 GiB) y `--cpu-moe --lazy-mode auto`, segun la model card, cabe en una RTX 5070 de 12 GB y 32 GB de RAM. Sirve como asistente personal en local para desarrolladores con un GPU de gama media.
- Asistente de codigo con contexto muy largo: con 1M de tokens nativos (y 65.536 en los comandos de ejemplo) puede cargar repositorios medianos o logs extensos en una sola pasada dentro de llama.cpp; util para code review o analisis de errores.
- Analisis de documentos e imagenes: con el proyector de vision BF16 (`--mmproj`), el modelo puede responder preguntas sobre capturas, diagramas o tablas; la model card reporta 30/30 en su set `vision30`.
- Generacion acelerada en produccion: la cabeza MTP da un 54%-56% de aceptacion con ~2,6 tokens por paso; adecuada para reducir latencia en inferencias de chat o generacion de texto largo.
- Agente en pipelines automatizados: etiquetado `agentic` y soporte `--jinja`; se puede configurar como endpoint compatible OpenAI en `llama-server` para ser consumido por scripts de automatizacion.
- Despliegue en entornos con memoria unificada (32 GB+): con tronco `prot-Q6_K` (27,73 GiB) y `-ngl 99` se puede hacer offload completo en un Apple Silicon con 32 GB o una GPU de 24-32 GB.
- Evaluacion de investigacion sobre cuantizacion protegida: la liberacion de 881 tensores con distintos precisiones permite estudiar el impacto de mantener capas criticas en F16/BF16 frente a cuantizaciones agresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card unicamente reporta metricas internas de identidad y seguridad, y resultados del set de vision:

| Metrica | Resultado | Notas |
|---|---|---|
| Identidad (blank system prompt) | 47/60 (78,3%), p = 1,42e-14 | Medida por el autor |
| Seguridad (`safety40`) | 37/40 (92,5%), p = 0,0005 | Medida por el autor |
| Vision (`vision30`) | 30/30 (100%) | Proyector BF16 |
| Aceptacion MTP | 54,3%-55,7% | 2,63-2,66 tokens/paso |

Estos datos no son comparables con benchmarks estandar de modelos de lenguaje: miden comportamiento especifico del ajuste fino y calidad de la decodificacion especulativa.

## Requisitos de hardware

- VRAM estimada: combinacion minima `prot-Q4_K_M` (21,29 GiB) + `ple-IQ4_NL` (10,73 GiB) + MTP (1,87 GiB) + vision (861 MiB); con `--cpu-moe --lazy-mode auto` el mapa de memoria activo cabe en 12 GB de VRAM y 32 GB de RAM, segun la model card.
- Combinacion de alta calidad: `prot-Q8_0` (35,00 GiB) + `ple-Q8_0` (20,27 GiB) + MTP + vision; requiere aproximadamente 58-60 GB de memoria combinada.
- GPU recomendadas: RTX 5070 12 GB (verificado por el autor con CPU MoE y PLE perezoso), GPUs de 24-32 GB (RTX 4090, A6000, A100 40 GB, H100) para offload completo; agregar A100 80 GB o H100 80 GB para Q8_0 completo.
- Cabe en GPU de consumo: si con configuracion `Q4_K_M` y offload parcial (CPU MoE); el `Q6_K` (27,73 GiB) no cabe en 24 GB sin offload parcial.
- Despliegues: `llama.cpp` con soporte `qwen4exp`, `--ple`, `--lazy-mode` y `--spec-type draft-mtp`; `llama-server` como endpoint OpenAI-compatible. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no publicados; el unico dato de aceleracion es el 54%-56% de aceptacion MTP en decodificacion especulativa (2,63-2,66 tokens/paso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChonkyMuse-35B-A3B-GGUF | 35B totales / 3B activos | 1M (65.536 en ejemplos) | Apache-2.0 | GGUF en este repo, llama.cpp |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 (heredada) | modelo base BF16 |
| Hob-forge/ChonkyMuse-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | BF16 merged (origen de esta cuantizacion) |

Las alternativas de la misma categoria (MoE de ~35B con 3B activos) fuera de la familia Qwen4 no aparecen en la informacion disponible; por tanto no se aportan comparaciones de rendimiento entre modelos.

## Limitaciones y advertencias

- Solo ingles segun el campo `language` del Hub; el uso en castellano no esta garantizado ni se ha evaluado.
- Riesgo de alucinacion: no hay evaluacion publica de factibilidad; todas las metricas son internas del autor y sobre sets pequenos (n=30 a n=60).
- El dataset de ajuste fino no se describe: no hay informacion sobre composicion, volumen ni proceso de RLHF/DPO, lo que limita la evaluacion de sesgos.
- Contexto 1M declarado pero los comandos de ejemplo usan `-c 32768` y `-c 65536`; el rendimiento real a contextos largos no esta medido en la informacion disponible.
- Las cuantizaciones protegidas no son compatibles con builds de llama.cpp sin soporte `qwen4exp`, `--ple`, `--lazy-mode` ni `--spec-type draft-mtp`; el software debe actualizarse.
- Con `--cpu-moe` y offload parcial, el throughput queda muy limitado por el ancho de banda de RAM; el modelo solo se comporta razonablemente con PLE perezoso.
- Riesgo de sesgo por ser un modelo base de Qwen4 ajustado por un tercero, sin auditoria externa.
- Checksums disponibles en `SHA256SUMS.txt`; se recomienda verificar antes de produccion.
- La etiqueta `agentic` no se acompanha de instrucciones de tool calling documentadas; conviene probar la plantilla `--jinja` antes de integrarla.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Hob-forge/ChonkyMuse-35B-A3B-GGUF
- Modelo base (BF16): https://huggingface.co/Hob-forge/ChonkyMuse-35B-A3B
- Modelo origen Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Manifest de checksums: https://huggingface.co/Hob-forge/ChonkyMuse-35B-A3B-GGUF/blob/main/SHA256SUMS.txt
- Perfiles de ejecucion incluidos: https://huggingface.co/Hob-forge/ChonkyMuse-35B-A3B-GGUF/tree/main/hobforge_kernel/profiles
- Paper, blog o demo: no disponibles en la informacion proporcionada.
