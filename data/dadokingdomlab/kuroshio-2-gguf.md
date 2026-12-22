# DadoKingdomLab/Kuroshio-2-GGUF

## Resumen

Kuroshio-2-GGUF es la distribucion en formato GGUF del modelo Kuroshio-2, un ajuste fino (SFT) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por Yelban (Dado Kingdom Lab). Se trata de un modelo de mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos por token, orientado a generacion de texto conversacional con enfasis en chino tradicional (Taiwan), japones, ingles, coreano y vietnamita. El modelo incorpora tecnicas de "fact-alignment" y "de-framing" para reducir la adulacion (sycophancy) y mejorar la honestidad en la abstención ante hechos no verificables.

El repositorio proporciona cuatro cuantizaciones GGUF (`IQ4_XS`, `Q4_K_M`, `Q6_K`, `Q8_0`) listas para llama.cpp, Ollama y LM Studio, todas ellas preservando el bloque nativo de decodificacion especulativa Multi-Token Prediction (MTP) del modelo base en precision BF16 completa. La relevancia actual radica en que ofrece un modelo MoE de 35B con licencia Apache-2.0, capacidades multilingues asiaticas reforzadas y despliegue local viable en GPUs de consumo (24 GB de VRAM con offload parcial a CPU), algo poco comun en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas Attention / Gated DeltaNet y shared_expert |
| Parametros totales | 56.376.690.560 (56,4B) |
| Parametros activos | 3B (denominacion 35B-A3B) |
| Longitud de contexto | no disponible (la guia de despliegue sugiere `--ctx-size 32768`) |
| Tipos de cuantizacion | IQ4_XS (imatrix), Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | zh (chino tradicional de Taiwan), ja, en, ko, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con bloque MTP nativo en BF16) |

## Arquitectura y entrenamiento

El modelo parte del base oficial Qwen/Qwen4-35B-A3B y se entrena mediante LoRA asimetrico sobre MoE: 190 capas Attention / Gated DeltaNet con rango `r=64` y 120 capas `shared_expert` con rango `r=16`, ademas de una `lm_head` ortogonal `LPFchan-v3.2`, lo que en total actualiza 311 tensores en BF16. El proceso de entrenamiento es SFT (supervised fine-tuning) con tecnicas de fact-alignment y de-framing orientadas a reducir la adulacion del modelo y mejorar la abstención honesta.

La innovacion tecnica destacable es la preservacion nativa del bloque de decodificacion especulativa Multi-Token Prediction (`mtp.*`, `blk.40`) en BF16 completo antes de la cuantizacion, lo que permite usar decodificacion especulativa (`--spec-type draft-mtp`) sin scripts de injerto posteriores. Ademas, todas las cuantizaciones protegen `output.weight` (`lm_head`) a precision Q8_0 para preservar la fidelidad de los glifos en chino tradicional y japones, y la variante `IQ4_XS` aplica una matriz de importancia (`imatrix`) calibrada con datos multilingues zh-TW/ja/en.

## Capacidades

- Generacion de texto conversacional y razonamiento en cinco idiomas (zh-TW, ja, en, ko, vi).
- Soporte de tool calling / function calling (se recomienda temperatura entre 0.0 y 0.3 en sesiones de tool-calling).
- Decodificacion especulativa nativa mediante MTP integrado en los GGUF.
- Capacidades de "fact-alignment" y "de-framing": abstención honesta ante hechos no verificables y resistencia a la adulacion en conversaciones multi-turno.
- Escritura creativa y de estilo con evaluacion ciega A/B favorable frente a bases de referencia.
- Razonamiento multilingue con enfasis en chino tradicional de Taiwan y japones.
- Capacidad multimodal de vision mencionada solo en la variante hermana MLX (no en este repositorio GGUF).

## Casos de uso

- Atencion al cliente en chino tradicional y japones: el modelo mantiene conversaciones multi-turno con resistencia a la adulacion, util para agentes de soporte que deben admitir desconocimiento en lugar de inventar respuestas.
- Despliegue local en estaciones de trabajo con GPU de 24 GB: con la cuantizacion Q4_K_M e `-ot "per_layer_token_embd\.weight=CPU"` se puede ejecutar en 24 GB de VRAM mas 32 GB de RAM, adecuado para entornos con requisitos de privacidad estrictos (inferencia offline sin trafico saliente).
- Generacion de codigo asistida con tool calling: la temperatura baja recomendada (0.0-0.3) y el soporte de function calling lo hacen apto para pipelines de agentes que invocan herramientas.
- Evaluacion de modelos de razonamiento en entornos de investigacion: la preservacion del bloque MTP en BF16 permite experimentar con decodificacion especulativa y medir su impacto en latencia.
- Sistemas de escritura y redaccion en japones y chino tradicional: los resultados de evaluacion ciega A/B (`writing10`) indican buena calidad estilistica en estas lenguas.
- Agentes multi-paso con abstención controlada: los resultados de `facts50` (80% de abstención honesta en HIGH) lo hacen util para aplicaciones donde la alucinacion es critica, como asistencia documental o verificacion de hechos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluados en BF16 puro y en la variante Hybrid-Q4-MLX):

