# Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-OpenVINO

## Resumen

Qwen3.5-2B-Pi-Arete-36124c01-OpenVINO es una exportación a OpenVINO IR del modelo Qwen3.5-2B-Pi-Arete-36124c01, un modelo de generación de texto de 2B parámetros afinado por Lucasgitguy-co sobre la base Qwen3.5-2B. El autor lo publica en dos variantes cuantizadas (int8 e int4) generadas con optimum-intel y comprimidas con NNCF mediante la herramienta lvw-calibrate. El objetivo es ofrecer inferencia eficiente en CPU, GPU y NPU de Intel, así como en CPU de Apple silicon, sin depender de GPUs dedicadas.

La relevancia de esta ficha radica en que demuestra un pipeline completo de cuantización post-entrenamiento con datos de calibración propios y una evaluación rigurosa de la degradación (KL divergence respecto al modelo BF16 original). Con 1,8 GB en int8 y 1,2 GB en int4, el modelo cabe en portátiles y equipos de escritorio convencionales, lo que lo hace interesante para despliegues en el borde y entornos sin aceleradores NVIDIA.

El modelo se publicó el 6 de diciembre de 2026 y se actualizó el 22 de diciembre de 2026. El repositorio ocupa 3,1 GB e incluye los pesos en formato OpenVINO, los conjuntos de calibración y la documentación del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B (modelo base Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 2B (según la denominación del modelo base; número exacto no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos int8) e int4 (pesos int4, NNCF awq + scale-estimation con calibración en wikitext2) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (archivos exportados con optimum-intel); subcarpetas int8 e int4 |
| Libreria | openvino, optimum-intel, nncf |
| Tamano del repo | 3,1 GB |
| Tamano de cada variante | int8: 1833 MiB; int4: 1202 MiB |
| Modelo base | Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01 |
| Relacion con el base | quantized |
| Datasets de entrenamiento / calibracion | NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor, ai-and/termgrade-environments |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-2B, un transformer de 2 mil millones de parámetros de la familia Qwen3.5. Esta ficha no dispone de detalles adicionales sobre capas, atención lineal, decodificación especulativa ni otras innovaciones del modelo base; el autor no los documenta en la información proporcionada. El modelo ha sido afinado sobre los datasets NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments, orientados a pares de datos y entornos de evaluación tipo harness. No se especifica si hubo RLHF, DPO u otras etapas de alineamiento.

La contribución técnica de esta versión concreta es el pipeline de cuantización: exportación a OpenVINO IR con optimum-intel y compresión con NNCF. La variante int4 emplea cuantización AWQ con estimación de escalas, calibrada sobre wikitext2. El autor publica además conjuntos de calibración y held-out junto con los comandos utilizados, lo que permite reproducir el proceso. La carpeta `training/` del repositorio documenta cómo se entrenó el modelo base afinado y cómo reentrenarlo.

## Capacidades

- Generación de texto en inglés con 2B parámetros.
- Modelo de propósito general derivado de Qwen3.5-2B; no se documentan capacidades específicas adicionales (razonamiento, código, matemáticas) en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución en Intel CPU, GPU y NPU, y en Apple silicon CPU mediante OpenVINO.

## Casos de uso

- Despliegue en portátiles y equipos sin GPU: la variante int4 ocupa 1,2 GB y puede ejecutarse en CPU Intel mediante OpenVINO, lo que permite integrar generación de texto en aplicaciones de escritorio o herramientas locales.
- Inferencia en el borde con NPU Intel: el formato OpenVINO IR está pensado para NPU de Intel, de modo que el modelo puede ejecutarse en dispositivos con acelerador integrado sin GPU dedicada.
- Prototipado rápido de aplicaciones de generación de texto en inglés: con 2B parámetros y una API estándar de optimum-intel (`OVModelForCausalLM`), el modelo se integra en notebooks y scripts con pocas líneas de código.
- Evaluación de pipelines de cuantización: el repositorio incluye conjuntos de calibración, held-out y resultados de KLD, por lo que sirve como caso de estudio reproducible para comparar int8, int4 y cuantizaciones GGUF en el mismo modelo.
- Generación de texto en entornos con restricciones de memoria: la variante int8 (1,8 GB) ofrece una degradación muy baja (KLD medio 0,0050) y resulta adecuada cuando se prioriza fidelidad al modelo BF16 sobre el ahorro de memoria.
- Integración en servidores CPU de bajo coste: el modelo puede servir peticiones de generación de texto en infraestructura sin tarjetas gráficas, aunque con throughput limitado (12,6 tok/s en Apple M4 CPU).

## Benchmarks y rendimiento

El autor publica una evaluación de degradación por cuantización frente al modelo BF16 original (commit `b76d26d`), medida sobre el texto held-out de `calibration/heldout.txt` con 32 fragmentos de 512 tokens y puntuando la segunda mitad (8.160 tokens). La velocidad se midió generando 128 tokens con decodificación greedy en un Apple M4 de 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD medio | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 4bit | 0,0877 | 0,412 | 83,2 % | 84,7 |
| OpenVINO int8 (CPU) (este repo) | 0,0050 | 0,023 | 94,8 % | 12,6 |
| OpenVINO int4 (CPU) (este repo) | 0,0701 | 0,421 | 86,1 % | 12,5 |
| GGUF Q4_K_M (referencia) | 0,0326 | — | — | — |
| GGUF Q4_K_M dynamic (referencia) | 0,0145 | — | — | — |

Los valores GGUF proceden de la tabla publicada en el repositorio GGUF del mismo modelo, medida con llama.cpp sobre el mismo texto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: int8 ocupa 1833 MiB y int4 1202 MiB en disco; en memoria, el consumo es del orden de 2 GB (int8) y 1,3 GB (int4), más el espacio de trabajo del runtime.
- GPU recomendadas: no se especifican; el formato está orientado a CPU, GPU y NPU de Intel, y a CPU de Apple silicon.
- Cabe en GPU de consumo: no disponible (no se documenta soporte para GPUs NVIDIA/AMD consumer).
- Opciones de despliegue: OpenVINO Runtime mediante optimum-intel (`OVModelForCausalLM`), con subcarpetas `int8` e `int4`; también existe una versión GGUF del mismo modelo base para llama.cpp.
- Latencia y throughput: 12,6 tok/s (int8, CPU Apple M4) y 12,5 tok/s (int4, CPU Apple M4) con 128 tokens nuevos y decodificación greedy; para GPU/NPU Intel no hay datos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Pi-Arete-36124c01-OpenVINO (este) | 2B | No disponible | KLD int8 0,0050; int4 0,0701 (vs BF16) | Apache-2.0 | Hugging Face, formato OpenVINO |
| Qwen3.5-2B-Pi-Arete-36124c01 (BF16) | 2B | No disponible | Referencia BF16 (KLD 0) | Apache-2.0 | Hugging Face, PyTorch |
| Qwen3.5-2B-Pi-Arete-36124c01-GGUF | 2B | No disponible | Q4_K_M 0,0326; dynamic 0,0145 (KLD) | Apache-2.0 | Hugging Face, GGUF/llama.cpp |
| Qwen3.5-2B (base) | 2B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de otros modelos de la familia Qwen3.5 en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente como inglés (`en`); no hay garantía de calidad en castellano u otros idiomas.
- Sesgos: no documentados en la información disponible; el modelo hereda los posibles sesgos del dataset de afinamiento y del base Qwen3.5-2B.
- Alucinación: no hay evaluaciones de fidelidad factual publicadas; como cualquier modelo de 2B, es propenso a alucinar en dominios especializados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B y de los datasets (NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor, ai-and/termgrade-environments) antes de producción.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- Cuantización int4: la KLD media (0,0701) es más de diez veces superior a la de int8 (0,0050) y comparable a MLX 4bit (0,0877); en aplicaciones sensibles conviene preferir int8 o el modelo BF16.
- Throughput en CPU: 12,6 tok/s en Apple M4 es bajo para cargas de servidor de alta concurrencia; el modelo está pensado para uso local o de baja concurrencia.
- Dependencia de OpenVINO: requiere el runtime de OpenVINO y optimum-intel; no es directamente compatible con vLLM, TGI ni llama.cpp sin conversión.
- Repositorio pequeño: 35 descargas y 0 likes; el modelo tiene poca validación comunitaria.
- Soporte de tool calling, agentes y modo thinking: no documentado; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-OpenVINO
- Modelo base (BF16): https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF
- Herramienta de cuantización lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Dataset NousResearch/arete-data-pairs: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset harness-hub/termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset ai-and/termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
