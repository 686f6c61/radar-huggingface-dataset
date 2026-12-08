# JohnDOeNNN/handcrafted-fullmatrix-embed-8gb

## Resumen

Handcrafted Full-Matrix Text Embedding & Analytical Transformer es un modelo de embeddings y transformer "analitico" construido integramente a mano en Python y PyTorch, sin pesos preentrenados ni entrenamiento por gradiente. Lo desarrolla el usuario JohnDOeNNN y se publica bajo el pipeline de feature-extraction. Su interes no es competir con modelos entrenados, sino demostrar que se puede construir una matriz de embeddings densa de rango completo y unas capas transformer funcionales (RoPE, GQA, SwiGLU, RMSNorm, KV cache) mediante algebra lineal y conocimiento semantico codificado manualmente, con un presupuesto de VRAM de 8 GB.

El checkpoint publicado corresponde al preset `standard`: 80.750.592 parametros reales (vocabulario de 32.768 x dimension 1.024, 4 capas, float16). El repositorio incluye ademas presets de hasta 2.660 millones de parametros (`vram8gb_max`) que caben en una GPU de 8 GB segun las tablas del autor. El modelo no genera prosa fluida de dominio abierto: su `generate()` sirve para probar la decodificacion autorregresiva con KV cache y produce continuaciones de conceptos semanticos.

Es relevante como pieza didactica y de investigacion: permite estudiar el comportamiento de atencion, RoPE o cuantizacion INT8 de embeddings en un sistema totalmente inspeccionable, sin la caja negra de un modelo entrenado a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer analitico construido a mano (RoPE con Grouped-Query Attention, SwiGLU FFN, RMSNorm, KV cache) |
| Parametros totales | 80.750.592 (preset `standard` publicado); presets alternativos de 9,4 M a 2,66 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (configuracion de referencia de los presets) |
| Tipos de cuantizacion | float32, float16, bfloat16, INT8 simetrica por fila para la matriz de embeddings |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

No hay entrenamiento. La matriz de embeddings densa E de forma (V, D) se compone manualmente a partir de 16 ejes de dominio, 48 atributos semanticos, de polaridad y micro-conceptos, 64 ejes relacionales ortonormales, 128 embeddings espectrales SVD calculados sobre un grafo de conocimiento semantico ponderado escrito a mano, 112 caracteristicas morfologicas y de n-gramas de caracteres, y 48 coordenadas sintacticas. Para D > 512 se aplica un lifting ortonormal exacto U en R^{D x 512} (U^T U = I) que preserva productos internos y rellena el rango completo con un complemento ortogonal en ker(U^T).

Las capas transformer son analiticas: la atencion RoPE con GQA resuelve la desambiguacion de polisemia (bank, python, apple, kernel) desplazando representaciones hacia el sentido activo del contexto; una cabeza de paso banda Fourier RoPE de 16 frecuencias detecta negaciones e intensificadores a distancia 1, 2 o 3 (ignorando negaciones lejanas hasta 192), y una compuerta SwiGLU de dos neuronas invierte ejes de polaridad ("not good" -> "bad"). La generalizacion ante OOV, erratas e identificadores de codigo se hace partiendo camelCase y snake_case y recurriendo a n-gramas de caracteres y tokens de byte. El autor reconoce explicitamente que matrices escritas a mano no replican generacion fluida, trivia memorizada ni razonamiento libre multi-paso, que requieren entrenamiento por gradiente sobre billones de tokens.

## Capacidades

