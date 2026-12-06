# masahiroid/ruri-v3-70m-coreai

## Resumen

ruri-v3-70m-coreai es una conversión de formato del checkpoint de embeddings cl-nagoya/ruri-v3-70m, un modelo de recuperación semántica y embeddings para japonés. El trabajo lo publica el usuario masahiroid y no introduce ningún ajuste fino nuevo: se limita a exportar los pesos originales al formato Apple Core AI (`*.aimodel`) en precisión F32, con pooling medio consciente de la máscara y normalización L2 ya integrados en el grafo exportado.

El modelo resuelve el problema de ejecutar un encoder de recuperación japonés dentro del ecosistema Core AI de Apple, orientado a scripts standalone sobre Apple Silicon. Frente al checkpoint original en PyTorch, la conversión fija formas estáticas y tamaño de lote 1, con una entrada de 128 tokens, lo que simplifica el despliegue pero recorta la ventana de contexto que ofrecía el modelo de origen.

Es relevante para desarrolladores que necesiten generar embeddings de búsqueda en local sobre macOS sin depender de PyTorch en tiempo de inferencia, y que acepten la limitación de 128 tokens por pasada. La validación numérica reportada es muy alta (diferencia absoluta máxima de 2,09e-07 y similitud coseno mínima de 0,999999999999 frente al checkpoint original), lo que indica una conversión fiel en el rango de entrada probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder estilo ModernBERT (heredada de ruri-v3-70m) |
| Parametros totales | no disponible (modelo base de 70M según nomenclatura) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens en la exportación (formas fijas); el checkpoint original soporta contextos más largos |
| Tipos de cuantizacion | F32 únicamente; el autor indica explícitamente que no es cuantización de 4 bits |
| Idiomas soportados | Japonés principalmente; validado también con entradas en inglés y entrada vacía |
| Licencia | Apache-2.0 (pesos); MIT para el código de conversión y runtime |
| Formato de pesos | Apple Core AI (`*.aimodel`), datos guardados sin checkpoints pickle |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del checkpoint cl-nagoya/ruri-v3-70m, un encoder de la familia ModernBERT orientado a embeddings de recuperación en japonés. Esta publicación no entrena ni ajusta el modelo: convierte directamente los pesos del checkpoint fuente en la revisión `07a8b0aba47d29d2ca21f89b915c1efe2c23d1cc` y conserva el pooling medio consciente de la máscara y la normalización L2 dentro del grafo exportado. No se dispone de detalles sobre el corpus de entrenamiento original, el número de tokens ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta ficha es puramente de despliegue: exportación a Core AI con formas estáticas (`input_ids` y `attention_mask` de `[1, 128]`), lote de 1 y ejecución en GPU sobre macOS 27.2 con `coreai-core==1.0.0b3`, exportado mediante `coreai-torch==0.4.3`. Se incluyen scripts de reproducción (`prepare.py`, `common.py`, `build.py`, `sources.json`) y un `provenance.json` que fija el checkpoint de origen. El autor advierte que no es un paquete Core ML y que no reclama mejoras de calidad, robustez ni velocidad frente al original.

## Capacidades

- Generación de embeddings de texto para recuperación y búsqueda semántica en japonés.
- Soporte de los prefijos de recuperación originales: `検索クエリ: ` para consultas y `検索文書: ` para documentos.
- Salida de vectores de dimensión 384 con normalización L2 aplicada en el propio modelo.
- Pooling medio consciente de la máscara, de modo que el padding no contamina el embedding.
- Procesamiento de entradas en inglés y de entrada vacía, según la validación incluida.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No dispone de modo de pensamiento ni de etiquetas think.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.

## Casos de uso

