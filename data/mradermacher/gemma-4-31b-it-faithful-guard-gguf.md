# mradermacher/gemma-4-31B-it-faithful-guard-GGUF

## Resumen

`gemma-4-31B-it-faithful-guard-GGUF` es la colección de cuantizaciones GGUF estáticas publicada por mradermacher del modelo `abacusai/Smaug-gemma-4-31B-it-faithful-guard`, un ajuste fino derivado de la familia Gemma 4 orientado a fidelidad en resúmenes, mitigación de alucinaciones, resistencia a inyección de prompts y uso en agentes con tool calling. El autor original es abacusai (Smaug), mientras que el repositorio aquí descrito corresponde exclusivamente a la conversión y cuantización a formato GGUF para inferencia local.

El modelo cuenta con 30.697.345.596 parámetros en los pesos completos según los metadatos del Hub, es decir, unos 30,7 mil millones, coherente con la nomenclatura "31B" del identificador. Se ofrece en 11 cuantizaciones (desde Q2_K de 12,0 GB hasta Q8_0 de 32,7 GB) más dos ficheros multimodales opcionales (`mmproj-f16` y `mmproj-Q8_0`), lo que permite desplegarlo en GPUs de consumo con cuantizaciones agresivas y en GPUs de servidor con cuantizaciones de alta calidad.

Su relevancia radica en cubrir un nicho concreto de producción: tareas de resumen y agentes donde la fidelidad factual frente a la fuente es crítica y donde el riesgo de prompt injection sobre herramientas es elevado. La licencia declarada es Apache 2.0 y el idioma listado en la model card es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30.697.345.596 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors para el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (la model card de la cuantización remite a `abacusai/Smaug-gemma-4-31B-it-faithful-guard` sin describirla). Los metadatos del Hub indican que pertenece a la familia Gemma 4 (`gemma4`), que es un modelo conversacional (`conversational`) con pipeline declarado de `summarization`. Los tags del repositorio señalan objetivos de entrenamiento o ajuste específicos: resistencia a `prompt-injection`, uso en `agents` y `tool-use`, fidelidad en `summarization` y reducción de `hallucination`, además de un tag `dial`.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación (RLHF, DPO u otras) para este ajuste. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención lineal. El proceso de cuantización se realizó con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, una conversión desde pesos de Hugging Face con cuantización a nivel de tensor.

## Capacidades

