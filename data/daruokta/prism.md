# daruokta/prism

## Resumen

Prism (`daruokta/prism`) es un modelo estático de encoder-decoder bidireccional y multimodal construido sobre `google/t5gemma-2-4b-4b`, publicado por el usuario `daruokta`. Fusiona dos especialistas derivados de la misma arquitectura —un reranker de documentos (`KaLM-Reranker-V1-Large-R2`, vía Lychee) y un modelo de decisión calibrado (`AgentBull/bongard-mini`)— en un único modelo de un encoder y un decoder, sin entrenamiento adicional y sin parámetros extra de inferencia en tiempo de ejecución.

El objetivo es doble: puntuar y reordenar documentos de forma comprimida y rápida, y emitir juicios probabilísticos tipados sobre los mismos estados de encoder ya cacheados. No es un modelo generativo autoregresivo: el autor lo describe explícitamente como un motor discriminativo y de recuperación de una sola pasada, pensado como complemento local de bajo coste para un LLM externo.

Su relevancia práctica está en el requisito de recursos: la variante cuantizada en NF4 de 4 bits ocupa 4,92 GB en disco y cabe en GPUs de 6 GB, con una paridad declarada del 99,83 % frente a BF16 según la model card. Los pesos se distribuyen en safetensors y la licencia es Gemma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5Gemma-2 encoder-decoder bidireccional, multimodal (visión SigLIP 417M), no autoregresiva |
| Parámetros totales | no disponible (el modelo base `google/t5gemma-2-4b-4b` indica 4B en encoder y 4B en decoder por nombre) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 y NF4 de 4 bits (4,92 GB); compresión INTRA INT8 de `k_bar` |
| Idiomas soportados | inglés y multilingüe (según etiquetas de la model card) |
| Licencia | Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Prism no aplica entrenamiento nuevo: se construye mediante merge de modelos (`orthomerge`, `mobo-merge`) sobre tres bases declaradas: `google/t5gemma-2-4b-4b`, `KaLM-Embedding/KaLM-Reranker-V1-Large-R2` y `AgentBull/bongard-mini`. La arquitectura resultante es un único encoder y un único decoder de tipo T5Gemma-2, con codificación bidireccional y soporte de imagen mediante SigLIP de 417M. Sobre esa base conviven dos cabezas de lectura: una cabeza de reranking `yes`/`no` heredada de KaLM con pooling Matryoshka (MEP) y un `JudgmentHead` bilineal de 1,31M de parámetros con softmax LSE particionado de tipo Hydragen.

Tres mecanismos técnicos destacan según la documentación: la reutilización de un único estado de encoder cacheado para ambas tareas; un slider de compresión MEP en tiempo de ejecución con factor `r` en `{1, 2, 4, 8, 16}` y cascada `r=16 -> r=2`; y la compresión algebraica sin entrenamiento INTRA (Reverse-QWK), que pliega `W_K` y `gamma_K` en consultas cortas y reduce la clave a un `k_bar` INT8 independiente de la capa. Los ratios de compresión declarados son de 54,4x en solitario, 108,8x con `r=2`, 217,6x con `r=4` y 870,4x con `r=16` (de 142,61 MB a 0,16 MB para 1K tokens), con `k_bar cos = 0.9999`. La model card aplica además rotación cíclica de opciones y calibración de scoring de tipo proper scoring sobre el juicio. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que no hay entrenamiento sustantivo en este release.

## Capacidades

- Reranking punto a punto de documentos en modo discriminativo, con puntuación `yes`/`no` y única pasada de inferencia.
- Compresión en tiempo de ejecución del estado de encoder como slider configurable (`r = 1, 2, 4, 8, 16`) con cascada `r=16 -> r=2`.
- Juicios probabilísticos tipados: primitivita `choice` con 2 a 255 opciones, verificación `noul` (True / False / Null), y gradación ordinal `score` con rubrica de 2 a 10 niveles.
- Agrupación de varias preguntas sobre el mismo estado cacheado (`judge_many`).
- Representaciones JEPA sobre los estados de encoder.
- Codificación multimodal con entrada de imagen a través del encoder SigLIP 417M.
- Uso de un único estado de encoder para tareas de recuperación y decisión, sin volver a codificar.
- Multilingüe según etiquetas, si bien el inglés es el idioma explícitamente listado en la model card.
- No soporta generación de texto libre ni chat: el modelo no incorpora bucles de decodificación token a token.

