# danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). La ficha que nos ocupa no es el modelo original, sino una cuantizacion pre-empaquetada publicada por danielhanchen (autor de Unsloth) bajo el identificador `danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit`. El objetivo de esta publicacion es doble: permitir cargar el modelo en 4 bits sin cuantizar en tiempo de carga y habilitar el entrenamiento con LoRA (incluido LoRA sobre los expertos enrutados) mediante `FastLanguageModel` de Unsloth.

El checkpoint conserva en bf16 (bit a bit respecto al original) todo lo que no son los expertos enrutados: atencion completa, indexador QSA, Gated DeltaNet, experto compartido, router, normas, hyper-connections, proyecciones PLE, `embed_tokens`, `lm_head`, torre de vision y capa MTP. Solo las pilas de expertos enrutados de las 40 capas del decodificador se almacenan en NF4 de bitsandbytes (blocksize 64, doble cuantizacion). El resultado ocupa 65,9 GB frente a los 113,7 GB del checkpoint bf16 de origen.

La relevancia practica es que reduce a casi la mitad el espacio en disco y la VRAM necesaria para afinar este MoE con adaptadores, manteniendo en precision completa los componentes criticos para la estabilidad del entrenamiento. Es una build de pruebas, sin licencia ni idiomas declarados en la model card, y con una restriccion importante: transformers + bitsandbytes estandar no pueden cargar las pilas de expertos en 4 bits, por lo que es obligatorio usar Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion completa + Gated DeltaNet + indexador QSA), con torre de vision y capa MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B, discrepancia no aclarada en la model card |
| Parametros activos | A3B segun el nombre del modelo (aproximadamente 3B activos); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (bitsandbytes, blocksize 64, doble cuantizacion) solo en expertos enrutados; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 65,9 GB; fuente bf16 de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas de decodificador. Cada capa contiene pilas de expertos enrutados (`mlp.experts.gate_up_proj` y `mlp.experts.down_proj`), un experto compartido, router, normas, hyper-connections y proyecciones PLE, ademas de un modulo de atencion completa con un indexador QSA y una rama Gated DeltaNet. Incorpora tambien una torre de vision (pipeline image-text-to-text) y una capa MTP (multi-token prediction), lo que sugiere capacidades multimodales y decodificacion especulativa interna. Hay ademas una tabla de n-gramas Engram/PLE (`ple.ple_embedding.ngram_embedding.shard_*`).

Sobre el entrenamiento del modelo original no hay informacion en la model card: no se indican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo unico documentado es el proceso de cuantizacion de esta build: los codigos de los expertos son identicos bit a bit a los que produce el `load_in_4bit` en vuelo de Unsloth, mientras que el resto de tensores se mantienen en bf16 sin alteracion. En GPUs de solo float16 (por ejemplo T4), Unsloth desquantiza las pilas de expertos a float16 en carga.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM MoE de gran escala; las capacidades concretas no estan detalladas en la informacion disponible.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text` y el checkpoint incluye torre de vision, por lo que se espera entrada multimodal.
- Entrenamiento con LoRA: esta build esta pensada para `FastLanguageModel.get_peft_model`, con soporte de LoRA sobre los expertos enrutados ademas de las proyecciones estandar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).
- Carga directa en 4 bits sin recuantizar en tiempo de carga.
- Tool calling, agentes, modo thinking, audio o capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Ajuste fino con LoRA en hardware limitado: cargar el modelo con `load_in_4bit = True` y entrenar adaptadores sobre los expertos enrutados permite afinar un MoE de este tamano en una unica GPU de 80 GB, algo inviable con el checkpoint bf16 de 113,7 GB.
- Investigacion sobre cuantizacion de MoE: sirve para comparar la calidad de los expertos en NF4 frente al original en bf16 con la tabla de wikitext-2 incluida, aislando el efecto de la cuantizacion.
- Prototipado de asistentes multimodales: al incluir torre de vision y pipeline image-text-to-text, se puede experimentar con tareas de descripcion de imagenes o VQA tras un ajuste con LoRA.
- Desarrollo de adaptadores de dominio: entrenar LoRA especificos (legal, medico, codigo) sobre la base cuantizada y distribuir solo los adaptadores, manteniendo el checkpoint base fijo.
- Evaluacion de pipelines de entrenamiento de Unsloth: como build de pruebas, es util para validar flujos de carga, cuantizacion y entrenamiento antes de pasar a produccion.
- Despliegue experimental en inferencia: aunque su proposito principal es el entrenamiento, puede usarse para inferencia con Unsloth en GPUs con suficiente VRAM, teniendo en cuenta que el checkpoint completo pesa 65,9 GB.

## Benchmarks y rendimiento

La model card incluye una tabla de precision sobre wikitext-2 (test, 64 secuencias de 1024 tokens, RTX PRO 6000), pero el contenido de esa tabla no esta disponible en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Wikitext-2 (perplejidad) | tabla referenciada en la model card, valores no disponibles |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 65,9 GB, por lo que se necesita al menos una GPU de 80 GB (A100, H100, RTX PRO 6000) para cargarlo completo; con offloading a CPU o RAM del sistema puede caber en configuraciones menores, aunque con latencia alta.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000; en GPUs de 24 GB (RTX 4090) no cabe el checkpoint completo sin offloading.
- Cabe en consumer GPU: no de forma directa; requeriria tecnicas de offloading o sharding no documentadas en la model card.
- Opciones de despliegue: obligatoriamente Unsloth (`FastLanguageModel.from_pretrained`); transformers + bitsandbytes estandar fallan con error de shape mismatch al cargar las pilas de expertos en 4 bits. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit | 56,8B totales (A3B activos) | no disponible | no disponible | safetensors (NF4 + bf16) | Build de pruebas para LoRA con Unsloth |
| unsloth/Qwen4-35B-A3B | no disponible | no disponible | no disponible | safetensors bf16 (113,7 GB) | Modelo base sin cuantizar |
| Qwen4-35B-A3B original (equipo Qwen) | no disponible | no disponible | no disponible | no disponible | Referencia de origen; datos no confirmados |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Build de pruebas: la propia model card la etiqueta como "testing build", no como version estable para produccion.
- Licencia no declarada: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base `unsloth/Qwen4-35B-A3B`.
- Dependencia obligatoria de Unsloth: transformers + bitsandbytes estandar no pueden cargar el checkpoint (error de shape mismatch), lo que limita la portabilidad.
- Precisión mixta: los expertos enrutados estan en NF4, lo que puede introducir degradacion de calidad frente al bf16; la model card no cuantifica esa perdida en la informacion disponible.
- Discrepancia de parametros: el nombre indica 35B pero safetensors reporta 56,8B totales; conviene verificar la configuracion real antes de planificar recursos.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son esperables en un LLM de esta escala y deben evaluarse antes de desplegar.
- Contexto maximo no documentado: el ejemplo de uso fija `max_seq_length = 2048`, pero no se confirma cual es el limite real del modelo.
- Sin datos de benchmarks estandar: no se puede comparar su calidad con alternativas sin ejecutar evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- bitsandbytes (repositorio): https://github.com/bitsandbytes-foundation/bitsandbytes