- Generación de texto conversacional en inglés, con perfil declarado de asistente instructivo (`-it`).
- Resumen fiel a la fuente: la nomenclatura `faithful-guard` y los tags `faithfulness` y `hallucination` indican optimización para resúmenes que no introduzcan contenido no presente en el documento original.
- Resistencia a inyección de prompts: tag explícito `prompt-injection`.
- Uso en agentes y tool calling: tags `agents` y `tool-use`.
- Capacidad multimodal: los ficheros `mmproj` (`multi-modal supplement`) permiten carga de un proyector multimodal junto con los pesos cuantizados, lo que implica soporte de entrada visual en el modelo base.
- Capacidades multilingües: únicamente inglés declarado; no se documentan otros idiomas.
- No se documenta el modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Resumen de documentación técnica con control de fidelidad: en informes largos de auditoría o actas de reunión, el modelo puede generar resúmenes donde cada afirmación sea trazable al texto original, reduciendo el riesgo de datos inventados que es crítico en entornos regulados.
- Atención al cliente con resumen automático de conversaciones: tras una sesión multi-turno o una llamada con transcripción, el modelo produce el resumen de cierre sin añadir expectativas o promesas no dichas por el agente humano, gracias al ajuste orientado a faithfulness.
- Agentes con herramientas en canal de soporte interno: la combinación de `agents` y `tool-use` permite invocar funciones (consulta de estado de pedidos, apertura de tickets) manteniendo cierta resistencia a inyección de prompts en mensajes del usuario.
- Detección y endurecimiento frente a prompt injection en pipelines RAG: el modelo puede utilizarse como capa de saneamiento de documentos recuperados antes de pasarlos al modelo principal, dado que su ajuste penaliza instrucciones incrustadas en contenido no confiable.
- Análisis de documentación con imágenes: los ficheros `mmproj` permiten pasar facturas, capturas de pantalla o diagramas junto con texto para tareas de extracción y resumen, aunque el idioma declarado es únicamente inglés.
- Despliegue local en estación de trabajo de investigación: con Q4_K_S (17,9 GB) o Q4_K_M (18,8 GB) el modelo cabe en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) y permite experimentar con resúmenes en local sin enviar datos a un servicio externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio únicamente incluye el tamaño de cada cuantización y enlaces a comparativas cualitativas de tipos de cuantización (gráfico de perplejidad de ikawrakow y notas de Artefact2), sin cifras numéricas de MMLU, HumanEval, GSM8K u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: según tipo de cuantización, entre 12 GB (Q2_K) y 32,7 GB (Q8_0) solo de pesos; hay que sumar caché KV y, si se usa multimodallidad, 0,9 GB (mmproj-Q8_0) o 1,3 GB (mmproj-f16).
- GPUs recomendadas: para Q8_0 y Q6_K se recomienda H100, A100 o GPUs de 40-80 GB; para Q4_K_S/Q4_K_M, RTX 4090 o RTX 3090 (24 GB) con holgura limitada; para Q3 y Q2, GPUs de 16 GB.
- ¿Cabe en consumer GPU? Sí, en las cuantizaciones Q2_K a Q4_K_M en GPUs de 24 GB, y hasta Q3_K_S en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio por soporte de GGUF), y servidores GGUF compatibles; los tags del repositorio incluyen `endpoints_compatible`. Para el modelo base sin cuantizar se indica `transformers` como librería.
- Latencia y throughput: no disponibles; no se han publicado mediciones específicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `mradermacher/gemma-4-31B-it-faithful-guard-GGUF` | 30,7 B | no disponible | apache-2.0 | GGUF | Ajuste orientado a fidelidad, agentes y anti prompt injection |
| `abacusai/Smaug-gemma-4-31B-it-faithful-guard` | 30,7 B | no disponible | apache-2.0 | safetensors (transformers) | Modelo base del que derivan las cuantizaciones |
| `mradermacher/gemma-4-31B-it-faithful-guard-i1-GGUF` | 30,7 B | no disponible | apache-2.0 | GGUF (imatrix) | Mismo modelo en cuantizaciones ponderadas i-matrix |

No se dispone de información sobre modelos de terceros directamente comparables (mismo tamaño y misma orientación a fidelidad/anti-inyección) en el material proporcionado; esta comparativa se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- El idioma declarado es únicamente inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- El modelo es un ajuste fino de Gemma 4; no se ha documentado la arquitectura ni el proceso de entrenamiento, por lo que no se puede evaluar el impacto del ajuste sobre capacidades generales (código, matemáticas).
- Riesgo de alucinación mitigado por el ajuste, pero no eliminado: sigue siendo un LLM de ~31 B y puede producir fabricaciones en dominios no representados.
- No se han publicado benchmarks; cualquier decisión en producción debe apoyarse en evaluación propia con datos del dominio.
- La cuantización Q2_K y Q3_K_M se marcan explícitamente como "lower quality" en la propia model card; para tareas sensibles a fidelidad conviene Q4_K_M o superior.
- Los ficheros `mmproj` son opcionales; cargar multimodalidad sin ellos desactiva la entrada de imágenes.
- El tamaño total del repositorio (213,9 GB) incluye todas las cuantizaciones; el usuario debe descargar solo el fichero necesario para su hardware.
- Licencia Apache 2.0 permisiva, pero conviene verificar la licencia y condiciones del modelo base (`abacusai/Smaug-gemma-4-31B-it-faithful-guard`) y de la familia Gemma 4 antes de un uso comercial, ya que la cadena de derivación puede introducir restricciones adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-faithful-guard-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard
- Cuantizaciones i-matrix (i1-GGUF): https://huggingface.co/mradermacher/gemma-4-31B-it-faithful-guard-i1-GGUF
- Página de descarga conveniente: https://hf.tst.eu/model#gemma-4-31B-it-faithful-guard-GGUF
- Guía de uso de ficheros GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
