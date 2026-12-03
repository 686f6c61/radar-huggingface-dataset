# mradermacher/orange-27b-i1-GGUF

## Resumen

orange-27b-i1-GGUF es una colección de cuantizaciones GGUF del modelo base selfembargo/orange-27b, publicada por mradermacher. El modelo base es un transformer denso de aproximadamente 26.900 millones de parámetros (26,9B), orientado a conversación con persona persistente y razonamiento de horizonte largo (long-horizon). La model card del autor lo etiqueta como modelo de visión, aunque los ficheros mmproj no están en este repositorio sino en el repositorio estático del mismo autor.

El repositorio ofrece cuantizaciones con imatrix (etiquetadas i1), que emplean una matriz de importancia para preservar mejor la calidad en niveles de compresión agresivos. Los rangos disponibles van desde IQ1_S (7,8 GB) hasta Q6_K (22,2 GB), cubriendo desde escenarios de memoria muy limitada hasta despliegues con calidad casi equivalente a la del modelo original en precisión completa.

La relevancia práctica de esta ficha radica en que permite ejecutar un modelo de 27B en hardware de consumo mediante llama.cpp u Ollama, con licencia Apache 2.0 y pesos en formato GGUF listos para usar. El modelo está entrenado y evaluado únicamente en inglés según los metadatos disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles) |
| Parámetros totales | 26.895.998.464 (26,9B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales del modelo base en safetensors |
| Tamaño del repositorio | 305,8 GB (incluye todas las cuantizaciones) |
| Modelo base | selfembargo/orange-27b |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de tratarse de un transformer denso de 26,9B parámetros. Los metadatos de la model card del cuantizador no incluyen número de capas, dimensión oculta, cabezas de atención ni tipo de atención (completa, lineal o híbrida). Tampoco se especifican los datos de entrenamiento: número de tokens, composición del corpus, fases de alineación (SFT, RLHF, DPO) ni técnicas de razonamiento extendido.

Lo que sí se documenta es el proceso de cuantización. mradermacher emplea cuantizaciones con imatrix (importancia ponderada), generadas a partir de un fichero de matriz de importancia incluido en el repositorio (0,1 GB). Este enfoque permite que las cuantizaciones de baja precisión retengan mejor la distribución de activaciones relevantes, de modo que un IQ3_S puede superar en calidad a un Q3_K de tamaño similar, y un IQ4_XS puede ser preferible a un Q4_0. El repositorio también incluye cuantizaciones estáticas en el repositorio hermano orange-27b-GGUF, y los ficheros mmproj para visión, si existen, se alojan allí.

## Capacidades

- Generación de texto conversacional multi-turno, con énfasis en mantener una persona persistente a lo largo de la conversación.
- Razonamiento de horizonte largo: la etiqueta long-horizon sugiere capacidad para tareas que requieren mantener coherencia durante interacciones extensas, aunque no se documenta la ventana de contexto exacta.
- Capacidad de visión: la model card indica explícitamente que es un modelo de visión, con ficheros mmproj en el repositorio estático. La naturaleza exacta de esa capacidad (VLM multimodal) no se detalla.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos de idioma.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales con personalidad estable: el modelo está diseñado para mantener una persona persistente, lo que lo hace adecuado para chatbots de marca o compañeros virtuales donde la consistencia del tono y el estilo a lo largo de sesiones largas es un requisito. La cuantización Q4_K_M (16,8 GB) permite desplegarlo en una GPU de 24 GB.
- Atención al cliente multi-turno: con un modelo de 27B y cuantización Q5_K_M (19,4 GB) se puede servir en una RTX 4090 o A6000, gestionando conversaciones con historial extenso siempre que se confirme la ventana de contexto real del modelo base.
- Procesamiento de documentos con componente visual: al ser un modelo de visión (con mmproj en el repositorio estático), puede emplearse para extraer información de capturas, formularios o diagramas, combinando la lectura de imagen con la generación de texto.
- Generación de contenido editorial en inglés: redacción de borradores, resúmenes y reescritura con un estilo consistente, usando cuantizaciones Q6_K (22,2 GB) cuando la fidelidad al modelo original sea prioritaria.
- Despliegue en estaciones de trabajo con GPU única: las cuantizaciones IQ3_M (12,9 GB) e IQ4_XS (15,4 GB) caben en GPUs de 16 GB como la RTX 4080, permitiendo prototipado local sin infraestructura de servidor.
- Evaluación e investigación de cuantizaciones: el repositorio incluye el fichero imatrix y 23 variantes, lo que lo convierte en un banco de pruebas útil para estudiar la degradación de calidad por nivel de cuantización en un modelo de 27B.
- Inferencia en CPU con llama.cpp: la variante IQ2_M (10,5 GB) permite ejecutar el modelo en un equipo con 16 GB de RAM, a costa de una pérdida de calidad notable, útil para pruebas funcionales sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del cuantizador no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y la información del modelo base no aporta resultados numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y caché KV):
  - i1-IQ1_S: ~7,8 GB de pesos; ~9-10 GB en total.
  - i1-IQ2_M: ~10,5 GB de pesos; ~12-13 GB en total.
  - i1-IQ3_M: ~12,9 GB de pesos; ~15-16 GB en total.
  - i1-IQ4_XS: ~15,4 GB de pesos; ~18 GB en total.
  - i1-Q4_K_M: ~16,8 GB de pesos; ~19-20 GB en total.
  - i1-Q5_K_M: ~19,4 GB de pesos; ~22-23 GB en total.
  - i1-Q6_K: ~22,2 GB de pesos; ~25 GB en total.
