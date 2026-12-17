# akashiitkanpur/indian-legal-lm-58m-statute-identification

## Resumen

Indian Legal LM 58M: Statute Identification es un clasificador multi-etiqueta de 56,2 millones de parámetros desarrollado por el equipo akashiitkanpur (IIT Kanpur) que, dado el texto de un caso legal indio, predice el conjunto de estatutos aplicables entre 100 identificadores posibles (IDs 0-99 definidos por el conjunto de datos de la competición CS781). Parte de un modelo de lenguaje de 58M con atención latente multi-cabeza (MLA) preentrenado sobre texto legal, hermano de `indian-legal-lm-58m` (variante MHA), y se afina parcialmente en sus 4 bloques superiores.

El modelo resuelve una tarea de recuperación legal estructurada: la identificación automática de disposiciones normativas relevantes en jurisprudencia. Es relevante como ejemplo de fine-tuning eficiente (solo 15,0M de parámetros entrenados sobre una Tesla T4 en 84 minutos) aplicado a un dominio especializado, y por su uso de atención bidireccional sobre fragmentos de 512 tokens con pooling por media y máximo.

Arquitectura transformer de 10 capas con MLA, RMSNorm, RoPE desacoplado y SwiGLU, con 576 dimensiones ocultas y latente clave/valor de 128. El contexto efectivo se limita a 8 fragmentos de 512 tokens extraídos de los primeros 16.000 y últimos 8.000 caracteres del caso (máximo 24.000 caracteres considerados). Licencia "other" sin licencia open source definida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 10 capas con multi-head latent attention (MLA), RMSNorm, RoPE desacoplado, SwiGLU; atención bidireccional |
| Parámetros totales | 56.235.684 (56,2M) |
| Parámetros activos | No aplica (no es MoE); 15,0M entrenados en el fine-tuning (4 bloques superiores, norm final y cabeza) |
| Longitud de contexto | 8 fragmentos × 512 tokens (4.096 tokens efectivos como máximo), extraídos de hasta 24.000 caracteres (primeros 16.000 + últimos 8.000) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | Inglés (en) |
| Licencia | Other (sin licencia open source elegida; uso más allá de investigación y docencia requiere permiso del autor) |
| Formato de pesos | Safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El backbone es un transformer de 10 capas con atención latente multi-cabeza (MLA), 576 dimensiones ocultas, latente clave/valor de 128, RMSNorm, RoPE desacoplado y SwiGLU. A diferencia de un modelo causal, lee cada fragmento de forma bidireccional: todos los tokens ven el fragmento completo. Cada fragmento de 512 tokens se codifica y se resume mediante mean pooling; los vectores resultantes se combinan por media y máximo, y una cabeza lineal produce una probabilidad independiente para cada uno de los 100 estatutos.

El entrenamiento usa el conjunto de la competición CS781 (42.750 casos de entrenamiento; 10.181 casos de dev para selección de modelo y ajuste de umbrales). Se congela el embedding y las 6 capas inferiores; se entrenan los 4 bloques superiores, la norm final y la cabeza. Cada época se muestrean 4 fragmentos aleatorios por caso (8 fragmentos distribuidos uniformemente en inferencia). La pérdida es entropía cruzada binaria con `pos_weight = sqrt(neg/pos)` por estatuto, recortado a [1, 50]. Optimizador AdamW con learning rate 1e-4 en backbone y 1e-3 en cabeza, weight decay 0,01, 6% de warmup, gradient clipping 1,0, batch de 8 casos, 5 épocas. El checkpoint corresponde a la época 5 (mejor Macro-F1 en dev). Umbrales por estatuto ajustados en dev para F1; los estatutos con menos de 3 positivos en dev usan el mejor umbral global (0,525). Entrenado en una Tesla T4 de Colab con precisión mixta en unos 84 minutos.

## Capacidades

- Clasificación multi-etiqueta de texto legal: predice el conjunto de estatutos aplicables entre 100 IDs fijos.
- Extracción de características sobre texto legal en inglés (pipeline `feature-extraction` / `text-classification`).
- Método `model.predict(texto, tokenizer)` que devuelve los IDs de estatuto ordenados; con `return_probs=True` devuelve probabilidades por estatuto para ranking o umbrales propios.
- Procesamiento de textos largos mediante truncado controlado (primeros 16.000 + últimos 8.000 caracteres) y troceado en fragmentos de 512 tokens con pooling por media y máximo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.
- Atención bidireccional dentro de cada fragmento, lo que permite contexto completo dentro del fragmento (no generativa).

## Casos de uso

