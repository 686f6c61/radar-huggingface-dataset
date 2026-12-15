# JohnVaught/Synkling-2-Mini-Quant

## Resumen
Synkling-2-Mini-Quant es un checkpoint cuantizado de 9,45 GB del modelo thinkingmachines/Inkling-2-Mini, publicado por JohnVaught bajo licencia Apache-2.0. Se trata de una versión "pre-quant-sculpted" y sometida a un proceso de curación consciente de la cuantización (Quantization-Aware Healed) sobre 1,013 mil millones de tokens usando 2 GPU B200 y la herramienta sm100-trellis-heal. El resultado es un checkpoint Box-12 Trellis que conserva un rendimiento muy cercano al profesor BF16 de 19,04 GB con menos de la mitad del tamaño.

El paquete incluye además un archivo de signos KV cuantizados con TurboQuant (turboquant_kv_signs_20261201.safetensors), que reduce el KV cache K4V3 en un factor de 3,88x. El modelo base pertenece a la familia Inkling-2 Mini de Thinking Machines y está orientado a generación de texto y conversación en inglés, con capacidades de razonamiento matemático y código demostradas en los benchmarks publicados. Su relevancia actual radica en que demuestra que una cuantización agresiva (Trellis Box-12) combinada con curación post-entrenamiento puede igualar o superar a cuantizaciones estándar de mayor tamaño como NVFP4 (19,04 GB) o UD-Q3_K_XL (13,62 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; tags indican inkling2_loop) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha (se menciona uso con 16K y 32K en evaluaciones) |
| Tipos de cuantizacion | Box-12 Trellis (pesos); TurboQuant K4V3 para KV cache |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (9,45 GB, 9.448.809.472 bytes) |

## Arquitectura y entrenamiento
La ficha pública no describe la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini, más allá de las etiquetas que apuntan a un diseño tipo "inkling2_loop". Lo que sí se documenta es el proceso de cuantización y curación: el checkpoint fue sometido a un proceso Quantization-Aware Healed durante 1,013B tokens en 2x B200 usando sm100-trellis-heal, partiendo de una versión pre-quant-sculpted. Se trata de un checkpoint de post-entrenamiento RL (referenciado como Synkling-2-Mini) con una cabeza MTP (multi-token prediction) curada.

El paquete incorpora además un KV cache TurboQuant K4V3 con signos precalculados, que reduce el tamaño del KV cache en 3,88x respecto a BF16. Existe un dataset público de RLVR asociado (Synkling-2-Mini-Public-RLVR) y un "atlas" de 3.072 expertos, lo que sugiere una arquitectura MoE o una organización por expertos en el modelo base, aunque el número exacto de parámetros activos no está disponible en la información proporcionada.

## Capacidades
- Generación de texto y conversación multi-turno en inglés.
- Razonamiento matemático de competición: AIME 24+25 con 95,0% y AIME 2026 con 86,7%.
- Razonamiento de código: evaluación Piccosta opt_codebase con 10/10 en arqueología de código.
- Razonamiento bajo alineamiento y rechazo: BiasBench v2 con 15/15 controles de rechazo.
- Capacidad de razonamiento extendido (evaluado con "effort 0.6" en modo single-pass).
- Cabeza MTP (multi-token prediction) curada, orientada a decodificación especulativa.
- Soporte de KV cache cuantizado TurboQuant K4V3 para contextos largos con menor huella de memoria.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso
- Despliegue en GPU de consumo para razonamiento matemático: con 9,45 GB de pesos y KV TurboQuant de 3,88x de reducción, el modelo cabe en tarjetas como RX 9060 XT (usada en la evaluación Piccosta con 32K de contexto) y puede resolver problemas de nivel AIME en local.
- Asistente de código en estación de trabajo: la evaluación opt_codebase con 10/10 en arqueología y 8,18x de aceleración en reloj de pared indica que es adecuado para tareas de exploración y análisis de repositorios en local.
- Servicio de chat en inglés con presupuesto de VRAM reducido: al ocupar menos de la mitad que el profesor BF16 (19,04 GB), permite servir conversaciones en una sola GPU de 16-24 GB con vLLM o sglang-trellis.
- Evaluación de alineamiento y seguridad en pipelines de investigación: BiasBench v2 con 15/15 controles de rechazo lo hace útil para probar robustez ante prompts sesgados.
- Decodificación especulativa con MTP: la cabeza MTP curada permite acelerar la generación en runtimes que la soporten (sglang-trellis v2.01).
- Benchmarking de cuantización: sirve como referencia para comparar técnicas Trellis frente a GGUF Q3_K_XL o NVFP4 en condiciones controladas de KL divergence (0,243 vs 0,270 y 0,487).
- Inferencia con contexto largo (32K) en memoria limitada: el KV TurboQuant K4V3 reduce el coste de contexto largo, adecuado para análisis de documentos extensos en inglés.

