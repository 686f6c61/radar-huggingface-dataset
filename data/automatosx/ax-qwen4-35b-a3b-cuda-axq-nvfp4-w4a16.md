# AutomatosX/AX-Qwen4-35B-A3B-CUDA-AXQ-NVFP4-W4A16

## Resumen

AX-Qwen4-35B-A3B-CUDA-AXQ-NVFP4-W4A16 es una conversión cuantizada del modelo multimodal Qwen4-35B-A3B, publicada por AutomatosX bajo el paraguas de su herramienta AX Quant. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por Qwen, con 35.000 millones de parámetros nominales (aunque el recuento real de safetensors asciende a 56.823.261.843 parámetros, incluyendo el codificador de visión, las tablas PLE y los tensores MTP integrados). La conversión aplica cuantización NVFP4 (4 bits) a los pesos de los expertos enrutados y mantiene las activaciones en 16 bits (W4A16).

El objetivo de esta release es ofrecer una variante del modelo base optimizada para inferencia en GPUs CUDA con SGLang, reduciendo la huella de memoria de los 40 bloques MoE mediante empaquetado NVFP4 de los expertos enrutados. Cada experto comparte una escala global entre las proyecciones gate y up. La model card indica que los 1.386 tensores preservados fueron verificados byte a byte contra el fuente original, incluyendo el codificador de visión, las tablas PLE y los tensores MTP integrados.

Se trata de una release experimental de desarrollo: la propia model card advierte que no se reclama throughput, precisión de tarea, contexto largo, MTP nativo ni capacidades de visión verificadas. El modelo está pensado para probar la pila de cuantización AXQ combinada con decodificación especulativa DFlash2 sobre hardware Blackwell, no como un artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parámetros totales | 56.823.261.843 (recuento real de safetensors; nominal 35B-A3B) |
| Parámetros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `--context-length 1024`) |
| Tipos de cuantización | NVFP4 en pesos de expertos MoE (W4A16), activaciones 16 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería sglang |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de mezcla de expertos, del que esta conversión preserva el codificador de visión, las tablas PLE y los tensores MTP integrados. La conversión AXQ aplica empaquetado NVFP4 a los expertos enrutados de las 40 capas MoE, con activaciones en 16 bits y una escala global compartida por las proyecciones gate y up de cada experto. Los 1.386 tensores preservados se verificaron byte a byte contra el commit fijado del modelo base (`849378c8db0d4537b7c6731738147378729d8920`).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base empleó RLHF o DPO. La innovación técnica de esta release es la combinación de cuantización NVFP4 con decodificación especulativa DFlash2, usando un drafter BF16 publicado por separado (RadixArk) cuyas embeddings de destino, LM head y tokenizer provienen de este repositorio. La model card no documenta el proceso de calibración de escalas ni detalles del pipeline AXQ más allá del empaquetado.

## Capacidades

- Generación de texto multimodal (pipeline image-text-to-text), aunque la model card no verifica capacidades de visión en esta conversión.
- Generación de texto autoregresiva con decodificación especulativa DFlash2 (drafter BF16 separado).
- Tensores MTP integrados (multi-token prediction), aunque la model card no reclama MTP nativo funcional.
- Codificador de visión preservado en los pesos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de la pila de cuantización AXQ: probar la conversión NVFP4 W4A16 sobre un MoE de 40 capas en SGLang y comparar la fidelidad de los tensores contra el modelo base, usando la verificación byte a byte como referencia.
- Investigación en decodificación especulativa DFlash2: medir la divergencia entre generación directa y asistida con el drafter RadixArk, dado que la model card documenta divergencia de tokens a partir del token 16 en un prompt de Python.
- Pruebas de despliegue en hardware Blackwell: validar el arranque de SGLang con `--mem-fraction-static 0.90` en una RTX PRO 6000 Blackwell Server Edition y ajustar parámetros de memoria.
- Benchmarking de precisión de cuantización: comparar las continuaciones greedy del modelo cuantizado frente al BF16 original en prompts cortos para estimar la degradación introducida por NVFP4.
- Prototipado de pipelines multimodales: aprovechar el codificador de visión preservado para experimentos de image-text-to-text, teniendo en cuenta que la model card no verifica esta capacidad.
- Desarrollo de infraestructura de serving: usar la configuración de SGLang documentada (radix cache desactivada, CUDA graphs de decode y prefill desactivados) como punto de partida para perfilar latencia y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una prueba cualitativa: con tres prompts cortos de texto y un límite de 32 tokens generados, la generación directa y la asistida con DFlash2 coincidieron en los IDs de token para los prompts de aritmética y capital, y divergieron en el token 16 de 32 para el prompt de Python (continuación directa: "Here's a simple Python function"; asistida: "Here's a simple and clean implementation"). No se reclama throughput ni precisión de tarea.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 67,4 GB en safetensors; con `--mem-fraction-static 0.90` la model card apunta a GPUs de gran capacidad. No se proporciona una estimación de VRAM de inferencia desglosada.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (única GPU verificada en la model card). No se documentan pruebas en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; el tamaño del repo (67,4 GB) y la configuración de memoria sugieren que no cabe en GPUs de consumo convencionales.
- Opciones de despliegue: SGLang (librería declarada), con el contenedor `lmsysorg/sglang@sha256:1a2931d9cb1e2815cc08b05b9c92a83a0e319ccf9519514dc31ccb2affc8165f`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card declara explícitamente que no se reclama throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B-CUDA-AXQ-NVFP4-W4A16 | 56,8B reales (3B activos) | no disponible | NVFP4 W4A16 | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | BF16 (presumible) | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Release experimental de desarrollo: la model card indica explícitamente que no se reclama throughput, precisión de tarea, contexto largo, MTP nativo ni visión.
- Divergencia directa/asistida: la decodificación especulativa DFlash2 no garantiza identidad exacta de tokens respecto a la generación directa; se documentó divergencia en el token 16 de 32 en un prompt de Python, con causa no determinada.
- Contexto de prueba muy limitado: el ejemplo de arranque usa `--context-length 1024`, lo que no valida comportamiento en contextos largos.
- Configuración restrictiva: `--max-running-requests 1`, radix cache desactivada y CUDA graphs de decode y prefill desactivados; el rendimiento en serving concurrente no está caracterizado.
- Idiomas soportados no documentados; riesgo de comportamiento degradado fuera de los idiomas del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; sin benchmarks no puede estimarse.
- Licencia apache-2.0 permite uso comercial, pero al ser una conversión experimental sin validación de precisión, su idoneidad para producción no está respaldada.
- Dependencia de un drafter externo (RadixArk) con revisión fijada; cambios en ese repositorio pueden romper la configuración.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-CUDA-AXQ-NVFP4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit fijado del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Commit fijado del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Contenedor SGLang de referencia: `lmsysorg/sglang@sha256:1a2931d9cb1e2815cc08b05b9c92a83a0e319ccf9519514dc31ccb2affc8165f`