- Triaje de expedientes legales: dado el texto de una demanda o sentencia, obtener la lista preliminar de estatutos candidatos para que un abogado revise, aprovechando la salida con probabilidades para priorizar.
- Indexación y búsqueda semántica de jurisprudencia: usar los IDs de estatuto predichos como etiquetas para organizar un corpus de casos indios y facilitar la recuperación por materia.
- Asistencia a la revisión documental en despachos: filtrar automáticamente grandes volúmenes de casos por estatutos relevantes antes de la revisión humana.
- Investigación académica en NLP legal: servir como línea base reproducible de 56M parámetros para comparar técnicas de fine-tuning parcial y arquitecturas MLA frente a MHA en tareas de clasificación legal.
- Sistemas de alerta normativa: detectar en flujos de documentos legales qué estatutos aparecen citados o son aplicables, para enrutar a los equipos correspondientes.
- Etiquetado asistido para construcción de datasets: generar propuestas de estatutos que luego se validan manualmente, acelerando la anotación de nuevos casos.
- Prototipado en entornos con recursos limitados: al caber en una GPU de consumo y entrenarse en una T4, es adecuado para experimentos docentes y pruebas de concepto sin infraestructura pesada.

## Benchmarks y rendimiento

| Conjunto | Macro-F1 | Micro-F1 | Subset accuracy |
|---|---|---|---|
| Test oficial | 0,3938 | 0,4866 | 0,0410 (puesto 45 de 129) |
| Dev (10.181 casos) | 0,411 (0,396 con umbrales cross-fitted) | 0,502 | No disponible |
| Muestra de verificación (1.000 casos de dev) | 0,4082 | 0,5106 | No disponible |

La subset accuracy cuenta un caso como correcto solo si el conjunto predicho coincide exactamente con el conjunto gold. En la verificación, las probabilidades coinciden con las del entrenamiento original con una diferencia media de 0,00005 y solo 1 de 100.000 decisiones de estatuto difiere.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 56,2M de parámetros en fp32 ocupa aproximadamente 225 MB de pesos, y en fp16 unos 112 MB, más overhead de activaciones para 8 fragmentos de 512 tokens.
- GPU recomendadas: cualquier GPU moderna; el modelo se entrenó en una Tesla T4. Funciona en CPU (el conjunto de dev completo tarda horas en CPU, según el autor).
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers con `trust_remote_code=True` (único formato documentado); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor indica que 1.000 casos de dev tardan horas en CPU y que el conjunto completo de 10.181 casos también tarda horas en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indian Legal LM 58M: Statute Identification | 56,2M | 8×512 tokens (hasta 24.000 caracteres) | Clasificación multi-etiqueta de estatutos (100 IDs) | Other (permiso del autor) | Hugging Face |
| indian-legal-lm-58m (variante MHA) | 58M (aprox.) | No disponible | Modelo de lenguaje legal base | No disponible | Hugging Face |
| Otros clasificadores legales comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable directo identificado es el modelo hermano `indian-legal-lm-58m`, que usa atención multi-cabeza (MHA) en lugar de MLA y sirve como base de lenguaje; no se dispone de datos de benchmarks de terceros para una comparación cuantitativa.

## Limitaciones y advertencias

- Los estatutos raros rinden peor: F1 medio de 0,51 para frecuentes, 0,40 para medios y 0,32 para raros (menos de 500 ejemplos de entrenamiento).
- La coincidencia exacta del conjunto completo de estatutos es poco frecuente: solo alrededor del 4% de los casos obtienen el conjunto exacto.
- Solo se lee parte de cada caso: como máximo 8 fragmentos de 512 tokens extraídos de hasta 24.000 caracteres (primeros 16.000 + últimos 8.000); el contenido intermedio puede perderse.
- Conjunto de etiquetas fijo: solo conoce los 100 IDs de estatuto del conjunto de datos de la competición; no generaliza a estatutos fuera de ese conjunto.
- Sesgos conocidos: no documentados explícitamente; el rendimiento desigual por frecuencia de estatuto implica sesgo hacia estatutos frecuentes.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador), pero puede predecir estatutos incorrectos con probabilidad alta; la subset accuracy de 0,041 indica alta tasa de error en conjuntos exactos.
- Restricciones de licencia: licencia "other" sin licencia open source elegida; para usos más allá de investigación y docencia, o antes de redistribuir los pesos, debe pedirse permiso al autor por la pestaña Community.
- Requiere `trust_remote_code=True` por el código personalizado de MLA y atención bidireccional, lo que implica ejecutar código del repositorio.
- No es asesoramiento legal; las predicciones deben validarse por profesionales.
- Idioma limitado al inglés, aunque el dominio sea derecho indio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m-statute-identification
- Modelo base hermano (variante MHA): https://huggingface.co/akashiitkanpur/indian-legal-lm-58m
- Código de entrenamiento (notebook Phase 5): https://github.com/akashiitkanpur/cs781-capstone/tree/main/phase5_statute_identification
- Conjunto de datos de entrenamiento (gated): https://huggingface.co/datasets/Exploration-Lab/CS-781-Capstone