- Búsqueda semántica en corpus japoneses: indexar documentos con el prefijo `検索文書: ` y consultar con `検索クエリ: ` para recuperar pasajes relevantes mediante similitud coseno sobre vectores de 384 dimensiones.
- Motor de recuperación local en aplicaciones macOS: al ejecutarse como `*.aimodel` sobre Apple Silicon con Core AI, permite integrar búsqueda semántica en apps de escritorio sin empaquetar PyTorch.
- Deduplicación y agrupamiento de textos cortos en japonés: calcular embeddings de títulos, asuntos o fragmentos de hasta 128 tokens y agrupar por distancia para detectar duplicados.
- Clasificación de tickets o correos por similitud: comparar la representación de una consulta entrante con prototipos de categorías previamente embebidos, útil en flujos de soporte en japonés.
- Filtrado previo en pipelines RAG: usar el modelo como recuperador de primera etapa sobre fragmentos cortos y delegar la generación a un LLM separado, aprovechando la latencia baja de un encoder de 70M.
- Prototipado e investigación de recuperación en japonés: los vectores de validación incluidos (`*_validation_vectors.npz`) y `validation.json` permiten verificar la fidelidad de la conversión antes de adoptarla en un experimento.
- Búsqueda en bases de conocimiento internas con documentos troceados: dado el límite de 128 tokens, encaja con indexación de pasajes cortos y no con documentos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (como MMLU, JMTEB o similares) en la información disponible. La única métrica reportada es la fidelidad de la conversión frente al checkpoint original en PyTorch:

| Metrica | Valor |
|---|---|
| Diferencia absoluta máxima de salida | 2,0861626e-07 |
| Similitud coseno mínima | 0,999999999999 |
| Casos validados | Prefijos de recuperación en japonés, texto japonés, inglés y entrada vacía |
| Throughput y latencia | no disponible |

## Requisitos de hardware

- Ejecución sobre Apple Silicon con macOS 27.2 y `coreai-core==1.0.0b3`; el autor valida ejecución en GPU.
- El tamaño del repositorio es de 0,3 GB, coherente con pesos F32 de un modelo de 70M de parámetros.
- VRAM/unified memory estimada: no disponible de forma explícita; por tamaño de pesos, el orden de magnitud es de unos pocos cientos de MB en F32.
- GPU recomendadas: no disponible; el runtime objetivo es Apple Silicon, no se mencionan A100, H100 ni RTX 4090.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el paquete es específico de Core AI.
- Dependencias declaradas: `numpy`, `huggingface_hub`, `transformers==4.57.3`; entorno de conversión con PyTorch 2.14.1, NumPy 1.26.4, coremltools 9.0 y MLX 0.32.4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| masahiroid/ruri-v3-70m-coreai | 70M (aprox.) | 128 tokens (fijo) | Core AI F32 | Apache-2.0 (pesos), MIT (código) | Conversión para Apple Silicon |
| cl-nagoya/ruri-v3-70m | 70M (aprox.) | Mayor que 128 según model card de origen | PyTorch/safetensors | Apache-2.0 | Checkpoint original, sin formas fijas |
| masahiroid/ruri-v3-70m-mlx | 70M (aprox.) | no disponible | MLX | Apache-2.0 (pesos) | Misma conversión para MLX |
| masahiroid/ruri-v3-70m-coreml | 70M (aprox.) | no disponible | Core ML | Apache-2.0 (pesos) | Misma conversión para Core ML |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto recortada a 128 tokens con formas fijas y lote 1; los textos más largos se truncan, lo que puede degradar la recuperación de documentos extensos.
- El autor declara explícitamente que no reclama mejoras de calidad, robustez ni velocidad respecto al checkpoint original.
- Es una conversión de formato, no un modelo nuevo: hereda los sesgos y limitaciones del checkpoint cl-nagoya/ruri-v3-70m, sobre los que no se aporta información.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de recuperaciones irrelevantes si se omiten los prefijos `検索クエリ: ` y `検索文書: `.
- El soporte multilingüe está validado solo con entradas en inglés y vacías; el uso principal es japonés y no se documentan otros idiomas.
- Dependencia de un runtime en versión beta (`coreai-core==1.0.0b3`) y de macOS 27.2, lo que limita la portabilidad y la estabilidad en producción.
- El helper síncrono está pensado para scripts standalone; dentro de un bucle de eventos asíncrono existente hay que adaptar la corrutina `predict` en lugar de anidar `asyncio.run`.
- El autor recomienda revisar el código Python incluido antes de ejecutarlo.
- Licencia Apache-2.0 para los pesos y MIT para el código, sin restricciones comerciales adicionales declaradas; conviene verificar los términos del checkpoint de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/ruri-v3-70m-coreai
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-70m
- Revisión del checkpoint de origen: https://huggingface.co/cl-nagoya/ruri-v3-70m/tree/07a8b0aba47d29d2ca21f89b915c1efe2c23d1cc
- Conversión MLX: https://huggingface.co/masahiroid/ruri-v3-70m-mlx
- Conversión Core ML: https://huggingface.co/masahiroid/ruri-v3-70m-coreml
