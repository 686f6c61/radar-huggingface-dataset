# aidevgen/Citron-Qwen4-35B-A3B-GGUF

## Resumen

Citron es una variante de investigacion intermedia del modelo Qwen4-35B-A3B de Qwen, cuantizada a GGUF por aidevgen y publicada bajo el identificador `aidevgen/Citron-Qwen4-35B-A3B-GGUF`. Se trata de un experimento de cuantizacion agresiva que combina la receta de tensores densos de Pomelo con la bajada de los expertos enrutados (tensores `ffn_gate_exps`, `ffn_up_exps` y `ffn_down_exps` de las 40 capas MoE activas) a Q3_K, replicando el patron "_e3" ya probado en la variante Lime. El objetivo era comprobar si el recorte adicional de expertos permitia reducir el tamano del modelo sin salirse del presupuesto de calidad aceptable.

El resultado es negativo: la variante falla el quality gate interno de aidevgen con una divergencia KL media de 0,1367 frente al fichero original `Qwen4-35B-A3B-UD-Q4_K_M`, muy por encima del umbral estricto (KL <= 0,024) y tambien del presupuesto laxo de 0,10 aprobado para variantes con perdida. El autor la mantiene publica unicamente por transparencia investigadora y marca explicitamente que no se recomienda para produccion.

