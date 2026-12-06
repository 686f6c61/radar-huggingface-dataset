# abhinand/Qwen4-35B-A3B-RedShift-5bpw

## Resumen

Qwen4-35B-A3B-RedShift-5bpw es una cuantización de alta calidad del modelo Qwen4-35B-A3B, desarrollada por el usuario abhinand. Se trata de un checkpoint derivado que reempaqueta el modelo base en un formato híbrido de precisión mixta, diseñado específicamente para caber en GPUs de 32 GB de VRAM (como la Radeon AI PRO R9700 o la RTX 5090) manteniendo una fidelidad de logits superior a la del FP8 oficial de 37 GiB.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 34.860 millones de parámetros totales y una arquitectura que combina expertos enrutados con componentes densos. Incluye una torre de visión (pipeline image-text-to-text), una cabeza de decodificación especulativa MTP y una tabla PLE (Per-Layer Embeddings) que se descarga a RAM/ disco. La cuantización mantiene en BF16 intacto todo lo que no son expertos enrutados (texto denso, atención, expertos compartidos, lm_head y la torre de visión completa), aplicando EXL3 QTIP de 5-6 bits únicamente a los expertos enrutados.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un modelo MoE multimodal de ~35B en una sola GPU de 32 GB con pérdida de calidad medible y muy contenida frente a BF16, algo que ni el FP8 oficial (37 GiB) ni las cuantizaciones de 4 bits logran con la misma fidelidad. El checkpoint es de licencia Apache-2.0 y está pensado para despliegues en vLLM sobre hardware Blackwell (sm_120) y RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión y cabeza MTP especulativa |
| Parametros totales | 34.856.643.219 (~34,86 B) |
| Parametros activos | no disponible (modelo etiquetado como A3B, pero el número exacto de activos no se detalla en la información) |
| Longitud de contexto | 262K+ tokens (según la model card, con ~5,8 GiB libres en una tarjeta de 32 GB) |
| Tipos de cuantizacion | EXL3 QTIP `mul1` K=5 y K=6 para expertos enrutados; BF16 para denso/atención/visión/lm_head; FP8 oficial para MTP y PLE; media de 5,09 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con tensores `.trellis`, `.suh`, `.svh`, `.mul1`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 34,86 mil millones de parámetros totales, que integra una torre de visión para tareas image-text-to-text, expertos compartidos y una cabeza de decodificación especulativa MTP (Multi-Token Prediction). La model card no detalla el número de tokens de entrenamiento del modelo base ni la composición de su dataset, por lo que esos datos deben consultarse en la ficha original de Qwen.

La innovación técnica de este checkpoint reside en su esquema de cuantización híbrida. Todo el cómputo sensible a la fidelidad (texto denso, mecanismos de atención, expertos compartidos, `lm_head` y la torre de visión completa) se conserva en BF16, mientras que los expertos enrutados se cuantizan a 5-6 bits con EXL3 QTIP `mul1` usando trellis. La calibración se realizó en dos pasadas secuenciales por capas con LDLQ (primero `gate`/`up`, luego `down_proj` sobre las intermedias SwiGLU ya cuantizadas), sobre una mezcla equilibrada de 1,02 millones de tokens en cinco dominios (chat, código, matemáticas, prosa general y JSON de tool calling). Se aplicó contracción empírico-bayesiana del Hessiano para expertos fríos o raros (`sigma_reg = 0.025`) y se seleccionaron las capas con K=6 estrictamente a partir de la energía de salida de calibración, sin ajuste sobre el conjunto de test. Los expertos enrutados se almacenan apilados por capa (`[256, ...]`) para permitir despacho fused-MoE.

## Capacidades

- Generación de texto y razonamiento general, con resultados sólidos en matemáticas (MATH-500 80,0%, AIME greedy 80,0%).
- Generación de código: HumanEval 93,9% y MBPP 87,0% en el checkpoint cuantizado.
- Razonamiento multimodal: la torre de visión se mantiene en BF16, con DocVQA ANLS 97,50% y ChartQA 74,0%.
- Tool calling / function calling: BFCL v3 85,0%, con soporte para JSON estructurado.
- Decodificación especulativa mediante cabeza MTP con tasa de aceptación `k=1` del 92,8%.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible explícitamente en la información; la model card menciona evaluaciones de razonamiento pero no describe etiquetas think ni un modo thinking separado.

