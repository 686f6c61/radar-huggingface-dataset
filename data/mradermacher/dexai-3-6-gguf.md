# mradermacher/DexAI-3.6-GGUF

## Resumen

DexAI-3.6-GGUF es la versión cuantizada en formato GGUF del modelo DexAI-3.6, desarrollado originalmente por rajarshisomvanshi. Se trata de un modelo de lenguaje de tipo transformer denso con 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), orientado a tareas de asistente conversacional y propósito general. La cuantización ha sido realizada por mradermacher, un conocido publicador de versiones GGUF de la comunidad, lo que facilita su despliegue en hardware de consumo mediante herramientas como llama.cpp u Ollama.

El modelo base está etiquetado con los identificadores "dexai" y "dextora", y declara soporte para doce idiomas: inglés, chino, hindi, español, francés, alemán, árabe, ruso, japonés, coreano, bengalí y tamil. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace atractivo para integraciones en producción.

La relevancia de esta ficha radica en que el repositorio GGUF ofrece hasta once variantes de cuantización (desde Q2_K de 3,1 GB hasta f16 de 15,3 GB), permitiendo ajustar el equilibrio entre calidad y requisitos de memoria según el hardware disponible. No obstante, la información pública sobre arquitectura interna, datos de entrenamiento y rendimiento es muy limitada, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles internos no disponibles) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, hi, es, fr, de, ar, ru, ja, ko, bn, ta |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base DexAI-3.6. Por el recuento de parámetros (7,6 mil millones) y el formato de pesos safetensors del modelo original, se trata con alta probabilidad de un transformer denso de escala 7B, pero no se confirma el número de capas, dimensiones ocultas, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco se han publicado datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, fases de ajuste fino supervisado, RLHF o DPO. La model card del repositorio GGUF es una plantilla estándar de mradermacher que solo documenta el proceso de cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la lista de cuantizaciones generadas. No se indica si existen cuantizaciones ponderadas o imatrix, y el propio autor señala que probablemente no las planee salvo petición en la discusión comunitaria.

## Capacidades

- Generación de texto conversacional multi-turno, según las etiquetas "chat", "conversational" y "assistant" del repositorio.
- Propósito general ("general-purpose"), lo que sugiere utilidad para tareas variadas de lenguaje natural.
- Soporte multilingüe declarado para doce idiomas, incluyendo español, inglés, chino, hindi, árabe y lenguas europeas y asiáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso explícito.
- No se documenta modo de razonamiento (etiquetas think), visión, audio ni otras capacidades especiales.
- No se dispone de información sobre rendimiento específico en código o matemáticas.

## Casos de uso

- Asistente conversacional en local: el modelo puede desplegarse con llama.cpp u Ollama en equipos de consumo usando cuantizaciones Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB), ofreciendo respuestas de chat sin dependencia de la nube.
- Prototipado rápido de aplicaciones de chat: gracias a la licencia Apache 2.0 y al reducido tamaño de las cuantizaciones, permite iterar sobre productos conversacionales sin costes de licencia ni infraestructura GPU dedicada.
- Atención al cliente en varios idiomas: el soporte declarado de doce idiomas permite atender consultas en español, inglés, francés, alemán, árabe o hindi con un único modelo, simplificando el mantenimiento de pipelines multilingües.
- Procesamiento de texto en entornos con recursos limitados: las variantes Q2_K (3,1 GB) y Q3_K_S (3,6 GB) permiten ejecución en portátiles o mini-PC sin GPU dedicada, útil para tareas de resumen o clasificación offline.
- Generación de contenido editorial asistida: para borradores, reescritura o expansión de textos en varios idiomas, con la ventaja de poder ejecutarse en estaciones de trabajo con una sola GPU consumer.
- Investigación y experimentación académica: al ser un modelo pequeño con licencia permisiva, sirve como base para estudios de cuantización, evaluación de sesgos o ajuste fino ligero en entornos con presupuesto limitado.
- Integración en aplicaciones de escritorio: el formato GGUF y las herramientas de inferencia CPU/GPU permiten embeber el modelo en aplicaciones nativas sin servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, más overhead de contexto y KV cache):
  - Q2_K: aproximadamente 3,1 GB de pesos, unos 4 GB de VRAM efectiva.
  - Q3_K_M: aproximadamente 3,9 GB de pesos, unos 5 GB de VRAM efectiva.
  - Q4_K_M: aproximadamente 4,8 GB de pesos, unos 6 GB de VRAM efectiva.
  - Q5_K_M: aproximadamente 5,5 GB de pesos, unos 7 GB de VRAM efectiva.
  - Q6_K: aproximadamente 6,4 GB de pesos, unos 8 GB de VRAM efectiva.
  - Q8_0: aproximadamente 8,2 GB de pesos, unos 10 GB de VRAM efectiva.
  - f16: aproximadamente 15,3 GB de pesos, unos 17 GB de VRAM efectiva.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 o H100 para las variantes de mayor precisión y contextos largos.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB con Q3_K_S o Q4_K_S, hasta una RTX 4090 para Q8_0 o f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para vLLM o TGI se requeriría el modelo base en safetensors, no la versión GGUF.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida. Como referencia cualitativa, la model card marca Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DexAI-3.6-GGUF | 7,6 B | No disponible | Apache 2.0 | GGUF en HF | Este modelo |
| Mistral-7B-Instruct (GGUF) | 7,2 B | 32 K (v0.3) | Apache 2.0 | GGUF y safetensors | Referencia consolidada de la categoría 7B |
| Llama-3.1-8B-Instruct (GGUF) | 8,0 B | 128 K | Llama 3.1 Community | GGUF y safetensors | Mayor contexto y ecosistema, licencia con restricciones |
| Qwen2.5-7B-Instruct (GGUF) | 7,6 B | 128 K | Apache 2.0 | GGUF y safetensors | Multilingüe con benchmarks publicados |

La comparación se ofrece como referencia de categoría; no se dispone de datos de rendimiento de DexAI-3.6 que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas consolidadas como Mistral-7B o Llama-3.1-8B.
- Información muy escasa sobre el modelo base: se desconoce el contexto máximo, la composición del dataset y si hubo alineación mediante RLHF o DPO.
- Riesgo de alucinación inherente a los modelos de 7B sin datos de evaluación que lo cuantifiquen; no debe usarse en dominios críticos sin verificación humana.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no se pueden anticipar sesgos de género, raza, idioma o cultura.
- Soporte multilingüe declarado pero no verificado: los doce idiomas figuran en la model card, pero no hay evaluaciones que confirmen calidad uniforme; es probable que el rendimiento sea inferior en lenguas de bajos recursos como bengalí o tamil.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) degradan la calidad; la propia model card marca Q3_K_M como "lower quality".
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling sin validación previa.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la procedencia de los datos de entrenamiento del modelo base antes de desplegarlo en producción regulada.
- El repositorio tiene muy poca tracción (941 descargas, 1 like en el momento de la consulta), lo que reduce la probabilidad de que la comunidad haya detectado y documentado problemas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DexAI-3.6-GGUF
- Modelo base: https://huggingface.co/rajarshisomvanshi/DexAI-3.6
- Página de descargas del cuantizador: https://hf.tst.eu/model#DexAI-3.6-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
