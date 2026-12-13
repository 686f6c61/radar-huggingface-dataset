# 11-47/WithInUsReasoner447M

## Resumen

WithInUsReasoner447M es un modelo de generación de texto publicado por el usuario 11-47 en Hugging Face, con 447.102.643 parámetros totales confirmados en los pesos safetensors. La model card lo etiqueta como un "recursive-language-model" con arquitectura sparse MoE y capacidades multimodales, además de mencionar destilación desde un supuesto "deepseek-v4.1-flash" y un enfoque orientado a agentes autónomos. El repositorio tiene un tamaño de 31,9 GB, lo que resulta desproporcionado para el número de parámetros declarado y sugiere pesos en precisión alta, múltiples checkpoints o artefactos adicionales.

El modelo se presenta como un razonador especializado, entrenado supuestamente sobre dos datasets propios del autor (Meta-Reasoning-Papers-2k e Inventor-Creative-Reasoning-10k) y con soporte para etiquetas think, tool calling y razonamiento multi-paso. Sin embargo, la información verificable es muy limitada: no hay licencia declarada, no se especifican idiomas, no hay benchmarks publicados y el acceso está restringido mediante gated access, lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo.

Por su tamaño (447M) y su orientación declarada a razonamiento y agentes, se posiciona en la categoría de modelos pequeños especializados, un nicho donde compite con alternativas como Qwen2.5-0.5B-Instruct o SmolLM2-360M-Instruct. No obstante, la ausencia de documentación técnica detallada, de resultados reproducibles y de licencia clara hace que deba tratarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recursive language model con sparse MoE (según tags); detalles no disponibles |
| Parametros totales | 447.102.643 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea una arquitectura de "recursive-language-model" con mezcla de expertos dispersa (sparse MoE), aunque no se detallan el número de expertos, el ratio de activación, la dimensión oculta ni el mecanismo de recursión. El tag `custom_code` implica que la carga requiere código personalizado incluido en el repositorio, lo que añade fricción para el despliegue y obliga a revisar el código antes de ejecutarlo. También aparece el tag `multimodal`, pero no se especifica qué modalidades adicionales soporta ni cómo se integran.

En cuanto al entrenamiento, la model card menciona destilación desde un modelo denominado "deepseek-v4.1-flash" y el uso de dos datasets del propio autor: WithinUsAI/Meta-Reasoning-Papers-2k (2.000 ejemplos de papers de meta-razonamiento) e WithinUsAI/Inventor-Creative-Reasoning-10k (10.000 ejemplos de razonamiento creativo e inventivo). No se indica el número total de tokens de entrenamiento, la composición completa del corpus, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y de razonamiento, con soporte declarado para etiquetas think (modo de pensamiento explícito).
- Razonamiento multi-paso y orientación a agentes autónomos, según los tags del repositorio.
- Tool calling / function calling, mencionado en los tags pero sin esquema documentado.
- Capacidades multimodales declaradas en los tags, sin especificar modalidades ni formato de entrada.
- Razonamiento creativo e "inventivo", vinculado al dataset Inventor-Creative-Reasoning-10k.
- Capacidades multilingües: no disponibles (no se declaran idiomas).

## Casos de uso

- Prototipado de agentes de razonamiento: el modelo puede usarse como núcleo de un agente que descompone tareas en pasos y emplea etiquetas think para hacer explícito el proceso, siempre que se valide su calidad real con pruebas propias.
- Generación de borradores de razonamiento creativo: adecuado para experimentar con prompts de ideación o generación de hipótesis a partir de los datasets de entrenamiento declarados, en entornos de investigación.
- Asistente conversacional ligero: con 447M parámetros puede desplegarse en hardware modesto para tareas de chat de baja complejidad, aunque la ausencia de benchmarks impide garantizar calidad.
- Experimentación académica con arquitecturas recursivas y MoE: útil para estudiar el comportamiento de modelos pequeños con código personalizado y comparar con alternativas estándar.
- Integración en pipelines de tool calling: si el soporte de function calling funciona según lo declarado, podría conectarse a APIs externas para tareas de automatización sencilla, previa validación.
- Fine-tuning sobre dominios específicos: su tamaño reducido facilita ajustes con recursos limitados, aunque la licencia no disponible impide confirmar si el uso comercial está permitido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 447M parámetros, en fp16 serían aproximadamente 0,9 GB de pesos; en fp32, unos 1,8 GB. A ello hay que sumar la caché KV y el overhead del código personalizado, por lo que se recomienda al menos 4-6 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter como A100 o H100, aunque estarían sobredimensionadas.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con 6 GB o más.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI, y la ausencia de GGUF limita el despliegue en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WithInUsReasoner447M | 447M | no disponible | no disponible | Gated en Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | Pública |
| SmolLM2-360M-Instruct | 362M | 8.192 tokens | Apache 2.0 | Pública |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 tokens | Apache 2.0 | Pública |

La comparación es limitada porque no hay benchmarks ni especificaciones de contexto para WithInUsReasoner447M. Frente a las alternativas, destaca por su orientación declarada a razonamiento recursivo y MoE, pero pierde en transparencia, licencia y documentación.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; tratarlo como no apto para producción hasta aclararlo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni otras tareas.
- Riesgo de alucinación: sin datos de evaluación ni de alineación (RLHF/DPO no documentados), el riesgo es alto, especialmente en razonamiento multi-paso.
- Código personalizado (`custom_code`): obliga a auditar el código del repositorio antes de ejecutarlo por posibles riesgos de seguridad.
- Idiomas no declarados: no se puede garantizar un rendimiento aceptable en castellano ni en otros idiomas.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Tamaño del repositorio (31,9 GB) desproporcionado para 447M parámetros: puede indicar checkpoints múltiples o artefactos no documentados; conviene revisar antes de descargar.
- Tags potencialmente engañosos: referencias a "deepseek-v4.1-flash" y "multimodal" sin verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/11-47/WithInUsReasoner447M
- Dataset Meta-Reasoning-Papers-2k: https://huggingface.co/datasets/WithinUsAI/Meta-Reasoning-Papers-2k
- Dataset Inventor-Creative-Reasoning-10k: https://huggingface.co/datasets/WithinUsAI/Inventor-Creative-Reasoning-10k
