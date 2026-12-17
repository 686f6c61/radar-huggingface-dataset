# gpustack/Clef-Flash-MLX-4bit-dynamic

## Resumen

Clef-Flash-MLX-4bit-dynamic es una cuantizacion de precision mixta nativa de MLX del modelo multimodal Cloudflare/clef-flash (arquitectura qwen3_5), publicada por gpustack para Apple Silicon. El checkpoint combina cuantizacion dinamica de 4 bits con precisiones superiores por modulo (8 y 6 bits) y mantiene en BF16 tanto el vision tower como la cabeza de decision `joint_head.safetensors`, de modo que la capacidad multimodal y la inferencia de decisiones no se degradan por la cuantizacion.

El modelo esta disenado como "decision model" no autoregresivo de tipo SystemOne: no genera texto libre, sino respuestas estructuradas a preguntas sobre un estado dado. Se recomienda ejecutarlo con Genie, un motor de inferencia de binario unico para Apple Silicon con kernels Metal y endpoint nativo `POST /v1/systemone`.

Su relevancia es practica: ofrece una via de despliegue local en Mac (pesos de ~6,99 GiB en 4 shards, repo de 7,5 GB) bajo licencia Apache 2.0, sin necesidad de GPUs NVIDIA ni de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal con vision tower y cabeza de decision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit dinamica (Q4G64 base), con overrides Q6G64 y Q8G64; `affine` con `group_size = 64`, metodo `rtn`; vision tower, normas, `A_log`, `dt_bias`, `conv1d` y `joint_head` preservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 shards, cabecera alineada a 64 bytes) |

## Arquitectura y entrenamiento

El checkpoint deriva de Cloudflare/clef-flash y conserva su arquitectura qwen3_5, que incluye un vision tower para entrada image-text-to-text y una cabeza de decision `JointSchemaHead` (`joint_head.safetensors`, ~232,26 MiB en BF16). La cuantizacion afecta al backbone: las proyecciones restantes se empaquetan en 4 bits (`Q4G64`), mientras que `lm_head`, `embed_tokens`, `in_proj_a` e `in_proj_b` se elevan a 8 bits (50 overrides) y `out_proj`, `down_proj`, `gate_proj`, `up_proj`, `k_proj`, `o_proj` y otros dos tipos de modulo se elevan a 6 bits (62 overrides). Los overrides se declaran en `config.json`.

El empaquetado usa `affine` con `group_size = 64` y metodo `rtn`, sin claves de relleno virtual. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base; la model card solo documenta el proceso de cuantizacion. La innovacion destacable es la preservacion selectiva de precision en las capas sensibles (vision y cabeza de decision) junto con la cuantizacion dinamica por modulo.

## Capacidades

- Inferencia de decisiones no autoregresiva mediante el endpoint `POST /v1/systemone`, con estados y preguntas tipadas (por ejemplo, `type: noul`).
- Procesamiento multimodal image-text-to-text gracias al vision tower preservado en BF16.
- Generacion de texto y codigo a traves del backbone `lm_head`/`embed_tokens` en 8 bits, aunque no es el modo recomendado por el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento tipo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Validacion de estados en pipelines de automatizacion: el modelo responde preguntas booleanas o tipadas sobre un estado JSON (`{"status": "ok"}`) mediante `/v1/systemone`, lo que permite sustituir reglas ad-hoc por una decision aprendida.
- Enrutamiento de decisiones en agentes: usar la salida estructurada de `joint_head` como selector de siguiente accion en un flujo multi-paso, sin generar texto libre.
- Clasificacion y verificacion sobre imagenes: al conservar el vision tower en BF16, puede evaluar capturas, documentos o imagenes junto con un estado textual para emitir decisiones.
- Inferencia local en Mac para prototipado: gracias a los ~6,99 GiB de pesos y al motor Genie, se puede servir en un Apple Silicon sin GPU dedicada.
- Servicio de decision de baja latencia en el borde: el formato no autoregresivo evita la decodificacion token a token, adecuado para comprobaciones frecuentes y de respuesta corta.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve como referencia para medir el impacto de la precision mixta (Q4/Q6/Q8) frente al modelo base en BF16 en tareas de decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: ~6,99 GiB de pesos en 4 shards; el repo ocupa 7,5 GB. El autor no publica cifras de memoria total en ejecucion.
- GPU recomendadas: Apple Silicon con Metal (macOS 14.0+ compatible, macOS 26.0+ recomendado); no se mencionan GPUs NVIDIA.
- Cabe en GPU consumer: si, en Mac con memoria unificada suficiente para ~7 GiB de pesos mas el contexto; no se especifica el minimo exacto.
- Opciones de despliegue: Genie (`genie serve` / `genie start --model-hf gpustack/Clef-Flash-MLX-4bit-dynamic`), con Node.js 18+ para la instalacion via npm o pnpm. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Clef-Flash-MLX-4bit-dynamic | no disponible | no disponible | MLX safetensors 4-bit dinamica | apache-2.0 | Hugging Face (gpustack) |
| Cloudflare/clef-flash (base) | no disponible | no disponible | safetensors BF16 | apache-2.0 | Hugging Face (Cloudflare) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (decision models multimodales no autoregresivos) en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de decision con salida estructurada, el riesgo se traslada a decisiones incorrectas mas que a texto inventado.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin restricciones copyleft; el modelo base tambien es apache-2.0.
- Caveats para produccion: el checkpoint es especifico de MLX/Apple Silicon y no es portable a CUDA sin reconversion; requiere Genie (o un runtime MLX compatible) y el endpoint `/v1/systemone` para el modo de decision recomendado; la cuantizacion 4-bit puede degradar tareas distintas de la decision; el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Clef-Flash-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Genie (motor de inferencia): https://github.com/gpustack/genie