Es relevante ahora porque documenta de forma cuantitativa el limite practico de la cuantizacion de expertos en arquitecturas MoE: bajar los expertos enrutados a Q3_K empeora la calidad de forma sustancial independientemente de la receta de tensores densos empleada (Mango o Pomelo), lo que sirve como evidencia para quien disene pipelines de cuantizacion de modelos MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), arquitectura GGUF `qwen4exp` |
| Parametros totales | 56.376.690.560 (56,38 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero la cifra exacta de parametros activos no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible (la prueba de quality gate se ejecuto con n_ctx=512, pero no es la ventana maxima del modelo) |
| Tipos de cuantizacion | GGUF con mezcla de tipos: Q3_K (expertos enrutados), Q4_K (tensores densos, `output.weight`), Q5_K (`token_embd.weight`, bloque 40/MTP), Q6_K (atención `attn_q/k/v/output`), Q8_0 (expertos compartidos `ffn_*_shexp`) |
| Idiomas soportados | en (ingles) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (dos ficheros: 16,49 GB + 11,52 GB, ~28 GB en total) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 40 capas MoE activas y un bloque adicional (bloque 40) de prediccion del siguiente token (MTP, multi-token prediction) que en esta variante queda en Q5_K y no se utiliza en las pruebas. La cuantizacion emplea un fichero de importancia (imatrix) y una receta mixta de tipos que combina la receta de tensores densos de Pomelo (`ssm_beta_alpha` y tensores de hiperconexion en Q4_K, atencion en Q6_K, expertos compartidos en Q8_0) con la bajada de todos los expertos enrutados a Q3_K, patron heredado de la variante Lime.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La innovacion tecnica destacable de esta variante es precisamente el experimento de cuantizacion: demostrar empiricamente que el recorte de expertos enrutados a Q3_K produce una divergencia KL de 0,1367 (mediana 0,048, percentil 95 de 0,520, maximo 5,14, con cola pesada), lo que indica que una minoria de tokens diverge de forma acusada respecto al modelo original. El porcentaje de mismo token top es del 85,922% y la relacion PPL(Q)/PPL(base) es de 1,020.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, aunque degradados por la cuantizacion agresiva de expertos.
- Soporte de decodificacion especulativa mediante el bloque MTP del modelo base (presente en el fichero, aunque no evaluado en esta variante).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Investigacion sobre cuantizacion de modelos MoE: sirve como caso de estudio reproducible para medir el impacto de bajar expertos enrutados a Q3_K frente a recetas que los mantienen en precisiones superiores, usando el protocolo de divergencia KL con 10 chunks y n_ctx=512.
- Validacion de pipelines de cuantizacion: util para ingenieros que disenen recetas mixtas de tipos GGUF y necesiten un punto de referencia negativo que delimite el presupuesto de calidad aceptable (KL <= 0,10).
- Comparacion de recetas densas (Mango frente a Pomelo): permite aislar el efecto de la receta de tensores densos cuando los expertos se cuantizan al mismo nivel, ya que Citron (receta Pomelo, KL 0,1367) mejora ligeramente a Lime (receta Mango, KL 0,1516).
- Pruebas de carga y despliegue en llama.cpp: los ficheros GGUF cargan en llama.cpp b12969 o superior, ik_llama.cpp o el motor de aidevgen, por lo que sirven para validar compatibilidad de la arquitectura `qwen4exp` en distintas versiones del runtime.
- Experimentos academicos de sensibilidad a la cuantizacion: el patron de cola pesada (max KLD 5,14) es util para estudiar que tipos de tokens se degradan primero al cuantizar expertos.
- Evaluacion de motores alternativos: permite comparar el comportamiento de llama.cpp, ik_llama.cpp y el motor de aidevgen sobre el mismo fichero cuantizado en escenarios de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no se realizo ninguna prueba de precision ni medicion de velocidad para este fichero; solo se ejecuto el quality gate de divergencia KL.

| Metrica (quality gate KL vs. Qwen4-35B-A3B-UD-Q4_K_M) | Valor |
|---|---|
| Chunks / contexto de prueba | 10 chunks, n_ctx=512 |
| KLD media | 0,136695 ± 0,005832 |
| Mismo token top | 85,922% ± 0,689% |
| PPL(Q)/PPL(base) | 1,020078 ± 0,014029 |
| KLD mediana | 0,048 |
| KLD percentil 95 | 0,520 |
| KLD maxima | 5,14 |
| Umbral estricto (KL <= 0,024, same-top >= 93%) | Falla (~5,7x por encima) |
| Umbral laxo (KL <= 0,10) | Falla (0,137 frente a 0,10) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero completo ocupa unos 28 GB (16,49 GB + 11,52 GB), por lo que se necesita al menos esa cantidad de memoria para cargar todos los pesos; con offload parcial a CPU puede ejecutarse en equipos con menos VRAM.
- GPU recomendadas: no disponible (no se publican mediciones de velocidad ni requisitos especificos de GPU para esta variante).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM solo si se usa offload parcial a CPU, dado que el modelo completo supera los 28 GB; en tarjetas de 32 GB o mas (por ejemplo, RTX 5090 o GPUs de datacenter) cabe completo.
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp, el motor de aidevgen (v1.2.7 recomendada) y, segun los tags, endpoints compatibles; no se menciona soporte explicito de vLLM, TGI u Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles; el autor no realizo mediciones de velocidad para este fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs. base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Citron (esta variante) | 56,38B totales | no disponible | 0,1367 (falla gate) | aidevgen-community-license-1.0 | Publico en HF, no recomendado para produccion |
| Lime-Qwen4-35B-A3B-GGUF | 56,38B totales | no disponible | 0,1516 (falla gate) | aidevgen-community-license-1.0 | Publico en HF, variante "_e3" sobre receta Mango |
| Pomelo-Qwen4-35B-A3B-GGUF | 56,38B totales | no disponible | no disponible en la informacion | aidevgen-community-license-1.0 | Publico en HF, receta densa de referencia |
| Mango-Qwen4-35B-A3B-GGUF | 56,38B totales | no disponible | no disponible en la informacion | aidevgen-community-license-1.0 | Publico en HF, variante para CPU |

## Limitaciones y advertencias

- Falla el quality gate de aidevgen: KLD media de 0,1367 frente al umbral estricto de 0,024 y al laxo de 0,10. El autor lo marca explicitamente como no recomendado para produccion.
- Cola pesada de divergencia: el KLD maximo de 5,14 indica que una minoria de tokens diverge de forma severa respecto al modelo original, lo que puede producir respuestas incorrectas en casos concretos.
- Solo ingles: los metadatos declaran unicamente el idioma `en`.
- Sin pruebas de precision ni velocidad: no hay datos de MMLU, HumanEval, GSM8K ni mediciones de latencia o throughput, por lo que el rendimiento real en tareas concretas es desconocido.
- Licencia restrictiva: aidevgen-community-license-1.0 (etiquetada como `other`); deben revisarse los terminos del fichero LICENSE antes de cualquier uso comercial.
- Variante de investigacion: no forma parte de las variantes recomendadas por el autor (Mango, Cherry, Durian, Kiwi, Ternberry) y el lanzador de aidevgen no la selecciona automaticamente.
- Riesgo de alucinacion: no se documenta de forma especifica, pero la degradacion por cuantizacion agresiva de expertos aumenta la probabilidad de errores en tareas de razonamiento y generacion de codigo.
- Dependencia de version del runtime: requiere llama.cpp b12969 o superior; versiones anteriores no cargaran la arquitectura `qwen4exp`.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Pomelo (receta densa de referencia): https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Variante Lime (patron "_e3" sobre receta Mango): https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Variante Mango (CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Variante Ternberry (ternary): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor de aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
