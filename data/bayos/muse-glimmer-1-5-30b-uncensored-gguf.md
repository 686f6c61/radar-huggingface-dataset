# Bayos/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una edición cuantizada en formato GGUF del modelo multimodal Muse-Glimmer 1.5 30B de meta-models, publicada por el usuario Bayos y cuantizada por AtomicChat. El modelo base es un image-text-to-text de aproximadamente 27.850 millones de parámetros, y esta variante incorpora una edición de la dirección de rechazo (abliteration) mediante un adaptador LoRA de rango 1, orientada a eliminar las negativas a responder en dominios sensibles. Se distribuye en un amplio abanico de niveles de cuantización, desde Q8_0 (29,61 GB) hasta IQ2_XXS (7,96 GB), lo que permite desplegarlo en hardware muy diverso.

La relevancia de esta ficha radica en que documenta una de las pocas ediciones "uncensored" de un modelo multimodal de 30B con licencia Apache 2.0 y pesos listos para llama.cpp. La model card detalla métricas de fidelidad frente al modelo original (acuerdo top-1 y divergencia KL media por cuantización) y velocidades de inferencia medidas, lo que facilita la elección de archivo según el presupuesto de VRAM. No obstante, la información pública sobre arquitectura interna, contexto y benchmarks del modelo base es limitada, y así se refleja en los apartados correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; familia Muse Glimmer) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS; LoRA de rango 1; proyector de visión mmproj en BF16 (3,85 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF; mmproj BF16 |

Otros datos del repositorio: tamaño total del repo 195,8 GB, 1.490 descargas, 0 likes, creado y actualizado el 20 de diciembre de 2026. Modelo base: meta-models/Muse-Glimmer-1.5-30B (revisión 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa). Cuantizado por AtomicChat. Pipeline: image-text-to-text.

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, datos de entrenamiento, número de tokens, uso de RLHF o DPO). La model card únicamente identifica el pipeline como image-text-to-text y la familia como Muse Glimmer, lo que implica capacidad de procesar imágenes y texto de forma conjunta, con un proyector de visión separado (mmproj) que debe cargarse adicionalmente en CUDA para el procesamiento de imágenes.

