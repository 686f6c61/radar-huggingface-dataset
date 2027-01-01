# ARRANCORE/DFlash2-Agnes-3.1-Flash-SWIM-VRAMfree-XS-GGUF

## Resumen

DFlash2-Agnes-3.1-Flash-SWIM-VRAMfree-XS-GGUF es un modelo borrador (drafter) para decodificación especulativa, empaquetado en formato GGUF y publicado por el usuario ARRANCORE en Hugging Face. No es un modelo generativo independiente: su función es acelerar la inferencia del modelo objetivo Agnes-AI/Agnes-3.1-Flash, un transformer MoE de tipo Qwen4-35B-A3B al que Agnes añade tres repeticiones de las capas 16-19. El borrador permite verificar varios tokens por paso del modelo grande y reducir la latencia efectiva.

Su relevancia técnica radica en dos aportaciones. Primera, el remapeo de índices de capas (`dflash.target_layers` de `[20, 24, 28, 32, 36]` a `[20, 32, 36, 40, 44]`), necesario porque Agnes inserta capas duplicadas que desplazan las activaciones que el borrador espera leer; sin ese remapeo el borrador queda prácticamente ciego. Segunda, un layout de cuantización Q2_KX (método SWIM) que reduce la VRAM del borrador un 60,2 % (de 387,3 MiB a 154,1 MiB) manteniendo el rendimiento en paridad estadística con la referencia IQ4_NL.

Con 395.158.784 parámetros de pesos y un repositorio de 0,6 GB, el modelo está pensado para ejecutarse junto a llama.cpp en GPUs de consumo, liberando unos 233 MiB de VRAM que pueden dedicarse a contexto o a más capas del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 sobre trunk Qwen4 MoE (familia `qwen4exp`) |
| Parametros totales | 395.158.784 |
| Parametros activos | No aplica (el modelo es un drafter, no un MoE completo) |
| Longitud de contexto | No disponible como límite propio; soporta aproximadamente 10.000 tokens de contexto f16 en el objetivo según el autor |
| Tipos de cuantizacion | Q2_KX (layout SWIM, archivo publicado); referencia del autor en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de tipo DFlash2 diseñado para acompañar a Agnes-3.1-Flash durante la decodificación especulativa en llama.cpp. Lee cinco capas del trunk mediante índices configurables (`dflash.target_layers`) y propone tokens que el modelo objetivo verifica en un único paso. El autor no detalla la arquitectura interna del borrador más allá de su dependencia de las cinco tomas de activación y del uso de la fuente de características `attn_mix`.

Sobre el entrenamiento del borrador, la información disponible indica que no se ha reentrenado para Agnes: los tensores del drafter son idénticos byte a byte a los del DFlash2 para Qwen4-35B-A3B ("Agent-Merge"), y el único cambio aplicado es el remapeo de índices de capas. La premisa es que Agnes-3.1-Flash es Qwen4-35B-A3B con las capas 16-19 repetidas tres veces (coseno 1,0000 en pesos y routers, tabla de n-gramas idéntica byte a byte), de modo que las activaciones de las capas `[20, 32, 36, 40, 44]` de Agnes corresponden a las capas `[20, 24, 28, 32, 36]` de Qwen4. El layout Q2_KX proviene de mediciones del método SWIM sobre este objetivo concreto, no de una derivación analítica.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Agnes-3.1-Flash.
- Verificación compatible con llama.cpp (`--spec-type draft-dflash2`, `--spec-draft-n-max 5`, `--spec-draft-feature-source attn_mix`).
- Aceleración medida de ×2,21 en código (ml-code) y ×1,55 en ml-code-2 en modo greedy; ×2,12 y ×1,49 con contrato de temperatura 1,0.
- Paridad en prosa: ×1,08 en ml-prose y degradación a ×0,85 en ml-prose-2, por debajo del umbral de rentabilidad τ ≈ 2,0.
- Remapeo de tomas mediante el script `remap_taps.py` para reutilizar otros borradores Qwen4-35B-A3B sobre Agnes.
- No dispone de capacidad de chat, tool calling, visión, audio ni razonamiento autónomo: esas capacidades residen en el modelo objetivo.

## Casos de uso

- Reducción de VRAM en despliegues con contexto largo: al liberar 233 MiB frente al borrador de referencia, esos MiB pueden reasignarse a KV cache, lo que permite más tokens de contexto en GPUs con 24 GB.
- Aceleración de generación de código en local: con τ de 4,69 y ×2,21 en ml-code, el caso de uso natural es asistencia de código interactiva en una RTX 4070 Ti SUPER u equivalente con llama-server.
- Servidores de inferencia con llama.cpp: integrar el borrador vía `llama-server` con `--spec-type draft-dflash2` para atender peticiones de código con menor latencia por token.
- Migración de borradores existentes: si ya se dispone de un drafter Qwen4-35B-A3B, `remap_taps.py` permite reutilizarlo sobre Agnes en un comando, sin reentrenamiento ni recompilación.
- Investigación sobre decodificación especulativa: el modelo sirve como material reproducible para estudiar el efecto de los índices de tomas (stock, proporcional y exacto) sobre τ en troncos con capas repetidas.
- Evaluación de cuantizaciones de borradores: la comparativa Q2_KX frente a IQ4_NL permite medir la relación entre MiB de VRAM del drafter y τ en cargas de trabajo propias.
- Despliegues con offload a CPU: el tensor `per_layer_token_embd` puede fijarse a CPU (`--override-tensor per_layer_token_embd=CPU`), útil en configuraciones mixtas.

## Benchmarks y rendimiento

