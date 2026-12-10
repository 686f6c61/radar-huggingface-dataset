# daruokta/prism-t5gemma2-4b

## Resumen

Prism-T5Gemma2-4B es un modelo encoder-decoder multimodal desarrollado por el usuario daruokta que fusiona, mediante técnicas de model merging y task arithmetic, dos adaptaciones especializadas sobre el backbone compartido `google/t5gemma-2-4b-4b`: un reranker de compresión (derivado de KaLM-Reranker-V1-Large-R2) y un modelo de decisión calibrado (derivado de AgentBull/bongard-mini). El resultado es un único backbone bidireccional de 4B parámetros que sirve simultáneamente como motor de reranking y como motor de juicio probabilístico no autorregresivo.

El modelo no genera texto libre: está diseñado estrictamente como un motor discriminativo y de recuperación no autorregresivo. Cada consulta se resuelve en un único forward pass, produciendo probabilidades calibradas en lugar de secuencias de tokens. Esto lo posiciona como un componente local rápido y ligero que acompaña a un LLM externo para tareas de recuperación, compresión, reranking multimodal, verificación de hechos, grading por rúbrica y enrutamiento.

La relevancia actual reside en su enfoque híbrido: combina compresión jerárquica de memoria (MEP con ratios de 16 a 2), compresión INTRA Reverse-QWK (hasta 870 veces menor que una cross-KV en FP16) y atención particionada Hydragen, todo sobre un encoder bidireccional de 34 capas con soporte visual SigLIP de 417M. La licencia es Gemma, con las restricciones que ello implica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer bidireccional (T5Gemma-2), 34 capas, 4-norm sandwich, con atención particionada Hydragen y compresión INTRA Reverse-QWK |
| Parametros totales | 4B (backbone `t5gemma-2-4b-4b`); visión SigLIP 417M adicional |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de la model card procesa 256 tokens visuales + 1.024 tokens de texto en un solo paso |
| Tipos de cuantizacion | BF16 y NF4 4-bit (variante `weights_nf4`); INT8 para el estado `k_bar` de INTRA |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Gemma |
| Formato de pesos | Safetensors (BF16 y NF4 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de `google/t5gemma-2-4b-4b`, un checkpoint base preentrenado sin versión oficial instruction-tuned. Sobre ese backbone se aplican técnicas de model merging y task arithmetic para unificar las adaptaciones de KaLM-Reranker-V1-Large-R2 (reranking con compresión MEP y cascada r=16 a r=2) y AgentBull/bongard-mini (juicio probabilístico System-One con cabeza bilineal). El encoder es bidireccional de 34 capas con normalización sandwich de 4 normas, y produce un estado `H_enc` de forma [1.280, 2560] tras procesar 256 tokens visuales y 1.024 de texto.

La innovación técnica principal es la reutilización de un único estado de encoder cacheado para múltiples paradigmas: compresión jerárquica Lychee MEP (1.280 a 320 a 80 tokens), compresión de memoria INTRA Reverse-QWK sin RoPE (hasta 870,4 veces menor que cross-KV FP16), y decodificación de un solo paso con atención self+cross fusionada (`concat(K_self, K_cross)`). La cabeza de reranking usa `lm_head` con salida yes/no pointwise; la cabeza de decisión Bongard usa una forma bilineal listwise donde un vector global `g` interactúa multiplicativamente con cada candidato `h_i` mediante `(W_c h_i)^T (W_g g) / √256`. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Reranking pointwise de documentos de texto e imagen con compresión MEP (ratios r=2 a 128, cascada r=16 a 2).
- Verificación de hechos y detección de nulos mediante juicio `noul` (True / False / Null) con abstención calibrada.
- Enrutamiento y clasificación multi-clase mediante juicio `choice` (2 a 255 opciones).
- Grading ordinal por rúbrica mediante juicio `score` (2 a 10 niveles).
- Evaluación de múltiples preguntas sobre un mismo estado de evidencia (`judge_many`).
- Representaciones con alcance JEPA para juicio estructurado.
- Procesamiento multimodal de imágenes mediante SigLIP 417M (búsqueda y reranking de imágenes, OCR QA visual).
- Recuperación multi-hop encadenando puntuaciones sobre memoria cacheada.
- Soporte multilingüe (inglés y otros idiomas, sin lista exhaustiva disponible).
- No soporta generación de texto libre ni tool calling en sentido conversacional; no es un modelo de chat.

## Casos de uso

- Funnel de recuperación en RAG: reranking de los top-100 documentos recuperados a un top-5, aprovechando la compresión MEP (16x sin pérdida de precisión según la model card) para puntuar cientos de chunks cacheados en un solo paso.
- Verificación de alucinaciones en pipelines de generación: usar el juicio `noul` con temperatura escalada para marcar afirmaciones como verdaderas, falsas o indeterminadas, con umbrales de riesgo configurables antes de publicar una respuesta.
- Enrutamiento de consultas en un sistema multi-agente: emplear `choice` para clasificar la intención del usuario entre hasta 255 opciones y dirigir la petición al agente o herramienta adecuada en milisegundos.
- Grading automático de respuestas: aplicar `score` con rúbricas ordinales de 2 a 10 niveles para evaluar calidad de respuestas generadas por otro LLM, con salida calibrada y comparable entre evaluaciones.
- Búsqueda y triage de imágenes: indexar documentos visuales con SigLIP y rerankearlos mediante el mismo estado cacheado, útil en búsqueda de facturas, capturas o material escaneado.
- Memoria de diálogo de largo alcance: comprimir el historial de conversación con INTRA Reverse-QWK (hasta 870 veces menor que cross-KV FP16) y consultarlo repetidamente con `judge_many` sin recalcular el encoder.
- QA visual sobre documentos: responder preguntas tipadas sobre una imagen más un documento de texto en un solo forward pass, como en el ejemplo de la model card con una factura y 1.024 tokens de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta métricas internas del ejemplo ilustrativo: `P(yes) = 0.964` para la cabeza KaLM (Rank #1), `choice = "2026-03-14"` con 94,2% de confianza y `noul = True` con 88,2%. También afirma 100% de precisión a compresión 16x para el reranker MEP y una reducción de memoria de 54x a 870x frente a cross-KV FP16, pero no se aportan tablas comparativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB en BF16 para el backbone de 4B (más overhead de activaciones y del encoder visual SigLIP de 417M); alrededor de 3 a 4 GB en NF4 4-bit.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput con lotes grandes de documentos cacheados; L40S o RTX 6000 Ada para producción con múltiples consultas concurrentes.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con margen amplio, y en RTX 3090 o RTX 4080 en NF4; en GPUs de 8 GB solo en cuantización NF4 con lotes pequeños.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; la model card enfatiza que cada consulta se resuelve en un único forward pass sin decodificación token a token, lo que reduce la latencia frente a modelos autorregresivos equivalentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-T5Gemma2-4B | 4B (+417M visión) | No disponible | Reranking + juicio no autorregresivo | Gemma | Hugging Face (12 descargas) |
| KaLM-Reranker-V1-Large-R2 | No disponible | No disponible | Reranking | No disponible | Hugging Face |
| AgentBull/bongard-mini | No disponible | No disponible | Juicio calibrado | No disponible | Hugging Face |
| google/t5gemma-2-4b-4b | 4B | No disponible | Backbone base encoder-decoder | Gemma | Hugging Face |

La comparativa cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada; los tres primeros comparten linaje directo con el backbone T5Gemma-2 y se diferencian por la especialización de sus cabezas y por la fusión de adaptaciones.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; usarlo como chat produciría salidas degeneradas.
- No hay versión instruction-tuned oficial del backbone, por lo que las capacidades conversacionales son inexistentes por diseño.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento: las probabilidades `noul` y `score` pueden no ser fiables en dominios muy distintos a los vistos.
- Sesgos conocidos: no documentados en la información disponible; al heredar de T5Gemma-2 y de los datasets de sus adaptaciones, es probable que arrastre sesgos de género, idioma y dominio no cuantificados.
- Limitaciones de idioma: solo se declaran inglés y multilingüe sin lista cerrada; el rendimiento en castellano no está verificado.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Google antes de desplegar en producción.
- El repositorio tiene 39,9 GB, lo que incluye probablemente múltiples variantes de pesos (BF16 y NF4); conviene descargar solo la variante necesaria.
- El modelo tiene 12 descargas y 0 likes, sin validación independiente de la comunidad; tratarlo como experimental.
- La fusión mediante task arithmetic puede degradar alguna de las dos cabezas frente a los modelos originales por separado; no hay ablaciones publicadas que lo descarten.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daruokta/prism-t5gemma2-4b
- Backbone base: https://huggingface.co/google/t5gemma-2-4b-4b
- Reranker de origen: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Large-R2
- Modelo de decisión de origen: https://huggingface.co/AgentBull/bongard-mini
- Paper T5Gemma-2 (arXiv:2512.14856): https://arxiv.org/abs/2512.14856
- Referencia arXiv:2606.22807: https://arxiv.org/abs/2606.22807
- Referencia arXiv:2609.39111: https://arxiv.org/abs/2609.39111
- Referencia arXiv:2605.05806: https://arxiv.org/abs/2605.05806