## Casos de uso

- Reranking de resultados en pipelines RAG multi-salto: un único encoder procesa cada documento y devuelve un score `yes`/`no`; la compresión MEP permite reordenar conjuntos grandes con `r` ajustado al coste, sin una pasada de generación.
- Verificación de afirmaciones y detección de nulos en bases de conocimiento: la primitiva `noul` responde True / False / Null, útil para marcar hechos no cubiertos sin instrucciones elaboradas.
- Pasarela de decisión y enrutado de consultas: la primitiva `choice` con 2 a 255 opciones permite clasificar una solicitud hacia un especialista o herramienta con una sola pasada y una probabilidad calibrada.
- Evaluación de rúbricas: la primitiva `score` con rúbrica ordinal de 2 a 10 niveles permite graduar respuestas de un LLM juez interno con ECE reducido, según la model card mejor que Bongard en 4 de 5 benchmarks de decisión.
- Recuperación multimodal: al admitir imagen y texto, puede puntuar pares de documento-imagen o reordenar resultados de un índice visual usando la misma compresión `k_bar`.
- Componente de evaluación reglada de una sola pasada en un sistema de agentes: `judge_many` agrupa varias preguntas sobre un mismo estado cacheado, de forma que un selector de herramienta, un verificador y un clasificador comparten coste de codificación.
- Despliegue en borde o commodity con GPU de 6 GB: la variante NF4 de 4,92 GB permite incrustar el modelo en un servicio de búsqueda local con paridad declarada del 99,83 % con BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible, pero la model card incluye una comparación agregada sobre 10 benchmarks públicos (5 de reranking tipo BEIR y 5 de decisión tipo System-One), en la que compara el modelo unificado con los dos especialistas por separado:

| Modelo | Reranking 5-BEIR | Decisión 5-System-One | Media unificada 10-bench | vs. KaLM-R2 | vs. Bongard |
|---|---:|---:|---:|---:|---:|
| KaLM-R2 (BF16 solo) | 67,62 | 40,68 % | 54,15 | — | -8,24 pts |
| Bongard (BF16 solo) | 46,51 | 78,26 % | 62,39 | +8,24 pts | — |
| Prism (BF16) | 63,71 | 75,08 % | 69,40 | +15,25 pts | +7,01 pts |
| Prism (NF4 4 bits) | 63,90 | 74,66 % | 69,28 | +15,13 pts | +6,89 pts |

El autor señala además un ECE inferior al de Bongard en 4 de 5 benchmarks de decisión en cuantización NF4 (`BoolQ` 0,016 frente a 0,069; `DecisionBench` 0,059 frente a 0,084; `WinoGrande` 0,095 frente a 0,152; `XNLI-10L` 0,069 frente a 0,144) y una curtosis máxima de 7,35 durante la cuantización. No se han detallado puntuaciones por benchmark individuales en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,92 GB en disco y aproximadamente 4,9 GB de VRAM para la cuantización NF4 de 4 bits; BF16 requiere mucha más memoria (no se especifica en la model card).
- GPU recomendadas: no disponible de forma explícita; el autor afirma que la variante NF4 cabe en GPUs de 6 GB, lo que sitúa el rango en tarjetas como RTX 3060 6 GB o superiores.
- Cabe en GPU de consumo: sí, confirmado por el autor para la versión NF4 en 6 GB de VRAM.
- Opciones de despliegue: librería `transformers` (pipeline `text-ranking`); no se documentan en la información disponible servidores de inferencia concretos como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor sostiene que el diseño no autoregresivo elimina los bucles de decodificación token a token y permite inferencia en una pasada.
- Compresión de memoria en inferencia: `k_bar` INT8 reduce el cross-KV a 0,16 MB por 1K tokens con `r=16` y 142,61 MB en FP16, según los cálculos de la model card.

## Comparativa con modelos similares

