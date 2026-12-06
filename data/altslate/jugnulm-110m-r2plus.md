# altslate/JugnuLM-110M-R2plus

## Resumen

JugnuLM-110M-R2+ es un modelo de lenguaje de 109,7 millones de parámetros entrenado desde cero por AltSlate Labs, pensado para la categoría sub-150M del Tiny-ML Leaderboard. Es la versión insignia de la familia Jugnu y aplica la receta R2: arquitectura Qwen3 combinada con value residuals (ResFormer) y optimizador Muon, escalada a 25.200 millones de tokens bajo un schedule WSD con refuerzo de datos educativos en la fase de decaimiento.

El modelo resuelve el problema de obtener un LM pequeño con calidad lingüística competitiva sin recurrir a destilación: se entrena íntegramente desde cero sobre FineWeb-Edu. Su relevancia actual radica en que demuestra que innovaciones arquitectónicas (value residuals) y de optimización (Muon) aportan mejoras medibles en el régimen sub-150M, donde cada punto de benchmark cuenta y el coste de entrenamiento es contenido (dos GPU RTX PRO 4500 Blackwell).

Con 23 capas y 576 dimensiones ocultas, GQA, embeddings atados y tokenizador SmolLM2 de 49.152 tokens, el checkpoint R2+ supera a su base R0 en las tres métricas del leaderboard y ocupa el primer puesto en eficiencia (EFF ≈ 80,21) dentro de su categoría, aunque con un margen estrecho frente a GPT-X2-125M y Haidass-143M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (Llama + QK-Norm) con value residuals (ResFormer) |
| Parametros totales | 109.737.302 (109,7M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor menciona carga en fp32 o bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) con codigo de modelado custom via auto_map |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3: transformer decoder-only con 23 capas, dimensión oculta de 576, atención con query-key normalization (QK-Norm), grouped-query attention (GQA) y embeddings atados. La innovación principal son los value residuals de ResFormer: el value de cada capa recibe una residual con puerta aprendida desde el value de la capa 0, según la fórmula v_i = v_proj_i(x) + λ_i·v0, con 22 escalares vr_lambda aprendidos (media ≈ 0,48 en este checkpoint). Esta vía requiere trust_remote_code=True; cargarla con from_pretrained estándar la elimina silenciosamente y degrada el modelo en unos 6 puntos de ARC-Easy y 0,18 de byte-perplexity. Se añade z-loss para estabilidad de logits.

El entrenamiento cubre 25.200 millones de tokens (48.000 pasos × 524.288 tokens por paso) sobre FineWeb-Edu, ejecutado en 2 GPU NVIDIA RTX PRO 4500 Blackwell. Se usa Muon como optimizador para las matrices 2D ocultas (atención y MLP) y AdamW para embeddings, cabeza, normas y vr_lambda. El schedule es WSD (warmup-stable-decay) con decaimiento durante el último ~21% de los pasos y un refuerzo de datos educativos en esa fase de decaimiento. El checkpoint final (paso 48.000) es el mejor, con la perplejidad de validación mínima al final del decaimiento.

## Capacidades

- Generación de texto en inglés con calidad lingüística medida por BLiMP (82,52 de accuracy), lo que indica buen dominio de fenómenos gramaticales.
- Razonamiento de sentido común y conocimiento elemental evaluado en ARC-Easy (55,13 de accuracy).
- Modelado de lenguaje de baja perplejidad: 1,8735 byte-perplexity en WikiText-2.
- Tokenizador SmolLM2 con vocabulario de 49.152 entradas, compatible con el ecosistema transformers.
- Carga como AutoModelForCausalLM estándar (con trust_remote_code para reconstruir la vía de value residuals).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Multilingüismo limitado al inglés; no se declaran otros idiomas.

## Casos de uso

- Prototipado rápido de pipelines de generación de texto: al ocupar 0,4 GB en safetensors y cargar en una sola GPU consumer, sirve para validar arquitecturas y flujos de inferencia antes de escalar a modelos mayores.
- Investigación en eficiencia de modelos pequeños: es un punto de referencia reproducible (receta, código y paper públicos) para estudiar el efecto de value residuals y Muon en el régimen sub-150M.
- Evaluación de corrección gramatical en inglés: su BLiMP de 82,52 permite usarlo como generador de frases de prueba y como sujeto de experimentos de aceptabilidad lingüística.
- Generación de texto educativo de dominio acotado: al haberse entrenado sobre FineWeb-Edu con refuerzo en la fase de decaimiento, es adecuado para completar explicaciones breves y material didáctico simple en inglés.
- Componente de sistemas de autocompletado o sugerencia de texto en aplicaciones de bajo consumo, donde el coste por token y la huella de memoria son críticos.
- Baseline en competiciones y leaderboards de modelos tiny: sirve como referencia de eficiencia (EFF ≈ 80,21) contra la que medir nuevos entrenamientos sub-150M.
- Filtrado y puntuación de texto por perplejidad: su bajo byte-perplexity en WikiText-2 lo hace útil para detectar texto anómalo o fuera de distribución en corpus ingleses.