La innovación técnica documentada de esta variante es la edición de la dirección de rechazo (abliteration). En la compilación actualizada del 19 de diciembre de 2026, la dirección de rechazo se extrae de la fila residual 32 a partir de prompts dañinos y benignos en inglés, y se aplica de forma idéntica a cada writer con una intensidad de 1,1. La primera compilación usaba direcciones por capa con intensidad 1,0 y seguía rechazando peticiones con esfuerzo de razonamiento `xhigh` (Extra High en Atomic Chat). Según el autor, en los prompts de prueba reservados la edición reconstruida no rechaza ninguno con esfuerzo `low` ni `xhigh`, y mantiene el MMLU del modelo original. La edición está integrada en todos los archivos cuantizados, que emplean los mismos niveles de cuantización que la versión estándar; los archivos IQ de baja precisión y Q2_K usan la misma matriz de importancia (imatrix) que los archivos estándar. Además se ofrece un adaptador LoRA de rango 1 para aplicar sobre los GGUF estándar.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational`).
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text, requiere el proyector mmproj BF16 para visión en CUDA).
- Modo de razonamiento con niveles de esfuerzo configurables (`low`, `xhigh`/Extra High).
- Edición de dirección de rechazo orientada a reducir negativas en dominios sensibles (comportamiento "uncensored").
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de cuantización con matriz de importancia (imatrix) para los niveles bajos.
- No hay información disponible sobre tool calling, function calling, uso de agentes, capacidades multilingües concretas, audio o modo de pensamiento extendido más allá del esfuerzo de razonamiento mencionado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la edición de la dirección de rechazo afecta al comportamiento del modelo en prompts sensibles, comparando las respuestas de esta variante con las del modelo estándar de AtomicChat.
- Despliegue local en equipos de consumo: con cuantizaciones Q4_K_M (16,94 GB) o IQ4_XS (15,22 GB) el modelo cabe en GPUs de 24 GB como la RTX 4090, permitiendo ejecutar un modelo multimodal de ~28B sin conexión a servicios en la nube.
- Asistentes conversacionales sin filtros en entornos controlados: para prototipos de chat donde se necesita que el modelo responda a temas que los modelos alineados rechazan, con la advertencia de que requiere supervisión humana.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text con el mmproj BF16 permite tareas de captioning o preguntas sobre imágenes en local, útil en entornos con requisitos de privacidad de datos.
- Evaluación comparativa de cuantizaciones: la tabla de la model card (acuerdo top-1 y divergencia KL media por archivo) permite seleccionar el nivel de cuantización óptimo según el equilibrio entre calidad y tamaño para un caso de uso concreto.
- Integración en pipelines llama.cpp: los archivos GGUF son directamente cargables en llama.cpp y en aplicaciones compatibles como Atomic Chat, lo que facilita su incorporación a herramientas de desarrollo existentes.
- Aplicación del adaptador LoRA sobre GGUF estándar: el adaptador de rango 1 (0,01 GB) permite aplicar la edición de rechazo sobre cualquier GGUF estándar del modelo base, desde BF16 hasta baja precisión, sin descargar una variante completa.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) más allá de afirmar que la edición mantiene el MMLU del modelo original sin dar cifras. Sí proporciona métricas de fidelidad y velocidad por cuantización:

| GGUF | GB en disco | Acuerdo top-1 | Divergencia KL media | Prompt tok/s | Generación tok/s |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,61 | 96,896% | 0,00821 | 2648,7 | 53,1 |
| Q6_K | 22,87 | 96,848% | 0,00944 | 1961,1 | 57,8 |
| Q5_K_M | 19,81 | 96,084% | 0,01283 | 2167,7 | 60,6 |
| Q4_K_M | 16,94 | 94,752% | 0,02527 | 2256,0 | 69,3 |
| IQ4_XS | 15,22 | 94,911% | 0,02357 | 2693,9 | 81,7 |
| Q3_K_M | 13,68 | 91,147% | 0,06522 | 2025,1 | 76,5 |
| IQ3_S | 12,52 | 92,064% | 0,05725 | 2182,3 | 63,6 |
| IQ3_XXS | 11,14 | 89,974% | 0,08991 | 2224,4 | 71,1 |
| Q2_K | 10,69 | 86,516% | 0,16359 | 1501,3 | 94,6 |
| IQ2_M | 9,85 | 86,064% | 0,17517 | 1791,0 | 70,5 |
| IQ2_S | 9,13 | 82,979% | 0,25937 | 1790,8 | 72,1 |
| IQ2_XS | 8,71 | 81,171% | 0,31001 | 1848,4 | 74,6 |
| IQ2_XXS | 7,96 | 75,721% | 0,49812 | 2394,3 | 81,1 |

Las métricas de velocidad se midieron en un entorno no especificado en la información disponible. El LoRA (0,01 GB) no tiene métricas propias.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~8 GB con IQ2_XXS (7,96 GB de pesos) hasta ~30 GB con Q8_0 (29,61 GB); añadir ~3,85 GB si se procesan imágenes en CUDA con el mmproj BF16.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño de pesos, Q4_K_M (16,94 GB) e IQ4_XS (15,22 GB) caben en GPUs de 24 GB como la RTX 4090; Q8_0 (29,61 GB) requiere GPUs de 32 GB o más (A100 40 GB, H100). No hay datos de rendimiento en A100, H100 ni otras GPUs profesionales.
- Cabe en GPU de consumo: sí, con cuantizaciones de Q4_K_M hacia abajo en tarjetas de 24 GB; las variantes IQ2/IQ3 permiten acercarse a 12-16 GB de VRAM.
- Opciones de despliegue: llama.cpp (librería declarada), Atomic Chat (aplicación recomendada por el autor de la cuantización) y endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: según la tabla anterior, la generación oscila entre 53,1 tok/s (Q8_0) y 94,6 tok/s (Q2_K), y el prompt entre 1501,3 tok/s (Q2_K) y 2693,9 tok/s (IQ4_XS), en el entorno de medida no especificado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia interna es el modelo base meta-models/Muse-Glimmer-1.5-30B y su versión estándar cuantizada publicada por AtomicChat (AtomicChat/Muse-Glimmer-1.5-30B-GGUF), de la que esta variante difiere únicamente por la edición de la dirección de rechazo integrada y por el adaptador LoRA adicional. No se han publicado datos que permitan comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La edición de dirección de rechazo elimina las negativas en dominios sensibles; el modelo puede generar contenido dañino, ilegal o inapropiado sin filtros, por lo que requiere supervisión humana y políticas de uso claras en cualquier despliegue.
- La información sobre el modelo base es escasa: no se conocen la longitud de contexto, los idiomas soportados ni la arquitectura interna, lo que dificulta planificar despliegues en producción.
- No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K); solo se afirma que la edición mantiene el MMLU del original, sin cifras verificables.
- La edición se calibró con prompts dañinos y benignos en inglés; su comportamiento en otros idiomas o dominios no está documentado.
- Las cuantizaciones IQ2 y Q2_K muestran degradaciones notables (acuerdo top-1 por debajo del 87% y divergencia KL de hasta 0,498 en IQ2_XXS), por lo que no son recomendables para tareas sensibles a la precisión.
- El procesamiento de imágenes en CUDA requiere descargar y cargar el proyector mmproj BF16 (3,85 GB) además del archivo GGUF.
- Aunque la licencia es apache-2.0, la responsabilidad legal del uso de una variante sin filtros recae en el usuario; conviene revisar las políticas de uso aceptable aplicables.
- La model card contiene enlaces de afiliación y promoción de servicios de terceros (Atomic Chat, AI/ML API); no son requisitos técnicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bayos/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF estándar (sin edición): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Archivos de la variante uncensored (prefijo de descarga): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/resolve/main/
- Aplicación Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API de terceros (AI/ML API): https://aimlapi.com/lp/muse-glimmer-1-5-30b-uncensored
