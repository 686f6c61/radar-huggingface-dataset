# mradermacher/Cyber-Tiel-Coder-27B-A3B-i1-GGUF

## Resumen

Cyber-Tiel-Coder-27B-A3B-i1-GGUF es la versión cuantizada con imatrix del modelo Cyber-Tiel-Coder-27B-A3B, un transformer de tipo mixture-of-experts (MoE) con poda de expertos y orientación a programación agéntica y ciberseguridad. El modelo base lo desarrolla ManniX-ITA, mientras que las cuantizaciones GGUF las produce mradermacher. El identificador "A3B" indica que, sobre un total de 26.213.016.704 parámetros (aproximadamente 26,2 mil millones), solo una fracción reducida se activa por token, lo que reduce el coste computacional en inferencia.

El modelo base deriva de la familia Qwen3.5-MoE (etiqueta qwen35moe) y ha sido sometido a poda de expertos y a un proceso de "abliteration" que elimina los mecanismos de rechazo, dando lugar a una variante sin censura (uncensored). Está especializado en tareas de código agéntico y seguridad informática, con soporte declarado para inglés y chino. La licencia es MIT, lo que facilita su uso comercial.

Esta ficha describe la variante GGUF cuantizada, que incluye un conjunto amplio de cuantizaciones con imatrix (desde Q2_K hasta Q6_K) pensadas para despliegue local con llama.cpp y herramientas compatibles. El repositorio ocupa 206,8 GB e incluye también el fichero imatrix para generar cuantizaciones propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda de expertos (etiqueta qwen35moe) |
| Parámetros totales | 26.213.016.704 (~26,2 mil millones) |
| Parámetros activos | no disponible (la etiqueta A3B sugiere ~3 mil millones, sin confirmación numérica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con poda de expertos (expert pruning), lo que implica que parte de los expertos originales de la arquitectura Qwen3.5-MoE han sido eliminados para reducir el tamaño total manteniendo el rendimiento en las tareas objetivo. La variante ha pasado además por un proceso de abliteration que suprime las capas o direcciones asociadas al rechazo de peticiones, generando un modelo sin censura. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Las cuantizaciones de este repositorio emplean imatrix (importance matrix), un método que pondera la cuantización según la relevancia de cada peso estimada a partir de un corpus de calibración, mejorando la calidad respecto a cuantizaciones estáticas de tamaño equivalente. El autor indica que las cuantizaciones IQ suelen superar a las no-IQ de tamaño similar. El modelo base se etiqueta como modelo de visión, por lo que los ficheros mmproj, si existen, se alojan en el repositorio estático enlazado.

## Capacidades

- Generación de texto y código con orientación a programación agéntica (agentic-coding).
- Razonamiento multi-paso y soporte para flujos de agentes.
- Capacidades específicas de ciberseguridad según la etiqueta del modelo.
- Modelo sin censura (abliterated/uncensored): no aplica rechazos por defecto.
- Soporte multilingüe limitado a inglés y chino.
- Posible soporte de visión según la model card (ficheros mmproj en el repositorio estático).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Asistencia a la programación en local: el modelo puede generar y revisar código en entornos sin conexión gracias a sus cuantizaciones GGUF de 10-22 GB, adecuadas para estaciones de trabajo con GPU de consumo.
- Automatización de tareas de seguridad ofensiva y defensiva en laboratorios controlados: su especialización en ciberseguridad y su naturaleza sin censura lo hacen útil para análisis de vulnerabilidades y generación de pruebas de concepto en entornos autorizados.
- Pipelines de agentes de código: su orientación agentic-coding permite integrarlo en bucles de razonamiento multi-paso para refactorización, generación de tests o corrección automática de errores.
- Despliegue en hardware modesto: las cuantizaciones Q3 y Q4 (11-16 GB) permiten ejecutar el modelo en GPUs de consumo con 16-24 GB de VRAM mediante llama.cpp u Ollama.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, sirve como objeto de estudio para comparar comportamientos con y sin mecanismos de rechazo.
- Prototipado rápido de asistentes técnicos bilingües inglés-chino en entornos de desarrollo con requisitos de privacidad, al poder ejecutarse íntegramente en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: ~10 GB (Q2_K), ~11,7-13,8 GB (Q3), ~14,3-16,6 GB (Q4), ~18,3-18,8 GB (Q5), ~21,7 GB (Q6_K).
- GPU recomendadas: RTX 4090 (24 GB) para Q4-Q5; A100/H100 para cuantizaciones altas o lotes grandes; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) para Q3-IQ3.
- Cabe en GPU de consumo: sí, desde Q2_K en adelante en GPUs de 12-24 GB; Q6_K requiere 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyber-Tiel-Coder-27B-A3B (este) | ~26,2 B totales (MoE) | no disponible | MIT | GGUF y safetensors |
| Modelo base Qwen3.5-MoE (referencia de familia) | no disponible | no disponible | no disponible | no disponible |
| Modelos de código densos de ~27B | ~27 B | no disponible | variable | variable |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Al ser un modelo abliterated/uncensored, no aplica filtros de rechazo: puede generar contenido dañino, ilegal o inseguro sin restricciones, lo que exige supervisión humana en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de datos de evaluación publicados.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible, lo que impide planificar su uso en tareas de contexto largo.
- La poda de expertos puede degradar capacidades generales respecto al modelo original completo.
- Aunque la licencia es MIT, el uso en ciberseguridad debe cumplir la legislación aplicable; la licencia no exime de responsabilidad legal.
- El repositorio ocupa 206,8 GB, por lo que la descarga completa requiere espacio significativo en disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Cyber-Tiel-Coder-27B-A3B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
