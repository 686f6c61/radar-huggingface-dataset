# buddhist-nlp/roberta-classical-chinese-buddhist-tagger

## Resumen
`roberta-classical-chinese-buddhist-tagger` es un etiquetador de secuencias a nivel de carácter, desarrollado por buddhist-nlp, que en un único pase de codificador restaura la puntuación, segmenta en palabras y asigna categoría gramatical (POS) a textos de chino clásico budista. El modelo es un ajuste fino de KoichiYasuoka/roberta-classical-chinese-large-char, un RoBERTa de unos 330 millones de parámetros, con vocabulario extendido con 217 caracteres variantes ausentes en el modelo base (癡, 婬, 麼, 吒, 脇, entre otros).

Su relevancia radica en que sustituye la parte china de un etiquetador decoder de 9B parámetros (`buddhist-nlp/mitra-bo-zh-tagger`, basado en Qwen3.5-9B) manteniendo calidad comparable y garantizando un 100 % de salidas válidas, frente al 86 % del modelo grande. Se emplea para producir los campos `full_analysis` de los textos chinos de DharmaNexus y alimenta la vista de gramática china de DharmaMitra.

La decodificación es determinista y exactamente alineada con la entrada: no se eliminan, inventan ni reescriben caracteres. El modelo está orientado a textos sin puntuar, y produce etiquetas por carácter para segmentación, POS y puntuación.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (character-level, variante `large`) |
| Parámetros totales | 330.010.624 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de entrenamiento de hasta 200 caracteres; inferencia en piezas de 254 caracteres, con frontera de palabra forzada en cada corte |
| Tipos de cuantización | No disponible (pesos publicados en `safetensors`; el package de inferencia usa `torch`) |
| Idiomas soportados | `lzh` (chino clásico), `zh` |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (repo de 1,3 GB) |

## Arquitectura y entrenamiento
El modelo es un codificador RoBERTa a nivel de carácter con tres cabezas lineales sobre el encoder:

- **`seg`**: marca si el carácter empieza palabra (`B`) o la continúa (`I`).
- **`pos`**: etiqueta de la palabra, leída en su primer carácter, con 13 estados entre los que se encuentran `N`, `P`, `V`, `J`, `A`, `R`, `M`, `X`, `C`, `K`, `S`, `L` e `I`.
- **`punct`**: cadena de puntuación escrita tras el carácter, con 53 clases (ausencia, `，`, `。`, `、`, `：「`, `」。`, etc.).

El entrenamiento se dividió en dos fases documentadas. En la fase *silver* se hizo una época sobre 185.450 ventanas de texto del canon Taishō de hasta 200 caracteres, con etiquetas construidas mecánicamente a partir de las lecturas kundoku del Kokuyaku issaikyō alineadas al chino y de los spans de diccionarios MITRA, enmascarando en la pérdida las posiciones sin etiqueta y eliminando previamente cualquier ventana con solapamiento de 12 caracteres con las de evaluación (tasa de aprendizaje 3e-5, batch 32). En la fase *gold* se hicieron tres épocas sobre 800 ventanas cuyas etiquetas fueron revisadas por Gemini 3.8 Flash contra un estándar de anotación completo (tasa 2e-5, batch 16).

## Capacidades
- Restauración de puntuación en una única pasada, incluyendo fin de oración y reconstrucción de signos compuestos como `：「` o `」。`.
- Segmentación de palabras a nivel de carácter con salida tipo BIO.
- Etiquetado gramatical (POS) con 13 etiquetas.
- Salida determinista: la cobertura de caracteres de entrada es exacta y no se reescriben formas variantes.
- Inferencia rápida: aproximadamente 180.000 caracteres por segundo (unas 1.000 ventanas de 180 caracteres) en una RTX PRO 6000 con lotes de 64; también funciona en CPU.
- Procesamiento por ventanas de hasta 254 caracteres con frontera de palabra forzada; el autor recomienda dividir textos largos en tramos de unos 200 caracteres.
- Soporte para etiquetado `tag_terse` (cadena compacta con `/TAG` y `/p`) y `labels_for` (etiquetas por carácter en bruto).
- No incluye capacidades de generación libre, tool calling, agentes, visión ni audio.

## Casos de uso
- Digitalización y publicación de textos canónicos del Taishō: aplicar `tag_terse` sobre ediciones sin puntuar permite obtener en una pasada un texto segmentado, puntuado y con categoría gramatical, evitando una cadena de modelos independientes.
- Construcción de corpus anotados para NLP de chino clásico: usar `labels_for` para exportar etiquetas BIO y POS por carácter como material de entrenamiento de otros modelos de `token-classification`.
- Indexación y búsqueda léxica en DharmaNexus: la segmentación a nivel de palabra (media de 1,2 caracteres por palabra) permite construir índices invertidos por término y categoría gramatical sobre los textos chinos del corpus.
- Vista de gramática china en DharmaMitra: el modelo es el componente que alimenta el análisis gramatical interactivo de la web, sustituyendo la inferencia de 9B y reduciendo coste y errores de formato (100 % de salidas válidas frente al 86 % del modelo decoder).
- Alineamiento entre lenguas budistas: al combinarse con `buddhist-nlp/mmbert-tibetan-wylie-tagger`, permite producir etiquetas consistentes en los lados chino y tibetano de textos paralelos.
- Extracción lingüística para estudios doctoralizados: filtrar formas verbales, numerales o nombres propios (`M`, `V`, `P`) sobre unabiblioteca completa de sutras para análisis cuantitativos de terminología budista (por ejemplo, evolución de nombres propios de maestros o de términos técnicos).
- Re-etiquetado incremental de corpus ya digitalizados: al ser un modelo encoder de 330M, puede ejecutarse en CPU sobre lotes nocturnos para puntuar colecciones sin depender de GPU de gran consumo.