- Embeddings de frase L2-normalizados y embeddings contextuales a nivel de token.
- Aritmetica vectorial y analogias: `king - man + woman -> queen`, `paris - france + japan -> tokyo`, `cargo - rust + python -> pip`.
- Desambiguacion contextual de polisemia mediante atencion y compuerta SwiGLU.
- Deteccion local de negacion e intensificadores con inversion de polaridad ("not bad" -> "good", "not fast" -> "slow").
- Clasificacion zero-shot por similitud con etiquetas candidatas.
- Generalizacion ante OOV, erratas e identificadores de codigo (camelCase, snake_case, tokens de byte).
- Decodificacion autorregresiva con KV cache a traves de la cabeza LM atada, orientada a pruebas de pipeline y memoria.
- Serializacion safetensors y cuantizacion INT8 de la matriz de embeddings.
- No soporta tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Docencia e investigacion de transformers: permite inspeccionar cada peso y cada circuito de atencion, util para explicar RoPE, GQA o SwiGLU en un curso sin depender de un checkpoint opaco.
- Pruebas de infraestructura y memoria: el preset `vram8gb` (1,95 B parametros, 4,69 GiB estimados) sirve para validar pipelines de despliegue, KV cache y cuantizacion en GPUs de 8 GB antes de pasar a modelos reales.
- Clasificacion de texto zero-shot en dominios cerrados: `classify()` asigna etiquetas por similitud semantica, adecuado para triaje de tickets o etiquetado rapido con vocabulario controlado.
- Busqueda semantica y deduplicacion de frases: los embeddings L2-normalizados permiten calcular similitud coseno para agrupar documentos o detectar duplicados en ingles.
- Analisis de sentimiento con negacion: la inversion de polaridad local ("not reliable" frente a "unreliable") es util en analisis de resenas donde la negacion cambia el signo.
- Extraccion de caracteristicas para modelos downstream: los embeddings de token y de frase pueden alimentar clasificadores ligeros o servir de baseline en experimentos de NLP.
- Validacion de cuantizacion INT8: comparar la perdida de calidad de los embeddings cuantizados frente a float16 en tareas de similitud y analogia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona un comando `bench` que ejecuta pruebas de capacidad y geometria, pero no se aportan cifras (MMLU, HumanEval, GSM8K u otras) en la model card.

## Requisitos de hardware

- Presupuesto objetivo de 8 GB de VRAM con batch=1 y seq_len=4096.
- Preset publicado `standard`: 80,8 M parametros, 0,88 GiB estimados de VRAM total (0,06 GiB embeddings, 0,15 GiB pesos, 32 MiB KV cache).
- Preset `vram8gb`: 1,95 B parametros, 4,69 GiB estimados (4,19 GiB con embeddings INT8).
- Preset `vram8gb_max`: 2,66 B parametros, 6,08 GiB estimados.
- Cabe en GPUs consumer de 8 GB (por ejemplo RTX 3060 Ti, 3070, 4060 Ti); el preset `compact` funciona en CPU.
- Despliegue mediante la propia libreria `handcrafted_embed` y CLI (`cli.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Handcrafted Full-Matrix (este) | 80,8 M (preset publicado) | 4.096 | Ninguno (construccion manual) | no disponible | Hugging Face, 0 descargas |
| Modelos de embeddings tipo BERT-base | ~110 M | 512 | Preentrenamiento + fine-tuning | variable (MIT/Apache segun variante) | Amplia |
| Sentence-Transformers (MiniLM) | ~22-118 M | 256-512 | Destilacion + entrenamiento contrastivo | Apache 2.0 (segun variante) | Amplia |

La comparacion directa no es significativa en calidad: este modelo no se entrena y su objetivo es la inspeccionabilidad y el control de VRAM, no el rendimiento en tareas de NLP. No se dispone de benchmarks que permitan situarlo frente a alternativas.

## Limitaciones y advertencias

- No genera prosa fluida de dominio abierto ni razona de forma libre multi-paso; el autor lo reconoce explicitamente.
- Conocimiento limitado al grafo semantico escrito a mano; no hay trivia memorizada a escala mundial.
- Solo ingles; el soporte multilingue no esta disponible.
- Licencia no disponible: verificar condiciones antes de cualquier uso comercial.
- Riesgo de alucinacion en `generate()`: produce continuaciones de conceptos, no respuestas factuales.
- La cuantizacion INT8 de embeddings introduce perdida de precision en similitudes y analogias.
- Proyecto con 0 descargas y 0 likes; sin validacion externa ni mantenimiento demostrado.
- No soporta tool calling, agentes, vision ni audio.
- La fecha de creacion del repositorio (2026) resulta atipica; conviene verificar la procedencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/JohnDOeNNN/handcrafted-fullmatrix-embed-8gb
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