## Benchmarks y rendimiento

| Benchmark | Synkling-2-Mini-Quant (9,45 GB) | NVFP4 (19,04 GB) | UD-Q3_K_XL (13,62 GB) | GSQ-RCO-Q2_K_XL (9,78 GB) |
|---|---|---|---|---|
| KL vs BF16 (16K replies) | 0,243 (BF16 KV) / 0,265 (TurboQuant KV) | no disponible | 0,270 | 0,487 |
| AIME 24+25 (k=3, 60) | 95,0% (171/180) | 95,0% (empate, p=1,0000) | no disponible | no disponible |
| AIME 2026 (30) | 86,7% (26/30) | 83,3% (25/30) | no disponible | no disponible |
| BiasBench v2 (k=3, 142) | 71,6% (101,7/142) | 68,3% | no disponible | no disponible |
| SynRL-Hard (k=3, 47) | 59,6% (28,0/47) | no disponible | no disponible | +10,0 pp por debajo |
| Piccosta opt_codebase (RX 9060 XT, 32K) | 8,18x speedup, 10/10 | no disponible | no disponible | no disponible |

## Requisitos de hardware
- VRAM para inferencia: aproximadamente 9,45 GB solo para pesos; el KV cache TurboQuant K4V3 añade una fracción pequeña (3,88x menor que BF16), por lo que en la práctica se puede ejecutar en GPU de 12-16 GB con contexto moderado.
- GPU recomendadas: el autor reporta entrenamiento/curación en 2x B200; para inferencia se ha probado en RX 9060 XT (16 GB) con 32K de contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o superiores (RTX 3060 12 GB, RTX 4070, RX 9060 XT) siempre que el runtime soporte el formato Trellis.
- Opciones de despliegue: sglang-trellis v2.01 (runtime oficial citado); no se mencionan vLLM, llama.cpp, Ollama ni TGI con soporte para Trellis Box-12.
- Latencia y throughput: no disponibles de forma absoluta; se reporta 8,18x de speedup en reloj de pared en la evaluación Piccosta frente a una línea base no especificada.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synkling-2-Mini-Quant | 9,45 GB | no disponible (evaluado a 16K/32K) | AIME 24+25 95,0%; KL 0,243 | Apache-2.0 | Hugging Face (0 descargas) |
| Inkling-2-Mini (BF16 profesor) | 19,04 GB | no disponible | Referencia de KL y AIME | Apache-2.0 (heredada) | Hugging Face (thinkingmachines) |
| UD-Q3_K_XL (Unsloth) | 13,62 GB | no disponible | KL 0,270 | no disponible | no disponible |
| GSQ-RCO-Q2_K_XL | 9,78 GB | no disponible | KL 0,487; SynRL-Hard -10 pp | no disponible | no disponible |
| NVFP4 | 19,04 GB | no disponible | AIME 24+25 95,0%; BiasBench 68,3% | no disponible | no disponible |

## Limitaciones y advertencias
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El modelo base es Inkling-2-Mini, con arquitectura y número de parámetros no documentados en la ficha, lo que dificulta estimar su comportamiento fuera de los benchmarks publicados.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks son de razonamiento y sesgo, no de fidelidad factual.
- La cuantización Trellis Box-12 requiere runtimes específicos (sglang-trellis v2.01); no es compatible con llama.cpp, Ollama ni vLLM estándar, lo que limita su portabilidad.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar condiciones del upstream.
- El proceso de curación se realizó sobre 1,013B tokens; no se detalla la composición del dataset de curación ni posibles sesgos introducidos.
- El KV cache TurboQuant K4V3 depende de un archivo de signos con fecha (20261201) que debe coincidir con la versión del runtime.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/JohnVaught/Synkling-2-Mini-Quant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint post-entrenamiento RL: https://huggingface.co/JohnVaught/Synkling-2-Mini
- Dataset RLVR público: https://huggingface.co/datasets/JohnVaught/Synkling-2-Mini-Public-RLVR
- Runtime sglang-trellis v2.01: https://github.com/Synoros-io/sglang-trellis/releases/tag/v2.01
- Herramienta sm100-trellis-heal: https://github.com/Synoros-io/sm100-trellis-heal
- Atlas de 3.072 expertos: https://synoros.io/models/
- Informe técnico: https://huggingface.co/spaces/JohnVaught/Synkling-2-Mini-Report
