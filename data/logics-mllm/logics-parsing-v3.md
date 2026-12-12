# Logics-MLLM/Logics-Parsing-V3

## Resumen

Logics-Parsing-V3 es un modelo de visión-lenguaje (VLM) compacto de 0,8B parámetros desarrollado por Logics-MLLM (Alibaba) que extiende la familia Logics-Parsing desde el reconocimiento a nivel de página hasta el parseo estructurado de documentos largos. Su propuesta central es el modelado documental con estado recurrente: en lugar de exigir que todo el documento quepa en una única ventana de contexto, el modelo propaga un estado estructural compacto entre páginas, reconstruyendo de forma incremental un árbol documental coherente.

El modelo aborda tres problemas que los pipelines OCR tradicionales resuelven de forma fragmentada: la comprensión estructural global (jerarquía de encabezados, orden de lectura), el parseo local de alta granularidad (texto, fórmulas científicas, notación química, tablas) y la escalabilidad a documentos muy largos. Todo ello dentro de un único modelo end-to-end, sin necesidad de orquestar múltiples etapas.

Es relevante ahora porque combina un tamaño muy reducido (852.985.920 parámetros según los pesos en safetensors, repo de 1,8 GB) con resultados líderes en MPDocBench para parseo multipágina, lo que lo sitúa como una alternativa práctica para digitalización documental a gran escala con costes de inferencia bajos. La arquitectura declarada en los tags es qwen3_5, y el modelo se publica bajo el formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en qwen3_5 (tag del repo); modelado documental con estado recurrente entre páginas |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra oficial; la evaluacion se realiza con un ajuste de inferencia de 1M y documentos de hasta 50 paginas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Logics-Parsing-V3 es un VLM de 0,8B parámetros construido sobre la familia qwen3_5, según el tag del repositorio. Su innovación arquitectónica principal es el modelado documental con estado recurrente: el modelo mantiene y actualiza un estado estructural compacto que se propaga de página en página, de modo que la recuperación de estructura se realiza de forma incremental conforme crece la longitud del documento, sin requerir que la totalidad del contenido esté presente simultáneamente en la ventana de contexto.

El parseo es jerárquico y unificado: el modelo combina razonamiento estructural global con reconocimiento local fino para reconstruir la jerarquía del documento, incluyendo niveles de encabezado, fusión de elementos que cruzan páginas y asociación entre contenido visual y texto relacionado. Conserva además el soporte para layouts complejos y contenido especializado como fórmulas científicas y notación química, heredado de las versiones anteriores de la familia. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Parseo de documentos a nivel de página y de documento completo, con reconstrucción de la jerarquía (niveles de encabezado y orden de lectura).
- Fusión de elementos que se extienden a través de varias páginas, manteniendo la continuidad del texto truncado entre páginas.
- Asociación entre contenido visual (figuras, imágenes) y el texto relacionado dentro del documento.
- Reconocimiento de texto, tablas, fórmulas matemáticas y notación química.
- Procesamiento de documentos largos mediante estado recurrente, con calidad sostenida a medida que aumenta el número de páginas.
- Manejo de layouts complejos y documentos de distinta tipología y resolución.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling, agentes o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Digitalización masiva de archivos administrativos: el modelo puede procesar expedientes de decenas de páginas manteniendo la jerarquía de secciones y la continuidad del texto entre páginas, lo que permite generar índices y estructuras navegables sin post-procesado manual.
- Extracción estructurada de documentación técnica y manuales: gracias a la recuperación de jerarquía y a la asociación visual-texto, se pueden generar representaciones en Markdown o JSON con figuras vinculadas a sus referencias en el cuerpo del texto.
- Procesamiento de literatura científica: el soporte para fórmulas y notación química permite convertir PDFs de investigación en texto estructurado con ecuaciones preservadas, útil para bases de conocimiento científico.
- Construcción de pipelines RAG sobre corpus documentales: el parseo jerárquico y la fusión de elementos entre páginas producen chunks coherentes semánticamente, lo que mejora la calidad de la recuperación en sistemas de pregunta-respuesta sobre documentos.
- Análisis de contratos y documentación legal: la reconstrucción de encabezados y la continuidad de texto truncado facilitan la localización de cláusulas y anexos que cruzan páginas, con un modelo de 0,8B que reduce el coste por documento.
- Procesamiento de informes financieros y memorias anuales: documentos extensos con tablas, gráficos y secciones jerárquicas se pueden convertir en estructura tabular y textual explotable para análisis automatizado.
- Digitalización de documentación histórica o escaneada con layouts heterogéneos: la robustez frente a distintos tipos y resoluciones de documento permite abordar colecciones mixtas sin reentrenamiento.

