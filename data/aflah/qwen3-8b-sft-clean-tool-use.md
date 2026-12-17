# aflah/Qwen3-8B-SFT-Clean-Tool-Use

## Resumen

Qwen3-8B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos sobre Qwen/Qwen3-8B, publicado por el usuario aflah. Su proposito declarado es servir como punto de partida para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (el fenomeno que el autor denomina "tool deference"). No es un modelo orientado a produccion generalista, sino una pieza de un experimento controlado de investigacion.

El entrenamiento se realizo con 10.000 trayectorias limpias de uso de herramientas del dataset aflah/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. El ajuste fue de parametros completos en BF16, una epoca, 625 pasos de optimizador y longitud maxima de secuencia de 4.096 tokens.

Por su naturaleza (checkpoint de investigacion derivado de Qwen3-8B, con 8.190.735.360 parametros y un repositorio de 16,4 GB), hereda la arquitectura y las capacidades base de Qwen3-8B, pero el autor no documenta evaluaciones de rendimiento ni licencia especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-8B; detalles concretos no disponibles en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento; contexto nativo de Qwen3-8B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (consolidado, no estado de entrenamiento shardeado), BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B y aplica un ajuste fino supervisado de parametros completos en precision BF16. La receta publicada especifica: 10.000 ejemplos de entrenamiento, 1 epoca y 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU con 8 pasos de acumulacion de gradientes (batch efectivo de 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1, atencion FlashAttention 2 y paralelismo en 2 GPU con FSDP2 full sharding y activation checkpointing. La semilla es 42.

Los datos provienen de 10.000 trayectorias limpias de uso de herramientas del dataset aflah/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y truncadas a 4.096 tokens renderizados. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el proceso es exclusivamente SFT. El checkpoint se publica consolidado e incluye tokenizer y plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, plantilla de chat incluida).
- Uso de herramientas (tool calling) como habilidad entrenada explicitamente sobre trayectorias de llamada a herramientas.
- Capacidad de investigacion sobre "tool deference": el checkpoint esta disenado para evaluar si el modelo cede ante respuestas incorrectas de herramientas.
- Capacidades heredadas de Qwen3-8B (razonamiento, codigo, matematicas, multilingue): no verificadas ni documentadas en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Estudio de fiabilidad en agentes con herramientas: el modelo sirve como baseline para medir la tasa a la que un LLM acepta respuestas erroneas de una herramienta frente a detectarlas y corregirlas, usando el repositorio de evaluacion del autor.
- Investigacion academica sobre calibracion y confianza en tool calling: permite comparar el comportamiento antes y despues del SFT sobre trayectorias limpias, aislando el efecto de los datos de entrenamiento.
- Desarrollo de pipelines de agentes con function calling: al estar entrenado sobre trayectorias de uso de herramientas, puede emplearse como punto de partida para prototipos de agentes que invocan APIs, siempre que se valide su comportamiento con evaluaciones propias.
- Generacion de datos sinteticos de tool use: el checkpoint puede usarse para producir trayectorias de llamada a herramientas que alimenten otros procesos de entrenamiento o evaluacion.
- Experimentos de ablacion de recetas de SFT: la receta completa (1 epoca, lr 1e-5, 10k ejemplos, 4.096 tokens) esta documentada, lo que facilita reproducir y variar hiperparametros en entornos de investigacion con 2 GPU.
- Evaluacion de robustez ante errores de herramientas en entornos simulados: integrable en bancos de pruebas donde se inyectan respuestas incorrectas para medir comportamiento diferencial frente al modelo base Qwen3-8B.
- Base para ajuste adicional (continuar SFT o aplicar DPO) en tareas especificas de agentes, dado que se distribuye como checkpoint consolidado con tokenizer y plantilla de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos (8.190.735.360 parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 24 GB para contexto moderado.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de pesos; a 4 bits: aproximadamente 4-5 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para BF16 con contexto amplio; en consumer, RTX 4090 (24 GB) puede ejecutar BF16 con margen ajustado, y GPUs de 16 GB requieren cuantizacion.
- Entrenamiento: la receta se ejecuto en 2 GPU con FSDP2 full sharding, microbatch 1 y activation checkpointing, lo que indica requisitos de memoria elevados por GPU (no se especifica el modelo exacto de GPU usado).
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag endpoints_compatible) y cualquier runtime compatible con safetensors BF16; no se documentan recetas para llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/Qwen3-8B-SFT-Clean-Tool-Use | 8,19 B | 4.096 tokens (entrenamiento) | SFT de investigacion sobre tool deference | No disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible en la informacion proporcionada | Modelo base generalista | No disponible en la informacion proporcionada | Hugging Face (modelo base oficial) |
| Otros checkpoints de la coleccion tool-error-analysis-finetuning | No disponible | No disponible | Variantes del mismo estudio | No disponible | Hugging Face (coleccion del autor) |

La comparativa con alternativas de terceros de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: su proposito es estudiar tool deference, no un despliegue generalista; no se han publicado evaluaciones que respalden su rendimiento en tareas abiertas.
- Licencia no disponible: no se especifica licencia en la informacion proporcionada, por lo que el uso comercial no puede asumirse y debe consultarse con el autor antes de cualquier despliegue productivo.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de tool calling que permitan estimar su calidad frente al modelo base.
- Contexto de entrenamiento limitado a 4.096 tokens: el ajuste se realizo con esa longitud maxima, por lo que el comportamiento en contextos mas largos no esta garantizado.
- Datos de entrenamiento acotados: solo 10.000 trayectorias y 1 epoca, lo que puede limitar la generalizacion a dominios de herramientas distintos de los presentes en dolci-tool-use-10k-clean.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al derivar de Qwen3-8B, hereda los sesgos y riesgos del modelo base, no evaluados aqui.
- Idiomas soportados no disponibles: no se documenta cobertura multilingue especifica para este checkpoint.
- Repositorio de 16,4 GB: requiere espacio en disco y ancho de banda considerables para su descarga.
- Sin variantes cuantizadas oficiales: el despliegue en hardware consumer requiere cuantizacion manual y validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-8B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-clean
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion del autor: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