## Casos de uso

- Despliegue en una sola GPU de 32 GB: el checkpoint ocupa 26,03 GiB en GPU más 19,07 GiB de PLE descargados a RAM/disco, lo que permite servir un MoE multimodal de ~35B en una Radeon AI PRO R9700 o RTX 5090 sin recurrir a cuantizaciones de 4 bits que degradan tool calling y visión.
- Agentes con tool calling en producción: con BFCL v3 de 85,0% y soporte de JSON estructurado, es adecuado para pipelines de agentes que necesitan invocar APIs de forma fiable manteniendo el contexto de conversación en ventanas de hasta 262K tokens.
- Asistencia sobre documentos largos y multimodal: la combinación de contexto de 262K+ y torre de visión en BF16 (DocVQA 97,50%) lo hace apto para extracción de información de PDFs, facturas o informes escaneados con preguntas multi-turno.
- Generación de código en CI/CD: con HumanEval 93,9% y MBPP 87,0%, puede integrarse en pipelines de revisión automática, generación de tests o autocompletado en entornos con GPU de 32 GB.
- Razonamiento matemático y análisis cuantitativo: MATH-500 80,0% y AIME greedy 80,0% permiten usarlo en asistentes de resolución de problemas, verificación de cálculos y tutoría técnica.
- Análisis de gráficos y tablas: ChartQA 74,0% habilita la interpretación automática de dashboards, figuras de papers y reportes financieros en formato imagen.
- Inferencia de bajas latencia con MTP: la cabeza especulativa con 92,8% de aceptación en `k=1` reduce el coste de decodificación en despliegues vLLM sobre Blackwell o RDNA4.
- Laboratorios de investigación con presupuesto de VRAM limitado: permite reproducir evaluaciones de un MoE multimodal de ~35B en una única tarjeta consumer de gama alta, con divergencia KL de 0,0198 frente a BF16.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con BF16, EXL3 5.13bpw y FP8 oficial:

| Benchmark | BF16 (Ref) | RedShift-5bpw | EXL3 5.13bpw | Official FP8 |
|---|---:|---:|---:|---:|
| GPU VRAM | ~70 GiB | 26,0 GiB | 20,7 GiB | 37,0 GiB |
| MTP `k=1` aceptación | 93,5% | 92,8% | — | 92,8% |
| HumanEval / `+` | 92,7 / 87,2% | 93,9 / 85,4% | 95,7 / 89,0% | 92,7 / 88,4% |
| MBPP / `+` | 89,5 / 75,9% | 87,0 / 74,4% | 90,0 / 76,4% | 88,0 / 75,4% |
| MATH-500 | 77,0% | 80,0% | 76,5% | 79,5% |
| GPQA Diamond | 75,3% | 74,2% | 74,7% | 79,3% |
| AIME (greedy / 4-seed) | 76,7 / 75,8% | 80,0 / 72,9% | 78,3 / 77,9% | 78,3% / — |
| BFCL v3 (tool calling) | 84,5% | 85,0% | 81,5% | — |
| ChartQA (visión) | 72,0% | 74,0% | 71,0% | — |
| DocVQA ANLS (visión) | 97,50% | 97,50% | 95,89% | 97,21% |

Fidelidad de logits (divergencia KL frente a BF16, 16.378 tokens):

| Checkpoint | GPU Size | 32 GB? | Mean KLD (95% CI) | Top-1 |
|---|---:|:---:|---|---:|
| RedShift-5bpw | 26,0 GiB | Sí | 0,0198 (0,0174–0,0224) | 95,2% |
| EXL3 5.13bpw (turboderp) | 20,7 GiB | Sí | 0,0230 (0,0203–0,0261) | 94,7% |
| Unsloth UD-Q6_K_XL | ~33 GiB | No | 0,0237 (0,0207–0,0272) | 94,9% |
| Official FP8 (W8A8) | 37,0 GiB | No | 0,0264 (0,0231–0,0300) | 94,5% |
| Unsloth UD-Q4_K_XL | ~24 GiB | Sí | 0,0308 (0,0272–0,0349) | 93,9% |
| RadixArk NVFP4 | 23,8 GiB | Sí | 0,0387 (0,0347–0,0429) | 93,4% |

