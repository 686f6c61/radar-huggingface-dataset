# mradermacher/ThinkingCap-Qwen3.8-27B-i1-GGUF

## Resumen

ThinkingCap-Qwen3.8-27B-i1-GGUF es la distribucion en formato GGUF, con cuantizacion de tipo imatrix, del modelo bottlecapai/ThinkingCap-Qwen3.8-27B. Lo publica mradermacher, un cuantizador independiente conocido por generar versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas derivadas. El modelo base es un ajuste de Qwen3.8 de 27.320.697.856 parametros (aproximadamente 27,3 mil millones), orientado a un modo de razonamiento eficiente en tokens y etiquetado como modelo de vision.

La relevancia de esta ficha radica en que ofrece el modelo base en un rango amplio de cuantizaciones (desde i1-Q2_K de 11,0 GB hasta i1-Q6_K de 22,5 GB), lo que permite desplegarlo en hardware muy distinto, desde GPUs de consumo con 12-16 GB de VRAM hasta estaciones de trabajo con 24 GB o mas. El repositorio incluye tambien el fichero imatrix empleado para generar las cuantizaciones, lo que facilita producir variantes propias.

La licencia es Polyform Small Business 1.0.0, con acceso restringido mediante solicitud (gated) en el modelo base. El autor declara unicamente el idioma ingles y la libreria transformers, con compatibilidad con endpoints. El pipeline no esta especificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8; detalles no disponibles) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; ademas imatrix y cuantizaciones estaticas en el repositorio hermano |
| Idiomas soportados | en (ingles) |
| Licencia | Polyform Small Business 1.0.0 (etiquetada como "other", con acceso gated en el modelo base) |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su vinculacion con la familia Qwen3.8 y su naturaleza de transformer. El identificador de parametros (27,3 B) corresponde a un modelo denso, ya que no se declaran parametros activos ni estructura MoE. La model card del cuantizador no aporta datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Las etiquetas del repositorio (`token-efficient`, `efficient-thinking`) sugieren que el ajuste del modelo base esta orientado a reducir el coste en tokens del razonamiento, presumiblemente mediante modos de pensamiento mas compactos que los de modelos de razonamiento convencionales. El cuantizador indica que se trata de un modelo de vision, y que los ficheros mmproj, si existen, se encuentran en el repositorio de cuantizaciones estaticas. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte declarado para uso conversacional.
- Razonamiento con modo de pensamiento eficiente en tokens, segun las etiquetas `token-efficient` y `efficient-thinking`.
- Capacidades de vision, ya que la model card del cuantizador califica el modelo como "vision model" y remite a los ficheros mmproj del repositorio estatico.
- Compatibilidad con endpoints, segun la etiqueta `endpoints_compatible`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue local de un asistente conversacional en ingles: con la cuantizacion i1-Q4_K_M (16,9 GB) el modelo cabe en una GPU de 24 GB y permite mantener conversaciones multi-turno sin depender de APIs externas.
- Prototipado en estaciones de trabajo con una sola GPU: la variante i1-Q3_K_M (13,6 GB) o i1-IQ3_M (12,9 GB) permite ejecutar el modelo en tarjetas de 16 GB, util para evaluar su calidad antes de invertir en hardware mayor.
- Procesamiento de documentos con componente visual: al ser un modelo de vision, puede emplearse para tareas de comprension de imagenes y texto combinados, siempre que se descarguen los ficheros mmproj del repositorio estatico y se use un runtime compatible.
- Generacion de razonamiento con coste controlado: el enfoque de pensamiento eficiente en tokens resulta adecuado para pipelines donde el coste por token de salida es un factor critico, como clasificacion con justificacion o extraccion estructurada.
- Investigacion sobre cuantizacion: la disponibilidad del fichero imatrix y de 20 variantes de cuantizacion permite estudiar el impacto de la cuantizacion en la calidad del modelo sin necesidad de generarlas desde cero.
- Creacion de cuantizaciones propias: el imatrix incluido (0,1 GB) sirve como base para generar variantes adaptadas a requisitos especificos de tamano o velocidad.
- Evaluacion comparativa de modelos de 27 B: las distintas variantes permiten medir el equilibrio entre calidad, velocidad y consumo de memoria en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el contexto y los buffers del runtime. La variante i1-Q2_K ocupa 11,0 GB; i1-Q4_K_M, 16,9 GB; i1-Q6_K, 22,5 GB.
- GPU recomendadas: para i1-Q4_K_M o superiores, una RTX 4090 (24 GB) o una A100/H100 con 40-80 GB para contextos largos y mayor throughput. Para variantes Q3, una RTX 4080 (16 GB) o similar.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con cuantizaciones Q3 (12,4-13,6 GB) y en tarjetas de 24 GB con Q4_K_M o Q5 (16,9-19,6 GB). Las variantes Q2 (11,0 GB) caben en GPUs de 12 GB, con perdida de calidad esperada.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, KoboldCpp) son los entornos naturales para GGUF. Para el modelo base en safetensors, vLLM o TGI, aunque no se confirma compatibilidad en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Dependen del hardware, la cuantizacion y el runtime; las variantes Q4_0 y Q4_K_M se describen como "fast" en la model card, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-i1-GGUF | 27,3 B | no disponible | Polyform Small Business 1.0.0 | GGUF (20 variantes) | Vision, razonamiento eficiente en tokens, solo ingles |
| ThinkingCap-Qwen3.8-27B (base) | 27,3 B | no disponible | Polyform Small Business 1.0.0 (gated) | safetensors | Modelo original sin cuantizar |
| ThinkingCap-Qwen3.8-27B-GGUF (estatico) | 27,3 B | no disponible | Polyform Small Business 1.0.0 | GGUF estatico | Incluye ficheros mmproj para vision |

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo declara unicamente ingles como idioma soportado; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La licencia Polyform Small Business 1.0.0 no es una licencia de codigo abierto al uso: restringe el uso comercial a empresas por encima de cierto umbral de facturacion. Es imprescindible revisar el fichero LICENSE antes de un despliegue en produccion.
- El modelo base esta sujeto a acceso mediante solicitud (gated), con formulario de empresa, nombre y correo corporativo; esto puede condicionar la redistribucion y el uso en entornos corporativos.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar casos de uso con ventanas largas.
- Las cuantizaciones de baja precision (Q2, Q3) degradan la calidad; la propia model card advierte de que i1-Q4_0 es de "low quality" y recomienda IQ-quants sobre cuantizaciones no IQ de tamano similar.
- El soporte de vision requiere descargar ficheros mmproj adicionales del repositorio estatico y un runtime con soporte multimodal; no esta incluido en este repositorio.
- No se confirma el soporte de tool calling ni de flujos de agentes, lo que limita su uso en pipelines automatizados complejos sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ThinkingCap-Qwen3.8-27B-i1-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ThinkingCap-Qwen3.8-27B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ThinkingCap-Qwen3.8-27B-i1-GGUF
- Formulario de acceso al modelo base: https://docs.google.com/forms/d/e/1FAIpQLSdU8MyVP_mVx0_y55d6QCMXVyCKsQ6yg68KEqWm_EIptKB0Nw/viewform
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- nethype GmbH: https://www.nethype.de/
