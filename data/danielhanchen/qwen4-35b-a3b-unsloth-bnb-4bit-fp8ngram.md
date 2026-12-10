# danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Alibaba (familia Qwen), distribuido en este repositorio como una version pre-cuantizada por danielhanchen (Unsloth) para entrenamiento e inferencia con `FastLanguageModel`. El checkpoint parte del modelo base `unsloth/Qwen4-35B-A3B` y aplica cuantizacion bitsandbytes NF4 unicamente a los expertos enrutados de las 40 capas del decodificador, dejando en bf16 el resto de componentes (atencion completa, indice QSA, Gated DeltaNet, experto compartido, router, normas, hyper-connections, torre de vision, capa MTP y cabeceras de embedding).

El modelo es multimodal (pipeline `image-text-to-text`) y su nombre indica una configuracion MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque el recuento real de safetensors del repositorio asciende a 56.823.261.843 parametros (incluyendo la torre de vision y otros componentes no-MoE). El repositorio ocupa 45,4 GB frente a los 113,7 GB del checkpoint bf16 original.

La relevancia de esta publicacion es practica: permite cargar el modelo en 4 bits sin recuantizar en el momento de la carga y entrenar LoRA (incluido LoRA sobre expertos enrutados) sobre una GPU con menos VRAM que la necesaria para el modelo en bf16. Es una build de pruebas ("testing build"), publicada el 10 de diciembre de 2026, sin descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa, indice QSA, Gated DeltaNet, hyper-connections y capa MTP; incluye torre de vision (pipeline image-text-to-text) |
| Parametros totales | 56.823.261.843 (recuento real de safetensors); el nombre indica 35B nominales |
| Parametros activos | aproximadamente 3B segun el sufijo A3B del nombre; no confirmado en la model card |
| Longitud de contexto | no disponible (el ejemplo de uso fija `max_seq_length = 2048`) |
| Tipos de cuantizacion | Expertos enrutados en bitsandbytes NF4 (blocksize 64, doble cuantizacion); tabla n-gram Engram/PLE en FP8 (F8_E4M3 con weight_scale por tensor); resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compatible con transformers y Unsloth; requiere Unsloth para cargar los expertos en 4 bits) |

## Arquitectura y entrenamiento

La arquitectura combina atencion completa con un indice QSA, capas Gated DeltaNet (mecanismo de estado recurrente lineal), hyper-connections, un experto compartido junto a expertos enrutados en 40 capas del decodificador, una capa MTP (multi-token prediction) y una torre de vision para entrada de imagenes. El repositorio incluye ademas una tabla de embeddings n-gram Engram/PLE (`ple.ple_embedding.ngram_embedding.shard_*`), tomada literalmente del checkpoint FP8 oficial de Qwen, lo que sugiere una innovacion orientada a memorizacion de n-gramas o recuperacion aumentada por lookup.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card solo describe el proceso de cuantizacion: los codigos de los expertos son identicos bit a bit a los que produce la carga `load_in_4bit` dinamica de Unsloth, mientras que el resto de tensores se mantienen en bf16 byte a byte respecto al origen. En GPUs de solo float16 (por ejemplo, T4), Unsloth desquantiza las pilas de expertos a float16.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes junto a texto.
- Procesamiento de lenguaje natural general (no se detallan tareas especificas en la model card).
- Entrenamiento con LoRA, incluido LoRA sobre expertos enrutados, mediante `FastLanguageModel.get_peft_model`.
- Carga directa en 4 bits sin recuantizacion en tiempo de carga.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades de tool calling, agentes, codigo, matematicas o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Ajuste fino eficiente en VRAM: cargar el modelo con `load_in_4bit=True` y entrenar adaptadores LoRA sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en una unica GPU, reduciendo el requisito de memoria frente a los 113,7 GB del checkpoint bf16.
- Investigacion sobre LoRA en expertos enrutados: el checkpoint mantiene los expertos en NF4 y permite aplicar adaptadores especificos a las pilas de expertos, un escenario poco cubierto por las herramientas estandar.
- Prototipado multimodal: al conservar la torre de vision en bf16, se puede experimentar con tareas imagen-texto sin perder precision en el codificador visual.
- Evaluacion de calidad de cuantizacion: util para comparar la perplexity en wikitext-2 frente al modelo bf16 y decidir si el ahorro de memoria compensa la perdida de precision.
- Despliegue en entornos con GPU de gama alta pero no H100: el checkpoint en 4 bits (45,4 GB) cabe en GPUs de 48 GB o 80 GB con margen para el contexto y los estados de activacion.
- Base para experimentos de recuperacion por n-gramas: la tabla Engram/PLE en FP8 permite estudiar el impacto de la memorizacion n-gramatica en tareas de conocimiento factual.
- Fine-tuning con contexto corto en GPUs de 24-48 GB: el ejemplo oficial usa `max_seq_length = 2048`, adecuado para tareas de clasificacion, extraccion o resumen de documentos cortos.

## Benchmarks y rendimiento

La model card incluye una seccion de precision medida en wikitext-2 (test, 64 secuencias de 1024 tokens, RTX PRO 6000) con una tabla que no se ha reproducido en la informacion disponible (aparece como `__TABLE__`). Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 45,4 GB; se necesita al menos esa cantidad mas margen para activaciones y cache KV. En la practica, una GPU de 48 GB (A6000, L40S, RTX PRO 6000) es el minimo razonable para contexto corto.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 (usada por el autor para las mediciones), L40S 48 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con esta cuantizacion de expertos, dado el tamano del checkpoint. Requiere al menos 48 GB.
- GPUs float16 (T4): compatibles, pero Unsloth desquantiza los expertos a float16, lo que aumenta el uso de memoria y probablemente impide cargar el modelo completo en 16 GB.
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained`) es obligatorio para cargar los expertos en 4 bits; transformers + bitsandbytes estandar falla con un error de desajuste de formas. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram | 56,8B (aprox. 3B activos) | no disponible | NF4 expertos + FP8 n-gram + bf16 resto | no disponible | Requiere Unsloth; build de pruebas |
| unsloth/Qwen4-35B-A3B (base) | 35B nominales | no disponible | bf16 (113,7 GB) | no disponible | Checkpoint de referencia |
| Checkpoint FP8 oficial de Qwen | no disponible | no disponible | FP8 | no disponible | Fuente de la tabla n-gram Engram/PLE |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una "testing build" publicada sin descargas ni validacion comunitaria; no debe usarse en produccion sin evaluacion propia.
- Licencia no disponible: no se puede confirmar el uso comercial. Verificar la licencia del modelo base `unsloth/Qwen4-35B-A3B` y del Qwen4 original antes de desplegar.
- Dependencia estricta de Unsloth: transformers + bitsandbytes estandar no puede cargar los expertos en 4 bits (error de desajuste de formas).
- El recuento real de parametros (56,8B) difiere del nominal del nombre (35B), lo que puede inducir a error al estimar requisitos de memoria.
- La cuantizacion NF4 de los expertos introduce perdida de precision; la model card solo reporta perplexity en wikitext-2, sin benchmarks de tareas.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni rendimiento en contexto largo.
- El ejemplo oficial limita `max_seq_length` a 2048; el contexto maximo real no esta documentado.
- En GPUs float16 la desquantizacion a float16 de los expertos puede degradar la precision respecto a bf16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram
- Modelo base en Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Unsloth (repositorio y documentacion): https://github.com/unslothai/unsloth
- bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
