# mradermacher/defender-1.1-26b-GGUF

## Resumen

mradermacher/defender-1.1-26b-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo base blackboxai-org/defender-1.1-26b, un modelo de lenguaje de 26.070.385.152 parametros (aproximadamente 26B) orientado a codigo y ciberseguridad y entrenado solo para ingles. El trabajo de cuantizacion lo publica mradermacher, un autor conocido en el ecosistema Hugging Face por generar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo resuelve el problema de ejecutar un modelo de 26B en hardware local o de gama consumidora mediante cuantizaciones de 2 a 8 bits.

El repositorio incluye 12 variantes GGUF que van desde Q2_K (11,0 GB) hasta Q8_0 (27,9 GB), ademas de dos suplementos multimodales mmproj (f16 y Q8_0), lo que indica que el modelo base incorpora capacidad de vision. La relevancia inmediata radica en que permite desplegar un modelo especializado en ciberseguridad y programacion en entornos donde no es viable servir los pesos completos en bf16 (unos 52 GB solo en pesos). El repo ocupa 190,5 GB en total y registra 2.781 descargas y 0 likes en el momento de la consulta.

Los metadatos no declaran licencia, pipeline ni listado de idiomas en la ficha del Hub; la model card del modelo base solo indica el idioma ingles. La cuantizacion se publico el 24 de diciembre de 2026 y el modelo base es blackboxai-org/defender-1.1-26b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el modelo base es de transformers; se infiere transformer, sin confirmar) |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y suplementos mmproj f16 y Q8_0; el autor indica que existe una version con imatrix (pesos ponderados) en mradermacher/defender-1.1-26b-i1-GGUF |
| Idiomas soportados | ingles (segun la model card del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (transformers como libreria declarada; repositorio tambien etiquetado como transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base blackboxai-org/defender-1.1-26b. Los metadatos del Hub solo confirman que es un modelo de 26.070.385.152 parametros, de libreria transformers, etiquetado como `code` y `cybersecurity`, y con componente multimodal (presencia de ficheros mmproj, que en GGUF se usan para modelos con proyeccion de vision). No consta si es un transformer denso o MoE, ni el numero de capas, dimensiones de atencion, tipo de activacion o mecanismo de posicionamiento.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset o si se aplicaron fases de RLHF/DPO) ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Esta ficha corresponde unicamente a la cuantizacion en GGUF, por lo que el trabajo tecnico documentado es el proceso de cuantizacion de mradermacher (quantize_version 2, tensor quantisation activada, conversion tipo HF y cuantizaciones en formatos K y IQ), no el entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (el repositorio esta etiquetado como `conversational`).
- Generacion y asistencia de codigo: el modelo esta etiquetado con `code`, lo que sugiere soporte para tareas de programacion y analisis de codigo.
- Aplicaciones de ciberseguridad: etiquetado con `cybersecurity`, orientado a tareas del ambito (analisis, auditoria, explicaciones tecnicas) segun inferencia a partir de la etiqueta, sin detalle en la informacion disponible.
- Capacidad multimodal: la existencia de ficheros mmproj (f16 y Q8_0) indica soporte de proyeccion de imagenes en el modelo base, no documentado en detalle en la model card.
- Compatible con endpoints: el repositorio esta etiquetado como `endpoints_compatible`.
- No se documenta tool calling, uso como agente, modo thinking ni soporte de audio en la informacion proporcionada.

## Casos de uso

- Asistencia de ciberseguridad en local: el modelo esta etiquetado como cybersecurity y puede desplegarse con quantizaciones Q4_K_S (16,2 GB) o Q5_K_M (20,0 GB) para analizar informes, explicar vulnerabilidades y redactar resumenes tecnicos en entornos con requisitos de confidencialidad donde no se permite enviar datos a APIs externas.
- Analisis y generacion de codigo: el etiquetado `code` permite emplearlo en revision de codigo, explicacion de funciones y generacion de snippets. Con Q4_K_M (17,6 GB) se obtiene un punto de equilibrio razonable entre calidad y huella de memoria para un modelo de 26B.
- Revision de configuraciones y scripts de infraestructura: puede integrarse en flujos de revision de IaC o scripts de shell para detectar patrones inseguros, con la ventaja de ejecutarse completamente offline.
- Educacion y formacion en seguridad: por su tamano y su enfoque, es util como modelo servido mediante llama-server o Ollama para preguntas y explicaciones en nebulosas de seguridad sin depender de servicios cloud.
- Procesamiento de capturas o diagramas de arquitectura (si se confirma el soporte multimodal): los ficheros mmproj permiten alimentar imagenes junto con texto para describir diagramas de red o capturas de pantalla de herramientas, aunque este punto no esta documentado en detalle en la model card.
- Despliegue perimetral en estaciones de trabajo con GPU de consumo: las variantes Q3_K_M (13,8 GB) o IQ4_XS (14,9 GB) caben en GPUs de 16 GB como la RTX 4080/5080 o en configuraciones mixtas CPU+GPU, permitiendo un asistente dedicado para tareas de codigo y seguridad en equipos individuales.
- Evaluacion comparativa de cuantizaciones: al ofrecer un espectro desde Q2_K hasta Q8_0, el repositorio sirve para estudiar el impacto de la cuantizacion en tareas de codigo y seguridad sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos GGUF, sin contar overhead de contexto ni KV cache): Q2_K ≈ 11,0 GB; Q3_K_S ≈ 12,7 GB; Q3_K_M ≈ 13,8 GB; Q3_K_L ≈ 14,3 GB; IQ4_XS ≈ 14,9 GB; Q4_K_S ≈ 16,2 GB; Q4_K_M ≈ 17,6 GB; Q5_K_S ≈ 18,7 GB; Q5_K_M ≈ 20,0 GB; Q6_K ≈ 23,6 GB; Q8_0 ≈ 27,9 GB. Si se usa multimodal, anadir aproximadamente 0,4 GB (mmproj Q8_0) o 0,7 GB (mmproj f16).
- GPUs recomendadas: modelos de datacenter como A100 40/80 GB, H100 para Q6_K/Q8_0 con contexto amplio; L40S (48 GB) o A6000 (48 GB) como opcion intermedia.
- Cabe en GPU de consumo: la RTX 4090 (24 GB) puede ejecutar Q6_K con margen ajustado; la RTX 3090 (24 GB) igual. En GPUs de 16 GB (RTX 4080, 4080 Super, 5080) solo caben variantes hasta IQ4_XS/Q3_K_L con contexto corto. En 12 GB se requiere Q2_K o descarga parcial a CPU con offload.
- Opciones de despliegue: llama.cpp, llama-server, Ollama (importando el GGUF), LM Studio, y cualquier cliente compatible con GGUF. El autor sugiere consultar los READMEs de TheBloke sobre el uso de GGUF y la concatenacion de ficheros multiparte.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Se recomienda ademas consultar la version con imatrix (mradermacher/defender-1.1-26b-i1-GGUF) para cuantizaciones ponderadas de mayor calidad en los mismos tamanos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| defender-1.1-26b-GGUF (este repo) | ~26B | no disponible | codigo y ciberseguridad | no disponible | GGUF, 12 cuantizaciones + mmproj |
| blackboxai-org/defender-1.1-26b (modelo base) | ~26B | no disponible | codigo y ciberseguridad | no disponible | pesos completos en el Hub (formato transformers) |
| mradermacher/defender-1.1-26b-i1-GGUF | ~26B | no disponible | codigo y ciberseguridad | no disponible | GGUF con imatrix (pesos ponderados) |
| Alternativas de 24-32B (por ejemplo, familias tipo Qwen de 32B o Mixtral de 8x7B) | 24-32B | no disponible | codigo generalista | no disponible | GGUF y safetensors |

