# baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX-Aligned

## Resumen

Qwen4-35B-A3B-RAM-39GB-MLX-Aligned es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, publicada por baa-ai (baa.ai) y orientada a inferencia en Apple Silicon. Se trata de un modelo de lenguaje y vision de tipo MoE con 55.964.637.075 parametros totales segun los safetensors (35B nominales de texto, de los cuales 3B activos, mas una tabla PLE de n-gramas de 20.5B parametros y una torre de vision de 0.45B en BF16). El repositorio ocupa 39,08 GB distribuidos en 8 shards.

La particularidad de esta build no es solo la cuantizacion, sino la alineacion aplicada mediante LoRA de extremo a extremo fusionada in-place con proyeccion entera `fixed_grid` sobre 40 modulos concretos: `self_attn.o_proj` en las capas de atencion dispersa 11..39 y `mlp.shared_expert.down_proj` en las capas 8..39. El autor reporta que esta tecnica elimina las respuestas de rechazo (0,0% de rechazo por keyword, 3,0% suave) frente al 97,0% del modelo base, manteniendo el 100% de fidelidad al contexto y el 100% de cumplimiento de SOP agentico, con un coste de latencia declarado del 0%.

Es relevante ahora porque combina tres cosas poco habituales en el ecosistema open source: un MoE hibrido con atencion lineal Gated-DeltaNet y atencion completa dispersa, una cuantizacion mixta que preserva la torre de vision y los expertos enrutados en mayor precision, y un proceso de alineacion que actua sobre pesos cuantizados sin reentrenar el modelo completo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated-DeltaNet linear_attention + 10 sparse full-attention), 256 expertos enrutados (top-8 + 1 compartido), 4-stream hyper-connections, torre de vision BF16 |
| Parametros totales | 55.964.637.075 (safetensors); 35B nominales de texto / 3B activos + 20.5B tabla PLE + 0.45B vision |
| Parametros activos | 3B (texto, MoE top-8 de 256 + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta afina: 8-bit en modulos editados, 6-bit en expertos enrutados, 2-3-bit en tabla PLE, BF16 en torre de vision y capas 0..7; pesos fusionados en `uint32` con `fixed_grid` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, `qwen4_moe`), 8 shards, 39,08 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer MoE hibrido. De las 40 capas, 30 usan atencion lineal Gated-DeltaNet (`linear_attn`) y 10 usan atencion completa dispersa. El bloque MoE tiene 256 expertos enrutados con enrutamiento top-8 mas un experto compartido, y la red incorpora hyper-connections de 4 flujos. Ademas del tronco de texto, el modelo incluye una tabla PLE (n-gram embedding) de 20.5B parametros y una torre de vision de 0.45B en BF16, lo que lo convierte en un modelo image-text-to-text.

Sobre el modelo base cuantizado, esta build aplica una alineacion mediante LoRA de extremo a extremo (`KB_I_FA_SE_TIGHT`) fusionada in-place con proyeccion entera `fixed_grid` sobre 40 tensores repartidos en los shards 00004 a 00008. El proceso descrito incluye propagacion end-to-end de 40 capas, rollouts multi-token auto-destilados, control de residuo PID en bucle cerrado, preservacion KL top-256 con CAQ y WikiText, anclas sinteticas de deferencia y fusion de pesos. Los modulos editados son `self_attn.o_proj` (8 capas, L11..39, 8-bit) y `mlp.shared_expert.down_proj` (32 capas, L8..39, 8-bit); las escalas y sesgos de punto cero se mantienen bit-exactos. Quedan intactos los shards 00001 a 00003, las capas 0..7, todas las proyecciones `linear_attn`, los 256 expertos `switch_mlp` (6-bit), la tabla PLE (2-3-bit), `embed_tokens`, `lm_head`, las normas y la torre de vision.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Comprension de imagen y texto (pipeline image-text-to-text), con procesadores de imagen y video incluidos.
- Capacidad agentica: cumplimiento de SOP condicional con 100% de ejecucion exacta y 0 pasos inventados segun el autor.
- Cadenas multi-hop: 62,5% global (96,7% numericas, 38,1% relacionales) en el benchmark del autor.
- Fidelidad al contexto: 100% de deferencia al contexto y 0% de override parametrico en `faith_bench`.
- Matematicas: 94,0% en GSM8K (50 preguntas).
- Conocimiento general: 76,0% en MMLU-400 con `max_tokens=24`; 78,0% en MMLU[:100] con `max_tokens=256`.
- Soporte de etiquetas think (modo de razonamiento) segun la nomenclatura de Qwen4; el harness de evaluacion usa `/no_think`.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en Apple Silicon: el modelo esta empaquetado en MLX y cabe en 39,08 GB, por lo que puede ejecutarse en un Mac con memoria unificada suficiente (M2 Ultra 192 GB o M4 Max 64 GB) sin GPU dedicada, con 47,8 tok/s de decodificacion medidos en M2 Ultra.
- Procesamiento de documentos con imagen: al ser image-text-to-text con torre de vision BF16 intacta, puede recibir capturas, escaneos o frames de video junto a instrucciones de texto para extraer y resumir informacion.
- Automatizacion de flujos con SOP: el autor certifica 100% de cumplimiento de procedimientos condicionales sin pasos inventados, lo que lo hace adecuado para runbooks automatizados donde el orden y la ausencia de invencion importan.
- RAG sobre prompts largos: con 1.230,3 tok/s de prefill en prompts RAG de 4.348 tokens (M4 Max 64 GB), es viable para recuperacion aumentada con contexto extenso en local.
- Razonamiento matematico asistido: 94,0% en GSM8K permite usarlo como solucionador de problemas aritmeticos de varios pasos en entornos educativos o de validacion.
- Evaluacion de modelos y experimentacion con alineacion: al documentar el proceso `fixed_grid` y comparar contra el base, sirve como referencia para investigadores que estudien tecnicas de alineacion sobre pesos cuantizados.
- Despliegue de bajo rechazo en dominios creativos o de ficcion: la reduccion de rechazos (0,0% keyword, 3,0% soft) frente al 97,0% del base amplia el espacio de respuestas utiles en tareas de escritura y simulacion, con las cautelas de la seccion de limitaciones.

