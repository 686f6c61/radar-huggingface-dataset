# ManniX-ITA/Qwen4-27B-A3B-Coder

## Resumen

Qwen4-27B-A3B-Coder es una versión podada (*expert pruning*) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por ManniX-ITA. Se eliminan 64 de los 256 expertos enrutados por capa (quedan 192), conservando los pesos restantes bit a bit idénticos al original: no se ha realizado ningún entrenamiento adicional. El resultado es un checkpoint BF16 de 27,0B parámetros en el núcleo de texto (frente a 35,0B del original) con unos 3B parámetros activos por token, lo que mantiene el coste de inferencia del modelo original mientras reduce el tamaño en disco de 113,6 GB a 97,1 GB.

La selección de expertos se optimizó específicamente para preservar el uso de herramientas agéntico y la generación de código, sacrificando rendimiento en ciencia, chat general y multilingüe. El modelo conserva la torre de visión, la tabla de embeddings n-gram y el chat template del original, por lo que mantiene la modalidad image-text-to-text. Es relevante porque demuestra que el podado estructurado de expertos en MoE puede reducir el footprint sin reentrenar y con pérdida mínima en dominios de código (HumanEval+ 91,5 % frente a 92,7 % del original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, tipo qwen4_moe |
| Parametros totales | 26,98B en el núcleo de texto (35,04B en el original); 48,56B en pesos completos del Hub incluyendo tabla n-gram de 20,48B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF: IQ4_XS, IQ3_M, IQ2_M, IQ2_XXS con imatrix; Q2_K a Q8_0 estáticas |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 256 expertos enrutados por capa. La poda elimina 64 expertos por capa (2.560 en total), seleccionados mediante una puntuación de daño basada en *router-refill* que prioriza mantener el rendimiento en código y uso de herramientas. Los routers y tensores de expertos se recortan; el resto de tensores (embeddings, torre de visión, cabeza MTP de draft de 0,66B) permanecen sin cambios. No hubo entrenamiento ni ajuste fino: todos los pesos conservados son idénticos bit a bit al original.

La selección de expertos se revisó el 17 de diciembre de 2026, cambiando aproximadamente 600 de los 2.560 expertos descartados respecto a la primera versión publicada el 16 de diciembre. La nueva selección reduce la pérdida en held-out en todos los dominios de texto y mantiene o mejora las puntuaciones de código. Se conserva la cabeza MTP (multi-token prediction) para decodificación especulativa, podada con el mismo criterio.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (*thinking*) activado por defecto.
- Generación de código en múltiples lenguajes (Python, Rust, Java, JavaScript y otros), con soporte de ejecución en benchmarks.
- Uso de herramientas (*tool calling*) y *function calling* en sesiones agénticas multi-paso.
- Capacidades de visión: interpretación de gráficos, documentos, texto en escena, capturas de UI, páginas web y fotos.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante cabeza MTP.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Generación de código en producción: el modelo mantiene HumanEval+ en 91,5 % y MultiPL-E en 87,3 %, con soporte de tool calling, lo que permite integrarlo en pipelines de CI/CD para autocompletado, revisión y generación de tests.
- Agentes de programación autónomos: las sesiones agénticas con uso de herramientas son el dominio mejor preservado tras la poda (aumento de pérdida de solo +0,0152 nats sobre el original), adecuado para bucles de razonamiento multi-paso con llamadas a herramientas.
- Asistentes de documentación técnica con visión: la torre de visión se conserva intacta y el modelo responde correctamente a documentos (8/8) y texto en escena (8/8), útil para extraer información de capturas, PDFs renderizados o diagramas.
- Automatización de tareas de matemáticas: el dominio matemático pierde solo +0,0239 nats, por lo que es viable para resolución de problemas y generación de explicaciones paso a paso.
- Despliegue en hardware con VRAM limitada: al reducir el checkpoint BF16 de 113,6 GB a 97,1 GB y ofrecer cuantizaciones GGUF desde 20,6 GB (IQ2_XXS), permite servir el modelo en GPUs de menor capacidad que el original.
- Evaluación comparativa de técnicas de podado: el modelo sirve como referencia reproducible para investigar el impacto del *expert pruning* en MoE, con métricas publicadas por dominio.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre pesos BF16, con vLLM y decodificación greedy:

| Modelo | HumanEval+ (164) | MultiPL-E 100 (Rust / Java / JS) | Bucles en 3 × 128 |
|---|---:|---:|---:|
| Qwen4-35B-A3B (original) | 92,7 % | 86,3 % (77 / 88 / 94) | 0 |
| Qwen4-27B-A3B-Coder | 91,5 % | 87,3 % (81 / 90 / 91) | 2 |
| Primera selección (hasta 2026-12-17) | 90,2 % | 85,0 % (78 / 87 / 90) | 1 |

Incremento de pérdida (nats por token generado) sobre el original en 722 secuencias held-out:

| Dominio | Pérdida del original | Este modelo | Primera selección |
|---|---:|---:|---:|
| Sesiones agénticas (tool use) | 0,3326 | +0,0152 | +0,0158 |
| Código (7 lenguajes + Python) | 0,3829 | +0,0235 | +0,0288 |
| Conversaciones con tool calling | 0,3518 | +0,0587 | +0,0689 |
| Matemáticas | 0,2987 | +0,0239 | +0,0251 |
| Imágenes | 0,2339 | +0,0508 | +0,0457 |
| Descripción de fotos | 0,2808 | +0,1324 | +0,1400 |
| Multilingüe | 0,3556 | +0,1676 | +0,1834 |
| Chat general | 0,4079 / 0,5121 | +0,3237 / +0,3312 | +0,3587 / +0,3540 |
| Preguntas de ciencia | 0,2410 | +0,4189 | +0,4527 |
| Total | 0,3923 | +0,1448 | +0,1584 |

Comprobación de visión (48 prompts held-out, 8 por tipo):

| Tipo | Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| Gráficos (referencia encontrada) | 6 / 8 | 6 / 8 |
| Documentos (referencia encontrada) | 8 / 8 | 8 / 8 |
| Texto en escena (referencia encontrada) | 7 / 8 | 8 / 8 |
| Fotos, UI, páginas web (respondidas) | 24 / 24 | 24 / 24 |

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 2 × 48,56B parámetros ≈ 97 GB de pesos, más KV cache; requiere GPUs de 80 GB o múltiples GPUs.
- Cuantizaciones GGUF disponibles: IQ4_XS (27,2 GB), IQ3_M (24,9 GB), IQ2_M (22,2 GB), IQ2_XXS (20,6 GB); las cuantizaciones de 20-27 GB caben en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen ajustado.
- GPUs recomendadas: A100 80GB, H100, o configuraciones multi-GPU para BF16; RTX 4090/3090 para cuantizaciones GGUF de 4 bits o menos.
- Opciones de despliegue: vLLM (usado en los benchmarks), llama.cpp (GGUF), Ollama, TGI; el repositorio incluye archivos GGUF con imatrix y proyector de visión (`mmproj`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Expertos enrutados | Contexto | HumanEval+ | Licencia |
|---|---:|---:|---|---:|---|
| Qwen4-35B-A3B (original) | 35,04B núcleo | 256 | no disponible | 92,7 % | Apache 2.0 |
| Qwen4-27B-A3B-Coder | 26,98B núcleo | 192 | no disponible | 91,5 % | Apache 2.0 |
| Otras podas de 192 expertos del mismo modelo | 26,98B núcleo | 192 | no disponible | no disponible | no disponible |

El autor menciona que existen otras tres selecciones de 192 expertos publicadas para Qwen4-35B-A3B, pero los resultados comparativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La poda sacrifica rendimiento en ciencia (+0,4189 nats de pérdida) y chat general (+0,3237 / +0,3312 nats), por lo que no es adecuado para tareas de conocimiento científico o conversación general.
- El rendimiento multilingüe se degrada notablemente (+0,1676 nats) pese a haberse protegido durante la selección; solo se soportan inglés y chino.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo no ha sido reentrenado ni alineado tras la poda.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- Los benchmarks de código no separan de forma significativa las distintas podas de 192 expertos entre sí (412 vs. 411 problemas resueltos de 464); la pérdida en held-out es la métrica discriminante.
- El modelo conserva la tabla de embeddings n-gram de 20,48B parámetros, lo que domina el tamaño total del repositorio (97,2 GB) pese a la reducción del núcleo de texto.
- No se dispone de información sobre longitud de contexto máxima ni sobre latencia/throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF propios: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-GGUF
- GGUF estáticos (mradermacher): https://huggingface.co/mradermacher/Qwen4-27B-A3B-Coder-GGUF
- GGUF con imatrix (mradermacher): https://huggingface.co/mradermacher/Qwen4-27B-A3B-Coder-i1-GGUF
- Herramienta de evaluación: https://github.com/mann1x/omnimergekit
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