## Benchmarks y rendimiento
Evaluación sobre 100 ventanas gold no vistas (unos 190 caracteres cada una), con referencias anotadas corregidas por Gemini, no por expertos.

| Sistema | Word F1 | Word+POS F1 | POS acc. | Sentence-break F1 | Punctuation F1 | Valid output |
|---|---|---|---|---|---|---|
| Este etiquetador | 0,940 | 0,884 | 0,940 | 0,814 | 0,774 | 100 % |
| Decoder 9B (`mitra-bo-zh-tagger`, Qwen3.5-9B) | 0,937 | 0,885 | 0,943 | 0,811 | 0,786 | 86 % |
| Este etiquetador, solo fase silver | 0,767 | 0,645 | 0,841 | 0,768 | 0,684 | 100 % |

En las 86 ventanas donde la salida del decoder 9B es válida, este etiquetador obtiene Word F1 0,942 y Word+POS F1 0,887. El modelo exportado reproduce las puntuaciones del checkpoint de entrenamiento: 94 de las 100 salidas son idénticas y las 6 restantes difieren en una o dos etiquetas POS por el padding en `bfloat16`.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita en la documentación; por el tamaño (330M parámetros y repo de 1,3 GB), la inferencia en `float16`/`bfloat16` cabe previsiblemente en GPUs de gama media, aunque el dato preciso no se ha publicado.
- GPU recomendadas: el modelo se ha medido en una RTX PRO 6000, con rendimiento de aproximadamente 180.000 caracteres por segundo en lotes de 64.
- Uso en CPU: el autor indica explícitamente que funciona en CPU, por lo que es viable en entornos sin GPU para el procesamiento por lotes.
- Opciones de despliegue: `transformers` junto con la clase `zh_tagger.py` del propio repo, `torch` y `safetensors`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (al ser un modelo en `safetensors` encoder-only, el despliegue natural es `transformers` o servidores de inferencia tipo TGI, no cuantizado en GGUF).
- Latencia y throughput: aproximadamente 180.000 caracteres por segundo (1.000 ventanas de 180 caracteres) por GPU en lotes de 64, según el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Salida válida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `buddhist-nlp/roberta-classical-chinese-buddhist-tagger` | RoBERTa encoder (fine-tune) | ~330M | lzh, zh | 100 % | Apache-2.0 | Hugging Face, `transformers` |
| `buddhist-nlp/mitra-bo-zh-tagger` (Qwen3.5-9B) | Decoder LLM | 9B | lzh, zh | 86 % | No disponible | Hugging Face |
| `KoichiYasuoka/roberta-classical-chinese-large-char` | RoBERTa base, char-level | ~330M | lzh, zh | No disponible | No disponible | Hugging Face |
| `buddhist-nlp/mmbert-tibetan-wylie-tagger` | Encoder (tibetano Wylie) | No disponible | lzh/bo (wylie) | No disponible | No disponible | Hugging Face |

La comparativa principal es con el decoder de 9B: el etiquetador de 330M iguala Word F1, Word+POS F1 y POS acc. y mejora en Sentence-break F1, con la ventaja operativa de un 100 % de salidas válidas frente al 86 %. El modelo base `KoichiYasuoka/roberta-classical-chinese-large-char` no incorpora las cabezas específicas de segmentación, POS y puntuación de este ajuste.

## Limitaciones y advertencias
- **Estándar de anotación**: las etiquetas gold proceden de la corrección por Gemini 3.8 Flash sobre una anotación silver mecánica, no de anotadores humanos expertos. La unidad de palabra es de grano fino (aproximadamente 1,2 caracteres por palabra) y responde a ese estándar, no a una gramática concreta.
- **Sin lematización ni estructura de compuestos**: los compuestos se tratan como palabras simples sin estructura interna.
- **Dominio restringido**: el texto de entrenamiento es casi en su totalidad Taishō en traducción, por lo que la generalización a otros registros del chino clásico (poesía, filosofía, prosa civil) no está garantizada.
- **Entrada sin puntuación**: la entrada debe limpiarse de puntuación antes del etiquetado; el modelo escribe la suya. Si se le pasa texto ya puntuado, puede producir duplicados o etiquetas inesperadas.
- **Ventana de 254 caracteres**: los cortes fuerzan frontera de palabra en cada límite, por lo que la segmentación en los bordes de ventana puede verse afectada; el autor recomienda ventanas de unos 200 caracteres.
- **Evaluación no experta**: las métricas comparan frente a referencias corregidas por Gemini, de modo que la precisión frente a anotación humana experta puede ser distinta.
- **Variación de salida por batch**: el checkpoint exportado presenta pequeñas diferencias (una o dos etiquetas POS) en 6 de las 100 salidas debido al padding en `bfloat16`.
- **Licencia**: Apache-2.0, compatible con uso comercial; conviene conservar la atribución al autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/buddhist-nlp/roberta-classical-chinese-buddhist-tagger
- Modelo base: https://huggingface.co/KoichiYasuoka/roberta-classical-chinese-large-char
- Etiquetador tibetano relacionado: https://huggingface.co/buddhist-nlp/mmbert-tibetan-wylie-tagger
- Etiquetador decoder de 9B: https://huggingface.co/buddhist-nlp/mitra-bo-zh-tagger
- DharmaNexus: https://dharmamitra.org
