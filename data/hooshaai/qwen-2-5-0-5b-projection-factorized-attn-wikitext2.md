# Hooshaai/qwen-2.5-0.5b-projection-factorized-attn-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-projection-factorized-attn-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hoosha AI / Mohammad Taha Majlesi) ha sustituido quirúrgicamente los bloques de atencion del decoder por un modulo propio llamado `projection_factorized_attn` (atencion lineal factorizada por SVD), perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El objetivo es explorar mecanismos de atencion subcuadratica dentro de un transformer ya entrenado, manteniendo el resto de la arquitectura Qwen2.5 intacta.

El checkpoint no es un modelo listo para produccion: es un artefacto de investigacion sobre atencion eficiente. Solo se publican los pesos de atencion (`attention_weights.safetensors`, 76,62 MB), no el modelo completo, y el autor reporta una perplejidad en WikiText-2 de 3099,36 tras un proceso de destilacion de conocimiento en dos etapas. La ficha resulta relevante para quienes investigan sustitucion de atencion, destilacion de representaciones o arquitecturas hibridas cuadraticas/subcuadraticas.

La licencia es MIT y el modelo base es Qwen2.5-0.5B (0,49 mil millones de parametros, contexto nativo de 32 768 tokens en el modelo original). El checkpoint se distribuye en formato safetensors y requiere el codigo de NeuralOps para reconstruir el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `projection_factorized_attn` (atencion lineal factorizada por SVD) y 6/24 capas con atencion cuadratica completa |
| Parametros totales | ~0,49 mil millones (heredados de Qwen2.5-0.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-0.5B soporta 32 768 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors FP16/BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 76,62 MB) + `config.json` + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (hidden_size 896, 14 cabezas de query, 2 cabezas KV, head_dim 64, GQA 7:1) y aplica una "cirugia" de atencion con patron `hybrid_3_1`: 3 capas con atencion factorizada por cada capa con atencion cuadratica completa. En concreto, 18 de las 24 capas se sustituyen por `ProjectionFactorizedAttention` mediante el adaptador `QwenAttentionAdapter`, y se preservan 6 capas "ancla" cuadraticas en los indices [3, 7, 11, 15, 19, 23]. El adaptador expande automaticamente las 2 cabezas KV a 7 cuando es necesario y respeta el contrato de proyeccion de salida unica (`o_proj`).

El modulo `ProjectionFactorizedAttention` declara soporte para atencion causal, bidireccional, cross-attention y GQA nativo, pero no para RoPE (`supports_rope: N/A`), lo que implica que la posicion se gestiona fuera del modulo de atencion. El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`): una etapa de alineacion con backbone congelado (127 pasos, 54,1 s, perdida MSE + coseno a nivel de capa con peso 0,25) y una etapa de destilacion multi-capa (294 pasos, 125,8 s, peso 0,50). En total, 421 pasos en 180,2 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 16 847 MB en FP16 autocast. No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Atencion causal, bidireccional y cross-attention a nivel de modulo (segun la tabla de capacidades del autor).
- Soporte nativo de GQA (14 cabezas de query, 2 cabezas KV en el modelo base).
- Capacidad de servir como banco de pruebas para evaluar atencion subcuadratica frente a atencion cuadratica.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; al ser un checkpoint de investigacion sobre atencion, no se garantiza que conserven las capacidades conversacionales del Qwen2.5-0.5B original.

## Casos de uso

- Investigacion en atencion eficiente: comparar la perplejidad y el coste computacional de `projection_factorized_attn` frente a atencion cuadratica completa en el mismo backbone, usando el patron `hybrid_3_1` como punto de partida reproducible.
- Destilacion de conocimiento post-cirugia: reutilizar el pipeline de dos etapas (alineacion con backbone congelado + destilacion multi-capa) como referencia para sustituir modulos de atencion en otros transformers.
- Experimentos de ablacion sobre el numero de capas ancla: modificar los indices [3, 7, 11, 15, 19, 23] para estudiar el equilibrio entre capas cuadraticas y lineales.
- Benchmarking de perplejidad en WikiText-2: usar el valor reportado (3099,36) como linea base para nuevas variantes de atencion subcuadratica.
- Prototipado de adaptadores de atencion: el `QwenAttentionAdapter` sirve como ejemplo de contrato de proyeccion (expansion GQA 7x y salida unica) para integrar modulos de atencion alternativos en Qwen2.
- Docencia y formacion: ilustrar de forma practica como se injerta un modulo de atencion nuevo en un modelo preentrenado y como se mide la recuperacion de perplejidad tras la cirugia.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---|---|
| WikiText-2 Validation Perplexity (post-KD) | 3099,36 | Resultado final declarado, `verified: false` |
| Pre-KD Causal PPL (Stage 0) | 1 657 112,85 | Linea base zero-shot tras la cirugia |
| Delta de perplejidad | -1 654 013,49 | Recuperacion tras la destilacion |
| Pasos totales de optimizacion | 421 | 180,2 s en total |
| Pico de VRAM | 16 847 MB | FP16 autocast con parametros maestros FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~0,49 mil millones de parametros, la inferencia en FP16 requiere aproximadamente 1-2 GB de VRAM; en cuantizacion de 4 bits puede bajar por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia; el entrenamiento de destilacion reportado por el autor uso 16 847 MB, por lo que se necesito una GPU de 24 GB o superior (RTX 3090/4090, A10, L4) o una A100/H100 para mayor holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el unico camino documentado es cargar el modelo base con `transformers`, aplicar la cirugia con `apply_qwen_attention_surgery` y cargar los pesos con `neuralops.hub.load_surgeried_model`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-projection-factorized-attn-wikitext2 | ~0,49 B | No disponible (base: 32 768) | 3099,36 (declarada) | MIT | Hugging Face, requiere NeuralOps |
| Qwen/Qwen2.5-0.5B | ~0,49 B | 32 768 | No disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |
| Modelos de atencion lineal comparables (p. ej. variantes Mamba/RWKV del mismo tamano) | ~0,5 B | Variable | No disponible | Variable | No disponible en la informacion proporcionada |

La comparativa directa mas relevante es con el propio `Qwen/Qwen2.5-0.5B`: el checkpoint de Hoosha AI no mejora la perplejidad del original (3099,36 es un valor muy alto para WikiText-2), sino que demuestra que la sustitucion de atencion es viable y recuperable mediante destilacion. No se dispone de datos de otros modelos de atencion subcuadratica en la informacion proporcionada.

## Limitaciones y advertencias

- Perplejidad muy elevada (3099,36 en WikiText-2), lo que indica que la calidad del modelo es muy inferior a la del Qwen2.5-0.5B original; no es apto para uso en produccion.
- Solo se publican los pesos de atencion, no el modelo completo; es obligatorio aplicar la cirugia con el codigo de NeuralOps para poder cargarlo.
- El modulo de atencion no soporta RoPE (`supports_rope: N/A`), lo que puede afectar a la gestion de posiciones en contextos largos.
- Entrenado exclusivamente en WikiText-2 en ingles; no hay evidencia de capacidades multilingues ni de generalizacion fuera del dominio.
- Riesgo alto de alucinacion y de degeneracion en generacion libre, dado el bajo rendimiento en perplejidad.
- La licencia MIT aplica al checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0); conviene revisar ambas antes de un uso comercial.
- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`.
- El repositorio se distribuye bajo la libreria `neuralops`, no bajo `transformers`, lo que limita la compatibilidad con herramientas estandar de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-projection-factorized-attn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com
