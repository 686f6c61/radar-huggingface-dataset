# Chaeseung/LangSAE-multilingual-e5-large-repro

## Resumen

LangSAE-multilingual-e5-large-repro es una reproducción no oficial de un autoencoder disperso (SAE, *sparse autoencoder*) de tipo TopK entrenado sobre los embeddings de frase del modelo `intfloat/multilingual-e5-large`. Lo publica el usuario Chaeseung en Hugging Face bajo licencia MIT, siguiendo el código del artículo *LangSAE Editing* (arXiv:2601.04768) de junkim100. El objetivo es interpretar y editar el espacio de embeddings multilingüe: identificar las unidades del SAE que se activan de forma casi universal en textos de un idioma concreto y ponerlas a cero para eliminar la "identidad de idioma" del vector.

El SAE tiene una dimensión de entrada de 1.024 (la del embedding de E5), un diccionario de 262.144 unidades (factor de expansión 256×) y una activación TopK con k = 4.096. Se entrenó con 119.680.290 segmentos de texto procedentes de mMARCO y MIRACL, repartidos en diez idiomas (árabe, inglés, español, francés, hindi, italiano, japonés, portugués, ruso y chino), con un 80 % para entrenamiento y un 20 % para validación.

Su relevancia práctica está en la recuperación multilingüe: al anular las unidades asociadas al idioma, las consultas en un idioma recuperan pasajes relevantes en otros idiomas mucho mejor que el modelo E5 original. En Belebele, la edición sube el nDCG@20 de 0,5360 a 0,6576; en XQuAD, de 0,7141 a 0,8691. Es, además, un caso poco habitual de reproducción independiente que publica pesos cuando los autores originales solo liberaron código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre embeddings de frase (encoder lineal + ReLU + top-k + decoder lineal, sin sesgos) |
| Parametros totales | 2 × 262.144 × 1.024 = 536.870.912 (encoder y decoder, float32) |
| Parametros activos | 4.096 unidades activas por entrada (k = 4.096 sobre 262.144) |
| Longitud de contexto | No aplica directamente; opera sobre embeddings de E5 con longitud máxima de 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | ar, en, es, fr, hi, it, ja, pt, ru, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (`sae.safetensors`, `lang_counts_val_first1m.safetensors`, `lang_counts_val_full.safetensors`) |

## Arquitectura y entrenamiento

El SAE sigue la formulación `z = topk(relu(x · Wₑᵀ), k)` y `x̂ = z · W_dᵀ`, con dimensión de entrada 1.024, diccionario de 262.144 unidades (expansión 256×) y k = 4.096. La entrada es el embedding final de frase de `intfloat/multilingual-e5-large` (mean pooling, longitud máxima 512), normalizado a norma unitaria L2. No hay sesgos ni capas no lineales adicionales más allá del ReLU y el TopK.

El entrenamiento usó 119.680.290 segmentos de texto de mMARCO y MIRACL, 11.968.029 por idioma en diez idiomas, con partición 80/20 (95.744.230 de entrenamiento). Optimizador Adam, tasa de aprendizaje 5e-4, batch efectivo de 73.216, semilla 42; una época equivale a 1.308 actualizaciones. El checkpoint publicado corresponde a la actualización 1.355, seleccionada por tener el FVU de validación más bajo tras observar que el error de reconstrucción no decrecía de forma suave (caía y luego saltaba unas 20 veces cada 50–70 actualizaciones). El artículo no describe este criterio de selección.

La innovación técnica destacable es el procedimiento de edición: se calcula, para cada idioma, la frecuencia con la que cada unidad se activa en sus embeddings y se construye una máscara con las unidades que superan un umbral τ (por defecto 0,999). Al aplicar la máscara se anulan esas unidades antes de decodificar, lo que reduce la componente de identidad lingüística del embedding y mejora la recuperación entre idiomas.

## Capacidades

