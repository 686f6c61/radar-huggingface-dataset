# mradermacher/llama-33B-instructed-GGUF

## Resumen

`mradermacher/llama-33B-instructed-GGUF` es un conjunto de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo `Secbone/llama-33B-instructed`, un modelo lingüístico de aproximadamente 32.528.943.616 parámetros (32,5 mil millones) distribuido en safetensors y publicado bajo licencia GPL-3.0. El objetivo de este repo es ofrecer versiones estáticas (Q2_K hasta Q8_0) ejecutables con llama.cpp y derivados, reduciendo los requisitos de memoria desde aproximadamente 65 GB en FP16 hasta 12,1 GB en Q2_K.

El modelo base está etiquetado únicamente en inglés y no publica detalles sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni proceso de alineación; la model card de la cuantización solo indica la procedencia del modelo y los archivos disponibles. La relevancia práctica de este repo es permitir ejecutar localmente un modelo de 33B en GPUs de consumo (por ejemplo, una RTX 4090 de 24 GB con Q4_K_M) o incluso en CPU con memoria del sistema abundante.

El repo fue creado el 8 de abril de 2025, actualizado el 25 de diciembre de 2026, acumula 141 descargas y 0 likes, y ocupa 221,4 GB en el Hub. Existen también cuantizaciones ponderadas con imatrix en `mradermacher/llama-33B-instructed-i1-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer según la familia Llama, sin confirmar en la información disponible) |
| Parametros totales | 32.528.943.616 (32,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); variantes ponderadas con imatrix en `mradermacher/llama-33B-instructed-i1-GGUF` |
| Idiomas soportados | inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en safetensors según `transformers` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base: únicamente se identifica como `Secbone/llama-33B-instructed`, con 32.528.943.616 parámetros y librería `transformers`. El nombre sugiere una variante del linaje Llama de 33B y una instruction fine-tuning posterior, pero no hay confirmación explícita ni datos sobre la composición del dataset, el número de tokens de entrenamiento, ni si se empleó RLHF o DPO.

El proceso de cuantización documentado es el estándar de mradermacher: conversión a GGUF con `quantize_version: 2` y salidas estáticas generadas sobre el repositorio original. Las cuantizaciones de tipo IQ (IQ4_XS) suelen ofrecer mejor calidad por byte que las cuantizaciones K estándar de tamaño similar. No se han publicado detalles sobre innovaciones técnicas en el modelo base.

## Capacidades

- Generación de texto en inglés, incluyendo conversación de instrucciones por el sufijo `instructed`.
- No se documentan capacidades de razonamiento avanzado, matemáticas de nivel competitivo ni código de forma específica.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el modelo declara únicamente inglés.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponibles.
- Ejecución local mediante llama.cpp, Ollama y motores compatibles con GGUF; también se indica que es `endpoints_compatible`.

## Casos de uso

- Asistente de conversación en inglés en local: usando un archivo Q4_K_M (19,7 GB) con llama.cpp en una RTX 4090 o A6000, el modelo mantiene respuestas instructivas sin depender de API externa, siempre que el prompt y el historial quepan en la ventana de contexto (no documentada).
- Prototipado de pipelines RAG en inglés: cuantizaciones Q5_K_M (23,1 GB) o Q4_K_S (18,6 GB) permiten indexar documentos en inglés y generar respuestas con calidad razonable en hardware de 24 GB de VRAM, dejando margen para el motor de inferencia.
- Evaluación en entornos de CPU: Q2_K (12,1 GB) o Q3_K_S (14,2 GB) permiten ejecutar el modelo en máquinas sin GPU con 32-64 GB de RAM, útil para experimentos académicos y comparativas de calidad.
- Educación e investigación local: el formato GGUF y la licencia GPL-3.0 permiten a grupos de investigación reproducir inferencias sin acceso a clústeres de IA.
- Generación de texto offline en portátiles o workstations con 32 GB de RAM: las cuantizaciones Q3_K_L (17,4 GB) o IQ4_XS (17,6 GB) ofrecen un compromiso entre tamaño y calidad para tareas de escritura asistida en inglés.
- Integración con endpoints compatibles: el tag `endpoints_compatible` indica que los archivos GGUF pueden servirse mediante plataformas de inferencia compatibles, útil para test A/B frente al modelo base en safetensors.
- Comparativas de cuantización: el repositorio permite medir impacto de Q2_K frente a Q8_0 (34,7 GB) en perplejidad y calidad de respuesta usando la misma base de pruebas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización, usando los tamaños publicados por el autor como referencia de memoria de pesos (se debe añadir el margen para KV cache y activaciones):
  - Q2_K: 12,1 GB de pesos.
  - Q3_K_S: 14,2 GB; Q3_K_M: 15,9 GB; Q3_K_L: 17,4 GB.
  - IQ4_XS: 17,6 GB; Q4_K_S: 18,6 GB; Q4_K_M: 19,7 GB.
  - Q5_K_S: 22,5 GB; Q5_K_M: 23,1 GB.
  - Q6_K: 26,8 GB.
  - Q8_0: 34,7 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q6_K y Q8_0; A6000 48 GB o L40S para Q5; RTX 4090 (24 GB) para Q4_K_M con contexto moderado; RTX 3090 o RTX 4080 (16 GB) para Q3_K_M o inferiores.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M, Q4_K_S o inferiores; en GPUs de 16 GB con Q3_K_M, Q3_K_S o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; también puede cargarse el modelo base con `transformers` en formato safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| `mradermacher/llama-33B-instructed-GGUF` (este repo) | 32,5B | no disponible | GPL-3.0 | GGUF estático (Q2_K–Q8_0) y variantes i1 | Sin benchmarks publicados |
| `Secbone/llama-33B-instructed` (modelo base) | 32,5B | no disponible | GPL-3.0 | safetensors en Hugging Face | Sin benchmarks publicados |
| Otros modelos de 30-40B en GGUF (por ejemplo, cuantizaciones de la familia Llama 2 34B o Yi 34B) | similares | 4K o superior según familia | distinta según modelo | GGUF en Hugging Face | no disponible en la información proporcionada |

No se dispone de modelos comparables confirmados con datos de benchmarks en la información disponible; la comparativa se limita a señalar la relación con el modelo base del mismo autor y el formato de cuantización.

## Limitaciones y advertencias

- La model card del repositorio no documenta sesgos conocidos, datos de entrenamiento ni evaluación ética; se recomienda auditoría propia antes de uso en producción.
- Riesgo de alucinación: inherente a modelos instructivos de este tamaño sin datos de evaluación publicados; no hay verificación disponible.
- Limitaciones de idioma: el modelo declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior.
- Longitud de contexto no documentada: hay que asumir valores conservadores y verificar en pruebas propias.
- Licencia GPL-3.0: implica obligaciones de copyleft si el modelo se distribuye o se incorpora en servicios; puede ser incompatible con productos propietarios. Es una licencia inusual para modelos de IA y conviene revisarla con asesoría legal.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S, Q3_K_M) pueden degradar la calidad de las respuestas; el autor marca Q4_K_S y Q4_K_M como recomendados y Q3_K_M como "lower quality".
- El repositorio ocupa 221,4 GB y contiene múltiples archivos; descargar todo es costoso y conviene seleccionar únicamente la cuantización objetivo.
- El repo tiene pocas descargas (141) y 0 likes, sin señales de validación comunitaria; el soporte y mantenimiento no están garantizados.

## Enlaces

- Hugging Face del repo GGUF: https://huggingface.co/mradermacher/llama-33B-instructed-GGUF
- Modelo base: https://huggingface.co/Secbone/llama-33B-instructed
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/llama-33B-instructed-i1-GGUF
- Página de descarga y vista general del autor: https://hf.tst.eu/model#llama-33B-instructed-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