## Benchmarks y rendimiento

| Metrica | JugnuLM-110M-R2+ | JugnuLM-110M (R0) |
|---|---:|---:|
| Parametros | 109,7M | no disponible |
| BLiMP (acc) | 82,52 | 81,22 (inferido de +1,3) |
| ARC-Easy (acc) | 55,13 | 52,48 (inferido de +2,65) |
| WikiText-2 (byte-ppl) | 1,8735 | 1,95 |
| Efficiency score (EFF) | 80,21 | no disponible |

Los valores de R0 se derivan de las diferencias indicadas en la model card (+1,3 en BLiMP, +2,65 en ARC-Easy, 1,8735 frente a 1,95 en byte-ppl). Las cifras de R2+ proceden de una evaluación VR-aware con lm-eval-harness. En el leaderboard de eficiencia, R2+ ocupa el primer puesto con 80,21, por delante de GPT-X2-125M (80,06) y Haidass-143M (79,83), con un margen dentro del ruido y favorecido por el bonus de tamaño al ser el más pequeño de los tres.

## Requisitos de hardware

- VRAM estimada: en fp32, los 109,7M de parámetros ocupan aproximadamente 0,44 GB; en bfloat16, unos 0,22 GB. Con overhead de activaciones y caché KV, la inferencia cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; el entrenamiento se realizó en 2× NVIDIA RTX PRO 4500 Blackwell.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (>= 4.51) con trust_remote_code=True es la vía documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; dado el código custom de value residuals, la compatibilidad con esos motores no está garantizada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLiMP (acc) | ARC-Easy (acc) | WikiText-2 (byte-ppl) | EFF | Licencia |
|---|---:|---|---:|---:|---:|---:|---|
| JugnuLM-110M-R2+ | 109,7M | no disponible | 82,52 | 55,13 | 1,8735 | 80,21 | Apache-2.0 |
| GPT-X2-125M | 125M (aprox.) | no disponible | no disponible | no disponible | no disponible | 80,06 | no disponible |
| Haidass-143M | 143M (aprox.) | no disponible | no disponible | no disponible | no disponible | 79,83 | no disponible |
| JugnuLM-110M (R0) | 109,7M | no disponible | 81,22 (inferido) | 52,48 (inferido) | 1,95 | no disponible | Apache-2.0 |

La comparativa se limita a los datos publicados en la model card; para GPT-X2-125M y Haidass-143M solo se dispone del efficiency score del leaderboard, no de métricas individuales.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de competencia en castellano ni en otros idiomas.
- Riesgo de alucinación elevado por su tamaño: con 109,7M de parámetros y 25.200 millones de tokens de entrenamiento, su conocimiento factual es muy limitado y no debe usarse como fuente de verdad.
- La longitud de contexto no está documentada; no se debe asumir una ventana larga sin verificarla empíricamente.
- Requiere trust_remote_code=True: cargarlo sin ese flag elimina la vía de value residuals y degrada el rendimiento (~6 puntos de ARC-Easy, ~0,18 de byte-ppl). Además, implica ejecutar código del autor, lo que añade superficie de riesgo en entornos de producción.
- El código de modelado custom puede no ser compatible con motores de inferencia optimizados (vLLM, TGI, llama.cpp) ni con herramientas de cuantización estándar; verificar antes de desplegar.
- La ventaja en el leaderboard de eficiencia es estrecha y está dentro del ruido (80,21 frente a 80,06 y 79,83), en parte atribuible al bonus por tamaño; no debe interpretarse como superioridad clara.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del dataset FineWeb-Edu y del tokenizador SmolLM2 en el contexto de la aplicación.
- Sin datos publicados sobre sesgos; al entrenarse sobre FineWeb-Edu, puede heredar sesgos de ese corpus filtrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/JugnuLM-110M-R2plus
- Modelo base: https://huggingface.co/altslate/JugnuLM-110M
- Paper (arXiv:2609.14715): https://arxiv.org/abs/2609.14715
- Paper en HF Papers: https://huggingface.co/papers/2609.14715
- Paper de ResFormer (arXiv:2410.17897): https://arxiv.org/abs/2410.17897
- Repositorio de código y receta: https://github.com/AltSlate-Labs/jugnu
- Organización AltSlate Labs: https://github.com/AltSlate-Labs
- Tiny-ML Leaderboard: https://huggingface.co/spaces/Glint-Research/Tiny-ML-Leaderboard
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