- Interpretabilidad de embeddings: descompone el embedding de E5 en 262.144 características dispersas y permite analizar qué unidades se activan ante qué textos.
- Edición de embeddings multilingües: anula unidades ligadas al idioma para obtener representaciones más independientes del idioma de origen.
- Mejora de recuperación cross-lingual: aplicada a consultas y documentos, aumenta el nDCG@20 y el Recall@20 en benchmarks multilingües como Belebele y XQuAD.
- Reconstrucción de embeddings: el SAE reconstruye el embedding original con FVU de 0,00228 y MSE de 6,25e-7 en validación.
- Análisis por idioma: incluye ficheros de recuento de activaciones por unidad y por idioma (`lang_counts_val_first1m.safetensors`, `lang_counts_val_full.safetensors`) y estadísticas JSON de reconstrucción.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso. Es un componente de análisis y edición de representaciones.

## Casos de uso

- Recuperación multilingüe en buscadores: integrar el SAE tras el encoder E5 para editar consultas y pasajes antes de calcular similitud coseno; en Belebele sube el nDCG@20 de 0,5360 a 0,6576, lo que se traduce en menos pasajes irrelevantes del idioma de la consulta en el top 20 (de 16,96 a 5,52 en chino).
- Búsqueda cross-lingual en catálogos corporativos: cuando los documentos están en varios idiomas y las consultas llegan en uno distinto, la edición reduce el sesgo hacia documentos del mismo idioma que la consulta.
- Análisis de sesgos lingüísticos en sistemas de recuperación: inspeccionar qué unidades del SAE se activan casi siempre en un idioma permite diagnosticar por qué un buscador favorece ciertos idiomas.
- Investigación en interpretabilidad mecanicista: usar el diccionario de 262.144 unidades para estudiar qué características semánticas captura E5 y cómo se distribuyen entre idiomas.
- Filtrado y deduplicación de corpus multilingües: las representaciones editadas, más independientes del idioma, facilitan agrupar documentos equivalentes escritos en lenguas distintas.
- Evaluación de técnicas de edición de representaciones: servir de referencia reproducible para comparar métodos de edición (ablación de unidades, proyecciones, etc.) con las métricas publicadas.
- Prototipado de sistemas RAG multilingües: sustituir el embedding crudo de E5 por el embedding editado en la fase de recuperación de un pipeline RAG para mejorar el recall entre idiomas.

## Benchmarks y rendimiento

Validación (23,9 M de embeddings):

| Métrica | Este checkpoint | Artículo (Tabla 4) |
|---|---|---|
| FVU | 0,00228 | 0,00211 |
| MSE | 6,25e-7 | 5,58e-7 |
| Unidades activas por entrada (L0) | 3.444 | 3.457 |

Recuperación multilingüe, media macro sobre idiomas de consulta, nDCG@20 / Recall@20, umbral τ = 0,999:

| Sistema | Belebele (10 idiomas) | Artículo | XQuAD (6 idiomas) | Artículo |
|---|---|---|---|---|
| E5 | 0,5360 / 0,4959 | 0,5359 / 0,4958 | 0,7141 / 0,7809 | 0,7141 / 0,7810 |
| Reconstrucción SAE | 0,5418 / 0,5027 | 0,5414 / 0,5022 | 0,7188 / 0,7868 | 0,7196 / 0,7874 |
| Edición LangSAE | 0,6576 / 0,6359 | 0,6534 / 0,6280 | 0,8691 / 0,9226 | 0,8613 / 0,9154 |

Barrido de umbral (nDCG@20, misma receta de máscara):

| τ | 1,0 | 0,999 | 0,998 | 0,997 | 0,996 | 0,995 |
|---|---|---|---|---|---|---|
| Unidades eliminadas | 175 | 2.139 | 2.974 | 3.306 | 3.422 | 3.455 |
| Belebele | 0,5996 | 0,6576 | 0,6061 | 0,4563 | 0,1913 | 0,0420 |
| XQuAD | 0,7881 | 0,8691 | 0,8198 | 0,6979 | 0,3979 | 0,1385 |

Unidades por idioma activas en al menos τ de los embeddings de ese idioma (media sobre idiomas):

