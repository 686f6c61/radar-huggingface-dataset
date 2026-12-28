# aidevgen/Citron-Qwen4-35B-A3B-GGUF

## Resumen
Citron-Qwen4-35B-A3B-GGUF es una variante cuantizada en formato GGUF del modelo MoE Qwen/Qwen4-35B-A3B, publicada por aidevgen. Se trata de una sonda de investigacion intermedia: aplica la receta de tensores densos de Pomelo y, ademas, reduce todos los tensores de expertos enrutados a Q3_K en las 40 capas MoE activas.

El propio autor indica que la variante ha fallado su puerta de calidad (KL media de 0,1367 frente al limite estricto de 0,024 y al presupuesto laxo de 0,10) y que no esta recomendada para produccion. Se mantiene publica por transparencia de investigacion y usa la licencia aidevgen-community-license-1.0.

El modelo base tiene 56.376.690.560 parametros (35B activos segun el nombre), soporta solo ingles segun la metadata, y se distribuye en dos partes GGUF que suman unos 28 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tipo `qwen4exp`), con tensores de hiper-conexion y bloque MTP/next-token-prediction (bloque 40, no usado en el test) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 35B (segun el nombre del modelo; valor exacto de activos por token no disponible) |
| Longitud de contexto | no disponible (el test de calidad se ejecuto con n_ctx=512) |
| Tipos de cuantizacion | GGUF con mezcla: Q3_K (expertos enrutados `ffn_gate_exps`/`ffn_up_exps`/`ffn_down_exps`), Q4_K (tensores densos, `output.weight`, `ssm_beta_alpha` y tensores `hc_*`), Q5_K (`token_embd.weight` y bloque 40), Q6_K (`attn_q`/`attn_k`/`attn_v`/`attn_output`), Q8_0 (FFN de expertos compartidos `ffn_*_shexp`) |
| Idiomas soportados | ingles (en) |
| Licencia | aidevgen-community-license-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (dos partes: 16,49 GB + 11,52 GB; repo de 28,0 GB) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer Mixture-of-Experts. La variante Citron es una recuantiacion en GGUF que reutiliza la receta de tensores densos de Pomelo (mismos niveles Q4_K/Q5_K/Q6_K/Q8_0 en tensores densos y de atencion) y anade un recorte adicional: todos los tensores de expertos enrutados de las 40 capas MoE activas pasan a Q3_K, siguiendo el patron `_e3` de la variante Lime.

No hay informacion sobre datos de entrenamiento, tokens vistos, composicion del dataset ni etapas de RLHF/DPO, ya que este repositorio es unicamente de cuantizacion del modelo base. La evaluacion realizada es una puerta de calidad por divergencia KL frente al archivo `Qwen4-35B-A3B-UD-Q4_K_M` original (10 chunks, n_ctx=512).

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento y codigo segun las capacidades heredadas del modelo base Qwen4-35B-A3B (no documentadas de forma especifica en esta model card).
- Capacidad multilingue limitada al ingles segun la metadata del modelo.
- Uso con llama.cpp (b12969 o superior), ik_llama.cpp y aidevgen engine.
- Compatible con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en esta ficha.

## Casos de uso
- Investigacion de cuantizacion: replicar el protocolo de puerta de calidad KL (10 chunks, n_ctx=512) frente al Q4_K_M original y comparar con Lime (KL 0,1516) para estudiar el efecto de bajar expertos a Q3_K.
- Estudio de la receta `_e3` sobre distintas estrategias densas: comparar el resulto en Citron (receta Pomelo) con el de Lime (receta Mango).
- Pruebas de carga y compatibilidad GGUF: validar la carga en llama.cpp b12969+, ik_llama.cpp y aidevgen engine con archivos divididos en dos partes.
- Experimentos de memoria en CPU: el poder ejecutarse con ~28 GB de pesos y decodificacion especulativa MTP permite probar despliegues en CPU en equipos con suficiente RAM.
- Pruebas internas de chat para validar los cambios de la version v1.2.5/v1.2.6 del engine (memoria de chat en 4 bits, comparacion con `--chat-bits 16`).
- Documentacion de casos negativos: ejemplificar en una publicacion o informe como una cuantizacion agresiva de expertos (Q3_K) supera el presupuesto de perdida de calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Solo se reporta la puerta de calidad de divergencia KL:

| Metrica (vs. Qwen4-35B-A3B-UD-Q4_K_M, 10 chunks, n_ctx=512) | Valor |
|---|---|
| Mean KLD | 0,136695 ± 0,005832 |
| Same top-token | 85,922% ± 0,689% |
| Mean PPL(Q)/PPL(base) | 1,020078 ± 0,014029 |
| KLD mediana | 0,048 |
| KLD percentil 95 | 0,520 |
| KLD maximo | 5,14 (heavy-tailed) |
| Puerta estricta (KL ≤ 0,024, same-top ≥ 93%) | FALLA (~5,7x por encima) |
| Presupuesto laxo (~0,10) | FALLA (0,137 > 0,10) |
| Comparacion con Lime | Lime: KL 0,1516, same-top 84,98% |

No se realizaron pruebas de precision ni mediciones de velocidad para este archivo.

## Requisitos de hardware
- Tamano de descarga: aproximadamente 28 GB (16,49 GB + 11,52 GB en dos partes).
- VRAM estimada para inferencia: no disponible como cifra oficial; debe reservarse espacio para los ~28 GB de pesos mas contexto y KV cache, o bien usar RAM del sistema.
- GPU recomendadas: el modelo esta pensado para CPU segun la documentacion del autor ("recommended CPU command"); no se publican GPUs recomendadas especificas.
- Cabida en GPU de consumo: no disponible; con 28 GB de pesos no cabe en GPUs de consumo actuales de 24 GB sin offload a RAM.
- Opciones de despliegue: llama.cpp b12969+, ik_llama.cpp, aidevgen engine (v1.2.4+ para los comandos con `--dld-profile exact_fast`) y llama-server (`-ctk f16 -ctv f16`).
- Latencia y throughput estimados: no disponibles; el autor no realizo mediciones de velocidad para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Receta | KLD vs Q4_K_M | Same top-token | Estado | Licencia |
|---|---|---|---|---|---|---|
| Citron (esta ficha) | 56,38B totales (35B activos) | Pomelo + expertos Q3_K | 0,1367 | 85,92% | Falla puerta de calidad | aidevgen-community-license-1.0 |
| Lime | no disponible | Mango + expertos Q3_K | 0,1516 | 84,98% | Falla puerta de calidad | no disponible |
| Pomelo | no disponible | Receta densa | no disponible | no disponible | Aparentemente aprobada (receta base de Citron) | no disponible |
| Mango | no disponible | Receta densa (referencia CPU) | no disponible | no disponible | Recomendada para uso diario en CPU | no disponible |
| Cherry | no disponible | Referencia GPU | no disponible | no disponible | Recomendada para uso diario en GPU | no disponible |

## Limitaciones y advertencias
- **Fallo de puerta de calidad**: el autor declara explicitamente que esta variante ha fallado su propia puerta de calidad y no esta recomendada para produccion.
- Riesgo de divergencia notable en una minoria de tokens: KLD maximo de 5,14 con cola pesada.
- No se han ejecutado pruebas de precision (accuracy) ni de velocidad.
- Solo soporta ingles segun la metadata.
- Licencia `aidevgen-community-license-1.0` (no es una licencia open source estandar; revisar sus terminos antes de cualquier uso comercial).
- Los comandos recomendados requieren aidevgen engine v1.2.4 o superior; desde v1.2.5 la memoria de chat esta en 4 bits por defecto en la mayoria de perfiles, lo que puede alterar la redaccion de las respuestas.
- El bloque 40 (MTP) queda en Q5_K y no se usa en la prueba de calidad, por lo que su comportamiento real en decodificacion especulativa no esta documentado para este archivo.
- El launcher de aidevgen no selecciona Citron automaticamente; solo se ejecuta con el comando avanzado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pomelo (variante de referencia): https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Lime (mismo patron `_e3`): https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Mango (CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Ternberry (ternary): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Aidevgen engine (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Web del autor: https://aidevgen.org
- Archivo de licencia: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF/blob/main/LICENSE