Los z-scores de block-bootstrap emparejados frente al checkpoint RedShift son -5,45 frente a EXL3 5.13bpw, -4,97 frente a Unsloth UD-Q6_K_XL y -7,73 frente a FP8 oficial (valores negativos indican que RedShift es estrictamente mejor).

## Requisitos de hardware

- VRAM estimada: 26,03 GiB en GPU para los pesos principales, más 19,07 GiB de la tabla PLE descargada a RAM o disco. En una tarjeta de 32 GB quedan ~5,8 GiB libres para contexto de 262K+.
- GPUs recomendadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y GPUs Blackwell con sm_120 (por ejemplo RTX 5090 de 32 GB). El FP8 oficial de 37 GiB no cabe en tarjetas de 32 GB.
- Cabe en GPU consumer de gama alta con 32 GB. No cabe en GPUs de 24 GB sin descargar más componentes.
- Opciones de despliegue: vLLM (soporte en curso; el checkpoint usa tensores EXL3 `mul1` apilados `[256, ...]` que no son cargables por el vLLM upstream ni por ExLlamaV3 estándar todavía). No se mencionan llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles de forma explícita; la tasa de aceptación MTP `k=1` del 92,8% sugiere aceleración de decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM GPU | KLD vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RedShift-5bpw (este) | ~34,86 B MoE | 262K+ | 26,0 GiB | 0,0198 | Apache-2.0 | Hugging Face |
| EXL3 5.13bpw (turboderp) | ~34,86 B MoE | no disponible | 20,7 GiB | 0,0230 | Apache-2.0 (derivada) | Hugging Face |
| Unsloth UD-Q6_K_XL | ~34,86 B MoE | no disponible | ~33 GiB | 0,0237 | Apache-2.0 (derivada) | Hugging Face |
| Official FP8 (W8A8) | ~34,86 B MoE | no disponible | 37,0 GiB | 0,0264 | Apache-2.0 | Hugging Face |
| RadixArk NVFP4 | ~34,86 B MoE | no disponible | 23,8 GiB | 0,0387 | Apache-2.0 (derivada) | Hugging Face |

## Limitaciones y advertencias

- Soporte de runtime incompleto: el checkpoint no es cargable por vLLM upstream ni por ExLlamaV3 estándar; requiere runtimes con soporte para tensores EXL3 `mul1` apilados y fused-MoE.
- La tabla PLE (19,07 GiB) debe residir en RAM o disco, lo que añade requisitos de memoria del sistema y puede afectar a la latencia si el ancho de banda RAM-GPU es limitado.
- Dependencia de hardware específico: el checkpoint está orientado a Blackwell (sm_120) y RDNA4 (gfx1201); en otras arquitecturas el soporte puede no estar disponible.
- Riesgo de alucinación inherente al modelo base; la cuantización no lo corrige y el autor no publica evaluaciones específicas de factualidad.
- Idiomas soportados no documentados en esta ficha; debe consultarse la model card del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero al ser una cuantización derivada conviene verificar los términos del modelo base y de las herramientas de cuantización empleadas (EXL3, QTIP).
- El autor advierte de que es un lanzamiento independiente y que podrían existir casos límite no detectados en pesos, evaluaciones o layout; recomienda abrir issues ante cualquier anomalía.
- Las cifras de benchmarks de conjuntos pequeños de razonamiento tienen varianza de semilla de ±3-5%, según la propia model card.
- No se han publicado datos de latencia ni throughput en tokens por segundo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de evaluación completo: `EVAL_REPORT.md` (incluido en el repositorio del modelo)
- Manifiesto de cuantización: `redshift_quant_manifest.json` (incluido en el repositorio del modelo)
- Gráfico comparativo VRAM vs KL: `assets/qwen4-redshift-5bpw-pareto-dark.png` (incluido en el repositorio del modelo)
- Gráfico de KL por dominio: `assets/qwen4-redshift-5bpw-domains-dark.png` (incluido en el repositorio del modelo)
