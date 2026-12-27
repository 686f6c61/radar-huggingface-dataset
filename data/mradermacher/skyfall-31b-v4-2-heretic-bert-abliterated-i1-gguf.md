# mradermacher/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-i1-GGUF

## Resumen

Skyfall-31B-v4.2-Heretic-BERT-Abliterated-i1-GGUF es un conjunto de cuantizaciones en formato GGUF creado por mradermacher a partir del modelo Skyfall-31B-v4.2-Heretic-BERT-Abliterated (hf92739), un modelo de lenguaje de aproximadamente 31.353 millones de parámetros derivado de una variante "abliterada" con filtrado de seguridad eliminado mediante técnicas de abliteration y con un módulo o fase de tipo BERT aplicado sobre el modelo base.

El paquete ofrece cuantizaciones con imatrix (etiquetadas como i1) en un rango muy amplio de niveles de compresión, desde IQ1_S (~7 GB) hasta Q5_K_M y superiores, cubriendo desde entornos muy limitados de memoria hasta configuraciones de mayor fidelidad numérica. Esta variedad permite desplegar el modelo en GPUs de consumo, en CPU o en servidores con aceleración de gama alta mediante llama.cpp y runners compatibles con GGUF.

Su relevancia radica en que pone a disposición de la comunidad un modelo de 31B "sin censura" (abliterated/heretic) en un formato portable y ampliamente soportado, con licencia Apache 2.0 y compatibilidad declarada con endpoints. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es escasa, por lo que la ficha refleja únicamente lo constatado en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia de transformador de 31.352.980.480 parámetros totales según metadatos del Hub; variante derivada con modificación "BERT Abliterated" sobre el modelo base) |
| Parametros totales | 31.352.980.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, IQ3_M, Q6_K, IQ4_XS, Q5_K_M (y superiores listados en los quants del repositorio) |
| Idiomas soportados | inglés (según etiqueta `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado por mradermacher, conversion_type hf) |

## Arquitectura y entrenamiento

El modelo cuantizado es una conversión a GGUF del modelo base hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated, que a su vez es una variante abliterated/heretic del Skyfall-31B-v4.2. La model card no documenta la arquitectura interna (tipo de atención, número de capas, dimensiones ocultas, número de cabezas), la longitud de contexto ni si se emplea Mixture of Experts; el único dato concreto es el recuento total de parámetros de los pesos completos (31.352.980.480).

En cuanto a los datos, los tags de la model card citan cuatro conjuntos: mlabonne/harmful_behaviors, mlabonne/harmless_alpaca, heretic-org/Semantic-Harmless y heretic-org/Semantic-Harmful. Estos corresponden a corpus utilizados típicamente en procesos de abliteration o alineación selectiva, orientados a separar representaciones de contenido dañino frente a contenido inofensivo. No se indica el número de tokens de entrenamiento, la composición completa del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas. La cuantización se ha generado con pesos ponderados/imatrix, y la model card anota también las etiquetas internas `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y `nicoboss`.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` del repositorio.
- Desbloqueo de respuestas típicamente filtradas por alineación, al tratarse de un modelo "abliterated" / "heretic".
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Conversión apta para inferencia local con llama.cpp y runners compatibles con GGUF.
- Razonamiento, código, matemáticas, tool calling, uso de agentes, visión, audio o modo de pensamiento: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card solo declara inglés.
- Etiquetas think: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre abliteration y seguridad de LLM: evaluar hasta qué punto la eliminación de filtros de seguridad degrada o no capacidades generales, comparando las distintas cuantizaciones i1-IQX frente a los pesos completos del modelo base.
- Replicación académica del proceso heretic/abliterated: utilizar los datasets citados (harmful_behaviors, harmless_alpaca, Semantic-Harmless/Harmful) como referencia para reproducir o comparar el comportamiento del modelo.
- Despliegue en estaciones de trabajo con GPU de consumo: con Q4_K_M (~19,1 GB) o IQ4_XS (~17,0 GB) es posible ejecutar el modelo en GPUs de 24 GB (por ejemplo, RTX 4090 o A5000) en configuraciones ajustadas de contexto.
- Escenarios de memoria muy restringida: las variantes IQ1/IQ2 (entre ~7,0 y ~10,8 GB) permiten cargar el modelo en equipos modestos, aunque a costa de calidad; son útiles para pruebas exploratorias, no para producción.
- Generación de contenido sin filtros editoriales en contextos literarios o de escritura creativa, aprovechando la naturaleza abliterated del modelo.
- Creación de cuantizaciones propias: el repositorio incluye el fichero imatrix (~0,1 GB) para que terceros generen sus propios quants con la matriz de importancia.
- Evaluación comparativa de calidad entre cuantizaciones: el rango completo de variantes (desde IQ1_S hasta Q5_K_M y superiores) permite medir el efecto de la cuantización sobre calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada solo para el peso de los cuantizados: aproximadamente coincidente con el tamaño de fichero, más margen para KV cache y activaciones.
- Variantes muy agresivas: i1-IQ1_S (~7,0 GB), i1-IQ1_M (~7,6 GB), i1-IQ2_XXS (~8,7 GB), i1-IQ2_XS (~9,6 GB), i1-IQ2_S (~9,9 GB), i1-IQ2_M (~10,8 GB). Cargables en GPUs de 12 GB en configuración ajustada; también viables en RAM con CPU.
- Variantes de calidad baja-media: i1-Q2_K_S (~11,0 GB), i1-Q2_K (~11,8 GB), i1-IQ3_XXS (~12,4 GB), i1-IQ3_XS (~13,2 GB), i1-Q3_K_S (~13,8 GB), i1-IQ3_S (~13,9 GB), i1-IQ3_M (~14,2 GB), i1-Q3_K_M (~15,3 GB), i1-Q3_K_L (~16,5 GB). Cargables en GPUs de 16 GB (por ejemplo, RTX 4060 Ti 16 GB, A4000 16 GB) con contexto corto.
- Variantes medias: i1-IQ4_XS (~17,0 GB), i1-Q4_0 (~18,0 GB), i1-Q4_K_S (~18,0 GB), i1-Q4_K_M (~19,1 GB), i1-Q4_1 (~19,8 GB), i1-Q5_K_S (~21,8 GB). Cargables en GPUs de 24 GB (RTX 3090/4090, A5000) con contextos contenidos; la model card recomienda Q4_K_M como opción rápida y Q4_K_S como mejor relación tamaño/velocidad/calidad.
- Para contexto largo o cuantizaciones superiores (Q6_K, Q5_K_M, pesos completos), se recomiendan GPUs de 40 GB o 80 GB (A100, H100, A6000) o sharding entre varias GPUs.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, kobold.cpp) admiten directamente GGUF; vLLM y TGI requieren el modelo en formato Hugging Face (no el GGUF). La model card indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.
- El repositorio completo ocupa ~335,3 GB, lo que corresponde a la suma de todas las cuantizaciones; conviene descargar solo el fichero deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated-i1-GGUF (este) | 31.352.980.480 | no disponible | Apache 2.0 | GGUF (i1) | Cuantización comunitaria con imatrix; etiquetas heretic/abliterated; idioma inglés |
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated (base de hf92739) | 31.352.980.480 | no disponible | Apache 2.0 | safetensors / HF | Pesos completos que sirven de origen a esta cuantización |
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated-GGUF (quants estáticos de mradermacher) | 31.352.980.480 | no disponible | Apache 2.0 | GGUF (estáticos) | Alternativa sin imatrix; menor tamaño por fichero pero calidad típicamente inferior a los i1 |
| Otros modelos abliterated/heretic de ~30B | no disponible | no disponible | variable | GGUF / safetensors | No se proporcionan modelos comparables concretos en la información disponible |

No se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas.

## Limitaciones y advertencias

- Modelo abliterated/heretic: el filtrado de seguridad ha sido eliminado o reducido, por lo que puede generar contenido dañino o inapropiado; no debe desplegarse sin una capa de moderación adicional en entornos de cara al usuario.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como cualquier modelo de 31B sin datos de benchmarks verificados, el riesgo no puede cuantificarse.
- Datos de entrenamiento limitados en la model card: no se documentan tokens, composición ni técnicas de alineación, lo que dificulta auditar sesgos o procedencia.
- Idioma: la etiqueta declara únicamente inglés; el rendimiento en castellano u otros idiomas es desconocido.
- Contexto: se desconoce la longitud máxima; no asumir ventanas largas sin pruebas.
- Cuantizaciones de baja precisión (IQ1/IQ2/Q2) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate", "mostly desperate", "very low quality" o "lower quality".
- Licencia Apache 2.0: permite uso comercial con atribución, pero la licencia cubre el artefacto del repositorio; los pesos base y los datasets citados pueden tener condiciones adicionales no detalladas en la información disponible.
- El repositorio ocupa 335,3 GB, por lo que un clon completo puede ser inviable en disco de consumo; descargar solo la variante deseada.
- Tamaño de contexto y parámetros activos no documentados: no es posible planificar presupuestos exactos de memoria sin medir en el hardware objetivo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated
- Quants estáticos (sin imatrix): https://huggingface.co/mradermacher/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-GGUF
- Lista de descargas y visión general: https://huggingface.co/mradermacher/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-i1-GGUF (README de la model card)
