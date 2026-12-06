# mradermacher/Ollpheist-12B-GGUF

## Resumen

Ollpheist-12B es un modelo de lenguaje de 12.247.782.400 parámetros (~12,25 B) generado mediante técnicas de fusión de modelos (merge) con la herramienta mergekit, concretamente un *frankenmerge*. El modelo original fue publicado por el usuario Retreatcost, y la versión analizada aquí es la cuantización en formato GGUF realizada por mradermacher. Está pensado para generación de texto conversacional en inglés y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha reside en que la versión GGUF permite ejecutar un modelo de 12 B en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio), con cuantizaciones que van desde 4,9 GB (Q2_K) hasta 13,1 GB (Q8_0). Al tratarse de un *frankenmerge*, conviene tratarlo como un modelo experimental: la model card no documenta arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que su evaluación debe basarse en pruebas propias.

El repositorio ocupa 84,7 GB e incluye 11 cuantizaciones estáticas. Existe además una variante con cuantizaciones ponderadas/imatrix publicada por el mismo autor. No se dispone de información sobre pipeline, longitud de contexto o idiomas más allá del inglés declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer fusionado con mergekit; detalles no publicados) |
| Parametros totales | 12.247.782.400 (~12,25 B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); variante imatrix en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en formato Hugging Face (transformers) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo base Retreatcost/Ollpheist-12B. Los metadatos indican que se trata de un *merge* realizado con mergekit y etiquetado como *frankenmerge*, una técnica que combina capas o bloques de distintos modelos para construir una red de mayor tamaño, en lugar de promediar pesos de modelos del mismo tamaño. Esto implica que el modelo no ha sido entrenado desde cero con un corpus documentado, sino ensamblado a partir de componentes preexistentes.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, ni sobre fases de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La información disponible se limita a los metadatos de cuantización: el autor de la cuantización indica que se usó el conversor de Hugging Face a GGUF con cuantización de tensores de salida, y que las cuantizaciones ponderadas/imatrix se publican por separado.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` del repositorio.
- Compatible con endpoints (etiqueta `endpoints_compatible`), lo que permite su despliegue en infraestructuras de inferencia compatibles con la API de Hugging Face.
- Ejecutable en llama.cpp y derivados gracias al formato GGUF, con soporte de cuantizaciones de 2 a 8 bits.
- Capacidades de razonamiento, código, matemáticas o tool calling: no documentadas en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés declarado; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado conversacional local: al caber en GPU de consumo con cuantizaciones Q4_K_S (7,2 GB) o Q4_K_M (7,6 GB), permite montar un chatbot de pruebas en una estación de trabajo sin depender de servicios en la nube.
- Evaluación de técnicas de fusión de modelos: investigadores que estudien *frankenmerge* pueden usar esta versión GGUF para comparar el comportamiento de un modelo fusionado frente a sus componentes originales con un coste de cómputo moderado.
- Generación de texto en pipelines de CI: la etiqueta `endpoints_compatible` y el formato GGUF facilitan integraciones en servicios de inferencia compatibles, útil para pruebas de regresión de prompts en inglés.
- Asistente de redacción en inglés: con 12 B de parámetros y cuantización Q6_K (10,2 GB) se obtiene buena calidad para tareas de resumen y reescritura en inglés en hardware de gama alta de consumo.
- Despliegue en entornos con recursos limitados: la cuantización Q2_K (4,9 GB) permite ejecutar el modelo en equipos con poca VRAM o incluso en CPU, a costa de degradar la calidad.
- Base para ajuste fino experimental: al estar bajo Apache 2.0 y en formato transformers en su versión original, puede servir como punto de partida para experimentos de fine-tuning, aunque la falta de documentación sobre su entrenamiento lo hace arriesgado para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead aproximado de contexto y caché KV):
  - Q2_K: ~4,9 GB de pesos; ~6-7 GB de VRAM en total.
  - Q4_K_M: ~7,6 GB de pesos; ~9-10 GB de VRAM en total.
  - Q6_K: ~10,2 GB de pesos; ~12-13 GB de VRAM en total.
  - Q8_0: ~13,1 GB de pesos; ~15-16 GB de VRAM en total.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q5; RTX 4090 (24 GB) o A100/H100 para Q8_0 con contexto amplio y mayor throughput.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q8_0 según la VRAM disponible; Q4_K_S y Q4_K_M son las opciones recomendadas por el autor de la cuantización por su equilibrio velocidad/calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; el modelo base en formato transformers puede servirse con vLLM o TGI, aunque no se documenta soporte específico.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ollpheist-12B (GGUF) | ~12,25 B | no disponible | Apache 2.0 | GGUF | *Frankenmerge* sin benchmarks publicados |
| Modelos densos de ~12-13 B (p. ej. Mistral-Nemo-12B, Qwen2.5-14B) | 12-14 B | 32K-128K según modelo | Apache 2.0 en varios casos | safetensors, GGUF | Documentación completa y benchmarks publicados |
| Modelos de ~7-8 B (p. ej. Llama 3.1 8B) | 7-8 B | 128K | Llama 3.1 Community License | safetensors, GGUF | Menor tamaño, cabe en más GPUs de consumo |

La comparación cuantitativa con alternativas no es posible porque Ollpheist-12B no publica resultados de benchmarks ni especifica su ventana de contexto. Frente a modelos densos de tamaño similar con documentación completa, la principal desventaja de Ollpheist-12B es la ausencia de información sobre entrenamiento y evaluación; su ventaja potencial es la licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF listas para usar.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia objetiva de calidad frente a modelos establecidos, lo que desaconseja su uso en producción sin evaluación previa.
- Origen por *frankenmerge*: la fusión de capas puede producir comportamientos erráticos, degradación en tareas específicas o incoherencias que no aparecen en modelos entrenados de forma convencional.
- Solo inglés declarado: no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas sin verificación empírica.
- Riesgo de alucinación: inherente a los modelos de lenguaje y no cuantificado para este modelo en particular.
- Sesgos: no documentados; al desconocerse los datos de entrenamiento de los componentes fusionados, no es posible evaluar sesgos de género, raza o ideología.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo y sobre posibles reclamaciones derivadas de los modelos componentes.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- Repositorio de 84,7 GB: la descarga completa es costosa; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Ollpheist-12B-GGUF
- Modelo base: https://huggingface.co/Retreatcost/Ollpheist-12B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Ollpheist-12B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Ollpheist-12B-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
