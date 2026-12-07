# glossia/Rambley-V2.2-64M

## Resumen

Rambley-V2.2-64M es un modelo de lenguaje de pequeno tamano (63.874.704 parametros) desarrollado por el usuario glossia, publicado bajo licencia CC-BY-SA-4.0. Se trata de un modelo base preentrenado desde cero sobre aproximadamente 12.900 millones de tokens procedentes de DCLM-Edu, UltraData-Math y otros conjuntos diversos, y posteriormente afinado sobre unos 4.000 millones de tokens adicionales de una mezcla filtrada de datos reales y sinteticos orientada a mejorar el rendimiento en benchmarks sin degradar por completo las capacidades generales de modelado del lenguaje. Esta segunda version (V2.2) parte del checkpoint de preentrenamiento glossia/Rambley-V2.2-64M-Pretrain.

El interes tecnico del modelo no reside en su capacidad bruta, limitada por su escala, sino en la densidad de decisiones arquitectonicas poco habituales en modelos de 64M: atencion con compuertas por cabeza, attention sinks aprendidos, patron hibrido SWA/SWA/GQA, embeddings posicionales HoPE, preentrenamiento a nivel de parche durante el 60% del presupuesto de tokens y un esquema de optimizacion dual con Muon y AdamW. Es un banco de pruebas para tecnicas modernas de entrenamiento aplicadas a un regimen de computo muy restrictivo.

