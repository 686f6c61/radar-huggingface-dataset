# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF es una cuantizacion en formato GGUF de un modelo derivado del Qwen4-35B-A3B de Alibaba, especializado en programacion y tareas STEM, al que el usuario master-is-six ha aplicado tecnicas de abliteration (supresion de rechazos) y post-entrenamiento para eliminar las negativas del modelo. El modelo base es un Mixture-of-Experts (MoE) multimodal con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite una inferencia mucho mas economica que un denso equivalente.

Este repositorio concreto contiene 12 archivos GGUF cuantizados con importance matrix, desde UD-IQ2_M (23,22 GiB) hasta Q8_0 en varias particiones, junto con un proyector de vision mmproj-F16 de 0,84 GiB. La relevancia actual radica en que permite ejecutar un modelo MoE de 35B con vision en GPUs de consumo de 12 a 24 GB mediante la tecnica de offload de la tabla PLE a RAM del host, algo impensable en un modelo denso de ese tamano.

La licencia es Apache-2.0, lo que facilita su uso comercial, aunque la naturaleza "uncensored" y "abliterated" implica riesgos de contenido que deben gestionarse en produccion. Los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con proyector de vision |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun el autor |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama.cpp) |
| Tipos de cuantizacion | UD-IQ2_M, UD-IQ3_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con mmproj-F16 separado para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un denso del mismo tamano. Incorpora un proyector de vision nativo (mmproj-F16, 0,84 GiB) que habilita el pipeline image-text-to-text, y utiliza una tabla de Per-Layer Token Embedding (PLE) que puede descargarse a RAM del host mediante el flag `-ot per_layer_token_embd=CPU` en llama.cpp.

Sobre el modelo base, el autor ha aplicado abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) y post-entrenamiento orientado a codigo y agentes, con soporte de modo dual (thinking on/off). Las cuantizaciones se generaron con importance matrix para preservar la calidad en bitrates bajos. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think) y modo directo sin razonamiento.
- Generacion de codigo, incluyendo FIM (fill-in-the-middle) y tareas de reparacion.
- Razonamiento matematico y STEM (GSM8K, MATH-500, AIME).
- Vision: entrada image-text-to-text para capturas de UI, diagramas y codigo en imagenes.
- Soporte de tool calling y function calling via plantilla Jinja (`--jinja`).
- Orientado a agentes de codigo (tags cline, roo-code, claude-code).
- Supresion de rechazos ("zero-refusal", "dual-mode-uncensored") en ambos modos.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede integrarse como backend de extensiones tipo Cline o Roo Code, usando el modo directo (thinking off) con temperatura 0,2-0,4 para autocompletado y FIM de baja latencia.
- Generacion de codigo en pipelines CI/CD: con tool calling y plantilla Jinja, puede invocarse desde llama-server para tareas de refactorizacion o generacion de tests automatizados.
- Analisis de capturas de UI y diagramas: gracias al proyector de vision, puede interpretar screenshots y generar codigo de interfaz a partir de imagenes.
- Agente multi-paso para tareas de arquitectura: en modo thinking (temperatura 0,6-0,7) aborda problemas de diseno y matematicas complejas con razonamiento extendido.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones UD-IQ3_XXS y UD-IQ2_M permiten ejecutar el modelo en GPUs de 12-16 GB con offload de PLE a RAM.
- Procesamiento de documentacion tecnica bilingue (en/zh): util para equipos que trabajan con documentacion en ingles y chino.
- Escenarios que requieren baja tasa de rechazo: el modelo responde a peticiones que modelos alineados rechazarian, util en entornos de investigacion controlados.

## Benchmarks y rendimiento

Datos declarados por el autor (heredados del modelo padre en Q8_0/BF16):

| Benchmark | Resultado |
|---|---|
| ARC-C | 95,14% |
| GSM8K | 95,75% |
| HumanEval | 92,68% |
| HumanEval+ | 85,37% |
| IFEval | 81,15% |
| Media macro (4 benchmarks) | 89,35% |
| EQ-Bench v2.4 (Q5_K_M) | 82,22 |
| EvalPlus greedy HE / HE+ | 91,5% / 86,6% |
| MBPP / MBPP+ | 84,9% / 73,0% |
| GPQA Diamond (198) | 79,29% |
| AIME 2024 / 2025 | 86,67% / 76,67% |
| MATH-500 | 76,6% |
| JBB-100 (directo y thinking) | 99,0% |
| State-Ledger 16K | 90,0% |
| Anti-Slop | 0,048 / 1k |
| UD-IQ3_XXS ARC-Challenge | 95,73% |
| UD-IQ2_M ARC-Challenge | 94,88% |

## Requisitos de hardware

- VRAM estimada: desde ~12,49 GiB (UD-IQ2_M) y ~14,23 GiB (UD-IQ3_XXS) con offload de PLE a RAM, hasta 33,59 GiB (Q4_K_M) y 38,19 GiB (Q5_K_M) sin offload.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; RTX 4080/4070 Ti Super (16 GB) para UD-IQ3_XXS e IQ3_S; GPUs de 12 GB para UD-IQ2_M; A100/H100 para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, con las cuantizaciones de 2 y 3 bits y offload de PLE.
- Despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, con soporte de `-fa on` y `--jinja`.
- RAM del host recomendada: 32 GB para cuantizaciones bajas, 64 GB para Q5_K_M y superiores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vision | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B abliterated) | 35B totales / 3B activos | 32K | Apache-2.0 | Si | Sin rechazos, GGUF |
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache-2.0 | Si | Alineado, con rechazos |
| Modelos densos de ~7B | 7B | variable | variable | no disponible | Menor capacidad STEM |
| MoE de ~30B activos alternativos | variable | variable | variable | no disponible | Mayor coste de inferencia |

No se dispone de datos comparativos detallados de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos, lo que puede producir contenido inapropiado, sesgado o danino; requiere filtros externos en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el modo thinking.
- Idiomas limitados a ingles y chino; el castellano no esta oficialmente soportado.
- Contexto efectivo de 32K tokens segun la configuracion recomendada, inferior a otros modelos de la categoria.
- Las cuantizaciones de 2-3 bits degradan la calidad respecto a Q4_K_M o superiores.
- El offload de PLE a RAM introduce latencia adicional y requiere RAM suficiente en el host.
- Aunque la licencia es Apache-2.0, el uso comercial de contenido generado sin moderacion conlleva riesgos legales y reputacionales.
- Los benchmarks son declarados por el autor y no verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Modelo padre (no cuantizado): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: README.zh-CN.md (en el repositorio)
