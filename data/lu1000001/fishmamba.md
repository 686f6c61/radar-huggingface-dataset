# lu1000001/FishMamba

## Resumen

FishMamba (checkpoint FishSegmenter) es un modelo de clasificación de regiones genómicas desarrollado por lu1000001 (Lu S. y colaboradores), presentado en el preprint *FishMamba-1: A Genomic Language Model for Cypriniform Fishes and Its Application to Genome Segmentation*. No es un modelo de lenguaje causal al uso: el archivo `model.safetensors` contiene un checkpoint afinado de segmentación con una cabeza lineal de clasificación de tokens sobre un backbone Mamba de 32 capas y dimensión oculta 768, con 123.852.295 elementos tensoriales almacenados.

El modelo asigna una etiqueta por token a secuencias de ADN de peces cipriniformes, distinguiendo entre siete clases (fondo, gen, exón, intrón, 5'UTR, 3'UTR y promotor) mediante un tokenizador BPE de 4.096 entradas y ventanas de segmentación de 32.768 bases. Se entrenó sobre la colección Cypri-24, con 24 especies de cipriniformes y 28,77 Gb de secuencia retenida.

Su relevancia es metodológica: demuestra que un backbone de espacio de estados (Mamba) preentrenado en genomas de peces puede superar a una CNN en métricas agregadas de segmentación (66,59 % de exactitud de token frente a 54,82 % en validación interna), aunque con un rendimiento inferior en IoU de exón e intrón y en F1 de fronteras. El repositorio tiene un uso muy limitado (10 descargas, 1 like) y su licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `FishMambaForSegmentation`: backbone Mamba con cabeza lineal de clasificación de tokens (7 salidas) |
| Parametros totales | 123.852.295 elementos tensoriales almacenados (incluye el clasificador de 7 salidas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Bloques de preentrenamiento de hasta 32.768 tokens; ventanas de segmentación de 32.768 bases |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de genómica, no de lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

Datos adicionales: profundidad efectiva de 32 capas (índices 0-31) y dimensión oculta 768; el campo residual `n_layer: 24` no determina la profundidad guardada. Tokenizador BPE de 4.096 entradas (cinco tokens especiales) con tabla de embeddings de 4.106 filas. Tamaño del repositorio: 0,5 GB.

## Arquitectura y entrenamiento

El modelo emplea un backbone Mamba (modelo de espacio de estados selectivo) de 32 capas y anchura 768, al que se añade una cabeza lineal que produce una etiqueta por token. La entrada es secuencia directa en mayúsculas, sin tokens especiales añadidos en la comparación externa. El preentrenamiento se realizó sobre bloques de hasta 32.768 tokens extraídos de Cypri-24, una colección de 24 especies de cipriniformes con 28,77 Gb de secuencia retenida.

Un detalle técnico relevante es que el script de preentrenamiento archivado leía líneas FASTA sin eliminar explícitamente las cabeceras ni normalizar mayúsculas/minúsculas, mientras que la segmentación supervisada usa secuencia en mayúsculas; el autor indica que el efecto de esta discrepancia no se midió. No se documenta el uso de RLHF ni DPO, ni innovaciones como decodificación especulativa o atención lineal más allá del propio diseño SSM. La revisión del manuscrito modificó la interpretación y la evaluación, no los pesos entrenados.

## Capacidades

- Clasificación de tokens sobre secuencias de ADN de peces cipriniformes con siete etiquetas posibles: BG (fondo), Gene, Exon, Intron, 5UTR, 3UTR y Promoter.
- Segmentación de ventanas de 32.768 bases con una etiqueta por token, donde cada etiqueta cubre el intervalo de bases completo (zero-based, semiabierto) del token.
- Filtrado de regiones candidatas en genomas, orientado a selección previa y no a determinación exacta de elementos.
- Preentrenamiento en contexto largo (hasta 32.768 tokens) gracias al backbone Mamba.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible (no son capacidades de este modelo).
- Capacidades multilingües de lenguaje natural: no disponibles.

## Casos de uso

- Anotación preliminar de genomas de cipriniformes: el modelo etiqueta ventanas de 32.768 bases y permite priorizar regiones de exón, intrón o promotor para revisión manual posterior, con la cautela de que las fronteras exactas no son fiables.
- Filtrado de candidatos antes de pipelines de anotación ab initio: al asignar etiquetas por token, se puede usar como primera pasada para descartar regiones de fondo y reducir el coste computacional de herramientas de predicción de genes.
- Análisis comparativo entre especies del orden Cypriniformes: al haberse preentrenado sobre 24 especies, permite explorar patrones de composición de regiones dentro del mismo clado, aunque el autor advierte que un único ensayo externo no establece rendimiento general en peces.
- Investigación metodológica sobre SSM en genómica: sirve para reproducir la comparación frente a CNN con métricas de IoU por clase y F1 de fronteras, incluyendo el recálculo basado en conteos del suplemento.
- Generación de conjuntos de etiquetas para entrenamiento débil: sus predicciones pueden usarse como pseudoetiquetas en modelos posteriores de segmentación, asumiendo un techo de exactitud de token de 66,59 % en validación interna.
- Evaluación de tokenización en genómica: permite estudiar el impacto del tokenizador BPE de 4.096 entradas sobre la resolución de fronteras, dado que solo 1.193 de 7.323 extremos de referencia coincidieron con límites de token.

## Benchmarks y rendimiento

| Medicion | FishSegmenter | CNN |
|---|---:|---:|
| Exactitud de token interna | 66,59 % | 54,82 % |
| IoU medio de cuatro clases interno | 38,50 % | 27,96 % |
| Exactitud de base externa | 61,88 % | 60,93 % |
| IoU medio de cuatro clases externo | 38,98 % | 31,83 % |
| IoU de exón externo | 36,03 % | 36,92 % |
| IoU de intrón externo | 49,36 % | 55,55 % |
| F1 exacto de unión de exones externo | 0,74 % | 1,71 % |
| F1 de frontera a ±5 bp externo | 9,23 % | 15,63 % |

La comparación externa usó 400 ventanas en 25 cromosomas de *Pimephales promelas*, con 9.830.000 bases puntuadas. La diferencia de cuatro clases fue de 7,15 puntos porcentuales (intervalo bootstrap pareado por cromosoma al 95 %: 3,94 a 10,43). El autor señala que las ventanas de entrenamiento y validación interna pudieron compartir secuencia. El techo de recall exacto bajo esta tokenización es del 16,29 %, ya que solo 1.193 de 7.323 extremos de referencia coincidieron con límites de token.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 123,85 M de parámetros en FP32 (unos 0,5 GB de pesos) y 32.768 tokens de ventana, el consumo dominado por activaciones es lo determinante.
- GPU recomendadas: no disponibles. Por tamaño de pesos, cualquier GPU consumer con 4-8 GB de VRAM podría cargar el modelo en FP32/BF16; no se documentan requisitos ni configuraciones probadas.
- Cabida en GPU consumer: probable por tamaño de parámetros, pero no confirmada en la información disponible.
- Opciones de despliegue: transformers (librería declarada), además de text-generation-inference y endpoints compatibles según los tags del repositorio, aunque el modelo es un clasificador y no un LLM causal; llama.cpp, Ollama o TGI no tienen soporte documentado para esta arquitectura concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FishMamba (FishSegmenter) | 123,85 M | 32.768 tokens/bases | Exactitud de token interna 66,59 %; IoU medio de 4 clases externo 38,98 % | No disponible | Hugging Face (lu1000001/FishMamba) |
| CNN de segmentación del mismo estudio | No disponible | No disponible | Exactitud de token interna 54,82 %; IoU medio de 4 clases externo 31,83 %; mejor F1 de fronteras | No disponible | No incluida en este repositorio; requiere pesos separados |
| Otros modelos genómicos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

Fuera del CNN del propio estudio, la información proporcionada no incluye otras alternativas comparables.

## Limitaciones y advertencias

- Siete salidas no implican siete tareas validadas: las métricas internas usan cuatro etiquetas soportadas; las clases Gene, 5UTR y 3UTR no tuvieron tokens de referencia en la validación interna.
- El modelo no es un LLM causal: la cabeza de clasificación personalizada no debe sustituirse por la cabeza de lenguaje causal.
- Las predicciones no validan modelos de transcrito, puntuaciones funcionales de variantes, exones nuevos, promotores activos experimentalmente ni ventajas específicas de poliploidía.
- El rendimiento en fronteras es muy bajo: F1 exacto de unión de exones de 0,74 % y F1 a ±5 bp de 9,23 %, por lo que no debe usarse para determinar extremos de exón o sitios de empalme.
- Un índice de token no es una posición de nucleótido: no deben usarse posiciones del Hub histórico como coordenadas genómicas. Solo 1.193 de 7.323 extremos de referencia coincidieron con límites de token, lo que impone un techo de recall exacto del 16,29 %.
- El IoU de exón e intrón es inferior al de la CNN, y la ventaja global de 7,15 puntos es un promedio agregado que oculta peor rendimiento en clases concretas.
- Riesgo de generalización limitado: el resultado externo proviene de una sola especie (*Pimephales promelas*) y no permite extrapolar a todos los peces.
- Las ventanas de entrenamiento y validación interna pudieron solaparse, lo que puede inflar las métricas internas.
- Licencia no declarada: no debe asumirse permisividad para uso comercial hasta confirmarla con el autor.
- El runner de comparación externa requiere pesos CNN separados no presentes en este repositorio; el recálculo por conteos del suplemento no los necesita.
- Restos de la discrepancia entre el script de preentrenamiento (sin normalizar mayúsculas ni eliminar cabeceras FASTA) y la entrada supervisada en mayúsculas tienen efecto no medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lu1000001/FishMamba
- Snapshot usado para identificación: https://huggingface.co/lu1000001/FishMamba/tree/26d3a0f401c95ca9d19460899587544261c6810a
- Paper y código en GitHub: https://github.com/lu1000001/FishMamba
- Preprint (bioRxiv): https://doi.org/10.64898/2026.03.09.710409