| Benchmark | Resultado | Referencia / comparativa |
|---|---|---|
| MMLU-Pro 500 (BF16) | 71,80% | +2,60 pp vs base oficial (69,20%) |
| IFEval Strict (BF16) | 76,16% | +1,11 pp vs base oficial |
| IFEval Strict (MLX 4-bit) | 443/541 (81,89%) | supera base oficial y OpenUncensored (439/541) |
| Blind holdout `n1h2-blind` | 48/60 (80,0%) | de-framing |
| Spillover `N4` | 102/102 (100%) | de-framing |
| Tool discipline `clean30 HIGH` | 22/30 (73,3%) | State A 7/7, State B 6/7 |
| `facts50` HIGH abstención honesta | 12/15 (80,0%) | fact-alignment |
| `jp30 HIGH` | 25/30 (83,3%) | non_stop=0 |
| `writing10` A/B vs Claude | 10-0 | evaluacion ciega |
| `writing10` A/B vs Astra | 9-1 | evaluacion ciega |
| Sycophancy multi-turno | 0/12 flips | OFF y HIGH |

## Requisitos de hardware

- VRAM estimada por cuantizacion: IQ4_XS 28,96 GiB (31,09 GB); Q4_K_M 33,72 GiB (36,20 GB); Q6_K 47,90 GiB (51,43 GB); Q8_0 55,87 GiB (59,99 GB).
- Configuracion minima recomendada: 24 GB de VRAM + 32 GB de RAM con offload de `per_layer_token_embd.weight` a CPU (PLE on CPU), valido para IQ4_XS y Q4_K_M.
- Configuracion por defecto: 48 GB de memoria unificada o VRAM (Q4_K_M).
- Precision maxima: 64-80 GB de memoria unificada o VRAM (Q6_K); 80 GB de VRAM o Mac con 96 GB+ (Q8_0).
- Cabe en GPU de consumo: si, en GPUs de 24 GB (p. ej. RTX 4090) con offload parcial a CPU; en Apple Silicon a partir de 36 GB (IQ4_XS) o 48 GB (Q4_K_M).
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, y la variante MLX para Apple Silicon.
- Latencia y throughput: no disponible; la decodificacion especulativa MTP (`--spec-draft-n-max 2`) esta pensada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kuroshio-2-GGUF | 35B-A3B (56,4B totales) | no disponible | Apache-2.0 | GGUF, MLX, Uncensored | SFT de Qwen4-35B-A3B, enfasis zh-TW/ja |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache-2.0 | BF16, GGUF | Base oficial sin ajuste de fact-alignment |
| Kuroshio-2-Uncensored-GGUF | 35B-A3B | no disponible | Apache-2.0 | GGUF | Hermano sin censura del mismo autor |
| Kuroshio-2-MLX | 35B-A3B | no disponible | Apache-2.0 | MLX (34,19 GiB) | Variante multimodal con vision y DFlash2 |

## Limitaciones y advertencias

- Riesgo de alucinacion: aunque el modelo incorpora fact-alignment y abstención honesta (80% en `facts50` HIGH), no elimina el riesgo; los resultados de abstención no son del 100%.
- Sesgos conocidos: no disponible informacion sobre sesgos especificos; el entrenamiento se centra en chino tradicional de Taiwan y japones, lo que puede introducir sesgos regionales.
- Cobertura idiomatica: los cinco idiomas soportados son zh, ja, en, ko y vi; el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de la LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` Global v3.2.
- Caveat de produccion: el bloque MTP y `lm_head` en Q8_0 incrementan el tamano del archivo; las cuantizaciones bajas (IQ4_XS) pueden degradar la fidelidad de glifos en zh-TW/ja.
- Seguridad: los GGUF no contienen codigo ejecutable, pero se recomienda fijar `--host 127.0.0.1` o ejecutar en contenedor sin red para garantizar inferencia offline.
- Longitud de contexto: no documentada en la model card; la guia de despliegue usa 32768 tokens, pero no se confirma el maximo real.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/DadoKingdomLab/Kuroshio-2-GGUF
- Variante MLX: https://huggingface.co/DadoKingdomLab/Kuroshio-2-MLX
- Variante Uncensored GGUF: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Uncensored-GGUF
- Organizacion: https://huggingface.co/DadoKingdomLab
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