| Modelo | Naturaleza | Reranking 5-BEIR | Decisión 5-System-One | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism (BF16) | Encoder-decoder fusionado | 63,71 | 75,08 % | Gemma | `daruokta/prism` |
| Prism (NF4) | Encoder-decoder fusionado, 4,92 GB | 63,90 | 74,66 % | Gemma | `daruokta/prism` |
| KaLM-Reranker-V1-Large-R2 | Reranker especializado | 67,62 | 40,68 % | no disponible | `KaLM-Embedding/KaLM-Reranker-V1-Large-R2` |
| Bongard-Mini | Modelo de decisión calibrado | 46,51 | 78,26 % | no disponible | `AgentBull/bongard-mini` |
| T5Gemma-2 4B-4B | Backbone encoder-decoder base | no disponible | no disponible | Gemma | `google/t5gemma-2-4b-4b` |

La lectura directa de la tabla es que Prism no busca superar a cada especialista en su tarea propia, sino acercarse a ambos en un único artefacto: retiene el 94,2 % del rendimiento de KaLM en reranking y el 95,9 % de Bongard en decisión, con una media unificada de 69,40 frente a 54,15 y 62,39 respectivamente.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto libre, diálogo ni explicaciones; solo expone scores y juicios tipados.
- La model card reconoce que no emplea los tokens de recuperación aprendidos de INTRA (`R = 64`) ni los parámetros `alpha_{l,g}`, que según el autor requerirían unas 2.000 H100-horas de warm-start tipo CLaRa; la compresión se sostiene en Reverse-QWK sin entrenamiento, que es un método distinto y con garantías empíricas, no teóricas.
- El rendimiento de reranking (63,71 a 63,90) queda por debajo del especialista KaLM-R2 (67,62), de modo que en cargas donde solo importe la calidad de ranking, usar el especialista puede ser preferible.
- La calibración se ha medido sobre 5 benchmarks de decisión; la propia model card indica que Prism supera el ECE de Bongard en 4 de 5, lo que implica que en al menos uno no lo hace.
- El tamaño del repositorio (59,8 GB) sugiere que la descarga completa incluye mucho más que los pesos de inferencia; no se detalla en la información disponible el desglose por variante.
- Licencia Gemma: existen restricciones y condiciones de uso comercial derivadas del contrato de licencia que deben revisarse antes de un despliegue en producción; no se detallan aquí sus términos.
- Idiomas: las etiquetas indican inglés y multilingüe, pero la model card solo acredita el inglés en el campo de idioma.
- Contexto máximo, sesgos conocidos y tasa de alucinación no se detallan en la información disponible. Al ser un puntuador, el riesgo de alucinación no es el mismo que en un LLM, pero sus probabilidades son calibraciones empíricas dependientes del dominio de los benchmarks citados.
- Al proceder de un merge de modelos, los resultados pueden depender de casos límite no cubiertos por los 10 benchmarks evaluados; se recomienda validar con una muestra propia antes de sustituir al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/daruokta/prism
- Backbone: https://arxiv.org/abs/2512.14856 (T5Gemma-2)
- Lychee / KaLM-Reranker-V1-Large-R2: https://arxiv.org/abs/2606.22807
- Bongard: https://arxiv.org/abs/2609.39111
- INTRA (Retrieval from Within): https://arxiv.org/abs/2605.05806
- Otros artículos citados en las etiquetas del modelo: https://arxiv.org/abs/2602.05943, https://arxiv.org/abs/2608.14264, https://arxiv.org/abs/2612.33762, https://arxiv.org/abs/2402.05099, https://arxiv.org/abs/2303.15343, https://arxiv.org/abs/2305.14314, https://arxiv.org/abs/2610.06415, https://arxiv.org/abs/2610.14762, https://arxiv.org/abs/2508.03121, https://arxiv.org/abs/2605.12843, https://arxiv.org/abs/2609.24322
- Modelos base en Hugging Face: https://huggingface.co/google/t5gemma-2-4b-4b, https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Large-R2, https://huggingface.co/AgentBull/bongard-mini
- Imágenes referenciadas en la model card: `assets/prism_phase12_offline.png` y `assets/prism_phase34_online.png` (relativas al repositorio del modelo)
