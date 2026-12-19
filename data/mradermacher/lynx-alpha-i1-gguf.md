# mradermacher/LYNX-ALPHA-i1-GGUF

## Resumen

LYNX-ALPHA-i1-GGUF es la versión cuantizada en formato GGUF, generada por mradermacher, del modelo base alphalabz/LYNX-ALPHA, un modelo de lenguaje especializado en seguridad ofensiva y defensiva. El modelo está orientado a tareas de red teaming, pentesting, análisis de malware, OSINT, ingeniería de detección (Sigma, MITRE ATT&CK) y análisis de cadenas de explotación de vulnerabilidades (CVE). La model card lo etiqueta como "uncensored" y lo vincula a la familia Qwen 3.5, con 8.953.803.264 parámetros (aproximadamente 9 mil millones).

Este repositorio concreto ofrece cuantizaciones con imatrix (etiquetadas como i1) en un rango que va desde IQ1_S (2,8 GB) hasta Q6_K (7,5 GB), lo que permite ejecutar el modelo en hardware de consumo con distintas relaciones calidad/tamaño. El repo también incluye un archivo imatrix para que otros usuarios puedan generar sus propias cuantizaciones. La licencia es Apache 2.0 y el modelo está entrenado únicamente en inglés.

La relevancia de esta ficha radica en que LYNX-ALPHA es un modelo de nicho para profesionales de la seguridad que necesitan un asistente local, sin censura y con conocimiento específico de dominio, ejecutable en estaciones de trabajo con GPU consumer. El repositorio acumula 3.442 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, según tags del repo) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); repo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna más allá de la etiqueta "qwen3.5" y el campo `library_name: transformers`. Los metadatos del Hub indican que el modelo base es alphalabz/LYNX-ALPHA, con 8.953.803.264 parámetros totales. No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones técnicas.

El dataset asociado en los metadatos es `alphalabz/cve-exploitability-chain`, lo que sugiere un entrenamiento orientado a razonamiento sobre cadenas de explotación de vulnerabilidades. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. La etiqueta "uncensored" indica que el modelo no ha sido sometido a un filtrado de seguridad restrictivo, algo coherente con su orientación a red teaming y pentesting.

## Capacidades

- Generación de texto especializada en seguridad ofensiva y defensiva.
- Razonamiento sobre cadenas de explotación de vulnerabilidades (CVE), según el dataset de entrenamiento.
- Red teaming y pentesting: generación de hipótesis de ataque, reconocimiento y análisis de superficie.
- Análisis de malware (etiqueta `malware-analysis`).
- OSINT (inteligencia de fuentes abiertas).
- Ingeniería de detección: generación de reglas Sigma y mapeo a MITRE ATT&CK.
- Tareas de blue team y detección.
- Capacidad de visión: la model card indica que es un "vision model" y que los archivos mmproj, si existen, están en el repositorio estático (mradermacher/LYNX-ALPHA-GGUF).
- Modelo "uncensored": sin filtros de seguridad restrictivos, lo que facilita consultas de seguridad sin rechazos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles explícitamente en la información proporcionada.
- Multilingüe: solo inglés (campo `language: en`).

## Casos de uso

