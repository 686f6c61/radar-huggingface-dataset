# mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF es la versión cuantizada en formato GGUF, generada con imatrix, del modelo Tenet-26B-A3B-Inkling2-Unslop-v3 desarrollado por mr-andrey-isachenko. La cuantización corre a cargo de mradermacher, un publicador habitual de pesos GGUF para llama.cpp. El nombre indica una arquitectura de mezcla de expertos (MoE) con 26.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token ("A3B"), lo que lo sitúa en la categoría de modelos eficientes en cómputo de inferencia.

El modelo base se presenta como un ajuste orientado a uso agéntico, tool calling y generación de código, con etiquetas que indican un proceso de "abliteration" (eliminación de rechazos) y un pipeline de RL con GRPO sobre datasets propios del autor (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR). La model card del cuantizador menciona además que se trata de un modelo de visión, con ficheros mmproj en el repositorio estático asociado.

La relevancia práctica de esta ficha reside en que ofrece el modelo en un rango amplio de cuantizaciones (desde IQ1_S de 8,7 GB hasta Q6_K y superiores), lo que permite desplegarlo en hardware de consumo con pérdida controlada de calidad. La licencia Apache 2.0 facilita el uso comercial, aunque las características de "uncensored" y "abliterated" exigen controles adicionales en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según nomenclatura A3B; detalles de capas y atención no disponibles |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (según el sufijo A3B del nombre); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M (y superiores según el patrón del repositorio); incluye fichero imatrix |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo base es una arquitectura de mezcla de expertos con 26.070 millones de parámetros totales y un número activo del orden de 3.000 millones por token, deducido del sufijo "A3B". No se detallan en la documentación proporcionada el número de capas, la dimensión oculta, el número de expertos por capa ni el mecanismo de enrutamiento. Las etiquetas del repositorio mencionan fp8, vLLM y OpenRouter, lo que sugiere que el autor publicó también pesos en fp8 para servir con vLLM.

En cuanto al entrenamiento, las etiquetas y datasets asociados indican un ajuste fino con GRPO (Group Relative Policy Optimization) sobre tres conjuntos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último orientado a consultas SQL. El término "Unslop" y la etiqueta "abliterated"/"uncensored" apuntan a una fase de eliminación de comportamientos de rechazo y de estilo excesivamente genérico. No se especifican en la información disponible el volumen de tokens de preentrenamiento, la composición del corpus base ni si hubo RLHF adicional más allá del GRPO citado. La model card del cuantizador indica que existen ficheros mmproj en el repositorio estático, lo que implica soporte multimodal de visión en el modelo base, aunque no se detalla el codificador visual.

## Capacidades

- Generación de texto conversacional multi-turno, con etiqueta "conversational".
- Razonamiento agéntico y ejecución de tareas multi-paso, con etiquetas "agentic" y "tool-use".
- Soporte de tool calling / function calling, según las etiquetas del repositorio.
- Generación y asistencia de código, con etiqueta "coding".
- Capacidades de visión: la model card del cuantizador indica que es un modelo de visión y remite a ficheros mmproj en el repositorio estático.
- Multilingüe limitado a inglés, chino y ruso según el campo language.
- Modo sin censura ("uncensored", "abliterated"): el modelo ha sido ajustado para reducir rechazos, lo que cambia su comportamiento por defecto frente a modelos alineados convencionales.
- Compatibilidad con endpoints y despliegue en vLLM y OpenRouter, según etiquetas.

## Casos de uso

