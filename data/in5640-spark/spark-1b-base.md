# IN5640-spark/spark-1b-base

## Resumen

spark-1b-base es un modelo de lenguaje base de 1.070 millones de parámetros (1,07B) desarrollado por el equipo *spark* (Eivind Bakke, Chunru Long y Shu Wang) en el marco del curso IN5640 de la Universidad de Oslo. Está entrenado desde cero sobre 56.200 millones de tokens de texto web en bokmål noruego, filtrado a partir del corpus HPLT 4.0, y su objetivo es servir como punto de partida para investigación y ajuste fino en noruego bokmål, un idioma con escasa cobertura en modelos abiertos de gran escala.

Arquitectura decoder-only de tipo transformer, almacenada en el formato `Qwen3ForCausalLM`, con 20 capas, dimensión oculta de 2048, FFN SwiGLU de 6144, atención con GQA (16 cabezas de consulta y 4 de clave-valor), QK-norm, RoPE con base 500.000 y embeddings de entrada y salida compartidos. La longitud de contexto es de 4096 tokens y el tokenizador es el de NorMistral-11B, con 51.200 tokens.

Es relevante porque demuestra que es posible entrenar un modelo base competente para un idioma minoritario con recursos de cómputo moderados (8 NVIDIA GH200) y datos públicos, y porque publica pesos en bfloat16 y GGUF bajo licencia Apache-2.0, lo que facilita su uso en investigación, ajuste fino y despliegue en dispositivos móviles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementación `Qwen3ForCausalLM`) |
| Parámetros totales | 1.069.636.608 (1,07B); 0,96B sin embeddings compartidos |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | bfloat16 (original); GGUF Q4_K_M (4 bits) y GGUF bf16 |
| Idiomas soportados | noruego bokmål (nb, no); nynorsk, inglés y código débiles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (Q4_K_M y bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 20 capas, dimensión oculta 2048, FFN de 6144 con activación SwiGLU, atención con 16 cabezas de consulta y 4 de clave-valor (GQA) con dimensión de cabeza 128 y QK-norm, normalización RMSNorm sin sesgos y embeddings de entrada y salida compartidos. La codificación posicional usa RoPE con base 500.000. El tokenizador proviene de NorMistral-11B (51.200 tokens, Apache-2.0).

El entrenamiento se realizó con Megatron-LM sobre 8 NVIDIA GH200 (2 nodos de 4) en el clúster Olivia de Sigma2, y los pesos se convirtieron a formato Hugging Face con Megatron-Bridge. Se procesaron 56.200 millones de tokens en 107.194 pasos (128 secuencias de 4096 tokens por paso), con optimizador AdamW (β = 0,9/0,95, ε = 1e-8, weight decay 0,1, clipping de gradiente 1,0), precisión bfloat16 y semilla 1234. El scheduler es warmup-stable-decay: 500 pasos de calentamiento hasta 1e-3, fase constante y decaimiento lineal a cero en el último 20% de los pasos.

Los datos proceden de la parte bokmål (`nob_Latn`) de HPLT 4.0 (37 millones de documentos). Se eliminaron documentos que compartían un 13-grama con cualquier tarea de NorEval (0,3% del total), se enmascararon correos electrónicos y direcciones IP con marcadores tipados (`[EMAIL]`, etc.) y se conservaron solo documentos con puntuación de calidad web (WDS) ≥ 5 y `bsc-edu` ≥ 1,0, lo que deja 18.780 millones de tokens. El modelo vio estos datos tres veces (3 épocas). No se aplicó RLHF ni DPO: es un modelo puramente base.

## Capacidades

- Generación de texto en noruego bokmål: continuación de texto coherente a partir de un prefijo.
- Modelado del lenguaje y representaciones contextuales útiles para tareas de comprensión y extracción (por ejemplo, question answering extractivo).
- Traducción bokmål ↔ inglés en calidad moderada (evaluada con chrF en Tatoeba).
- Comprensión de expresiones idiomáticas en bokmål (tarea NorIdiom).
- Capacidad de servir como base para ajuste fino supervisado en tareas descendentes de noruego.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso con agentes ni modo de pensamiento (no es un modelo instruct).
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües limitadas: el inglés es débil y el nynorsk también.

## Casos de uso

- Punto de partida para ajuste fino en tareas de PNL en noruego bokmål: al ser un modelo base Apache-2.0 de 1B, se puede afinar con SFT o LoRA sobre datasets específicos (clasificación, extracción de entidades, resumen) sin necesidad de infraestructura de gran escala.
- Investigación académica sobre modelos de idiomas minoritarios: sirve como referencia reproducible para estudiar el efecto de la composición del corpus, las épocas y el scheduler en un idioma con pocos recursos.
- Generación asistida de texto en bokmål para prototipos: con prompts bien formados, el modelo continúa texto de forma plausible en dominios cercanos a los datos web de entrenamiento, útil para demos y experimentos.
- Traducción bokmål → inglés en entornos de bajo recurso: con un chrF de 48,9 en Tatoeba, puede emplearse como componente en pipelines de traducción ligera o como baseline en investigación, siempre con revisión humana.
- Extracción de respuestas sobre documentos en bokmål: la tarea NorQuAD (F1 0,363) indica que el modelo puede localizar respuestas en pasajes, por lo que es viable como extractor en sistemas de búsqueda documental tras un ajuste fino específico.
- Despliegue en dispositivos móviles: la versión GGUF Q4_K_M está pensada para llama.cpp y aplicaciones como PocketPal, lo que permite experimentar con generación de texto en bokmål offline en un teléfono.
- Evaluación de técnicas de tokenización y preprocesado: la discrepancia documentada entre el tokenizador de Hugging Face y el pre-tokenizador `tekken` de llama.cpp lo convierte en un caso de estudio útil para ingeniería de tokenizadores.

## Benchmarks y rendimiento

Resultados publicados en NorEval 1.1 (tareas de bokmål), con ± un error estándar:

| Tarea | Métrica | Shots | spark-1b-base | spark-1b-base-10k |
|---|---|---|---|---|
| NorQuAD | F1 | 1 | 0,363 ± 0,008 | 0,406 ± 0,008 |
| NorIdiom | exact match | 5 | 0,356 ± 0,003 | 0,374 ± 0,003 |
| Tatoeba bokmål → inglés | chrF | 1 | 48,9 ± 0,3 | 55,9 ± 0,3 |
| Tatoeba inglés → bokmål | chrF | 1 | 53,2 ± 0,3 | 52,1 ± 0,3 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en bfloat16: los 1,07B parámetros ocupan aproximadamente 2,1 GB de VRAM solo para pesos; con caché KV para 4096 tokens y overhead de runtime, se recomienda al menos 4-6 GB de VRAM.
- Cuantización Q4_K_M (GGUF): alrededor de 0,7-0,8 GB, apta para teléfonos y equipos con poca memoria.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo en bf16; para producción en lote, A100 o H100 ofrecen mayor throughput, aunque el modelo es pequeño y no las requiere.
- Cabe en GPU consumer: sí, en todas las GPU con 6 GB o más de VRAM en bf16, y en muchas integradas con la versión Q4_K_M.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye la etiqueta `text-generation-inference`), llama.cpp y aplicaciones basadas en él como PocketPal; vLLM y Ollama son viables al ser un modelo `Qwen3ForCausalLM`, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| spark-1b-base | 1,07B | 4096 | bokmål | Apache-2.0 | Entrenado desde cero en HPLT 4.0; base, sin instrucciones |
| NorMistral-11B (norallm) | 11B | no disponible en la información | noruego | Apache-2.0 | Mayor tamaño; su tokenizador se reutiliza en spark-1b-base |
| spark-1b-base-10k | 1,07B | 10.000 | bokmål, algo de inglés y código | Apache-2.0 | Mid-training del mismo equipo sobre el checkpoint de 45B tokens; mejora NorQuAD y traducción a inglés |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni de seguridad: continúa texto, no sigue instrucciones y puede generar contenido falso, sesgado u ofensivo heredado de los datos web.
- Con 1,07B parámetros es demasiado pequeño para ser una fuente fiable de hechos; el propio autor lo desaconseja para ese uso.
- Entrenado solo con texto web en bokmål: el nynorsk, el inglés y el código son débiles, y el rendimiento fuera de ese dominio es limitado.
- Contexto de 4096 tokens; para entradas más largas hay que usar la variante spark-1b-base-10k.
- En GGUF, el pre-tokenizador `tekken` de llama.cpp no equivale exactamente al tokenizador de NorMistral: hay que empezar el prompt con un espacio y los prompts multilínea pueden dar peor resultado que con el modelo de Hugging Face.
- Licencia Apache-2.0 para los pesos, pero los datos de HPLT 4.0 se usaron bajo la excepción de minería de textos y datos de la UE; el empaquetado de HPLT es CC0, pero HPLT no posee el texto original, por lo que conviene revisar las implicaciones para uso comercial.
- Riesgo de alucinación elevado en preguntas factuales y en generación abierta sin verificación humana.
- Sin datos publicados de sesgos específicos más allá de la advertencia genérica del autor sobre el origen web de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IN5640-spark/spark-1b-base
- Variante de contexto 10k: https://huggingface.co/IN5640-spark/spark-1b-base-10k
- Tokenizador NorMistral-11B: https://huggingface.co/norallm/normistral-11b-warm
- Dataset HPLT 4.0: https://hplt-project.org/datasets
- Paper de HPLT citado (Burchell et al., 2025): https://arxiv.org/abs/2503.10267
- Infraestructura Olivia (Sigma2): no disponible como enlace en la información proporcionada