- Red teaming asistido en local: el modelo puede generar hipótesis de ataque, enumerar vectores y proponer cadenas de explotación sobre un objetivo autorizado, ejecutándose en una estación de trabajo con GPU consumer gracias a las cuantizaciones de 4-6 GB.
- Pentesting con reconocimiento y OSINT: el modelo puede resumir y correlacionar información de fuentes abiertas sobre un objetivo (dominios, servicios, tecnologías) y proponer siguientes pasos de enumeración, manteniendo los datos sensibles fuera de la nube.
- Ingeniería de detección (blue team): generación de reglas Sigma y mapeo de técnicas a MITRE ATT&CK a partir de descripciones de incidentes o de telemetría, útil para equipos SOC que quieren borradores rápidos antes de revisión humana.
- Análisis de malware y triaje: el modelo puede asistir en la interpretación de indicadores, cadenas de ejecución y comportamiento sospechoso, como primer nivel de triaje antes de un análisis más profundo con herramientas dedicadas.
- Análisis de exploitability de CVEs: dado un CVE y contexto de un activo, el modelo puede razonar sobre la cadena de explotabilidad (vector de entrada, requisitos, impacto) apoyándose en el dataset `cve-exploitability-chain` con el que fue entrenado.
- Formación y simulación en ciberseguridad: generación de escenarios de ataque, preguntas de evaluación y explicaciones técnicas para entrenar a analistas, sin depender de servicios externos.
- Asistente local para investigadores que necesitan consultas sin censura sobre técnicas de ataque y defensa, evitando que proveedores cloud rechacen consultas legítimas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, solo pesos): desde ~2,8 GB (IQ1_S) hasta ~7,5 GB (Q6_K). Hay que añadir el overhead de contexto KV cache, que depende de la longitud de contexto (no disponible en la información).
- Cuantizaciones recomendadas por el autor de las cuantizaciones: Q4_K_M (5,7 GB, "fast, recommended") y Q4_K_S (5,5 GB, "optimal size/speed/quality").
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, las cuantizaciones Q4-Q6 caben en GPUs consumer con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: sí, en el rango Q4-Q6 con 8-12 GB de VRAM; las cuantizaciones IQ1-IQ3 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repo base (alphalabz/LYNX-ALPHA) es compatible con transformers. No se mencionan vLLM ni TGI para la versión GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables explícitamente mencionados en la información proporcionada. Como referencia estructural, el modelo comparte tamaño (~9 B) y familia (Qwen 3.5) con otros modelos de ~8-9 B, pero no se han proporcionado métricas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| LYNX-ALPHA-i1-GGUF | ~8,95 B | no disponible | apache-2.0 | Seguridad ofensiva/defensiva, uncensored | GGUF (este repo) y base en HF |
| Alternativas de ~9 B de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de seguridad restrictivos, por lo que puede generar contenido ofensivo o peligroso. Su uso debe restringirse a entornos autorizados (pentesting con contrato, red teaming interno, formación).
- Riesgo de alucinación: como cualquier LLM de ~9 B, puede inventar CVEs, técnicas, comandos o referencias. En seguridad, una alucinación puede traducirse en un comando destructivo o en una recomendación incorrecta; se requiere validación humana.
- Idioma: solo inglés. No hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto: no disponible en la información, lo que impide planificar tareas que requieran ventanas largas (por ejemplo, análisis de logs extensos) sin verificación previa.
- Licencia Apache 2.0: permite uso comercial, pero el carácter "uncensored" y la orientación a seguridad ofensiva trasladan al usuario la responsabilidad legal y ética del uso.
- Cuantizaciones de baja precisión (IQ1, IQ2, Q2_K): el propio autor advierte de calidad muy baja ("for the desperate", "very low quality"); no son aptas para producción.
- Capacidad de visión: la model card menciona que es un modelo de visión, pero los archivos mmproj no están en este repositorio sino en el estático; hay que descargarlos por separado para usar la modalidad de imagen.
- No se han publicado benchmarks: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta la selección objetiva en producción.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/LYNX-ALPHA-i1-GGUF
- Repositorio estático de cuantizaciones: https://huggingface.co/mradermacher/LYNX-ALPHA-GGUF
- Modelo base: https://huggingface.co/alphalabz/LYNX-ALPHA
- Dataset de entrenamiento: https://huggingface.co/datasets/alphalabz/cve-exploitability-chain
- Página de resumen del modelo (mradermacher): https://hf.tst.eu/model#LYNX-ALPHA-i1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del colaborador nicoboss: https://huggingface.co/nicoboss
- Empresa patrocinadora: https://www.nethype.de/
