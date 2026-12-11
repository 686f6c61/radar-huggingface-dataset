# mradermacher/cellgemma-e4b-GGUF

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional, desarrollado originalmente por Google y distribuido en formato GGUF por mradermacher. Está construido sobre la arquitectura Gemma y entrenado específicamente para tareas de transcriptómica de célula única (single-cell), predicción de perturbaciones genéticas y análisis de expresión génica. El modelo resuelve el problema de aplicar modelos de lenguaje de gran escala a datos biológicos estructurados, un ámbito donde los LLM generalistas rinden por debajo de lo esperado.

El modelo cuenta con 7.730.531.626 parámetros totales (aproximadamente 7,7 mil millones) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial e investigación. Esta versión concreta es una cuantización estática en formato GGUF generada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo imposible con los pesos originales en precisión completa.

La relevancia de esta ficha radica en que combina un modelo de dominio científico con un formato de despliegue accesible. El repositorio ocupa 77,8 GB e incluye múltiples niveles de cuantización desde Q2_K hasta f16, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria según el caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma), segun modelo base google/cellgemma-e4b |
| Parametros totales | 7.730.531.626 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales del modelo base no incluidos en este repo |

## Arquitectura y entrenamiento

El modelo base google/cellgemma-e4b pertenece a la familia Gemma, por lo que emplea una arquitectura transformer decoder-only. La información disponible no detalla el número exacto de capas, dimensiones ocultas ni el mecanismo de atención específico. El sufijo "e4b" sugiere una variante de eficiencia dentro de la familia, aunque la model card no confirma esta interpretación ni documenta el proceso de entrenamiento.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Los tags del repositorio (biology, single-cell, transcriptomics, perturbation-prediction, gene-expression) indican que el entrenamiento o el ajuste fino se orientó a datos de expresión génica y experimentos de perturbación celular. Esta versión GGUF es una conversión estática de los pesos originales mediante herramientas de cuantización, sin reentrenamiento adicional.

## Capacidades

- Análisis de datos de transcriptómica de célula única (single-cell RNA-seq).
- Predicción de perturbaciones genéticas y sus efectos sobre la expresión génica.
- Modelado de expresión génica y tareas relacionadas con biología molecular computacional.
- Generación de texto en inglés sobre contenido científico y biológico.
- Procesamiento de entradas estructuradas propias del dominio biológico (según los tags del modelo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Predicción de efectos de perturbaciones génicas: el modelo puede estimar cómo responde el perfil de expresión de una célula ante un knockout o sobreexpresión génica, útil en cribados CRISPR in silico para priorizar experimentos de laboratorio.
- Análisis exploratorio de datos scRNA-seq: integrado en pipelines de bioinformática para interpretar matrices de expresión y generar hipótesis sobre poblaciones celulares o genes marcadores.
- Investigación en biología de sistemas: modelado de relaciones gen-regulación y ayuda en la interpretación de resultados de experimentos de transcriptómica a gran escala.
- Asistencia en diseño experimental: generación de hipótesis sobre qué perturbaciones merecen validación experimental, reduciendo costes de cribado.
- Docencia y formación en bioinformática: despliegue local en entornos educativos gracias a las cuantizaciones Q4 que caben en GPU de consumo.
- Prototipado de herramientas científicas: al estar en GGUF y bajo Apache 2.0, se puede integrar en aplicaciones de investigación con llama.cpp u Ollama sin dependencias de servicios en la nube, preservando la confidencialidad de datos genómicos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~4,7 GB; Q4_K_M ~5,6 GB; Q6_K ~6,5 GB; Q8_0 ~8,4 GB; f16 ~15,6 GB (tamaños de archivo del repositorio, que sirven como cota inferior de memoria).
- GPU recomendadas: para Q4_K_M basta una GPU con 8 GB de VRAM (por ejemplo RTX 3060 Ti, RTX 4060); para Q8_0 se recomienda 10-12 GB (RTX 3080, RTX 4070); para f16 se necesita 16 GB o más (RTX 4080, RTX 4090, A100).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 con GPUs de gama media-alta; la variante f16 requiere gama alta.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La librería indicada es transformers, pero al ser GGUF el uso principal es mediante llama.cpp y derivados.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| cellgemma-e4b (este, GGUF) | 7,73 B | no disponible | Biologia / single-cell | Apache 2.0 | GGUF |
| google/cellgemma-e4b (original) | 7,73 B | no disponible | Biologia / single-cell | Apache 2.0 | safetensors |
| mradermacher/cellgemma-e4b-i1-GGUF | 7,73 B | no disponible | Biologia / single-cell | Apache 2.0 | GGUF (imatrix) |

La alternativa más directa es la versión original de Google en safetensors (mayor precisión pero mayor requisito de memoria) y la variante i1-GGUF del mismo autor, que emplea cuantización con imatrix y suele ofrecer mejor calidad por tamaño que las cuantizaciones estáticas. No se dispone de información sobre otros modelos de dominio biológico comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está garantizado.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos biológicos podría heredar sesgos de las bases de datos de origen (infrarrepresentación de ciertas poblaciones o tejidos).
- Riesgo de alucinación inherente a los modelos generativos: las predicciones biológicas deben validarse experimentalmente y no deben tomarse como resultados definitivos.
- No se especifica la longitud de contexto, lo que impide planificar su uso con secuencias largas de forma fiable.
- Aunque la licencia es Apache 2.0, conviene revisar el enlace de licencia de Google (ai.google.dev/gemma/apache_2) para confirmar términos de uso comercial.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar la calidad de forma notable en tareas científicas sensibles; se recomienda Q4_K_M o superior para uso en producción.
- No hay información sobre tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su disponibilidad.
- El repositorio es una cuantización de terceros; la responsabilidad sobre la calidad del modelo recae en el modelo base de Google.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/cellgemma-e4b-GGUF
- Modelo base original: https://huggingface.co/google/cellgemma-e4b
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/cellgemma-e4b-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#cellgemma-e4b-GGUF
- Enlace de licencia Gemma/Apache 2.0: https://ai.google.dev/gemma/apache_2
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