Datos publicados por el autor (llama.cpp con `qwen4exp` y `--ple`, RTX 4070 Ti SUPER, trunk MicroPlus, n_max 5, thinking desactivado):

| Modo | ml-code | ml-code-2 | ml-prose | ml-prose-2 |
|---|---:|---:|---:|---:|
| Greedy, ×trunk | ×2,21 (215/98 t/s, τ 4,69) | ×1,55 (151/98 t/s, τ 3,24) | ×1,08 (106/97 t/s, τ 2,07) | ×0,85 (83/97 t/s, τ 1,54) |
| T 1,0, ×trunk | ×2,12 (207/98 t/s, τ 4,65) | ×1,49 (144/97 t/s, τ 2,90) | ×1,08 (105/97 t/s, τ 2,02) | ×0,86 (84/97 t/s, τ 1,55) |

| Tarjeta | VRAM del drafter (MiB) | Ahorro frente a referencia | τ (12 materiales, greedy) |
|---|---:|---:|---:|
| Q2_KX (SWIM-VRAMfree-XS) | 154,1 | −60,2 % | 3,44 (−2,1 % frente a referencia) |
| Referencia IQ4_NL | 387,3 | — | 3,50 |
| Mismos tensores, tomas stock Qwen4 | — | — | 1,42 |

| Variante de índices de tomas (IQ4_NL, greedy, 4 materiales) | τ ml-code | τ ml-code-2 | τ prosa |
|---|---:|---:|---:|
| Stock `[20, 24, 28, 32, 36]` | 1,60 | 1,34 | 1,18 |
| Proporcional `[24, 29, 34, 38, 43]` | 3,56 | 2,58 | 1,56 |
| Exacto `[20, 32, 36, 40, 44]` | 4,69 | 3,24 | 1,81 |
| Exacto con primera toma en tercera copia | 4,64 | 3,26 | 1,81 |

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el objeto evaluado es un drafter, no un modelo de lenguaje completo.

## Requisitos de hardware

- VRAM del borrador: 154,1 MiB en el layout Q2_KX publicado; 387,3 MiB en la referencia IQ4_NL.
- Trunk: el modelo principal Agnes-3.1-Flash debe residir aparte; el borrador no es autónomo.
- GPU recomendadas: el autor mide en RTX 4070 Ti SUPER; el tamaño permite cualquier GPU de consumo con al menos ~154 MiB libres adicionales al trunk.
- Despliegue: llama.cpp (build b12973+ con `qwen4exp`, `--ple` y soporte de la toma `attn_mix`); también fork del repositorio de ggml-org. Otros motores como vLLM, TGI, Ollama o transformers no se contemplan en la información disponible.
- Latencia y throughput: el trunk rinde 98 t/s y cada ronda de verificación cuesta alrededor de 2,0 pasos del trunk, por lo que el borrador compensa cuando τ > 2,0.
- Ajustes recomendados por el autor: `-ngl 99`, `-fa on`, `-c 32768`, `-ub 256`, `--n-gpu-layers-draft 99`, `--spec-draft-n-max 5`, `--spec-draft-p-min 0`, `--temp 1.0`, `--min-p 0.1`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relevante | Licencia |
|---|---|---:|---|---|---|
| Q2_KX (este modelo) | Drafter DFlash2 | 395.158.784 | ~10k tokens f16 en objetivo | τ 3,44 (12 materiales), 154,1 MiB | Apache-2.0 |
| Referencia IQ4_NL Agent-Merge | Drafter DFlash2 | No disponible en la información | No disponible | τ 3,50, 387,3 MiB | Apache-2.0 |
| Drafter DFlash2 con tomas stock Qwen4 | Drafter DFlash2 | No disponible | No disponible | τ 1,42 | No disponible |

## Limitaciones y advertencias

- No es un modelo de propósito general: sin el trunk Agnes-3.1-Flash y llama.cpp con `--ple`, no produce salida útil.
- En prosa el borrador puede degradar el rendimiento (×0,85 en ml-prose-2, por debajo del umbral τ ≈ 2,0); conviene desactivarlo o no usarlo en cargas predominantemente conversacionales.
- El cambio de índices de tomas es imprescindible: con los índices stock de Qwen4 el τ cae de 4,69 a 1,60. Olvidar el remapeo invalida la aceleración.
- La ganancia depende del largo del contexto: el autor cifra el equilibrio en torno a 10.000 tokens f16 en este objetivo.
- Riesgo de alucinación y sesgos: al no publicarse datos de idiomas ni evaluación de sesgos, no pueden caracterizarse; el drafter no genera contenido propio, pero puede sesgar la distribución de tokens aceptados si su τ baja en dominios no evaluados.
- Aplicabilidad condicionada a la equivalencia Agnes = Qwen4-35B-A3B con capas repetidas; cambios en el trunk invalidarían el remapeo.
- Licencia Apache-2.0: permite uso comercial, pero el modelo objetivo tiene su propia licencia que debe verificarse por separado.
- Requisitos de versión: se necesita llama.cpp b12973+ con `qwen4exp` y soporte de `attn_mix`; versiones anteriores no son compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Agnes-3.1-Flash-SWIM-VRAMfree-XS-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Licencia: https://huggingface.co/ARRANCORE/DFlash2-Agnes-3.1-Flash-SWIM-VRAMfree-XS-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación GGUF: https://huggingface.co/docs/hub/gguf
- Código de build: https://github.com/vmfu/DFlash2-Agnes-3.1-Flash-SWIM-VRAMfree-XS-GGUF
- Descargas: https://huggingface.co/ARRANCORE/DFlash2-Agnes-3.1-Flash-SWIM-VRAMfree-XS-GGUF?tab=downloads
