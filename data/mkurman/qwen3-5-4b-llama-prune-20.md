# mkurman/Qwen3.5-4B-llama-prune-20

## Resumen

`mkurman/Qwen3.5-4B-llama-prune-20` es un checkpoint derivado de `Qwen/Qwen3.5-4B` al que se le ha aplicado un podado estructural de anchura en las capas MLP, reduciendo la anchura intermedia de 9216 a 7424 neuronas (-19,44 %) y el total de parametros de 4,54B a 4,10B (-9,70 %). Lo publica el usuario mkurman dentro del proyecto `llama-pruning`, y no requiere ni fine-tuning ni destilacion posterior: el ajuste se hace mediante reconstruccion Ridge en forma cerrada sobre la proyeccion `down_proj`.

El interes practico esta en que conserva intactas las 32 capas del decoder (hibridas de atencion lineal GatedDeltaNet y atencion completa), de modo que mantiene la estabilidad en contexto largo y en tool calling del modelo original mientras reduce el tamano del checkpoint en BF16 de unos 9,1 GB a 7,7 GB. Segun la model card, retiene el 94,4 % del rendimiento en MMLU-200 zero-shot (67,00 % frente a 71,00 %), con un aumento de perplejidad en held-out de 7,11 a 8,72.

Es relevante para quienes despliegan modelos de razonamiento y agentes en GPUs de 24 GB: la model card indica que cabe en una RTX 3090 Ti o 4090 con mas de 336k tokens de cache KV y 5,13x de concurrencia a 64k de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 32 capas de decoder con GatedDeltaNet (atencion lineal) y atencion completa; MLP SwiGLU |
| Parametros totales | 4.098.863.616 (4,10B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens (configuracion de servicio en vLLM; la model card menciona sesiones agente de 25k-64k) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles y multilingue (segun metadatos del Hub) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer de 32 capas que combina capas de atencion lineal GatedDeltaNet con capas de atencion completa, y MLP con activacion SwiGLU (proyecciones `gate`, `up` y `down`). El podado actua solo sobre la anchura intermedia del MLP, que pasa de 9216 a 7424 neuronas; no se elimina ninguna capa ni se toca el mecanismo de atencion.

El procedimiento de podado, segun la model card, consta de cuatro pasos: calibracion con 65.536 tokens (64 secuencias de 1024) muestreados de forma uniforme entre codigo, matematicas, razonamiento e ingles general del dataset `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k`; puntuacion de saliencia por salida exacta post-SiLU (`swiglu_output`), usando la norma L2 de la activacion multiplicada por la norma de la columna correspondiente de `down_proj`; reconstruccion secuencial en forma cerrada con Ridge amortiguado (damping = 0,5) capa a capa de la 0 a la 31, de modo que cada `down_proj` absorbe la energia de salida de las neuronas eliminadas; y conservacion de las 32 capas de atencion/GDN para evitar deriva de estado en contextos largos. No hubo RLHF, DPO, fine-tuning ni destilacion posteriores al podado.

## Capacidades

- Generacion de texto en ingles y otros idiomas (etiqueta multilingue).
- Razonamiento multi-paso y modo de pensamiento: la model card menciona parser de razonamiento `qwen3` en vLLM y etiquetas think en el formato del modelo base.
- Generacion de codigo y matematicas, con calibracion especifica en esas categorias.
- Tool calling / function calling: soporte de eleccion automatica de herramienta y parser `qwen3_coder` en vLLM.
- Uso en agentes y sesiones largas: la conservacion de las 32 capas busca mantener estabilidad en sesiones de 25k-64k tokens.
- Capacidades multimodales: el checkpoint se publica como text-only; el uso de vision no esta probado segun el autor.

## Casos de uso

- Atencion al cliente automatizada: con hasta 65.536 tokens de contexto y cache KV amplia en vLLM, el modelo puede mantener conversaciones multi-turno largas con historial e instrucciones de sistema extensas en una sola GPU de 24 GB.
- Agentes de codigo en pipelines de CI/CD: el soporte de tool calling con parser `qwen3_coder` permite integrarlo como planificador que invoca herramientas (ejecucion de tests, lectura de ficheros) en flujos automatizados.
- Asistente de programacion en local: al caber en una RTX 4090 o 3090 Ti en BF16, es adecuado para entornos de desarrollo sin acceso a la nube donde se requiere generacion de codigo y explicaciones.
- Razonamiento con modo de pensamiento: util en tareas de matematicas y analisis donde interesa una cadena de razonamiento explicita antes de la respuesta final.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre entradas de decenas de miles de tokens gracias a la ventana de 64k y a la atencion hibrida.
- Despliegue de bajo coste en servidores con una sola GPU: la reduccion de 1,4 GB en BF16 y la concurrencia de 5,13x a 64k permiten servir mas peticiones simultaneas que el modelo original en el mismo hardware.
- Evaluacion de tecnicas de podado: como checkpoint de referencia para investigadores que quieran medir el impacto del podado estructural sin fine-tuning frente al modelo base.

## Benchmarks y rendimiento

Datos publicados en la model card (comparacion con el modelo base):

| Metrica | Qwen/Qwen3.5-4B | Este modelo (20 % MLP podado) | Delta |
|---|---:|---:|---:|
| Parametros | 4,54B | 4,10B | -9,70 % |
| Tamano del checkpoint (BF16) | ~9,1 GB | 7,7 GB | -1,4 GB |
| Capas x anchura MLP | 32 x 9216 | 32 x 7424 | -19,44 % MLP |
| Perplejidad held-out (512 tokens, 14,4k tokens) | 7,11 | 8,72 | +1,61 |
| KL forward frente al original | 0,0000 | 0,2617 | — |
| Acuerdo top-1 de token | 100,0 % | 79,10 % | — |
| Coseno de hidden final | 1,0000 | 0,9354 | — |
| MMLU-200 (zero-shot) | 71,00 % | 67,00 % | 94,4 % retenido |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 8-9 GB de pesos, mas cache KV; la model card indica que se sirve comodamente en una GPU de 24 GB con `--gpu-memory-utilization 0.85`.
- GPU recomendadas: RTX 3090 Ti o RTX 4090 (24 GB) para servicio con 64k de contexto; GPUs de datacenter (A100, H100) para mayor concurrencia o BF16 sin cuantizar a gran escala.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores; en tarjetas de 16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: vLLM (con `--language-model-only`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser qwen3`) y transformers con `AutoModelForCausalLM` en `bfloat16` y `device_map="auto"`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo menciona capacidad de cache KV (336k+ tokens, 5,13x de concurrencia a 64k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-4B prune 20) | 4,10B | 65.536 tokens (config. vLLM) | MMLU-200: 67,00 % | Apache 2.0 | Hugging Face (transformers, vLLM) |
| Qwen/Qwen3.5-4B (modelo base) | 4,54B | No disponible en la informacion | MMLU-200: 71,00 % | Apache 2.0 | Hugging Face |
| Alternativas de ~4B de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Podado zero-shot sin fine-tuning ni destilacion: la perplejidad held-out sube de 7,11 a 8,72 y el acuerdo top-1 de token cae al 79,10 %; el autor indica que un LoRA ligero o destilacion por logits recuperaria buena parte de la brecha.
- Solo texto: el uso multimodal (vision) no esta probado, aunque los tags del Hub incluyen `image-text-to-text`.
- Riesgo de alucinacion: no se documentan evaluaciones especificas de factualidad; el podado puede degradar tareas sensibles a la precision de las representaciones intermedias.
- Idiomas: el autor solo declara ingles y multilingue generico; no hay evaluaciones por idioma.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.5-4B.
- Despliegue: la model card recomienda `--language-model-only` en vLLM para maximizar la cache KV en modo texto; no se ofrecen pesos cuantizados, lo que limita el despliegue en GPUs de menos de 24 GB.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkurman/Qwen3.5-4B-llama-prune-20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de la herramienta de podado: https://github.com/MedITSolutionsKurman/llama-pruning
- Dataset de calibracion: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