No hay datos de benchmarks ni comparativas publicadas en la informacion disponible para equiparar rendimiento frente a modelos de tamano similar.

## Limitaciones y advertencias

- Licencia no declarada: ni el repo GGUF ni la model card del modelo base indican licencia, por lo que el uso comercial queda sin autorizacion explicita y requiere confirmacion del autor original antes de produccion.
- Solo ingles: la model card del modelo base declara `language: en`, sin soporte declarado de castellano ni otros idiomas.
- Contexto desconocido: no se indica la longitud de contexto, por lo que no debe asumirse una ventana grande; es un riesgo para conversaciones multifase o documentos extensos.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad; en tareas de ciberseguridad, cualquier salida tecnica (comandos, exploits, CVE) debe verificarse manualmente.
- Cuantizacion: las variantes Q2_K y Q3 tienen calidad reducida por diseno; el autor marca Q3_K_M como "lower quality" y Q4_K_S/Q4_K_M como recomendados. Para tareas sensibles se recomienda Q5_K_M o superior.
- Multimodalidad no documentada en la ficha: la presencia de mmproj indica soporte, pero no se detallan arquitectura de vision, resolucion de imagen ni calidad.
- Repositorio pesado: 190,5 GB de tamano total; descargar solo los ficheros GGUF necesarios para evitar consumir espacio innecesariamente.
- Sin likes ni datos de uso publicados: apenas hay senales de adopcion o validacion de la comunidad, lo que incrementa la incertidumbre sobre la calidad real del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/defender-1.1-26b-GGUF
- Pagina de descarga del autor para este modelo: https://hf.tst.eu/model#defender-1.1-26b-GGUF
- Variante con imatrix: https://huggingface.co/mradermacher/defender-1.1-26b-i1-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/defender-1.1-26b
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa que soporta el trabajo del autor: https://www.nethype.de/