## Benchmarks y rendimiento

La model card presenta resultados en tres conjuntos de evaluación, pero los valores numéricos se muestran únicamente en gráficos e imágenes, no en tablas de texto, por lo que no se dispone de cifras concretas que reproducir aquí.

| Benchmark | Resultado | Notas |
|---|---|---|
| MPDocBench (MPDocBench-Parse) | Mejor puntuación Overall entre los modelos comparados; liderazgo en Truncated Text Edit y Heading TEDS | Valores numéricos no disponibles en texto |
| OmniDocBench v1.6 | Resultados competitivos en texto, fórmulas, tablas y orden de lectura | Valores numéricos no disponibles en texto |
| MPDocBench-Long | Calidad más consistente que Unlimited-OCR al crecer la longitud, bajo ajuste de inferencia de 1M | Cinco rangos de longitud hasta 50 páginas, 50 secuencias por rango; valores numéricos no disponibles en texto |

No se han publicado resultados numéricos de benchmarks en formato texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.985.920 parámetros y pesos en safetensors de 1,8 GB, la inferencia en precisión reducida requiere del orden de 2-3 GB para los pesos; en fp16/bf16 se sitúa en torno a 1,7 GB solo para parámetros, más el coste del codificador visual y de las activaciones.
- GPU recomendadas: al ser un modelo de 0,8B, cabe holgadamente en GPUs de consumo; una RTX 4090, RTX 3090 o RTX 4080 son suficientes. Para despliegues de alto throughput, A100 o H100 permiten mayor paralelización y procesamiento por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, incluidas RTX 3060/4060 y superiores.
- Opciones de despliegue: el repo no detalla el stack de inferencia en la información disponible; al publicarse en safetensors y estar basado en qwen3_5, es esperable compatibilidad con frameworks de inferencia de VLMs, pero no se confirma en la información proporcionada. Soporte de llama.cpp, Ollama, vLLM o TGI: no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Parseo conjunto a nivel de documento | Fusión de elementos entre páginas | Asociación visual-texto | Recuperación de jerarquía | Licencia |
|---|---|---|---|---|---|---|
| Logics-Parsing-V3 | 0,8B | Sí | Sí | Sí | Sí | no disponible |
| MinerU2.5-Pro | no disponible | No | Sí | No | No | no disponible |
| MinerU2.5-Pro + MinerU-PoPo | no disponible | No | Sí | Sí | Sí | no disponible |
| Unlimited-OCR | no disponible | Sí | No | No | No | no disponible |

La comparativa de capacidades procede de la tabla incluida en la model card. No se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible, por lo que no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia en el repositorio antes de un despliegue en producción.
- No se especifican los idiomas soportados ni el grado de cobertura multilingüe, lo que impide garantizar calidad en documentos en castellano u otras lenguas distintas de las evaluadas.
- No se detalla la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos conocidos ni la representatividad de dominios documentales.
- Como todo modelo generativo, existe riesgo de alucinación en la transcripción de texto, tablas o fórmulas, especialmente en documentos con baja resolución o layouts atípicos; se recomienda validación posterior en flujos críticos.
- La ventana de contexto oficial no se declara numéricamente; el rendimiento en documentos muy largos se ha evaluado con un ajuste de inferencia de 1M, pero no se confirma el límite real del modelo.
- El estado recurrente entre páginas introduce dependencia del orden de procesamiento: errores acumulados en páginas tempranas pueden propagarse a la reconstrucción estructural de páginas posteriores.
- No se dispone de información sobre cuantizaciones soportadas ni sobre el stack de inferencia recomendado, lo que puede requerir trabajo de integración adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Logics-MLLM/Logics-Parsing-V3
- Página del proyecto: https://logics.alibaba-inc.com/parsing/
- Repositorio GitHub: https://github.com/alibaba/Logics-Parsing/tree/main?tab=readme-ov-file
- Demo en ModelScope: https://www.modelscope.cn/studios/Alibaba-DT/Logics-Parsing
- Informe técnico de Logics-Parsing-Omni: https://arxiv.org/pdf/2603.09677
- Referencia arXiv del modelo: arxiv:2603.09677
