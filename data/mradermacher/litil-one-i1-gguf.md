# mradermacher/LiTiL-One-i1-GGUF

## Resumen

LiTiL-One es un modelo de lenguaje de 27.320 millones de parámetros (27,3B) desarrollado por el laboratorio litillabs y orientado específicamente al dominio jurídico: contratos, redlining, razonamiento agéntico y tool calling. Esta ficha describe la versión cuantizada en GGUF publicada por mradermacher bajo el identificador `mradermacher/LiTiL-One-i1-GGUF`, que incluye cuantizaciones con imatrix (i1) desde Q2_K hasta Q6_K, además de un fichero imatrix para generar cuantizaciones propias. El modelo base es `litillabs/LiTiL-One`, del que se derivan tanto estas cuantizaciones ponderadas como las estáticas del repositorio hermano.

La relevancia de esta publicación radica en que permite ejecutar localmente un modelo de 27B especializado en tareas legales con requisitos de memoria que van desde unos 11,3 GB en Q2_K hasta 22,5 GB en Q6_K, lo que lo hace viable en GPUs de consumo de gama alta con suficiente VRAM. Los tags de la model card indican soporte para contexto largo, razonamiento, tool calling y capacidades agénticas, así como una posible base arquitectónica Qwen 3.5 (tag `qwen3_5`), aunque este extremo no se detalla en la documentación disponible.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos. No obstante, la información publicada sobre arquitectura, datos de entrenamiento, idiomas y benchmarks es muy limitada: la model card se centra en los aspectos de cuantización y no documenta el proceso de entrenamiento del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag `qwen3_5` sugiere base Qwen 3.5) |
| Parámetros totales | 27.320.697.856 (27,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (tag `long-context`) |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; fichero imatrix |
| Idiomas soportados | inglés (campo `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. El tag `qwen3_5` en la model card apunta a que LiTiL-One podría estar construido sobre una arquitectura de la familia Qwen 3.5, y el recuento de parámetros (27,3B) es consistente con un transformer denso de ese orden de magnitud, pero no se confirma ni el tipo de atención, ni si emplea mezcla de expertos, ni innovaciones como decodificación especulativa o atención lineal.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Los tags `legal`, `contracts`, `redlining`, `agentic`, `tool-calling`, `reasoning` y `long-context` indican el enfoque del ajuste, presumiblemente orientado a tareas jurídicas y flujos agénticos, pero sin cifras que lo respalden. La model card de esta versión cuantizada se limita a describir el proceso de cuantización con imatrix llevado a cabo por mradermacher.

## Capacidades

- Generación de texto y razonamiento, con especialización declarada en el dominio jurídico (contratos y redlining).
- Tool calling / function calling, según los tags de la model card.
- Flujos agénticos y razonamiento multi-paso (tags `agentic` y `reasoning`).
- Procesamiento de contexto largo (tag `long-context`), aunque la longitud exacta no está documentada.
- Capacidades multilingües limitadas: el campo `language` solo declara inglés.
- Posible soporte de visión: la model card de mradermacher indica que se trata de un modelo de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio estático `mradermacher/LiTiL-One-GGUF`.
- No se documentan modo thinking explícito, audio ni otras modalidades.

## Casos de uso

- Revisión y redlining de contratos: el modelo puede analizar cláusulas, proponer modificaciones y justificar cambios en un flujo de revisión legal asistida, aprovechando su ajuste específico en contratos y redlining.
- Asistente jurídico interno para despachos: consultas multi-turno sobre documentación contractual con contexto largo, ejecutado localmente en GGUF para mantener la confidencialidad de los documentos del cliente.
- Automatización de extracción y resumen de obligaciones contractuales: procesamiento por lotes de contratos para generar resúmenes estructurados de plazos, penalizaciones y condiciones, con despliegue en llama.cpp o vLLM.
- Agentes de revisión documental con tool calling: integración en pipelines donde el modelo invoca herramientas de búsqueda, cálculo de fechas o consulta a bases de datos jurídicas antes de emitir una recomendación.
- Generación de borradores de cláusulas y respuestas a requerimientos: redacción asistida de textos legales a partir de plantillas y contexto aportado, con revisión humana posterior obligatoria.
- Despliegue en infraestructura propia con requisitos moderados: al caber en GPUs de consumo en cuantizaciones Q4_K_M (17,1 GB) o IQ4_XS (15,6 GB), permite prototipar asistentes legales en estaciones de trabajo sin depender de la nube.
- Evaluación comparativa de modelos legales en investigación: las cuantizaciones i1 con imatrix permiten estudiar la degradación de calidad por nivel de cuantización en tareas de razonamiento jurídico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin caché KV): aproximadamente 11,3 GB en i1-Q2_K; 12,9-13,8 GB en IQ3_S a Q3_K_M; 15,6-17,4 GB en IQ4_XS a Q4_1; 19,1-19,7 GB en Q5_K_S/M; 22,5 GB en Q6_K.
- La caché KV para contexto largo añade memoria adicional no cuantificada en estos tamaños; con contexto extendido conviene reservar varios GB extra.
- GPU recomendadas: A100 40/80 GB y H100 para despliegue concurrente con contexto largo; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K en un solo dispositivo; RTX 3090 (24 GB) con las mismas opciones; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) limitadas a cuantizaciones IQ3 o Q4 pequeñas y contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o superiores; en GPUs de 16 GB con IQ3_S o Q4_K_S a costa de calidad y contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM o TGI requerirían los pesos originales en safetensors del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiTiL-One (esta ficha, GGUF i1) | 27,3B | no disponible | Apache 2.0 | GGUF en HF | Especializado en legal, tool calling y agentes |
| Modelo base litillabs/LiTiL-One | 27,3B | no disponible | Apache 2.0 | safetensors en HF | Pesos originales sin cuantizar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre modelos comparables en la documentación proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La documentación disponible no detalla sesgos conocidos del modelo; al estar entrenado principalmente en inglés y en el dominio legal, es probable un sesgo hacia jurisdicciones y terminología anglosajonas, aunque no se confirma.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en dominio jurídico: las salidas no deben considerarse asesoramiento legal sin revisión humana.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- Longitud de contexto: el tag `long-context` no viene acompañado de una cifra verificable; conviene validar empíricamente el contexto efectivo antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Las cuantizaciones de menor tamaño (Q2_K, IQ3_XXS) degradan la calidad; para tareas jurídicas se recomienda Q4_K_M o superior.
- La model card advierte de que es un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático; verificar su disponibilidad antes de asumir capacidades multimodales.
- No hay información publicada sobre evaluación de seguridad, filtros de contenido ni robustez frente a prompt injection, aspecto relevante en despliegues agénticos.

## Enlaces

- Repositorio Hugging Face de esta versión: https://huggingface.co/mradermacher/LiTiL-One-i1-GGUF
- Modelo base: https://huggingface.co/litillabs/LiTiL-One
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/LiTiL-One-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#LiTiL-One-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
