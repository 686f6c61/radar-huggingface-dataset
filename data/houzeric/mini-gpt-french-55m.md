# Houzeric/mini-gpt-french-55m

## Resumen

mini-gpt-french-55m es un modelo de lenguaje en francés de 54,7 millones de parámetros (38,3 millones fuera de los embeddings), entrenado desde cero por Eric Houzelle (usuario Houzeric) sin pesos preentrenados. Es un modelo base de tipo causal LM pensado como punto de partida para ajuste fino en tareas francesas acotadas, no como asistente conversacional: continúa texto, no sigue instrucciones.

La arquitectura es un transformer decoder-only compacto de 8 capas y anchura 512, con RoPE, RMSNorm pre-norm, SwiGLU en la capa feed-forward (dimensión oculta 2688) y atención con GQA (8 cabezas de consulta, 2 de clave/valor). Emplea el tokenizador de CamemBERT (SentencePiece, vocabulario de 32k) y una longitud de contexto de 512 tokens. El entrenamiento se realizó íntegramente en un Apple M4 Pro (MPS, float32) durante unas 27 horas, sobre aproximadamente 0,98 mil millones de tokens de Wikipedia francesa y FineWeb-2 en francés.

Su relevancia radica en ser un ejemplo reproducible y ligero de entrenamiento desde cero en hardware de consumo, con una licencia permisiva (Apache 2.0) para pesos y código. Su tamaño permite inferencia en CPU en pocos milisegundos por token, lo que lo hace adecuado para tareas de clasificación, extracción o parseo de comandos en francés tras un ajuste fino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (RoPE, RMSNorm pre-norm, SwiGLU, GQA) |
| Parámetros totales | 54,7 M (38,3 M no-embedding, 16 M en embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors en float32/float16 según repo; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 (pesos y código); datos con sus propias licencias: Wikipedia CC BY-SA 4.0, FineWeb-2 ODC-By 1.0 |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas y dimensión 512, con atención de 8 cabezas de consulta y 2 cabezas de clave/valor (GQA), feed-forward SwiGLU de tamaño oculto 2688, RMSNorm en configuración pre-norm, RoPE para las posiciones y sin sesgos (biases). Los embeddings de entrada y salida están atados (tied). El tokenizador es el de CamemBERT (SentencePiece, 32k tokens), que añade un token de cierre al final de cada texto; el autor advierte que debe eliminarse de los prompts que se quieran continuar. El contexto máximo es de 512 tokens.

El entrenamiento consumió aproximadamente 0,98 mil millones de tokens (15.000 pasos × 65.536 tokens) procedentes de Wikipedia francesa (~510 M tokens) y FineWeb-2 francés (~500 M tokens), con documentos completos mezclados con semilla fija y un conjunto de validación reservado. Como optimizador se usó Muon para las matrices de pesos 2D y AdamW para embeddings y normas, con tasa de aprendizaje 7e-3, 500 pasos de warmup y decaimiento coseno, batch de 32 × 512 con 4 pasos de acumulación, sin dropout ni label smoothing. Todo se ejecutó en un Apple M4 Pro (MPS, float32) a ~6,3 s por paso. La pérdida de validación final fue 3,0774 en el paso 14.500, con una progresión desde 4,25 en el paso 500.

## Capacidades

- Generación y continuación de texto en francés fluido y gramatical a lo largo de unas pocas frases.
- Modelo base (causal LM): no sigue instrucciones ni mantiene diálogo; está diseñado para ajuste fino posterior.
- Extracción de características (feature-extraction) al ser un causal LM base.
- Soporte multilingüe limitado al francés.
- Sin capacidades de visión, audio ni razonamiento simbólico documentadas.
- Sin soporte documentado de tool calling ni function calling.
- No puede escribir JSON ni la mayor parte de código porque el tokenizador CamemBERT carece de llaves `{` y `}`.

## Casos de uso

- Clasificación de texto en francés: tras ajuste fino con una cabeza de clasificación, el modelo puede etiquetar reseñas, noticias o tickets; su tamaño permite inferencia en CPU y despliegue en edge.
- Extracción de entidades o datos estructurados en francés: ajustándolo a tareas de extracción (nombres, fechas, importes) sobre documentos cortos, aprovechando su contexto de 512 tokens.
- Parseo de comandos en francés: el autor referencia su modelo derivado Houzeric/mini-gpt-french-55m-mixcmd, que convierte peticiones en francés en comandos de mesa de mezclas, como ejemplo de ajuste a dominios estrechos.
- Reescritura corta: ajuste fino para reescribir o resumir frases o párrafos breves en francés con latencia de milisegundos por token en CPU.
- Prototipado de investigación sobre entrenamiento desde cero: sirve como referencia reproducible de arquitectura, tokenizador y bucle de entrenamiento en hardware de consumo.
- Generación de texto de relleno o aumento de datos: continuación de fragmentos en francés para crear corpus sintéticos de baja criticidad tras ajuste.
- Filtrado o puntuación de lenguaje: uso como modelo de probabilidad para puntuar o filtrar textos franceses en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación final: 3,0774 en el paso 14.500 (con progresión 4,25 en el paso 500, 3,55 en el 3.000, 3,42 en el 6.000 y 3,25 en el 10.000) sobre un conjunto de validación reservado de Wikipedia francesa y FineWeb-2.

## Requisitos de hardware

- VRAM estimada: muy reducida. Con ~54,7 M de parámetros en float32 (~220 MB de pesos más activaciones), cabe holgadamente en cualquier GPU con 1-2 GB de VRAM; en cuantización de 8 bits o menor cabría en menos de 100 MB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: no requiere GPU dedicada; el autor entrenó e infirió en un Apple M4 Pro (MPS, float32). Para producción bastan CPU multinúcleo o GPUs de consumo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo (RTX 4090, RTX 30xx, etc.), y también en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (código personalizado, requiere `safetensors` y `sentencepiece`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: el autor indica que puede ejecutarse en CPU en pocos milisegundos por token; no se publican cifras de throughput concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Houzeric/mini-gpt-french-55m | 54,7 M | 512 | Apache 2.0 | Modelo base en francés entrenado desde cero; sin benchmarks publicados |
| Modelo francés pequeño de referencia (mismo orden de magnitud) | no disponible | no disponible | no disponible | No se aportan comparables en la información disponible |

No se dispone en la información proporcionada de datos cuantitativos de modelos rivales de la misma categoría para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Alucinación factual: el autor advierte de que el modelo tiene muy poco conocimiento del mundo y los hechos son a menudo incorrectos a este tamaño.
- Repetición: tendencia a repetir contenido en generaciones largas con decodificación codiciosa (greedy).
- Sin ajuste de instrucciones: es un modelo base; no responde a instrucciones hasta que se le aplica fine-tuning.
- Limitación de idioma: entrenado solo en francés; no se documenta soporte de otros idiomas.
- Limitación de tokenizador: CamemBERT carece de `{` y `}`, por lo que no puede escribir JSON ni la mayor parte de código.
- Contexto corto: ventana de 512 tokens, insuficiente para documentos largos o conversaciones prolongadas.
- Licencia: pesos y código en Apache 2.0; los datos de entrenamiento conservan sus licencias (Wikipedia CC BY-SA 4.0, FineWeb-2 ODC-By 1.0), lo que puede afectar a obligaciones de atribución en derivados.
- Código personalizado: requiere `trust_remote_code=True`, con el riesgo de seguridad asociado a cargar código del repositorio.
- Sesgos: no se documentan evaluaciones de sesgos; al entrenarse sobre Wikipedia y FineWeb-2 hereda los sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/Houzeric/mini-gpt-french-55m
- Modelo derivado de ejemplo (mixcmd): https://huggingface.co/Houzeric/mini-gpt-french-55m-mixcmd
- Perfil del autor: https://huggingface.co/Houzeric
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Tokenizador CamemBERT: https://huggingface.co/camembert-base
