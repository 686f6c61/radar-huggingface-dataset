# mradermacher/Solar_Rain-GGUF

## Resumen

Solar_Rain-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo fusionado SzilviaB_SzilviaB_Solar_Rain-2x10.7b, publicada por el usuario mradermacher. El modelo subyacente es un merge de tipo "2x10.7b", es decir, una fusión de dos instancias de un modelo de aproximadamente 10.700 millones de parámetros cada una, lo que da un total real de 19.187.634.176 parámetros según los safetensors del repositorio original. La arquitectura es la de un transformer denso (no MoE), con un tamaño efectivo de inferencia equivalente a un modelo de ~19B.

El propósito de este repositorio no es entrenar un modelo nuevo, sino ofrecer versiones cuantizadas listas para usar con llama.cpp y derivados (Ollama, LM Studio, etc.), de modo que el modelo pueda ejecutarse en hardware de consumo. Las cuantizaciones van desde Q2_K (7,2 GB) hasta Q8_0 (20,5 GB), lo que permite desplegar el modelo en GPUs con tan solo 8 GB de VRAM en las variantes más agresivas.

La relevancia de esta ficha es doble: documenta un caso típico de modelo comunitario derivado de un merge (mergekit) y muestra cómo el ecosistema de cuantización de mradermacher facilita el acceso a modelos que de otro modo requerirían hardware de datacenter. No obstante, la información publicada sobre el modelo base es muy escasa: no hay datos de entrenamiento, benchmarks ni licencia declarada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo fusionado mediante mergekit; 2x10.7b) |
| Parametros totales | 19.187.634.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); variantes imatrix en repositorio i1 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |
| Tamano del repositorio | 155,2 GB (incluye todas las cuantizaciones) |
| Cuantizacion mas pequena | Q2_K, 7,2 GB |
| Cuantizacion mas grande | Q8_0, 20,5 GB |

## Arquitectura y entrenamiento

El modelo base es un merge de dos modelos de ~10.7B de parámetros, generado con mergekit. No se trata de un MoE: los 19.187 millones de parámetros son todos activos en cada paso de inferencia, por lo que el coste computacional y de memoria es el de un transformer denso de ese tamaño. La model card no especifica la técnica de fusión concreta (SLERP, TIES, DARE, passthrough, etc.), ni los modelos de origen que se combinaron, ni la proporción de mezcla.

No hay información publicada sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, ni si hubo fases de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio de mradermacher se limita a la conversión y cuantización del checkpoint original de SzilviaB; no aporta información adicional sobre el proceso de entrenamiento. Las cuantizaciones estáticas se generaron con la versión 2 del pipeline de cuantización de mradermacher (output_tensor_quantised: 1), y existen variantes con imatrix en el repositorio Solar_Rain-i1-GGUF para quienes necesiten mayor calidad a igual tamaño.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` del repositorio.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base fusionado (no verificado con benchmarks).
- Capacidades multilingües limitadas: la model card solo declara inglés (`en`).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere uso en despliegues tipo API.
- No hay evidencia de soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantización Q4_K_M (11,7 GB) el modelo cabe en una GPU de 12-16 GB y permite iterar sobre prompts y flujos de chat sin depender de APIs externas.
- Experimentación con modelos fusionados: investigadores que quieran estudiar el comportamiento de merges 2x10.7b pueden comparar las distintas cuantizaciones (Q2_K frente a Q8_0) para medir la degradación por cuantización en tareas concretas.
- Despliegue en estaciones de trabajo con llama.cpp u Ollama: la disponibilidad de 14 variantes GGUF permite ajustar el equilibrio entre calidad y VRAM según el hardware disponible.
- Evaluación comparativa de técnicas de merge: al ser un artefacto derivado de mergekit, sirve como caso de estudio para analizar si la fusión de dos modelos de 10.7B supera a un modelo denso de tamaño similar.
- Generación de texto en inglés para tareas de redacción y resumen: adecuado para pipelines simples donde no se requiera multilingüismo ni tool calling.
- Servicio de inferencia ligero en CPU: las variantes Q2_K y Q3 permiten ejecución en CPU con RAM moderada, útil para demos o entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF no incluye métricas (MMLU, HumanEval, GSM8K ni otras), y el repositorio del modelo base tampoco aporta datos verificables en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño del archivo GGUF más overhead de contexto):
  - Q2_K: ~8 GB
  - IQ3_XS / Q3_K_S / IQ3_S: ~9 GB
  - Q4_K_S: ~12 GB
  - Q4_K_M: ~13 GB
  - Q5_K_M: ~15 GB
  - Q6_K: ~17 GB
  - Q8_0: ~22 GB
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4; RTX 4090 24 GB para Q6/Q8; A100 40 GB o H100 para despliegues concurrentes con contexto largo.
- Cabe en GPU de consumo: sí, desde Q2_K en tarjetas de 8 GB hasta Q8_0 en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (no verificado para este merge concreto).
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Solar_Rain-GGUF (este) | 19,19B | no disponible | no disponible | GGUF | Merge 2x10.7b, solo inglés |
| Modelo denso de ~20B típico (p. ej. familia Yi-34B no aplica; referencia genérica) | ~20B | variable | variable | safetensors/GGUF | No disponible comparación directa verificada |
| Merge 2x7B (p. ej. variantes comunitarias) | ~13B | variable | variable | GGUF | Menor tamaño, menor coste de VRAM |
| Modelo base original de 10.7B | ~10.7B | variable | variable | safetensors | La mitad de parámetros; referencia para medir el efecto del merge |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas concretas. La comparativa anterior es estructural, no de rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor del modelo base antes de usarlo en producción.
- Solo inglés declarado: no hay garantía de calidad en castellano ni en otros idiomas.
- Sin benchmarks publicados: no hay evidencia objetiva de su rendimiento frente a modelos densos de tamaño comparable.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin datos de RLHF/DPO documentados, el alineamiento y la resistencia a instrucciones maliciosas son desconocidos.
- Al ser un merge comunitario sin documentación de entrenamiento, los sesgos heredados de los modelos de origen no están caracterizados.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta sin verificarla empíricamente.
- Las cuantizaciones Q2_K y Q3 pierden calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- Repositorio de 155,2 GB: la descarga completa es costosa; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Solar_Rain-GGUF
- Modelo base: https://huggingface.co/SzilviaB/SzilviaB_SzilviaB_Solar_Rain-2x10.7b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Solar_Rain-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Solar_Rain-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
