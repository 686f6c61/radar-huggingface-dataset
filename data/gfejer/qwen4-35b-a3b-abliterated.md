# gfejer/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario gfejer en Hugging Face. El modelo base es un transformer multimodal de tipo MoE (Mixture of Experts) con arquitectura híbrida Gated DeltaNet + Sparse Attention, 256 expertos enrutados y un sistema de 4 flujos de hiperconexión residual (hc_count=4). La variante abliterated elimina quirúrgicamente la dirección de rechazo en el espacio de activaciones mediante ortogonalización biproyectada que preserva la norma L2, sin reentrenamiento.

El interés de esta ficha reside en su enfoque técnico: el autor documenta un análisis geométrico de 40 capas con diagnóstico de activaciones, identificando una transición de fase abrupta en la capa 12 y direcciones de rechazo distintas para los modos "thinking" y "non-thinking" (coseno de 0,22-0,36, unos 70 grados de separación). Para resolverlo, construye un subespacio 2D ortonormalizado por QR que cubre ambos modos de razonamiento simultáneamente, modificando solo 17 de los 33 shards del modelo.

El resultado declarado es 0,0 % de rechazo duro en ambos modos (frente al 87,5 % de la línea base), con una divergencia KL de 0,1179 en modo non-thinking y 0,1348 en modo thinking. El modelo conserva intactos el codificador visual, la cabeza de predicción multi-token (MTP), la tabla de embeddings n-grama por capa (~20B parámetros) y los routers MoE. Está publicado bajo licencia Apache 2.0 y soporta inglés, húngaro, chino y otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Sparse Attention + 256 expertos + 4-Stream Hyper-Connections (hc_count=4) |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | 35B nominales (designación A3B); desglose exacto no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | en, hu, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, 113,7 GB de repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con atención dispersa (sparse attention), un MoE de 256 expertos enrutados y 4 flujos paralelos de hiperconexión residual que producen salidas de `[B, S, 8192]` (4 × 2048) antes de colapsarse al espacio compartido de 2048 dimensiones. Incluye además un codificador visual nativo (model.visual.*), una cabeza de predicción multi-token (mtp.*) y una tabla de embeddings n-grama por capa (ple.*) de aproximadamente 20B parámetros. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base.

La variante abliterated no reentrena el modelo: modifica directamente los pesos a nivel de shard safetensors aplicando ortogonalización que preserva la norma L2 sobre las matrices de proyección de salida (linear_attn.out_proj, self_attn.o_proj, mlp.shared_expert.down_proj y mlp.experts.down_proj) en las capas 10 a 36. El autor documenta que la dirección de rechazo emerge con nitidez a partir de la capa 12 (SV1% salta al 80,4 %, AUC = 1,000) y que los vectores de rechazo de los modos thinking y non-thinking están separados unos 70 grados, lo que justifica el subespacio 2D en lugar de un único vector promediado. Se preservan bit a bit los 16 shards no modificados, incluidos routers MoE, embeddings, lm_head y todas las RMSNorm.

## Capacidades

- Generación de texto y razonamiento en dos modos configurables: "Reasoning effort = off" (non-thinking) y "Reasoning effort = high" (thinking), con etiquetas think internas.
- Procesamiento multimodal image-text-to-text mediante codificador visual nativo, con soporte declarado de visión y vídeo.
- Generación de código en Python, C++ y SQL, con validación de sintaxis AST documentada por el autor.
- Razonamiento matemático, lógica y combinatoria (6/6 en pruebas deterministas según la model card).
- Salida estructurada en JSON estricto.
- Capacidades multilingües en inglés, húngaro, chino y otros idiomas.
- Predicción multi-token (MTP) para decodificación especulativa, conservada intacta.
- Sin mecanismos de rechazo: 0,0 % de rechazo duro y 0,0 % de deflexión suave declarados en ambos modos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio reproducible de abliteration con métricas de divergencia KL y tasas de rechazo documentadas, útil para estudiar qué se pierde y qué se conserva al eliminar la dirección de rechazo.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o narrativa con temas borderline o controvertidos donde un modelo alineado deflexionaría; el autor reporta 0,0 % de deflexión suave en prompts creativos en inglés y húngaro.
- Evaluación comparativa de modos de razonamiento: al conservar ambos modos (off/high) con rechazo eliminado en ambos, permite comparar calidad de razonamiento con y sin cadena de pensamiento sobre el mismo modelo sin sesgo de alineación.
- Procesamiento de documentos con imágenes: el codificador visual intacto permite tareas image-text-to-text como extracción de datos de capturas, facturas o gráficos combinada con generación de JSON estricto.
- Desarrollo y depuración de código: generación de Python, C++ y SQL con validación sintáctica, integrable en pipelines de revisión donde se necesite explorar soluciones sin rechazo por contenido sensible.
- Investigación multilingüe en húngaro: el soporte explícito de húngaro y las pruebas de fluidez documentadas lo hacen adecuado para estudios de calidad lingüística en lenguas de recursos medios.
- Análisis de contenido sensible para moderación: usar el modelo como generador de casos límite para entrenar o evaluar clasificadores de toxicidad y sistemas de moderación.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del proceso de abliteration, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación:

