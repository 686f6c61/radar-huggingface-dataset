# mradermacher/Jah-8.0-i1-GGUF

## Resumen

Jah-8.0-i1-GGUF es la colección de cuantizaciones GGUF, generadas con imatrix, del modelo Jah-8.0 desarrollado por RMDWLLC. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de modelos abiertos. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 26.070.385.152 parámetros totales según los safetensors del repositorio original, orientado a ciberseguridad, programación, uso agéntico, tool calling, contexto largo y capacidades de visión.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 26.000 millones de parámetros en hardware de consumo mediante cuantizaciones que van desde 8,7 GB (IQ1_S) hasta 23,6 GB (Q6_K). El repositorio incluye 23 variantes de cuantización con distintos equilibrios de tamaño, velocidad y calidad, además de un fichero imatrix para generar cuantizaciones propias. La licencia Apache 2.0 facilita su uso comercial.

La información pública disponible es limitada: no se detallan la longitud de contexto, los idiomas soportados, la composición del dataset de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables del repositorio y de la model card, e indica explícitamente los campos no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), según etiquetas del repositorio |
| Parámetros totales | 26.070.385.152 (26,07 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; más fichero imatrix |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

El modelo base Jah-8.0 se describe mediante etiquetas como "moe", "bf16", "vision", "tool-calling" y "long-context". Esto indica una arquitectura transformer con mezcla de expertos, pesos en bfloat16 en el modelo original y capacidad multimodal de visión, además de soporte para llamadas a herramientas y ventanas de contexto extensas. No se dispone de información sobre el número de parámetros activos por token, el número de expertos, la dimensionalidad de las capas ni la estrategia de enrutamiento.

Respecto al entrenamiento, la model card no detalla el volumen de tokens, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Las etiquetas "sovereign-ai", "cybersecurity", "coding" y "agentic" sugieren un enfoque de entrenamiento orientado a tareas técnicas y de seguridad, pero no hay cifras publicadas. Las cuantizaciones de este repositorio se han generado con imatrix (importance matrix), una técnica que calibra la cuantización con datos de activación para preservar mejor la calidad en bits bajos; el fichero imatrix está incluido para que terceros puedan generar sus propias variantes.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y resolución de tareas de programación, según las etiquetas "coding".
- Capacidades de ciberseguridad, según la etiqueta "cybersecurity".
- Soporte de tool calling / function calling (etiqueta "tool-calling").
- Uso agéntico y razonamiento multi-paso (etiqueta "agentic").
- Procesamiento de imágenes (etiqueta "vision"; los ficheros mmproj, si existen, se alojan en el repositorio estático).
- Contexto largo (etiqueta "long-context", sin cifra publicada).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Asistencia en programación: el modelo puede integrarse en editores o pipelines de CI/CD para generar y revisar código, apoyándose en su etiqueta "coding" y en el soporte de tool calling para invocar linters o ejecutar tests.
- Automatización de tareas de ciberseguridad: análisis de configuraciones, revisión de políticas y triaje de alertas, aprovechando la orientación declarada del modelo hacia seguridad.
- Agentes autónomos multi-paso: con la etiqueta "agentic" y tool calling, puede orquestar llamadas a APIs y encadenar razonamientos para completar flujos de trabajo.
- Procesamiento de documentos con imágenes: al ser un modelo con visión, puede extraer información de capturas, diagramas o formularios en combinación con texto.
- Análisis de conversaciones y logs extensos: la etiqueta "long-context" permite procesar historiales largos en una sola pasada, útil para auditoría o resumen de incidentes.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (14,5 GB) y Q4_K_M (17,6 GB) permiten ejecución local en GPUs de 16-24 GB para prototipos y entornos de desarrollo.
- Servicio de inferencia en servidor: con Q6_K (23,6 GB) o el modelo base en bf16, se puede desplegar en GPUs profesionales para producción con mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más el overhead de contexto. Las variantes van de 8,7 GB (IQ1_S) a 23,6 GB (Q6_K); el modelo base bf16 requiere alrededor de 52 GB solo para pesos.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, GPUs de 24 GB como RTX 3090/4090 o A10G; para bf16, A100 80 GB o H100.
- ¿Cabe en GPU de consumo? Sí: IQ4_XS (14,5 GB) y Q4_K_S (16,2 GB) caben en GPUs de 16 GB; Q4_K_M (17,6 GB) y Q5_K_M (20,0 GB) en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Jah-8.0 (este) | 26,07 mil millones | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas de ~24-30B MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano no está verificado.
- No hay datos publicados sobre sesgos, alucinación ni evaluación de seguridad.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas de forma fiable.
- Las cuantizaciones por debajo de Q4 pierden calidad de forma notable; el propio autor desaconseja IQ1 e IQ2 salvo como último recurso.
- El repositorio ocupa 311,6 GB; conviene descargar únicamente la variante necesaria.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base RMDWLLC/Jah-8.0 y de los datos de entrenamiento, no detallados.
- Los ficheros mmproj para visión, si existen, no están en este repositorio sino en el estático.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Jah-8.0-i1-GGUF
- Modelo base: https://huggingface.co/RMDWLLC/Jah-8.0
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Jah-8.0-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Jah-8.0-i1-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