- Asistentes de código en IDE: el modelo puede integrarse en extensiones de editor para autocompletado, explicación y refactorización, aprovechando su especialización en coding y su bajo número de parámetros activos, que reduce la latencia por token en comparación con un modelo denso de 26B.
- Agentes autónomos con tool calling: adecuado para pipelines donde el modelo decide qué función invocar (APIs, bases de datos, shell) en varios pasos, gracias a las etiquetas agentic y tool-use y al ajuste con GRPO sobre tareas de tipo SQL.
- Generación de consultas SQL y análisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste específico para traducir lenguaje natural a SQL y para tareas de diagnóstico, útil en herramientas internas de business intelligence y operaciones.
- Atención al cliente multilingüe en inglés, chino y ruso: despliegue en un endpoint compatible con OpenAI para gestionar conversaciones multi-turno en esos tres idiomas, con la cautela de que no cubre castellano de forma nativa.
- Procesamiento de documentos con componente visual: al disponer de mmproj, puede emplearse para extraer información de capturas, formularios o diagramas en flujos de digitalización, combinando entrada de imagen y texto.
- Experimentación en investigación sobre alineación y censura: al ser un modelo abliterated, sirve como objeto de estudio para comparar comportamientos de rechazo frente a modelos alineados, siempre en entornos controlados y con revisión ética.
- Despliegue en hardware de consumo para prototipado: las cuantizaciones i1-Q4_K_M (17,6 GB) e i1-IQ4_XS (14,5 GB) permiten ejecutar el modelo en una GPU de 24 GB o en configuraciones con offload parcial a CPU mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño de fichero, más overhead de contexto y caché KV): i1-IQ1_S 8,7 GB; i1-IQ2_M 10,8 GB; i1-IQ3_S 12,7 GB; i1-IQ4_XS 14,5 GB; i1-Q4_K_M 17,6 GB; i1-Q5_K_S 18,7 GB. Los quants de mayor tamaño (Q5_K_M, Q6_K y superiores) requieren más de 20 GB.
- GPU recomendadas: para i1-Q4_K_M o superiores, una RTX 4090 (24 GB) o A100/H100 de 40-80 GB permiten mantener contexto amplio sin offload. Para i1-IQ3_S o i1-IQ4_XS, una RTX 3090 o 4090 con 24 GB es suficiente.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones de hasta Q4_K_M y contexto moderado; en GPUs de 12-16 GB solo con cuantizaciones IQ2/IQ3 y contexto reducido.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM para el modelo base en fp8 o safetensors; el autor cita compatibilidad con OpenRouter y endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. Al ser MoE con unos 3B parámetros activos, el throughput por token debería ser sustancialmente mayor que el de un modelo denso de 26B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-26B-A3B-Inkling2-Unslop-v3 (esta ficha, GGUF) | 26,07B / ~3B | No disponible | Apache 2.0 | GGUF, safetensors, fp8 | Ajuste agéntico, tool use, abliterated, visión |
| Modelo base Tenet-26B-A3B-Inkling2-Unslop-v3 | 26,07B / ~3B | No disponible | Apache 2.0 | safetensors, fp8 | Pesos sin cuantizar del mismo autor |
| Alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de referencia como Mixtral, Qwen MoE u otros, por lo que la comparativa se limita al propio linaje del modelo.

## Limitaciones y advertencias

- El modelo es "abliterated" y "uncensored": se ha reducido deliberadamente la tendencia a rechazar peticiones, lo que incrementa el riesgo de generar contenido inapropiado, dañino o ilegal sin filtros. En producción requiere una capa de moderación externa.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Cobertura lingüística limitada a inglés, chino y ruso; no se declara soporte de castellano, por lo que la calidad en español no está garantizada.
- Longitud de contexto no documentada: no se puede planificar el despliegue para tareas de contexto largo sin verificación empírica.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K_S) degradan la calidad de forma notable; la propia model card advierte "very low quality" en i1-Q2_K_S y "for the desperate" en i1-IQ1_S.
- El repositorio tiene 311,6 GB y aloja múltiples cuantizaciones; conviene descargar solo el fichero necesario para evitar consumo de almacenamiento desproporcionado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura implica responsabilidad legal y reputacional sobre las salidas; se recomienda auditoría previa.
- No hay garantías de mantenimiento: el modelo se publicó en noviembre de 2026 y no se documentan versiones posteriores ni soporte del autor.
- Los detalles de arquitectura y entrenamiento son escasos; la reproducibilidad del ajuste no está garantizada.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF citada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
