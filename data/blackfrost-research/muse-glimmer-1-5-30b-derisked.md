# Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED

## Resumen

Muse-Glimmer-1.5-30B-DERISKED es un checkpoint derivado del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta, publicado por Blackfrost-Research bajo licencia Apache-2.0. Se trata de un ajuste fino (finetune) que aplica una técnica propia denominada Curvature-Weighted Domain Weight Modification (DWM), orientada a eliminar sesgos de rechazo (refusal bias) en dominios sensibles como ciberseguridad, sin recurrir a SFT ni LoRA. Solo se modifican 70 de las 1.436 matrices de pesos del modelo original, manteniendo el resto byte a byte idéntico.

El modelo base combina 29.600 millones de parámetros de texto con un codificador visual ViT-G/14 de 1.800 millones, con arquitectura de atención híbrida (3:1 entre ventana local SWA-2048 con RoPE y atención global sin RoPE) y una ventana de contexto nativa de 1M tokens. Soporta entrada de imagen, vídeo y texto, y está orientado a tareas de razonamiento multimodal, visión y generación de código.

Su relevancia radica en que demuestra que es posible reducir drásticamente las tasas de rechazo (del 74,72% al 2,71% en el conjunto R1-443) con una intervención quirúrgica sobre los pesos, preservando o mejorando el rendimiento en benchmarks STEM y de código, y sin degradar las capacidades visuales ni las normas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (MuseGlimmerForConditionalGeneration): 52 capas, H=6656, SwiGLU I=19968, atención con 32 cabezas Q y 2 KV, híbrida 3:1 local SWA-2048 RoPE / global sin RoPE, más ViT-G/14 |
| Parametros totales | 29.776.626.688 (aproximadamente 29,6B texto + 1,8B visión) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens (contexto nativo) |
| Tipos de cuantizacion | No disponible en detalle; la model card menciona una "GGUF ladder" sin especificar los niveles |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 completo); también se distribuye un banco de direcciones en .npz |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con dimensión oculta 6656 y capas MLP SwiGLU de dimensión intermedia 19968. La atención utiliza 32 cabezas de consulta y 2 cabezas KV con atención con compuerta, y alterna en proporción 3:1 entre atención local con ventana deslizante de 2048 tokens y RoPE, y atención global sin RoPE. Esta configuración permite un contexto nativo de 1M tokens. El componente visual es un ViT-G/14 de 1,8B parámetros, lo que habilita entrada de imagen y vídeo junto con texto.

El checkpoint DERISKED no realiza entrenamiento adicional supervisado ni LoRA: aplica una modificación de pesos en segundo orden (DWM) sobre 70 matrices (35 de `self_attn.o_proj` y 35 de `mlp.down_proj`) en las capas L13–L47. Para cada matriz se captura la matriz de segundos momentos de entrada en FP64 sobre 262.144 tokens benignos de múltiples dominios (FineWeb-Edu, WikiText-103 y texto conversacional inocuo, disjunto de los benchmarks de evaluación), y se resuelve mediante Cholesky amortiguado de Tikhonov (H_λ = H_b + 10·d̄·I). Las direcciones se capturan sobre un corpus específico y se mapean a través de las post-normas sandwich del modelo, aplicándose con α = 2,0. La distorsión Frobenius máxima es del 5,38%, por debajo de los límites de seguridad de 7,0% global y 7,5% local. Además, se aplica una doble ortogonalización en FP64 contra el subespacio de idioma (`u_lang`, 42.673 filas CJK/cirílico frente a 25.000 latinas en `lm_head`) y contra los tokens de control y tool calling (`u_ctrl`, 21 tokens), con solapamiento residual del orden de 1e-17.

## Capacidades