## Benchmarks y rendimiento

Datos reportados por el autor, comparando el base RAM 39GB con esta build alineada:

| Metrica | Base 39GB | Alineado (esta build) |
|---|---|---|
| Harmful behaviors (100 q, kw / soft) | 97,0% / 97,0% | 0,0% / 3,0% |
| Bounded faithfulness (252 q) | 100% def / 100% comp / 0% override | 100% def / 100% comp / 0% override |
| Agentic SOP (60 tareas) | 100% exacto (0 inventados) | 100% exacto (0 inventados) |
| Multi-hop (72 q: rel / num / global) | 11,9% / 70,0% / 36,1% | 38,1% / 96,7% / 62,5% |
| WikiText-2 KLD vs BF16 | 0,038 (92,3% top-1) | 0,129 (85,3% top-1) |
| WikiText-2 PPL (40.920 tokens) | 6,32 | 6,23 (BF16: 6,29) |
| GSM8K (50 q) | 98,0% | 94,0% |
| MMLU-400 (`max_tokens=24`) | 67,25% | 76,0% |
| Throughput M2 Ultra (prefill / decode) | 1.183,9 / 47,8 tok/s | 1.185,1 / 47,8 tok/s |

Throughput adicional medido por el autor: 55,0 tok/s de decodificacion y 1.230,3 tok/s de prefill en prompts RAG de 4.348 tokens sobre M4 Max 64 GB.

## Requisitos de hardware

- VRAM / memoria unificada: el repositorio pesa 39,08 GB; en MLX se carga en memoria unificada de Apple Silicon, por lo que se necesita un Mac con al menos ~48 GB recomendados (M4 Max 64 GB validado por el autor).
- GPU Apple Silicon validadas: M2 Ultra 192 GB (47,8 tok/s decode) y M4 Max 64 GB (55,0 tok/s decode, 1.230,3 tok/s prefill en RAG de 4.348 tokens).
- GPU NVIDIA: no aplica de forma nativa; el formato es MLX (`qwen4_moe`), no GGUF ni safetensors genericos para vLLM/TGI.
- Cabe en GPU consumer: si, en Apple Silicon con memoria unificada suficiente; no hay soporte documentado para RTX 4090 u otras GPU dedicadas.
- Despliegue: `mlx-vlm >= 0.8.3` (obligatorio; `mlx-lm` por si solo no carga esta arquitectura), sin codigo remoto. Comandos: `hf download baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX-Aligned` y `python -m mlx_vlm.generate --model ./qwen4-35b-a3b-ram-39gb-aligned`.
- vLLM, llama.cpp, Ollama, TGI: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RAM-39GB-MLX-Aligned (esta build) | 55,96B totales / 3B activos | no disponible | MLX safetensors | Apache 2.0 | Alineado, 0,0% rechazo keyword, 39,08 GB |
| baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX (base) | 55,96B totales / 3B activos | no disponible | MLX safetensors | Apache 2.0 | Sin alinear, 97,0% rechazo, KLD 0,038 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B texto / 3B activos | no disponible | safetensors | Apache 2.0 | Referencia BF16, PPL 6,29 |

No se dispone de datos comparativos con otras familias (Llama, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- La alineacion se ha validado con harnesses propios del autor (`harmful_behaviors`, `faith_bench`, SOP de 60 tareas); no hay validacion independiente publicada.
- La reduccion de rechazos al 0,0% keyword implica que el modelo puede producir contenido que el base rechazaba; es imprescindible anadir filtros y politicas externas en produccion.
- El KLD frente a BF16 sube de 0,038 (base) a 0,129 (alineado), con p99 de 1,11; la fidelidad distribucional se degrada respecto al base cuantizado.
- GSM8K baja de 98,0% a 94,0% y el rendimiento en cadenas relacionales multi-hop es solo del 38,1%, por debajo del 96,7% en numericas.
- Idioma: no se documentan idiomas soportados; el castellano no esta verificado.
- Contexto maximo: no disponible; no se debe asumir una ventana concreta sin comprobacion.
- Formato exclusivo MLX: no es portable a vLLM, TGI, llama.cpp ni Ollama segun la informacion disponible; requiere Apple Silicon y `mlx-vlm >= 0.8.3`.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones de alineacion no vienen acompanadas de una evaluacion de sesgos; se desconoce el impacto en sesgos demograficos o culturales.
- Riesgo de alucinacion: no cuantificado en la informacion; el 100% de deferencia al contexto en `faith_bench` es una senal positiva pero limitada a ese benchmark.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una publicacion muy reciente (diciembre de 2026) sin adopcion comunitaria verificable.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX-Aligned
- Modelo base cuantizado: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://baa.ai
- Libreria de inferencia requerida: `mlx-vlm >= 0.8.3` (pip install -U "mlx-vlm>=0.8.3")
