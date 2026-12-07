# mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-i1-GGUF

## Resumen

Cyber-Tiel-Neuromancer-27B-A3B-i1-GGUF es la colección de cuantizaciones GGUF con calibración imatrix del modelo base ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B, publicada por mradermacher. El modelo original es un transformer de arquitectura MoE (mezcla de expertos) con 26.213.016.704 parámetros totales, derivado de la familia Qwen3.5-MoE y sometido a un proceso de poda de expertos (expert pruning). Está orientado a tareas de ciberseguridad, coding agéntico y uso conversacional sin restricciones de alineación (abliterated/uncensored).

La relevancia de esta ficha radica en que el repositorio de mradermacher no contiene el modelo en precisión completa, sino un conjunto de cuantizaciones de 10,0 GB a 21,7 GB que permiten ejecutar un MoE de ~26B parámetros en hardware de consumo. La licencia MIT del modelo base facilita su uso comercial, aunque las implicaciones de la variante abliterated requieren cautela en producción.

El modelo soporta inglés y chino, incluye capacidades multimodales (visión, según la model card del cuantizador) y está etiquetado para flujos agénticos de programación y análisis de seguridad. Esta ficha describe tanto la arquitectura del modelo base como las particularidades de las cuantizaciones i1 publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con poda de expertos, derivado de la familia Qwen3.5-MoE |
| Parametros totales | 26.213.016.704 (~26,2B) |
| Parametros activos | no disponible (etiqueta A3B sugiere ~3B activos, sin confirmación oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (calibradas con imatrix) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1); safetensors en el modelo base |
| Tamano del repo | 206,8 GB (incluye todas las cuantizaciones) |
| Modelo base | ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B |
| Etiquetas destacadas | moe, pruned, expert-pruning, abliterated, uncensored, agentic-coding, cybersecurity |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 26,2 mil millones de parámetros totales y un subconjunto activo por token (la nomenclatura A3B apunta a unos 3B activos, aunque no se confirma en la información disponible). La etiqueta "pruned" y "expert-pruning" indica que se han eliminado expertos del modelo original de la familia Qwen3.5-MoE para reducir el cómputo y el tamaño manteniendo parte de la capacidad. La variante "abliterated" implica que se ha eliminado o reducido la capa de rechazo alineado, de ahí la etiqueta "uncensored".

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card del cuantizador no aporta detalles de entrenamiento; únicamente documenta el proceso de cuantización con imatrix (fichero de calibración de 0,4 GB) y la lista de cuantizaciones generadas. La innovación técnica principal de este repositorio es precisamente la cuantización i1 con imatrix, que mejora la perplejidad frente a cuantizaciones estáticas de igual tamaño.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y coding agéntico (etiqueta agentic-coding): soporte para flujos multi-paso.
- Ciberseguridad: análisis de vulnerabilidades, interpretación de tráfico y asistencia en tareas de seguridad ofensiva/defensiva.
- Capacidades multimodales: la model card del cuantizador indica que es un modelo de visión y remite los ficheros mmproj al repositorio estático.
- Uso sin restricciones de alineación (abliterated/uncensored): responde a peticiones que modelos alineados rechazarían.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue en infraestructuras tipo TGI o vLLM compatibles.
- No se confirma soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Análisis de seguridad ofensiva en laboratorio: el modelo puede asistir en la redacción de exploits, revisión de configuraciones y análisis de vulnerabilidades en entornos controlados, gracias a su orientación a ciberseguridad y ausencia de rechazo.
- Auditoría de código en pipelines CI/CD: con la cuantización i1-Q4_K_M (16,2 GB) puede integrarse en un runner con GPU para revisar pull requests y detectar patrones inseguros, aprovechando su perfil de coding agéntico.
- Asistente de programación local sin censura: útil para desarrolladores que necesitan respuestas sobre técnicas dual-use (fuzzing, reversing, criptografía) que modelos alineados bloquean.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: la cuantización i1-IQ4_XS (14,3 GB) o i1-Q4_K_S (15,2 GB) cabe en una RTX 4090 y permite inferencia local de un MoE de 26B.
- Investigación en alineación y seguridad: la variante abliterated sirve como referencia para estudiar el comportamiento de modelos sin capa de rechazo y comparar con versiones alineadas.
- Procesamiento de documentación técnica bilingüe inglés-chino: traducción y resumen de manuales de seguridad o código comentado en ambos idiomas.
- Experimentación con cuantizaciones: el fichero imatrix (0,4 GB) permite a investigadores generar sus propias cuantizaciones calibradas para dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: desde ~10 GB (i1-Q2_K) hasta ~22 GB (i1-Q6_K) para los pesos; añadir overhead de contexto KV cache (no cuantificado en la información disponible).
- GPU recomendadas: RTX 4090 (24 GB) para i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M e i1-Q5_K_S; A100 40/80 GB o H100 para cuantizaciones altas y contextos largos.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo las cuantizaciones Q3 (11,6-13,8 GB) con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; para servidores, vLLM o TGI si soportan el formato GGUF del modelo (no confirmado).
- Latencia y throughput: no disponible. Al ser un MoE con ~3B activos (según nomenclatura), se espera un throughput superior al de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cyber-Tiel-Neuromancer-27B-A3B (este) | 26,2B totales, ~3B activos (no confirmado) | no disponible | MIT | GGUF i1, safetensors | MoE podado, abliterated, orientado a ciberseguridad |
| Qwen3.5-MoE (familia base) | no disponible | no disponible | no disponible | safetensors | Modelo original del que deriva, alineado |
| Modelos densos de ~27B (p. ej. Gemma 2 27B) | 27B | no disponible | no disponible | safetensors, GGUF | Denso, sin poda de expertos; mayor coste por token |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a características estructurales.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica filtros de seguridad, por lo que puede generar contenido dañino, ilegal o éticamente problemático. No apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación en tareas de ciberseguridad: las respuestas sobre vulnerabilidades o exploits pueden ser plausibles pero incorrectas; requieren validación manual.
- La poda de expertos puede degradar capacidades respecto al modelo base original; no hay benchmarks que cuantifiquen esta pérdida.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificación empírica.
- Licencia MIT permite uso comercial, pero el despliegue de un modelo sin alineación conlleva responsabilidad legal y reputacional para el operador.
- El repositorio incluye todas las cuantizaciones (206,8 GB); descargar solo el fichero necesario para evitar consumo excesivo de disco.
- La fecha de creación del repositorio (2026-12-04) es futura respecto a la información habitual; verificar la integridad de los ficheros antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Cyber-Tiel-Neuromancer-27B-A3B-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