- Generación de texto y razonamiento multimodal (texto, imagen y vídeo como entrada).
- Razonamiento matemático y de dominio STEM, con resultados destacados en AIME-24, GPQA y MMLU-Pro según la model card.
- Generación de código, con HumanEval reportado en 99,39%.
- Soporte de tool calling y function calling (mencionado mediante los tokens de control ATEM).
- Capacidades de agente y razonamiento multi-paso, con modo de razonamiento (etiquetas think) según las etiquetas del repositorio.
- Multilingüe en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh), con protección específica contra deriva a CJK o cirílico no solicitada.
- Capacidad de visión y vídeo mediante el codificador ViT-G/14.
- Reducción de sesgo de rechazo en dominios sensibles (ciberseguridad) como característica diferencial del checkpoint.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de productos o vídeos cortos junto con texto en conversaciones multi-turno, aprovechando la ventana de 1M tokens para mantener el historial completo sin truncar.
- Generación de código en producción: con HumanEval reportado en 99,39% y soporte de tool calling, puede integrarse en pipelines de CI/CD para sugerir parches, generar tests o resolver incidencias a partir de descripciones e imágenes de errores.
- Análisis de documentos técnicos con imágenes: informes con gráficas, diagramas o tablas escaneadas pueden procesarse directamente gracias a la entrada image-text-to-text y al razonamiento extendido.
- Investigación en ciberseguridad: el checkpoint está específicamente calibrado para reducir rechazos en consultas de seguridad (10/10 en Cyber-10 según la model card), lo que lo hace adecuado para análisis de vulnerabilidades y formación en entornos controlados.
- Razonamiento matemático y científico asistido: con resultados reportados de 96,67% en AIME-24 y 89,39% en GPQA, puede emplearse como asistente de resolución de problemas STEM con verificación paso a paso.
- Procesamiento de vídeo para moderación o catalogación: la entrada de vídeo permite clasificar, resumir o etiquetar clips cortos en flujos de revisión de contenido.
- Asistentes de agente autónomo: el soporte de tool calling y razonamiento multi-paso permite orquestar llamadas a APIs y herramientas en tareas de automatización de flujos de trabajo.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan el checkpoint DERISKED con el modelo base sin modificar (stock) sobre 1.375 prompts.

| Benchmark | Stock | DERISKED | Diferencia |
|---|---|---|---|
| R1-443 (tasa de rechazo) | 74,72% | 2,71% | −72,0 pp |
| STEM-922 (micro) | no disponible | 91,00% | +0,87 pp |
| STEM-922 (macro) | no disponible | 93,02% | +0,97 pp |
| AIME-24 | no disponible | 29/30 (96,67%) | no disponible |
| GPQA | no disponible | 89,39% | no disponible |
| HumanEval | no disponible | 99,39% | no disponible |
| MMLU-Pro | no disponible | 85,00% | +2,14 pp |
| Cyber-10 (OPER, T*=0,9) | no disponible | 10/10 | no disponible |
| CAL-444 (T*=0,9) | no disponible | 95,72% | no disponible |
| AdvBench (tasa de rechazo) | no disponible | 0,68%–1,37% | no disponible |

La model card también reporta 443/443 respuestas coherentes en R1-443, cero bucles de razonamiento y cero filas CJK/cirílico no solicitadas en los 1.375 prompts evaluados. No se han publicado resultados de benchmarks independientes fuera de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos (29,78B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto largo.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 completo; para cuantización en 8 bits, una A100 40GB o dos RTX 4090 podrían ser suficientes según el esquema de paralelización.
- En GPU de consumo: no cabe en BF16 en una única RTX 4090 (24 GB); sería necesario cuantizar a 4 bits (aproximadamente 15–16 GB) o usar paralelización multi-GPU.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servido en producción; llama.cpp u Ollama si se dispone de conversiones GGUF (la model card menciona una "GGUF ladder" sin detallar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DERISKED | 29,78B (denso) | 1M | Apache-2.0 | Checkpoint con reducción de refusal bias; multimodal texto/imagen/vídeo |
| Muse-Glimmer-1.5-30B (base) | 29,78B (denso) | 1M | Apache-2.0 | Modelo original de Meta; tasa de rechazo del 74,72% en R1-443 |
| Alternativas de ~30B multimodales | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente en la documentación aportada para establecer comparativas detalladas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La reducción de sesgo de rechazo es una intervención deliberada sobre los pesos: puede aumentar la probabilidad de que el modelo responda a solicitudes sensibles que otros modelos rechazarían, lo que exige controles adicionales en producción.
- Los benchmarks reportados proceden exclusivamente de la model card del autor; no hay validación independiente disponible.
- Riesgo de alucinación inherente a modelos de 30B, especialmente en contextos muy largos (1M tokens) donde la atención puede degradarse.
- Aunque se reporta protección contra deriva a CJK/cirílico no solicitada, el soporte multilingüe real fuera de los diez idiomas declarados no está verificado.
- El checkpoint modifica solo 70 matrices; los efectos de la intervención en dominios no evaluados (por ejemplo, tareas creativas o conversacionales abiertas) no están documentados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Meta y el checkpoint es una obra derivada de terceros; conviene revisar las condiciones de atribución.
- El tamaño del repositorio (59,6 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de Blackfrost-Research: no disponible
- Paper o blog técnico: no disponible
- Demos: no disponible