| τ | 1,0 | 0,999 | 0,998 | 0,997 | 0,996 | 0,995 | 0,99 |
|---|---|---|---|---|---|---|---|
| Este checkpoint | 37 | 354 | 617 | 867 | 1.124 | 1.364 | 2.374 |
| Artículo (Figura 3, aproximado) | 38 | 375 | 630 | 890 | 1.120 | 1.350 | 2.290 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 2,2 GB en float32 (536,9 M de parámetros). En la práctica, la memoria adicional depende de los embeddings de E5 (unos 560 M de parámetros, ~1,1 GB en float16) y del tamaño del lote; con lotes grandes de 1.024 dimensiones el consumo de activaciones es reducido.
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM puede ejecutar el SAE junto con E5 en float16. Una RTX 3060 de 12 GB o superior es suficiente; para procesar lotes grandes de embeddings a alta velocidad conviene una RTX 4090 o una A100/H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más si se usa E5 en float16 y lotes moderados.
- Opciones de despliegue: no hay integración nativa con vLLM, llama.cpp, Ollama o TGI porque no es un modelo generativo; se usa como librería de PyTorch cargando los safetensors con `safetensors.torch.load_file` y ejecutando el código del ejemplo del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La operación dominante es el producto `x · Wₑᵀ` de forma (n, 1024) × (1024, 262144), que escala linealmente con el número de embeddings.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensión de entrada | Diccionario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LangSAE-multilingual-e5-large-repro (este) | SAE TopK sobre E5 | 1.024 | 262.144 | MIT | Pesos en Hugging Face |
| Checkpoint original de LangSAE (artículo arXiv:2601.04768) | SAE TopK sobre E5 | 1.024 | 262.144 | MIT (código) | Solo código en GitHub; sin pesos publicados |
| SAE genéricos sobre modelos de lenguaje (p. ej. los de Anthropic o Gemma Scope) | SAE sobre activaciones de capas de LLM | Variable según capa | Variable | Variable | Disponibles, pero no comparables directamente: operan sobre activaciones internas, no sobre embeddings de frase |

No se dispone de datos de benchmarks de los SAE genéricos sobre las mismas tareas de recuperación multilingüe, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- Es una reproducción no oficial: los autores del artículo no publicaron pesos, y este checkpoint se entrenó con su código (commit `4769cae`) y su script de datos, pero con decisiones propias donde el artículo no especifica detalles.
- El criterio de selección del checkpoint (actualización 1.355, tras observar saltos en el FVU) no está descrito en el artículo; los resultados pueden variar respecto a un entrenamiento con selección distinta.
- La edición solo funciona en un rango estrecho de umbrales: por debajo de τ ≈ 0,997 se eliminan casi todas las unidades activas y la recuperación se derrumba (nDCG@20 de 0,4563 en Belebele con τ = 0,997 y de 0,0420 con τ = 0,995).
- La máscara publicada en el ejemplo es la unión de las máscaras de todos los idiomas (2.139 unidades), no una máscara específica por idioma; usarla con otro umbral o con otro criterio de agregación cambia los resultados.
- Depende de la versión exacta de `intfloat/multilingual-e5-large` y de su tokenizador y pooling; cambios en el encoder base invalidan los embeddings y la máscara.
- Solo cubre diez idiomas (ar, en, es, fr, hi, it, ja, pt, ru, zh); no hay garantía de comportamiento en otros.
- No es un modelo generativo ni un recuperador autónomo: requiere el encoder E5 y un pipeline de similitud coseno.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero la reconstrucción del embedding es aproximada (FVU 0,00228) y la edición altera deliberadamente la representación, lo que puede degradar tareas distintas de la recuperación cross-lingual.
- Licencia MIT: permite uso comercial y modificación, pero conviene citar el artículo original y el código de junkim100/LangSAE-Editing.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Chaeseung/LangSAE-multilingual-e5-large-repro
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Artículo LangSAE Editing: https://arxiv.org/abs/2601.04768
- Código de los autores: https://github.com/junkim100/LangSAE-Editing
