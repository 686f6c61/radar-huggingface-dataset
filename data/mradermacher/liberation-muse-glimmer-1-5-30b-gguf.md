# mradermacher/Liberation-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Liberation-Muse-Glimmer-1.5-30B-GGUF es la coleccion de cuantizaciones en formato GGUF publicada por mradermacher a partir del modelo TeskesLab/Liberation-Muse-Glimmer-1.5-30B. Se trata de un modelo conversacional derivado mediante tecnicas de abliteration (eliminacion de rechazos) a partir de la familia Muse-Glimmer 1.5, orientado a casos de uso sin censura con capacidades de razonamiento y multimodales. El repositorio concentra cuantizaciones estaticas (no imatrix) desde Q2_K hasta Q8_0, ademas de dos suplementos multimodales mmproj.

El modelo pesa 27.854.794.240 parametros segun los metadatos del Hub (unos 27,85 mil millones, comercializado como serie 30B), lo que lo situa en la categoria de modelos densos de gran tamano utilizables en hardware profesional y, en cuantizaciones bajas, en estaciones con multiples GPU de consumo. El repo tiene un tamano total de 197,5 GB al agregar todas las variantes.

Esta ficha resulta relevante para desarrolladores que necesitan ejecutar modelos de ~28B sin censura en entornos locales con llama.cpp u Ollama, y que quieran evaluar el compromiso exacto entre calidad, tamano en disco y VRAM requerida en funcion de la cuantizacion elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); mmproj Q8_0 y f16 para multimodal |
| Idiomas soportados | en, pt, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (los originales subyacentes en safetensors segun la libreria transformers del Hub) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base TeskesLab/Liberation-Muse-Glimmer-1.5-30B: no se especifica si es un transformer denso, MoE u otra variante, ni el numero de capas, dimensiones o mecanismos de atencion. Los metadatos indican 27.854.794.240 parametros de pesos completos y la etiqueta "multimodal", coheren con la presencia de ficheros mmproj en las cuantizaciones.

Tampoco se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Las etiquetas del repo indican "abliteration", "uncensored" y "reasoning": esto sugiere que el checkpoint deriva de un modelo base con alineacion eliminada parcialmente mediante abliteration, y que conserva capacidades de razonamiento, aunque no se aportan detalles tecnicos del procedimiento. Este repositorio es una cuantizacion generada con quantize_version 2 y output_tensor_quantised 1, sin pesos imatrix (los imatrix se distribuyen en un repo aparte).

## Capacidades

- Generacion de texto conversacional en ingles, portugues y chino.
- Razonamiento multi-paso, segun la etiqueta "reasoning" del modelo.
- Capacidad multimodal: el repo incluye ficheros mmproj (Q8_0 y f16) que habilitan entrada de imagen cuando se cargan junto al modelo.
- Comportamiento sin censura y con rechazos reducidos, segun las etiquetas "uncensored" y "abliteration".
- Codigo y matematicas: no se documenta soporte explicito en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo de pensamiento explicito: no disponible (no se mencionan etiquetas think).
- Endpoints compatibles, segun la etiqueta "endpoints_compatible".

## Casos de uso

- Inferencia local en workstation con una o dos GPU de consumo: usar Q4_K_M o Q4_K_S con llama.cpp, Ollama o Jan permite ejecutar un modelo de ~28B en 24-48 GB de VRAM con buena calidad.
- Asistente conversacional sin filtros editoriales: el abliteration reduce los rechazos en conversaciones de roleplay, escritura creativa o debates, por lo que encaja en entornos donde se requiere menor censura del modelo.
- Procesamiento de imagenes y preguntas visuales: cargando el mmproj junto con el GGUF en llama.cpp o en un servidor compatible se puede hacer VQA, descripcion de imagenes o extraccion de contenido visual.
- Despliegue en servidores sin GPU de alta gama: cuantizaciones Q2_K (~10,8 GB) o Q3_K_S (~12,6 GB) permiten servir el modelo en una sola GPU de 16-24 GB o en CPU con offload parcial.
- Aplicaciones multilingues en ingles, portugues y chino: prompts en esos idiomas sin necesidad de traduccion previa, siempre con la cautela de idiomas limitados.
- Razonamiento y borradores en pipelines internos: usar el modelo en modo "thinking" implicito (si el base lo soporta) para generar analisis previos o resumenes antes de pasarlos a un modelo mas pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar overhead de contexto ni KV cache):
  - Q2_K: ~10,8 GB.
  - Q3_K_S: ~12,6 GB.
  - Q3_K_M: ~13,8 GB.
  - Q3_K_L: ~14,8 GB.
  - IQ4_XS: ~15,4 GB.
  - Q4_K_S: ~16,2 GB.
  - Q4_K_M: ~17,0 GB.
  - Q5_K_S: ~19,4 GB.
  - Q5_K_M: ~19,9 GB.
  - Q6_K: ~23,0 GB.
  - Q8_0: ~29,7 GB.
  - Suplementos mmproj: 2,2 GB (Q8_0) y 3,9 GB (f16), adicionales cuando se usa multimodal.
- GPU recomendadas: para Q4_K_M y superiores, una RTX 4090 (24 GB) funciona en Q4 y Q5_K_S; para Q6_K y Q8_0 conviene una A6000 (48 GB), L40S (48 GB), A100 40/80 GB o H100.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con cuantizaciones Q4_K_S, Q4_K_M, Q5_K_S y Q5_K_M (con margen justo), y en RTX 3090 con las mismas opciones. Para Q2_K y Q3_K_S hay margen en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, KoboldCpp; tambien servidores compatibles con la API de OpenAI segun la etiqueta endpoints_compatible. La modelo card referencia READMEs de TheBloke para uso de GGUF particionados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liberation-Muse-Glimmer-1.5-30B-GGUF | 27,85 B | No disponible | Apache-2.0 | GGUF | Cuantizaciones estaticas de un modelo con abliteration y multimodal. Idiomas en, pt, zh. |
| TeskesLab/Liberation-Muse-Glimmer-1.5-30B | 27,85 B | No disponible | Apache-2.0 | safetensors (transformers) | Modelo base del que se derivan estas cuantizaciones. |
| mradermacher/Liberation-Muse-Glimmer-1.5-30B-i1-GGUF | 27,85 B | No disponible | Apache-2.0 | GGUF (imatrix) | Variante con cuantizaciones imatrix/weighted para mayor calidad a igual tamano. |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- La abliteration o uncensoring reduce los rechazos pero no elimina los sesgos del modelo base; puede generar contenido sensible o inapropiado en produccion sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los modelos de ~28B sin benchmarks publicados pueden fallar en tareas factuales.
- Solo se listan ingles, portugues y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto no se especifica: asumir ventanas cortas hasta verificarlo en el modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base podria tener terminos adicionales no recogidos aqui; conviene revisar el LICENSE del repo original TeskesLab/Liberation-Muse-Glimmer-1.5-30B.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Los ficheros mmproj son necesarios para multimodal; sin ellos el modelo funciona solo como LLM.
- El tamano total del repo (197,5 GB) lo hace poco adecuado para descargas masivas; conviene bajarse solo la cuantizacion deseada.
- No hay informacion sobre tool calling, agentes ni soporte de codigo, por lo que no debe asumirse sin validacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Liberation-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B
- Variante imatrix: https://huggingface.co/mradermacher/Liberation-Muse-Glimmer-1.5-30B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Liberation-Muse-Glimmer-1.5-30B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
