# ikxn5/looped-bonsai-sidecar

## Resumen

Looped Bonsai Sidecar es un adaptador LoRA (sidecar) publicado por el usuario ikxn5 para el modelo ternario `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, derivado a su vez de `Qwen/Qwen3.8-27B`. No se trata de un modelo completo, sino de un conjunto de pesos auxiliares que se cargan junto al modelo base cuantizado a 1,58 bits (`PTQ1_0`) sin modificar sus pesos, y que introducen recurrencia de profundidad sobre las capas intermedias 24 a 39. El paquete incluye además un LoRA específico para la capa de predicción multi-token (`blk.64`) que habilita decodificación especulativa con `--spec-type draft-mtp`.

El modelo base es un híbrido Qwen3.5 con 48 capas Gated DeltaNet y 16 capas de atención completa, más una capa MTP. El sidecar aplica un LoRA de rango 32 en todas las capas (F16) con puertas de bucle en F32, excluyendo `token_embd.weight`. Con `--loop-passes 1` el modelo opera con 64 capas efectivas; con `--loop-passes 2` alcanza 80 capas, ofreciendo un modo de razonamiento más profundo a costa de latencia.

La relevancia del artefacto está en su enfoque: demuestra que se puede añadir recurrencia latente y decodificación especulativa sobre un modelo ternario congelado mediante parches a un fork de llama.cpp (`PrismML-Eng/llama.cpp`), con presets de servicio que cubren contextos de 262K, 512K y 1M tokens mediante YaRN, y con validación de paridad numérica entre PyTorch y C++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar LoRA sobre transformer híbrido Qwen3.5 (48 Gated DeltaNet + 16 full-attention + 1 MTP), con recurrencia de profundidad en capas 24..39 |
| Parametros totales | 7.929.856 (sidecar, dato de safetensors); el modelo base es de 27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por defecto; hasta 1M con YaRN factor 4.0 |
| Tipos de cuantizacion | Base en PTQ1_0 (1,58 bits); sidecar en F16 y F32; cachés KV en f16 o q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El sidecar implementa un LoRA de rango 32 en todas las capas del modelo base (1.418 tensores en F16) junto con puertas de bucle en F32, excluyendo el tensor de embeddings. La innovación central es la recurrencia de profundidad: las capas 24 a 39 se ejecutan repetidamente según `--loop-passes`, de modo que con T=1 el grafo tiene 64 capas y con T=2 tiene 80. Existe además una guía de contraste opcional (`--loop-cd-omega 0.15 --loop-cd-think-only`) que se aplica solo durante la generación de tokens de razonamiento.

El segundo componente es `looped-qwen38-bonsai-agent-sidecar.blk64_lora.gguf`, un LoRA de 16 tensores F16 (15,86 MB) para la capa MTP `blk.64`, que habilita la decodificación especulativa `draft-mtp` con `--spec-draft-n-max` configurable. Los pesos del modelo base ternario permanecen completamente congelados. No se especifican en la información disponible los datos de entrenamiento, el número de tokens ni si se emplearon RLHF o DPO para el sidecar.

## Capacidades

- Generación de texto y razonamiento con modo dual: T=1 para uso rápido y T=2 para razonamiento algorítmico y matemático más profundo.
- Generación de código en múltiples lenguajes, evaluada en LiveCodeBench v6, HumanEval+ y MBPP+.
- Razonamiento matemático de competición (AIME 2024 y 2025).
- Razonamiento científico de nivel graduado (GPQA Diamond).
- Tool calling y flujos agénticos multi-paso, con rendimiento medido en el caso AMD BC-250.
- Decodificación especulativa mediante MTP para acelerar la generación.
- Contexto largo con recuperación de aguja en pajar (NIAH) validada hasta 1M tokens con YaRN.
- Modo de razonamiento con etiquetas think, compatible con `--loop-cd-think-only`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión y generación de parches, apoyándose en su 92,07% en HumanEval+ Direct (T=1) y su soporte de tool calling.
- Agente de terminal o IDE con contexto largo: con 262K tokens por defecto, puede mantener el estado completo de un repositorio mediano y varias sesiones de conversación en una sola ventana.
- Reparación automática de bugs: HumanEvalFix con etiquetas think alcanza 98,78% en T=1, adecuado para tareas de corrección de código con explicación del razonamiento.
- Razonamiento matemático asistido: con `--loop-passes 2 --loop-cd-think-only` mejora en AIME 2025 (70,00% frente a 60,00% en T=1), útil para tutores o verificación de soluciones.
- Análisis de documentos extensos: los presets `long_512k_yarn` y `long_1m_yarn` permiten resumir o consultar contratos, informes o bases de conocimiento de cientos de miles de tokens con recuperación fiable.
- Despliegue en hardware de consumo o integrado: el preset `amd_bc250_vulkan` con 16 GB de memoria unificada alcanza 19,54 tok/s de decodificación y 112–116 tok/s de prefill, viable para estaciones de trabajo modestas.
- Evaluación científica asistida: GPQA Diamond al 76,26% en T=2 permite usar el modelo como apoyo en preguntas de nivel posgrado con verificación humana.

## Benchmarks y rendimiento

Evaluados con `draft-mtp`, temperatura 0,6, top_p 0,95, top_k 20 y topes de generación de 16K–24K tokens.

| Benchmark | Tareas | Tope | T=1 | T=2 |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 | 175 | 24.576 | 60,57% (106/175) | 62,29% |
| GPQA Diamond | 198 | 24.576 | 75,76% (150/198) | 76,26% |
| AIME 2024 | 30 | 16.384 | 66,67% (20/30) | 63,33% |
| AIME 2025 | 30 | 16.384 | 60,00% (18/30) | 70,00% |
| HumanEval+ Direct | 164 | 16.384 | 92,07% (151/164) | 90,24% |
| HumanEvalFix think | 164 | 16.384 | 98,78% (162/164) | 96,95% |
| MBPP+ Direct | 378 | 16.384 | 77,78% (294/378) | 76,72% |
| MBPP+ think | 378 | 16.384 | 81,48% (308/378) | 79,89% |

Adicionalmente: NIAH de 64K a 1M con YaRN pasa 12/12 en profundidades 0,1/0,5/0,9; paridad PyTorch vs C++ en T=2 con delta de logprob top-1 de 0,0005–0,0015 y coincidencia greedy exacta de 48 tokens; en AMD BC-250 Vulkan (16 GB) se obtienen 19,54 tok/s de decodificación mediana (21,45 tok/s pico), 21,13–22,31 tok/s en tool calling y 112–116 tok/s de prefill.

## Requisitos de hardware

- VRAM estimada: el modelo base ternario ocupa 6,23 GB; el sidecar añade 545,21 MB y el LoRA MTP 15,86 MB. Con caché KV en f16 y contexto de 24K se recomienda al menos 12–16 GB de memoria.
- GPU recomendadas: H100 o A100 para contextos de 262K–1M con `-ngl 99`; RTX 4090 (24 GB) para contexto completo en 262K; AMD BC-250 (16 GB unificados) validada con el parche Vulkan.
- Cabe en GPU de consumo: sí, en GPUs con 16 GB o más usando cuantización ternaria del base y cachés q8_0 para el draft.
- Opciones de despliegue: llama.cpp con el fork `PrismML-Eng/llama.cpp` en el commit `41c86f7d6d0ab27c5d0529958d7ee7aa3091309f` más los parches del repositorio; compilación CUDA o Vulkan; `llama-server` con presets incluidos.
- Latencia y throughput: en BC-250 Vulkan, 19,54 tok/s de decodificación y 112–116 tok/s de prefill en prompts de 2,8K–16,6K tokens. En CUDA no se publican cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Looped Bonsai Sidecar (este) | 27B base + 7,9M sidecar | 262K–1M (YaRN) | Apache-2.0 | Requiere fork de llama.cpp y parches |
| Ternary-Bonsai-2.5-27B (base) | 27B | 262K | Apache-2.0 | Sin recurrencia ni MTP; menor profundidad efectiva |
| Qwen3.8-27B (base original) | 27B | no disponible | Apache-2.0 | Pesos completos en precisión original; sin cuantización ternaria |
| Modelos densos de 27B en FP16 | 27B | variable | variable | Mayor huella de memoria; no comparable en despliegue de 16 GB |

La comparación con alternativas fuera de la familia Qwen no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El sidecar no es un modelo autónomo: requiere el GGUF base `Ternary-Bonsai-2.5-27B-PTQ1_0-mtp.gguf` y un fork parcheado de llama.cpp; no funciona con llama.cpp upstream ni con vLLM, TGI u Ollama.
- La cuantización ternaria PTQ1_0 degrada la precisión respecto al modelo original en FP16/BF16; los benchmarks publicados son del conjunto base + sidecar, no del Qwen3.8-27B original.
- T=2 no mejora de forma uniforme: AIME 2024 y HumanEval+ empeoran frente a T=1, por lo que el modo profundo debe seleccionarse por tarea.
- El contexto de 1M depende de YaRN factor 4.0 y puede degradar la calidad en tareas que no sean de recuperación; los resultados NIAH no garantizan razonamiento fiable a esa longitud.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación independiente de los benchmarks ni de la paridad numérica reportada.
- No se documentan sesgos, composición del dataset de entrenamiento del sidecar ni evaluación multilingüe.
- El rendimiento en AMD BC-250 depende del parche `vulkan_ptq1_opt.patch`; sin él, las cifras de throughput no son aplicables.
- Licencia Apache-2.0 permite uso comercial, pero la atribución a los modelos base y al fork de llama.cpp (MIT) debe mantenerse.

## Enlaces

- Hugging Face: https://huggingface.co/ikxn5/looped-bonsai-sidecar
- GitHub con parches y guía: https://github.com/mahdialsalkadi/looped-bonsai-sidecar
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork de llama.cpp: https://github.com/PrismML-Eng/llama.cpp
- Paper, blog o demo adicionales: no disponible
