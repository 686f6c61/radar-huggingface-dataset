# mradermacher/LYNX-ALPHA-GGUF

## Resumen

LYNX-ALPHA-GGUF es la versión cuantizada en formato GGUF del modelo LYNX-ALPHA, publicado por el usuario mradermacher a partir del modelo base alphalabz/LYNX-ALPHA. Se trata de un modelo de lenguaje de aproximadamente 8.950 millones de parámetros, orientado específicamente a tareas de ciberseguridad: seguridad ofensiva, red teaming, pruebas de penetración, OSINT, análisis de malware, detección defensiva (blue team), ingeniería de detección con reglas Sigma y mapeo a MITRE ATT&CK. Los metadatos lo etiquetan como derivado de la familia Qwen 3.5 y como "uncensored", es decir, sin las restricciones de rechazo habituales en modelos alineados.

El modelo está entrenado o ajustado con el dataset alphalabz/cve-exploitability-chain y se distribuye bajo licencia Apache 2.0, con soporte únicamente para inglés. Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: asistentes especializados en análisis de vulnerabilidades, cadenas de explotación y detección defensiva, empaquetados en cuantizaciones GGUF que permiten ejecutarlo en hardware de consumo.

Esta ficha describe la variante GGUF de mradermacher, que ofrece cuantizaciones desde Q2_K (3,9 GB) hasta f16 (18,0 GB), además de complementos multimodales mmproj en Q8_0 y f16, lo que sugiere capacidades de visión en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, según etiquetas del autor); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; complementos mmproj en Q8_0 y f16; variantes con imatrix en el repo LYNX-ALPHA-i1-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors/transformers); repo de 83,0 GB en total |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta "qwen3.5" incluida por el autor, que indica que el modelo base pertenece a la familia Qwen 3.5. Con 8,95 mil millones de parámetros, se sitúa en la categoría de modelos de ~9B, un tamaño habitual en transformers densos. La presencia de ficheros mmproj (multi-modal supplement) en las cuantizaciones indica que el modelo base incorpora un codificador multimodal, presumiblemente de visión.

El ajuste del modelo base alphalabz/LYNX-ALPHA se realizó sobre el dataset alphalabz/cve-exploitability-chain, orientado a cadenas de explotabilidad de CVE. No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset, ni si se aplicaron técnicas de RLHF o DPO. La etiqueta "uncensored" sugiere que se evitó o revirtió el alineamiento de seguridad convencional, algo coherente con su orientación a seguridad ofensiva. Esta ficha corresponde a la cuantización GGUF realizada por mradermacher, que no modifica la arquitectura del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, con orientación a dominios de ciberseguridad.
- Razonamiento sobre vulnerabilidades y cadenas de explotación (CVE), según el dataset de ajuste.
- Soporte declarado para tareas de seguridad ofensiva: red teaming, pruebas de penetración y OSINT.
- Análisis de malware y asistencia en ingeniería de detección defensiva (blue team).
- Generación de reglas Sigma y mapeo de técnicas a MITRE ATT&CK.
- Capacidades multimodales (visión) inferidas de la presencia de ficheros mmproj en el repositorio GGUF; el alcance exacto no está documentado.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones sensibles de seguridad.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Análisis de vulnerabilidades y priorización de CVE: el modelo puede ayudar a evaluar cadenas de explotabilidad de vulnerabilidades concretas, apoyándose en su ajuste sobre el dataset cve-exploitability-chain, para decidir qué parches aplicar primero en un entorno corporativo.
- Red teaming asistido: generación de hipótesis de ataque, enumeración de vectores y guiones de prueba en ejercicios de seguridad autorizados, aprovechando su orientación ofensiva y su comportamiento sin censura.
- Ingeniería de detección (blue team): redacción de reglas Sigma y correlación con técnicas MITRE ATT&CK para construir detecciones en un SIEM, tarea para la que el modelo está explícitamente etiquetado.
- Análisis de malware en laboratorio aislado: asistencia en la interpretación de comportamiento sospechoso y extracción de indicadores, ejecutando el modelo en local con cuantizaciones Q4_K_M o Q5_K_M (5,7-6,6 GB) en una GPU de consumo.
- OSINT y reconocimiento: resumen y estructuración de información pública sobre infraestructuras y organizaciones en investigaciones de seguridad, con el modelo desplegado vía llama.cpp u Ollama sin dependencia de la nube.
- Formación y concienciación en seguridad: simulación de escenarios de ataque y explicación de técnicas a analistas junior, aprovechando que el modelo no rechaza contenido técnico sensible.
- Análisis de capturas o diagramas: si se confirma la capacidad de visión mediante los ficheros mmproj, el modelo podría interpretar capturas de herramientas de seguridad o diagramas de red en tareas de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización): Q2_K ~3,9 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,7 GB; Q3_K_L ~5,0 GB; IQ4_XS ~5,3 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,7 GB; Q5_K_S ~6,4 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB. Añadir ~0,7-1,0 GB si se usa el complemento multimodal mmproj.
- GPU recomendadas: para cuantizaciones Q4/Q5, cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); para Q8_0, 12 GB o más; para f16, 24 GB (RTX 3090/4090, A5000) o A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q6_K en GPUs de 8-12 GB; Q8_0 en GPUs de 12-16 GB; f16 requiere 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repo también incluye variantes con imatrix (LYNX-ALPHA-i1-GGUF) para mejor calidad por bit. vLLM y TGI no consumen GGUF directamente, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LYNX-ALPHA-GGUF (este) | ~8,95B | No disponible | Ciberseguridad (ofensiva y defensiva), uncensored | Apache 2.0 | GGUF en Hugging Face |
| Modelos base Qwen 3.5 de tamaño similar | ~8-9B (según familia) | No disponible | Propósito general | Según variante | Hugging Face |
| Modelos generalistas de ~8B (p. ej. Llama 3.1 8B) | 8B | 128K (Llama 3.1 8B) | Propósito general con alineamiento | Llama Community License | Hugging Face, GGUF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de LYNX-ALPHA frente a estas alternativas; la comparación se limita a parámetros, enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica los filtros de rechazo habituales, por lo que puede generar contenido ofensivo o peligroso; su uso debe restringirse a entornos autorizados y con supervisión.
- Riesgo de alucinación: como todo modelo de ~9B, puede inventar CVE, técnicas MITRE o reglas Sigma incorrectas; toda salida técnica debe validarse.
- Idioma: solo inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado en seguridad ofensiva puede estar sujeto a legislación local; la responsabilidad recae en el usuario.
- Al ser una cuantización GGUF, las versiones de baja precisión (Q2_K, Q3_K) degradan la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio y Q8_0 para máxima calidad.
- No hay información sobre tool calling, agentes ni benchmarks; no debe asumirse su soporte en producción sin pruebas previas.
- El repositorio ocupa 83 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LYNX-ALPHA-GGUF
- Modelo base: https://huggingface.co/alphalabz/LYNX-ALPHA
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/LYNX-ALPHA-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#LYNX-ALPHA-GGUF
- Dataset de ajuste: alphalabz/cve-exploitability-chain (referenciado en la model card)
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