La longitud de contexto nativa es de 2.048 tokens, con una ventana deslizante de 128 tokens en las capas SWA. No se declaran idiomas soportados en la model card. El modelo se distribuye en formato safetensors con codigo personalizado (custom_code), lo que implica que requiere cargar la implementacion especifica del autor en lugar de una arquitectura estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida SWA:SWA:GQA, compuertas por cabeza y attention sinks aprendidos |
| Parametros totales | 63.874.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens nativos; ventana deslizante de 128 tokens en capas SWA |
| Tipos de cuantizacion | No disponible (entrenado nativamente en FP8; pesos publicados en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 64M de parametros con varias modificaciones sobre el diseno convencional. Los MLP SwiGLU tienen una dimension intermedia de 2,5x, mas ancha de lo habitual para compensar la reduccion de parametros derivada de otras decisiones. La atencion usa compuertas por cabeza (headwise gated attention) en lugar de por elemento, una eleccion explicita del autor para ahorrar parametros en las familias pequenas. Cada cabeza de atencion incorpora attention sinks aprendidos. El patron de atencion es SWA:SWA:GQA, con la ultima capa forzada a GQA, y una ventana deslizante de 128 tokens en las capas SWA. Los embeddings posicionales son HoPE, aplicados tanto en capas SWA como GQA.

El preentrenamiento cubre aproximadamente 12.900 millones de tokens, de los cuales el 60% se proceso con preentrenamiento a nivel de parche. Los datos provienen de DCLM-Edu, UltraData-Math, PICL-Text, TxT360-v2, LibreTexts filtrado, MGA-FineWeb-Edu y ClimbMix (solo los clusters 2, 6, 12 y 15, excluyendo matematicas y buena parte de STEM). El modelo se entreno nativamente en FP8. La optimizacion combina Muon con LR 0,02 para matrices, con restricciones de norma de pesos Hyperball, y AdamW con LR 0,002 para embeddings, vectores y normas, sin weight decay ni Hyperball, bajo el scheduler AIR. La segunda fase de entrenamiento anade unos 4.000 millones de tokens de una mezcla filtrada de datos reales y sinteticos.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo.
- Razonamiento de sentido comun y respuesta a preguntas de opcion multiple a nivel elemental (resultados en ARC y HellaSwag por debajo del azar en varias metricas).
- Capacidad aritmetica muy limitada: 33,10% en arithmark-3 (33,20% normalizado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- No se documenta modo thinking, vision ni audio.
- Modelo base: no esta afinado para instrucciones ni para dialogo.

## Casos de uso

- Investigacion sobre tecnicas de entrenamiento a escala reducida: el modelo sirve como referencia reproducible para estudiar el efecto de attention sinks, HoPE, compuertas por cabeza y preentrenamiento por parches en un regimen de 64M de parametros.
- Experimentos de ablacion arquitectonica: su configuracion hibrida SWA/GQA permite comparar patrones de atencion y ventanas deslizantes frente a baselines densos del mismo tamano.
- Prototipado de pipelines de evaluacion: con 0,1 GB de repo y ~931 ejemplos/s en arithmark-3, es adecuado para iterar rapidamente sobre harness de benchmarks sin coste de GPU significativo.
- Generacion de texto en entornos con recursos minimos: cabe en CPU y en GPUs de gama baja, por lo que puede usarse en demos educativas o en pruebas de integracion de infraestructura de inferencia.
- Estudio de mezclas de datos: la model card documenta la composicion exacta del dataset y las exclusiones de ClimbMix, lo que facilita replicar o contrastar experimentos de curacion de datos.
- Base para afinado posterior en tareas acotadas: al ser un modelo base pequeno, puede servir de punto de partida para fine-tuning en dominios especificos donde el contexto de 2.048 tokens sea suficiente.
- Benchmarking de cuantizacion: su tamano permite medir el impacto de FP8, INT8 e INT4 en calidad y latencia sin necesidad de hardware de datacenter.

## Benchmarks y rendimiento

Resultados publicados en la model card (zero-shot, filtro none):

| Tarea | Metrica | Valor | Stderr |
|---|---|---|---|
| arc_challenge | acc | 0,1980 | ± 0,0116 |
| arc_challenge | acc_norm | 0,2474 | ± 0,0126 |
| arc_easy | acc | 0,4903 | ± 0,0103 |
| arc_easy | acc_norm | 0,4390 | ± 0,0102 |
| hellaswag | acc | 0,2883 | ± 0,0045 |
| hellaswag | acc_norm | 0,3061 | ± 0,0046 |
| piqa | acc | 0,6289 | ± 0,0113 |
| piqa | acc_norm | 0,6208 | ± 0,0113 |
| arithmark-3 | raw | 33,10% | no disponible |
| arithmark-3 | normalized | 33,20% | no disponible |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,13 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica menos de 1 GB.
- VRAM estimada en FP8: aproximadamente 0,07 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: no se requiere hardware de datacenter; cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: al usar custom_code, requiere cargar la implementacion del autor con transformers y trust_remote_code. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput observado en la propia model card: 931,5 ejemplos/s en arithmark-3 (tokenize 0,24 s, evaluate 1,07 s) sobre el hardware del autor, no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rambley-V2.2-64M | 63,9M | 2.048 | CC-BY-SA-4.0 | Arquitectura hibrida SWA/GQA con attention sinks; sin benchmarks estandar publicados |
| SmolLM2-135M | 135M | 8.192 | Apache-2.0 | Mayor escala y contexto; benchmarks publicados |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | Muy superior en parametros y contexto; multilingue |
| Pythia-70M | 70M | 2.048 | Apache-2.0 | Referencia clasica de 64-70M; sin tecnicas modernas de atencion |

La comparacion directa con estos modelos no es posible en terminos de rendimiento porque Rambley no publica MMLU, HumanEval ni GSM8K, y sus resultados en ARC y HellaSwag estan por debajo de los de modelos de su categoria. La comparativa debe interpretarse en terminos de diseno arquitectonico, no de calidad absoluta.

## Limitaciones y advertencias

- Rendimiento bajo en tareas estandar: 19,8% en ARC-Challenge y 28,8% en HellaSwag (acc), por debajo o cerca del azar en varias metricas.
- Capacidad aritmetica muy limitada (33,1% en arithmark-3).
- No es un modelo de instrucciones: no esta afinado para seguir ordenes ni para dialogo.
- Contexto nativo corto (2.048 tokens) con ventana deslizante de 128 tokens, lo que limita el razonamiento sobre documentos largos.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- Riesgo elevado de alucinacion y de generacion incoherente por la escala del modelo.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir; revisar implicaciones para productos propietarios.
- Requiere trust_remote_code por el uso de custom_code, lo que implica ejecutar codigo del autor.
- Entrenado nativamente en FP8: no se documenta el impacto de la cuantizacion posterior en la calidad.
- Dataset de entrenamiento con exclusion de matematicas y parte de STEM en ClimbMix, lo que puede sesgar el rendimiento en dominios cientificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glossia/Rambley-V2.2-64M
- Checkpoint de preentrenamiento: https://huggingface.co/glossia/Rambley-V2.2-64M-Pretrain
- Codigo de preentrenamiento: https://code.allura.moe/fizz/lobotomy
- Discord del autor: https://discord.gg/6acXmq3yx2
- Paper headwise gated attention (Qiu et al., 2025): https://arxiv.org/abs/2505.06708v1
- Paper attention sinks (OpenAI, 2026): https://arxiv.org/abs/2508.10925
- Paper attention sinks (LLM-Core Xiaomi, 2026): https://arxiv.org/abs/2601.02780
- Paper ventana deslizante (Qiao et al., 2026): https://arxiv.org/abs/2606.15378
- Paper HoPE (Chen et al., 2024): http://arxiv.org/abs/2410.21216v2
- Paper preentrenamiento por parches (Shao et al., 2025): https://arxiv.org/abs/2407.12665v3
- Paper preentrenamiento por parches (Peng et al., 2026): https://arxiv.org/abs/2605.06546
- Paper Muon con Hyperball (Wen et al., 2026): https://arxiv.org/abs/2606.16899v1
- Paper scheduler AIR (Yu et al., 2026): https://arxiv.org/abs/2610.40362
