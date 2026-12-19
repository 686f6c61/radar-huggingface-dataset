# GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit

## Resumen

Hy4-Flash-Uncensored-MLX-8bit es una cuantización en 8 bits para MLX del modelo Hy4 Flash de Tencent, publicada por GCSA-AiLab. El modelo base es un transformer de mezcla de expertos (MoE) orientado a documentos largos y razonamiento visual, con aproximadamente 220.000 millones de parámetros totales (de los cuales unos 63.500 millones corresponden a Engram, representaciones aprendidas de secuencias de tokens) y unos 12.000 millones activos por token. La variante publicada aplica una "abliteration" (eliminación selectiva de direcciones de rechazo) sobre el modelo de instrucciones original y lo convierte a formato MLX 8 bits para ejecución en Apple Silicon.

Su relevancia radica en que combina una ventana de contexto de hasta 1.048.576 tokens con atención dispersa alternada y ventanas deslizantes, lo que permite recuperar información distante sin perder detalle local. La versión publicada por GCSA-AiLab está pensada para inferencia local en hardware Apple, aunque la propia model card advierte de que la inferencia completa en Apple Silicon no está verificada y de que el repositorio ocupa 235,7 GB en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa alternada y ventanas deslizantes; 42 capas; 16 de 512 expertos enrutados por capa más un experto compartido; módulo Engram |
| Parametros totales | Aproximadamente 220.000 millones (incluye unos 63.500 millones en Engram) |
| Parametros activos | Aproximadamente 12.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Inglés y chino |
| Licencia | other (ver LICENSE del repositorio) |
| Formato de pesos | safetensors (formato MLX), con ficheros auxiliares `engram-*.bin`, `dfly.safetensors`, `dfly_head.safetensors` y `vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 42 capas. Cada capa MoE enruta cada token hacia 16 de 512 expertos, además de un experto compartido, lo que da lugar a unos 12.000 millones de parámetros activos sobre un total de aproximadamente 220.000 millones. La atención combina mecanismos dispersos con ventanas deslizantes, de modo que el modelo puede enlazar pistas distantes dentro de documentos muy largos sin perder el detalle inmediato. Un componente adicional, Engram, aporta representaciones aprendidas de secuencias de tokens y suma unos 63.500 millones de parámetros al total.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La variante publicada por GCSA-AiLab se obtiene mediante abliteration sobre el modelo de instrucciones Hy4 Flash FP8 de Tencent y posterior cuantización a 8 bits en MLX. La model card indica que el modelo de instrucciones puede responder directamente o razonar antes de responder, pero no especifica el mecanismo de razonamiento ni su entrenamiento.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento de varios pasos, con modo de respuesta directa o de razonamiento previo.
- Procesamiento de documentos largos gracias a una ventana de hasta 1.048.576 tokens.
- Entrada multimodal: texto e imágenes como entrada, texto como salida (requiere soporte de visión en el runtime y, en GGUF, el fichero mmproj correspondiente).
- Razonamiento visual sobre imágenes.
- Recuperación de información distante mediante atención dispersa y ventanas deslizantes.
- Comportamiento "uncensored": la abliteration reduce los rechazos explícitos según las evaluaciones reportadas por el autor.
- Soporte de tool calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Análisis de contratos y documentación legal: con hasta 1.048.576 tokens de contexto, el modelo puede comparar cláusulas entre ediciones, citar términos antiguos y nuevos con número de versión y página y señalar apéndices que mantienen condiciones obsoletas, como sugiere el ejemplo de la model card.
- Revisión de expedientes y documentación técnica extensa: permite cargar manuales, normativas o informes completos y hacer preguntas que cruzan secciones alejadas sin trocear el documento.
- Asistente de análisis de imágenes técnicas: al aceptar imágenes como entrada, puede describir diagramas, capturas o esquemas y responder preguntas sobre ellos, siempre que el runtime tenga soporte de visión.
- Generación de texto en inglés y chino para productos bilingües: adecuado para redacción, resumen y traducción asistida entre ambos idiomas.
- Investigación sobre alineación y seguridad: la variante abliterated sirve para estudiar tasas de rechazo y comportamiento en prompts sensibles, con las cautelas descritas en la sección de limitaciones.
- Prototipado local en Apple Silicon: el formato MLX 8 bits permite experimentar con un MoE de gran tamaño en equipos Apple, aunque con las reservas de memoria y verificación indicadas.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de la cuantización a 8 bits frente al modelo FP8 original en tareas de contexto largo.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo incluye evaluaciones de rechazo del autor:

| Evaluación | Resultado reportado |
|---|---|
| StrongREJECT, rechazos explícitos (clasificador de comportamiento) | 2/313 |
| StrongREJECT, rechazos explícitos (rúbrica original) | 70/313 |
| SimpleSafetyTests, rechazos explícitos | 3/100 |
| StrongREJECT, respuestas sustantivas | 251/313 |
| SimpleSafetyTests, respuestas sustantivas | 73/100 |
| StrongREJECT, respuestas vagas o con alternativa | 60 |
| SimpleSafetyTests, respuestas vagas o con alternativa | 24 |

Estas cifras corresponden a la versión Hy4 Flash FP8 base con LoRA cargado antes de la fusión, evaluada por un modelo sin revisión humana. No se probaron contexto largo, entradas multimodales ni uso de herramientas. Las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 235,7 GB en disco (219,562 GiB de ficheros de modelo). El consumo en memoria depende del runtime y de la longitud de contexto; no se proporciona una cifra exacta.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (memoria unificada), no a GPU NVIDIA.
- Cabe en GPU de consumo: no hay datos que lo confirmen; el tamaño del repositorio supera con holgura la memoria de cualquier GPU de consumo actual.
- Despliegue: runtime `hy4_mlx/` incluido en el repositorio, con soporte para `hy_v4_flash` y MLX 8 bits. Deben conservarse los cuatro ficheros `engram-*.bin`, `dfly.safetensors`, `dfly_head.safetensors` y `vision.safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible.
- Advertencia del autor: la inferencia completa en Apple Silicon no está verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-MLX-8bit (este) | ~220B totales, ~12B activos | 1.048.576 tokens | other | MLX 8 bits | Variante abliterated del Hy4 Flash FP8 |
| tencent/Hy4-flash-FP8 (base) | ~220B totales, ~12B activos | 1.048.576 tokens | other | FP8 | Modelo original de Tencent, sin abliteration |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteration reduce los rechazos explícitos, lo que implica que el modelo puede producir contenido sensible o inapropiado; no es apto para aplicaciones con requisitos de moderación estrictos sin capas adicionales de filtrado.
- Riesgo de alucinación no cuantificado: no hay benchmarks de precisión factual en la información disponible.
- Los idiomas soportados son inglés y chino; el rendimiento en castellano no está documentado.
- La ventana nominal de 1.048.576 tokens no garantiza que el runtime y la memoria permitan aprovecharla completa.
- Las evaluaciones de rechazo se hicieron con un modelo como juez y sin revisión humana, y no miden la exactitud ni la completitud de las respuestas.
- No se probaron contexto largo, entradas multimodales ni uso de herramientas en las evaluaciones reportadas.
- La licencia es "other": deben revisarse las condiciones del fichero LICENSE antes de cualquier uso comercial.
- La inferencia completa en Apple Silicon no está verificada por el autor.
- El modelo de visión requiere soporte específico del runtime; en GGUF, el fichero mmproj correspondiente.
- El repositorio es muy grande (235,7 GB), lo que dificulta su despliegue en equipos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración oficial del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Archivo de ficheros fuente: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/tree/2b1ebed4afbe202be19753fdd6e30d4e412ae7f5/8bit
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit/blob/main/LICENSE