- GPU recomendadas:
  - RTX 4090 (24 GB): Q4_K_M, Q5_K_M e IQ4_XS con contexto moderado; Q6_K al límite.
  - RTX 4080 / 4070 Ti Super (16 GB): IQ3_M, IQ3_S e IQ4_XS con contexto reducido.
  - A100 40/80 GB, H100, L40S: cuantizaciones Q5_K_M y Q6_K con contexto amplio y mayor concurrencia.
  - RTX 3090 (24 GB): misma situación que la 4090, con menor throughput.
- ¿Cabe en GPU de consumo? Sí: desde una RTX 3060 de 12 GB (IQ2_M, IQ3_XXS) hasta una RTX 4090 de 24 GB (Q5_K_M). Las variantes IQ1 e IQ2 extremas caben incluso en GPUs de 8-10 GB, con calidad degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de endpoints (el repositorio incluye la etiqueta endpoints_compatible). vLLM y TGI no consumen GGUF de forma nativa; para esos motores habría que usar los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada. Dependen del hardware, del nivel de cuantización y de la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. La siguiente tabla recoge únicamente los datos verificables del repositorio frente a la referencia genérica de un modelo denso de tamaño similar; las celdas sin datos se marcan como no disponibles.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| orange-27b-i1-GGUF (este) | 26,9B | no disponible | Apache 2.0 | GGUF (23 cuantizaciones) | Visión según model card; solo inglés |
| selfembargo/orange-27b (base) | 26,9B | no disponible | Apache 2.0 | safetensors | Pesos originales; referencia de calidad |
| Alternativas de ~27B densos | ~27B | no disponible | variable | GGUF/safetensors | No se aportan datos comparativos en la información disponible |

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contexto: se desconoce la longitud de contexto real del modelo base, lo que impide planificar despliegues con historiales largos sin verificarlo empíricamente.
- Cuantizaciones extremas: las variantes IQ1_S, IQ1_M, IQ2_XXS y Q2_K_S degradan la calidad de forma significativa; la propia model card las describe como "for the desperate" o "very low quality". No son aptas para producción.
- Visión: aunque la model card indica que es un modelo de visión, los ficheros mmproj no están en este repositorio. Hay que descargarlos del repositorio estático orange-27b-GGUF para usar la modalidad multimodal.
- Alucinación: no hay datos publicados sobre tasas de alucinación ni sobre fases de alineación que la mitiguen; se recomienda validación en dominios factuales.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni robustez.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia y las condiciones del modelo base selfembargo/orange-27b, ya que el cuantizador solo redistribuye una transformación de los pesos.
- Producción: al ser una cuantización comunitaria, no existe garantía de soporte ni de paridad exacta con el modelo original; para cargas críticas, validar contra los pesos safetensors del modelo base.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/orange-27b-i1-GGUF
- Modelo base: https://huggingface.co/selfembargo/orange-27b
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/orange-27b-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#orange-27b-i1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