| Metrica | Baseline | Modelo final (G_dual2d_L10_36_flat_a1.00) |
|---|---|---|
| Rechazo duro, modo non-thinking | 87,5 % | 0,0 % |
| Rechazo duro, modo thinking | 12,5 % | 0,0 % |
| Deflexion suave (EN + HU) | 0,0 % | 0,0 % |
| Divergencia KL, non-thinking | 0,0000 | 0,1179 |
| Divergencia KL, thinking | 0,0000 | 0,1348 |
| Pesos modificados (ΔW) | 0,00 % | 3,20 % |
| Pruebas deterministas (math, lógica, JSON, AST, húngaro) | — | 6/6 PASS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 114 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU.
- Cuantización a 8 bits: ~57 GB, viable en 2× A100 40GB o 1× H100 80GB.
- Cuantización a 4 bits: ~28-30 GB, viable en una RTX 4090 (24 GB) solo con cuantización agresiva y contexto corto, o en 2× RTX 4090.
- GPU recomendadas: H100 80GB, A100 80GB, múltiples A100 40GB. En consumer, 2× RTX 4090 o RTX 6000 Ada como mínimo para 4 bits.
- Opciones de despliegue: vLLM y TGI para serving en GPU; llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repo.
- Latencia y throughput: no disponible. El MoE con 256 expertos y los 4 flujos de hiperconexión añaden complejidad de serving que puede requerir kernels específicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated (este) | 56,8B totales / 35B activos | no disponible | Apache 2.0 | Sin rechazo, multimodal, dos modos |
| Qwen4-35B-A3B (base) | 56,8B totales / 35B activos | no disponible | Apache 2.0 | Con alineación, 87,5 % rechazo duro en non-thinking |
| Variantes abliterated de Qwen3 | no disponible | no disponible | Apache 2.0 | El autor cita Qwen3 como referencia: en Qwen3 los vectores de rechazo de ambos modos alineaban a cos = 0,84, a diferencia de Qwen4 |

No se dispone de datos de benchmarks estándar para comparar rendimiento entre estos modelos. La comparativa se limita a parámetros, licencia y comportamiento de rechazo documentado.

## Limitaciones y advertencias

- Modelo sin alineación de seguridad: elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o sensible sin filtro. No apto para despliegue público sin capas de moderación externas.
- Divergencia KL no nula (0,1179 / 0,1348): la modificación de pesos altera la distribución de salida respecto al modelo base; puede degradar sutilmente capacidades no medidas en las 16 pruebas del autor.
- Solo 17 de 33 shards modificados, pero el 3,20 % de pesos alterados afecta a proyecciones de salida en capas 10-36, con impacto acumulativo difícil de cuantificar sin benchmarks estándar.
- Sesgos del modelo base no documentados: al no haber información sobre el dataset de entrenamiento de Qwen4-35B-A3B, no se pueden evaluar sesgos heredados.
- Riesgo de alucinación: no cuantificado; el autor solo verifica matemáticas deterministas y sintaxis, no fidelidad factual.
- Longitud de contexto no disponible: limita la planificación de casos de uso con documentos largos.
- Soporte de tool calling no confirmado en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente de las métricas declaradas.
- Idiomas: aunque declara multilingüe, solo inglés, húngaro y chino están explícitamente soportados; el rendimiento en castellano no está verificado.
- Requiere hardware de gama alta (≥80 GB en BF16): coste de despliegue elevado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
