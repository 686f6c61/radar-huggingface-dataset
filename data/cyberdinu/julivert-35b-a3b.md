# Cyberdinu/julivert-35b-a3b

## Resumen

Julivert 35B-A3B es un ajuste fino (SFT) del modelo Qwen/Qwen4-35B-A3B, desarrollado por Cyberdinu, especializado en lengua catalana. El modelo parte de una arquitectura MoE (Mixture of Experts) con unos 35.000 millones de parámetros totales y aproximadamente 3,8 mil millones de parámetros activos por token, además de unos 20,5 mil millones de parámetros PLE (engram), y se distribuye con licencia Apache 2.0.

El objetivo del proyecto es cubrir el catalán estándar normativo (IEC/AVL) y sus variantes dialectales (valenciano, balear, nord-occidental, septentrional, alguerés y lectura de catalán antiguo bajo petición), manteniendo capacidades multilingües en catalán, inglés y español. El ajuste se realizó con un conjunto de 35.676 ejemplos descontaminados (11,19 millones de tokens assistant-only) mediante LoRA de rango 32 sobre el modelo base.

Su relevancia radica en que mejora al modelo base en la evaluación CLAM oficial (64,71 frente a 60,58) y en tareas específicas de catalán como gramática (CatCoLA), generación con instrucciones (IFEval-ca) y control de deriva lingüística (Mantinc), aunque con ligeras pérdidas en traducción automática medida con COMET.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Qwen4-35B-A3B: atención lineal, HyperConnection, MTP, PLE/Engram) |
| Parametros totales | ~35B MoE + ~20,5B PLE (según model card) |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | 131.072 tokens (configuración recomendada en vLLM) |
| Tipos de cuantizacion | BF16 (pesos fusionados), LoRA r=32, FP8 on-the-fly en vLLM; GGUF no publicado en v1; PTQ estático MXFP8 verificado en CPU pero aplazado |
| Idiomas soportados | Catalán (estándar IEC/AVL y variantes dialectales), inglés, español |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen4-35B-A3B, descrita en la model card como híbrida: combina atención lineal, mecanismo HyperConnection, Multi-Token Prediction (MTP) y una capa de parámetros PLE/Engram con aproximadamente 20,5 mil millones de parámetros adicionales. Es un modelo MoE con unos 35.000 millones de parámetros totales y unos 3,8 mil millones activos por token.

El ajuste se realizó mediante SFT con LoRA (r=32, alpha=64) sobre las proyecciones q/k/v/o/gate/up/down_proj, durante 659 pasos, con learning rate 5e-6, pérdida assistant-only y pérdida final de 1,0563. El conjunto de entrenamiento `sft_v3` contiene 35.676 ejemplos limpios (10.544 secuencias empaquetadas, 11,19 millones de tokens assistant-only), filtrados a partir de 2.471.594 registros brutos tras eliminar 1.512 ejemplos contaminados contra un índice de 23 splits y 3,52 millones de 13-gramas. Los corpus extractivos asociados son `Cyberdinu/julivert-curated-ca` (37.631 archivos, CC BY-SA 4.0) y `Cyberdinu/julivert-eval-ca` (155 casos, CC BY 4.0). Se excluyeron estrictamente los datos sintéticos sin licencia redistribuible.

## Capacidades

- Generación de texto en catalán normativo (IEC/AVL) por defecto, con adaptación bajo petición a valenciano, balear, nord-occidental, septentrional, alguerés y lectura de catalán antiguo.
- Capacidades multilingües en catalán, inglés y español.
- Razonamiento y generación con instrucciones (evaluado con IFEval-ca: 72,0 strict).
- Control de deriva lingüística: la métrica Mantinc alcanza 87,0 en modo general y 100,0% en modo monolingüe.
- Generación de JSON válido (100,0% en eval250) y estructura sintáctica correcta (98,8% de núcleo verbal).
- Modo de razonamiento configurable: la model card recomienda `enable_thinking: false` para respuestas directas en tareas generales y benchmarks.
- Compatibilidad con vLLM, incluyendo LoRA dinámico y decodificación especulativa MTP.
- Capacidad de imagen-texto a texto declarada en los tags del repositorio (pipeline `image-text-to-text` en tags, aunque el pipeline principal es `text-generation`).

## Casos de uso

- Atención al cliente en catalán: el modelo mantiene registro normativo y controla la deriva lingüística (87,0 en Mantinc), lo que permite conversaciones multi-turno con contexto de hasta 131.072 tokens sin cambiar de idioma.
- Generación de contenido editorial en catalán estándar: adecuado para redacción de artículos, resúmenes (CaSum ROUGE-L 45,5) y respuestas a preguntas (CLUB QA F1 77,6) con calidad normativa.
- Adaptación dialectal: mediante system prompt se puede solicitar salida en valenciano, balear, alguerés u otras variantes, útil para medios regionales o administraciones locales.
- Procesamiento de catalán antiguo: la suite propia reporta 10/10 en la categoría `catala_antic`, lo que lo hace apto para digitalización y análisis de textos históricos.
- Generación estructurada de datos: con 100,0% de JSON válido en eval250, es adecuado para extracción de información y pipelines que requieran salida estructurada.
- Evaluación y benchmarking lingüístico: el modelo sirve como referencia para investigaciones sobre calidad del catalán en LLM, con conjuntos de evaluación públicos asociados (julivert-eval-ca).
- Despliegue en producción con vLLM: soporta FP8 on-the-fly, LoRA y decodificación especulativa MTP, lo que permite servir el modelo con menor huella de memoria y mayor throughput.

