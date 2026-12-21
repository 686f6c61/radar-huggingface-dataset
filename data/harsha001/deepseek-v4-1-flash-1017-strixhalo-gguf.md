# Harsha001/DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF es una cuantización GGUF de bajo bit del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Harsha001 y optimizada específicamente para ejecutarse en GPU integradas AMD Strix Halo con 128 GB de memoria unificada. Se trata de una variante "uncensored" (refusals eliminados mediante abliteration) que aplica poda de expertos y cuantización mixta ROCmIQ para reducir un modelo MoE de gran tamaño a aproximadamente 95 GiB de memoria de GPU, dejando la tabla Engram de 110 GB en SSD.

El modelo base es un MoE (Mixture of Experts) de DeepSeek con 384 expertos por capa, de los cuales esta cuantización conserva los 312 más útiles a 1-2 bits. La relevancia de esta ficha radica en que permite ejecutar un modelo de escala frontera en hardware consumer de gama alta (AMD Strix Halo), algo inusual, aunque con las limitaciones propias de una cuantización extrema de 1-2 bits y una poda agresiva de expertos.

El repositorio ocupa 976.9 GB e incluye el modelo en 4 shards (3 de pesos + 1 de la tabla Engram) y un drafter opcional para decodificación especulativa. El autor ha publicado una versión más reciente (1214) que añade visión y mejoras de velocidad, por lo que esta ficha documenta la versión 1017 como referencia histórica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, con tabla Engram y drafter MTP |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 65 536 tokens (configurado en el comando de ejemplo con `-c 65536`) |
| Tipos de cuantización | ROCmIQ1_S (gate/up), ROCmIQ2_XXS (down), Q5_K (attention y shared experts); drafter en IQ2_XXS_ROCMIQ, Q4_0_STRIX, Q8_0_ROCMFPX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards: 3 de modelo + 1 de tabla Engram de 110.6 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer MoE con 384 expertos por capa. Esta cuantización aplica poda de expertos (expert pruning) conservando 312 de los 384 expertos, y cuantiza los expertos restantes a 1-2 bits mediante los tipos ROCmIQ (diseñados para Vulkan/GPU). La atención y los expertos compartidos se mantienen en Q5_K para preservar calidad. Incluye una tabla Engram de 110.6 GB que permanece en SSD y se consulta por filas bajo demanda mediante `-lzm on`.

El entrenamiento del modelo base no está documentado en la información proporcionada (no se indica número de tokens, composición del dataset ni si hubo RLHF/DPO). La variante "uncensored" se obtiene mediante abliteration, eliminando los mecanismos de rechazo del modelo original. Incluye un drafter MTP (Multi-Token Prediction) para decodificación especulativa, con tres opciones de cuantización (IQ2_XXS_ROCMIQ de 4.8 GB, Q4_0_STRIX de 8.3 GB y Q8_0_ROCMFPX de 14.7 GB). La inferencia requiere el fork ROCmFPX de llama.cpp, ya que el llama.cpp upstream no soporta DeepSeek-V4.1.

## Capacidades

- Generación de texto en modo conversacional y de razonamiento (thinking mode activable).
- Razonamiento multi-paso y planificación extendida cuando el thinking mode está activo.
- Generación de código y tool calling (el autor menciona evaluación específica en tool calls y código con perplejidad de 1.660-1.671).
- Decodificación especulativa mediante drafter MTP (DStrix) para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión (entrada de imagen): no en esta versión 1017 (sí en la 1214).
- Modo "uncensored": refusals eliminados mediante abliteration.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Inferencia local en AMD Strix Halo (128 GB): el modelo está diseñado para ejecutarse íntegramente en GPU integrada con ~95 GiB de memoria de GPU, dejando la tabla Engram en NVMe. Es adecuado para desarrolladores que quieren un modelo de escala frontera sin GPU dedicada.
- Razonamiento y generación de código en local: con tool calling y modo thinking, puede integrarse en flujos de asistencia de código donde la privacidad impide usar APIs externas.
- Investigación sobre cuantización extrema y poda de expertos: la model card documenta métricas de KL divergence (0.524 ± 0.006), coincidencia de top token (78.4%) y perplejidad (3.43 en wikitext-2) frente al modelo completo (perplejidad 2.28), lo que lo convierte en un caso de estudio reproducible.
- Evaluación de decodificación especulativa: el drafter MTP permite medir ganancias de throughput en hardware Strix Halo, con velocidades reportadas por la comunidad de ~18.4 tok/s (1017) y ~21 tok/s (1214).
- Experimentación con modelos sin censura: para investigación sobre comportamiento de modelos abliterados y comparación con el modelo original.
- Servidor local compatible con OpenAI: el comando de ejemplo usa `llama-server` con `--jinja`, permitiendo exponer el modelo como endpoint compatible con clientes OpenAI.
- Benchmarking de cuantizaciones de bajo bit en CPU/GPU: el autor publica métricas de KL divergence y perplejidad que permiten comparar builds (E312 vs E320).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de la cuantización frente al modelo completo:

| Build | KL divergence | Same top token | Perplexity (wikitext-2) |
|---|---|---|---|
| IQ1_S_ROCMIQ-E312 | 0.524 ± 0.006 | 78.4% | 3.43 |
| IQ1_M-E320 (eliminado) | 0.550 ± 0.006 | 77.7% | 3.54 |
| Modelo completo (MXFP4 nativo) | - | - | 2.28 |

En tool calls y código (16 chunks de 2048 tokens, CPU): perplejidad 1.660 ± 0.018 (archivo antiguo) y 1.671 ± 0.019 (actual). Velocidad en Strix Halo: no medida para 1017; la 1214 reporta ~21 tok/s (medido por la comunidad).

## Requisitos de hardware

- VRAM/GPU memory estimada: 94.9 GiB para el build IQ1_S_ROCMIQ-E312; ~102 GiB con el drafter IQ2_XXS (4.4 GiB adicionales).
- GPU recomendada: AMD Strix Halo con 128 GB de memoria unificada (configurar el máximo de memoria gráfica en BIOS o AMD Software en Windows, o elevar el límite GTT en Linux).
- No cabe en GPU consumer discretas (RTX 4090 con 24 GB, etc.); requiere hardware con ~100 GiB de memoria de GPU.
- Almacenamiento: descarga de ~213 GB; los archivos deben estar en NVMe rápido (la tabla Engram de 110.6 GB se lee desde SSD).
- Despliegue: fork ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON`), usando `llama-server`, `llama-cli` o `llama-bench`. Los tipos ROCmIQ funcionan en GPU (Vulkan) y en CPU, pero lentamente en CPU.
- Comando de arranque: `-lm dio -lzm on` obligatorio (no usar `-lm mmap`, que puede colgar el driver de GPU en builds anteriores al commit `1901e9d51`).
- Latencia/throughput: no medido para 1017; la 1214 reporta ~21 tok/s en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF (esta ficha) | no disponible (MoE, 312/384 expertos) | 65 536 | MIT | Hugging Face | Cuantización 1-2 bits para Strix Halo, uncensored |
| DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF | no disponible | no disponible | MIT | Hugging Face | Versión más nueva: añade visión, ~21 tok/s, KL 0.478, 94.9 GiB |
| DeepSeek-V4.1-Flash-1017 (modelo base) | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) | Modelo completo sin cuantizar ni podar |
| Modelo completo MXFP4 (Infatoshi) | no disponible | no disponible | no disponible | no disponible | Perplejidad 2.28 en wikitext-2 |

## Limitaciones y advertencias

- Cuantización extrema de 1-2 bits: la perplejidad (3.43) es notablemente superior a la del modelo completo (2.28), con KL divergence de 0.524; la calidad degrada de forma medible.
- Poda de expertos: se eliminan 72 de 384 expertos por capa, lo que puede afectar a dominios poco representados.
- Modelo "uncensored" (abliteration): los refusals están eliminados, lo que implica riesgo de generar contenido inapropiado o dañino; no es apto para producción sin filtros adicionales.
- Con thinking mode activo, el modelo puede planificar extensamente antes de responder a peticiones que el original rechazaría; requiere mayor presupuesto de tokens o menor effort.
- Requiere hardware muy específico (AMD Strix Halo, ~100 GiB de memoria de GPU) y el fork ROCmFPX de llama.cpp; el llama.cpp upstream no soporta DeepSeek-V4.1.
- La tabla Engram de 110.6 GB permanece en SSD: el rendimiento depende de un NVMe rápido.
- Uso de `-lm mmap` puede colgar el driver de GPU en builds anteriores al commit `1901e9d51`; usar `-lm dio -lzm on`.
- Esta versión (1017) no soporta visión; la 1214 sí.
- Versión obsoleta: el autor recomienda descargar la 1214.
- Idiomas soportados no documentados.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base y la abliteration pueden tener implicaciones legales/éticas según jurisdicción.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF
- Versión nueva (1214): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Repositorio ROCmFPX (fork de llama.cpp): https://github.com/HV3002/ROCmFPX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Paper arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Paper arXiv 2605.00649: https://arxiv.org/abs/2605.00649