## Benchmarks y rendimiento

| Benchmark | Métrica | Base (Qwen4-35B-A3B) | Julivert 35B-A3B (v3-ck659) |
|---|---|---|---|
| CLAM oficial (media global, 7 bloques) | Media | 60,58 | 64,71 (+4,13) |
| CatCoLA (CLAM instruct) | MCC / Acc | 37,5 / 70,0% | 52,5 / 85,0% |
| STS-ca | Pearson | 76,9 | 78,3 |
| CLUB QA | F1 | 75,0 | 77,6 |
| CaSum | ROUGE-L | 43,0 | 45,5 |
| IFEval-ca | Strict | 68,3 | 72,0 |
| Mantinc | Drift pass | 83,7 | 87,0 (monolingüe 100,0%) |
| FLORES-200 en→ca (COMET) | COMET | 0,8846 | 0,8816 |
| FLORES-200 ca→en (COMET) | COMET | 0,8969 | 0,8962 |
| FLORES-200 es→ca (COMET) | COMET | 0,8639 | 0,8522 |
| FLORES-200 ca→es (COMET) | COMET | 0,8685 | 0,8625 |
| CatalanBench copa_ca (0-shot) | Accuracy | — | 77,40% |
| CatalanBench arc_ca_easy (0-shot) | Accuracy | — | 74,96% |
| CatalanBench xstorycloze_ca (0-shot) | Accuracy | — | 71,08% |
| eval250 (@xaviviro, n=250) | Exacto / F1 funciones / Sujeto | — | 90,0% / 94,5% / 99,6% |
| banc-oralitat (n=102) | Dentro de banda (100-180 palabras) | — | 75/102 (73,53%) |
| Suite propia determinista (n=155) | Total aprobado | — | 122/155 (78,71%) |

La model card indica que el modelo supera a `gpt-5.4-mini` (63,4) y `qwen3.8-27b` (62,9) en la media global de CLAM oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 113,7 GB, lo que sugiere pesos en BF16 de aproximadamente 70-80 GB más adaptadores y overhead.
- GPU recomendadas: no especificadas en la información disponible; por tamaño de pesos en BF16 se requiere hardware de clase A100/H100 de 80 GB o superior para carga completa.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio y los parámetros totales indican que no cabe en GPUs de consumo de 24 GB en BF16 sin cuantización adicional.
- Opciones de despliegue: vLLM con FP8 on-the-fly, `--enable-lora`, `--max-model-len 131072`, `--gpu-memory-utilization 0.70`, `--engram-config '{"disk_offload": true}'` y decodificación especulativa MTP. GGUF no está publicado en v1 porque la rama actual de llama.cpp no soporta completamente la arquitectura híbrida de Qwen4-35B-A3B.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CLAM (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julivert 35B-A3B (v3-ck659) | ~35B MoE + 20,5B PLE (~3,8B activos) | 131.072 | 64,71 | Apache 2.0 | Hugging Face (Cyberdinu/julivert-35b-a3b) |
| Qwen/Qwen4-35B-A3B (base) | ~35B MoE + 20,5B PLE (~3,8B activos) | no disponible | 60,58 | Apache 2.0 | Hugging Face (Qwen) |
| gpt-5.4-mini | no disponible | no disponible | 63,4 | propietaria | API |
| qwen3.8-27b | 27B (según nombre) | no disponible | 62,9 | no disponible | no disponible |

Los datos de comparación proceden de la propia model card; no se dispone de información adicional sobre los modelos alternativos en la búsqueda realizada.

## Limitaciones y advertencias

- Identidad dependiente del system prompt: sin system prompt, el modelo devuelve la identidad del modelo base (0/8 en sondas de identidad como Julivert; 7/8 con marca del modelo base, incluyendo respuesta en francés a "¿Quién eres?"). Con el system prompt recomendado se identifica como Julivert en 8/8 sondas.
- Ligeras pérdidas en traducción automática: FLORES-200 COMET baja respecto al base en en→ca (0,8816 frente a 0,8846), es→ca (0,8522 frente a 0,8639) y ca→es (0,8625 frente a 0,8685).
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación en la información disponible.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial; los datasets asociados tienen licencias CC BY-SA 4.0 (julivert-curated-ca) y CC BY 4.0 (julivert-eval-ca), con atribución y compartir igual en el caso del primero.
- GGUF no disponible en v1: no se puede desplegar en llama.cpp/Ollama con el soporte actual de la arquitectura híbrida.
- PTQ estático aplazado: MXFP8 verificado en CPU pero sin validación completa en hardware nativo; FP8_DYNAMIC restringido por la implementación MegaMoE de vLLM.
- La model card recomienda `enable_thinking: false` para tareas generales y benchmarks; el comportamiento con thinking activado no está documentado en la información disponible.
- El recuento de parámetros no está verificado por la plataforma; el tamaño del repo (113,7 GB) no debe usarse para inferir VRAM directamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Cyberdinu/julivert-35b-a3b
- Dataset de entrenamiento: https://huggingface.co/datasets/Cyberdinu/julivert-curated-ca
- Dataset de evaluación: https://huggingface.co/datasets/Cyberdinu/julivert-eval-ca
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Evaluación CLAM oficial: Softcatala/ai-eval-catalan (referenciada en la model card)
- CatalanBench: referenciado en la model card (lm-eval)
- eval250: referencia @xaviviro (según model card)
