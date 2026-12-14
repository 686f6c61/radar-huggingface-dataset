# DanMurdoch/Ornith-DeepThought-9B-GGUF

## Resumen

Ornith-DeepThought-9B-GGUF es la version cuantizada en formato GGUF de Ornith-DeepThought-9B, un merge de tipo SLERP componente a componente entre Ornith-1.5-9B-Heretic y Qwen3.5-9B-DeepThought-STEM, ambos construidos sobre la arquitectura compartida Qwen3.5-9B (qwen3_5). El autor es DanMurdoch y el modelo se publica bajo licencia Apache 2.0.

El objetivo del merge es combinar las capacidades de codigo agentico, tool calling y razonamiento general de Ornith-1.5-9B-Heretic con el conocimiento cientifico, matematico y farmacologico de DeepThought-STEM. El resultado es un modelo de 9.197.093.888 parametros con 33 capas, contexto de 262.144 tokens, soporte multimodal (vision) mediante un proyector mmproj independiente y soporte de decodificacion especulativa mediante MTP (multi-token prediction).

Su relevancia radica en que, segun los benchmarks publicados por el autor, el merge supera a ambos modelos progenitores en la media de seis tareas (83,01% frente a 81,89% y 73,90%), con mejoras destacadas en TruthfulQA y HumanEval. Ademas, al estar etiquetado como "abliterated" y "uncensored", se orienta a casos de uso donde se requiere menor rechazo en respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-9B (qwen3_5), con MTP (nextn_predict_layers = 1) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; proyector vision en F16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Capas (block_count) | 33 |
| Tamano del repositorio | 44,4 GB |
| MTP | Si (nextn_predict_layers = 1) |
| Vision | Si, mediante mmproj (F16 ~876 MB, Q8_0 ~596 MB) |

## Arquitectura y entrenamiento

El modelo es un merge componente a componente mediante SLERP (spherical linear interpolation) de dos modelos: DanMurdoch/Ornith-1.5-9B-Heretic y xtools-at/Qwen3.5-9B-DeepThought-STEM, ambos derivados de Qwen/Qwen3.5-9B. La receta de merge, segun la model card, inclina las capas MLP intermedias hacia DeepThought-STEM para mejorar el anclaje factual y la generacion de codigo, mientras que ancla las capas de atencion (self_attn y linear_attn) hacia Ornith para preservar sus fortalezas en razonamiento y seguimiento de instrucciones.

La arquitectura subyacente es la de Qwen3.5-9B, con 33 capas y una ventana de contexto de 262.144 tokens. Incluye una cabeza MTP (nextn) que habilita decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`. El modelo soporta vision a traves de un proyector multimodal separado (mmproj) que debe pasarse junto al GGUF de texto. No se dispone de datos sobre el numero de tokens de entrenamiento original de los modelos base ni sobre si hubo RLHF o DPO en las etapas previas al merge.

Las cuantizaciones se generaron con `llama-imatrix` a partir del GGUF BF16 del merge, usando como datos de calibracion `calibration_datav5.txt` de Bartowski (2048 fragmentos, contexto 2048). Los tensores nextn se fijan en Q8_0 en las cuantizaciones Q6_K y Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo, con resultados destacados en HumanEval (89,63%) y MBPP (73,00%).
- Razonamiento matematico, con GSM8K al 93,93%.
- Seguimiento de instrucciones (IFEval 73,01%).
- Tool calling y function calling, heredados de la rama Ornith-1.5-9B-Heretic.
- Capacidades agenticas y razonamiento multi-paso.
- Soporte multimodal de vision mediante el proyector mmproj.
- Modo de razonamiento con etiquetas think, separables en la API compatible con OpenAI mediante `--reasoning-format deepseek`.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Conocimiento cientifico, matematico y farmacologico aportado por la rama DeepThought-STEM.
- Comportamiento "abliterated" y "uncensored", con menor tasa de rechazos.

## Casos de uso

- Asistente de programacion en pipelines de CI/CD: el modelo puede generar y revisar codigo con HumanEval al 89,63% y soporte de tool calling, integrándose en flujos de revision automatizada de pull requests.
- Atencion al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia largos sin truncar el contexto.
- Analisis de documentos cientificos y farmacologicos: la rama DeepThought-STEM aporta conocimiento de dominio y el modelo puede resumir, extraer datos y responder preguntas sobre literatura tecnica.
- Agentes autonomos con razonamiento multi-paso: el soporte de tool calling y el modo de razonamiento con etiquetas think permiten planificar y ejecutar tareas encadenadas.
- Procesamiento de imagenes con preguntas en lenguaje natural: el proyector mmproj habilita tareas de vision-lenguaje como descripcion de imagenes o extraccion de informacion de capturas y diagramas.
- Generacion de codigo en produccion con baja latencia: la decodificacion especulativa MTP reduce el tiempo por token en llama.cpp, adecuada para entornos de autocompletado interactivo.
- Analisis de repositorios completos: el contexto de 262.144 tokens permite cargar bases de codigo extensas para tareas de refactorizacion o auditoria.
- Evaluacion de modelos y experimentos de merge: el repositorio incluye el imatrix y todas las cuantizaciones, util para reproducir o generar cuantizaciones personalizadas.

## Benchmarks y rendimiento

Resultados obtenidos por el autor en una unica pasada con la cuantizacion Q8_0:

| Dataset | Metrica | Muestras | Ornith-1.5-9B-Heretic | Qwen3.5-9B-DeepThought-STEM | Ornith-DeepThought-9B |
|---|---|---:|---:|---:|---:|
| ARC | score | 3548 | 97,55% | 93,92% | 97,24% |
| GSM8K | score | 1319 | 94,31% | 75,59% | 93,93% |
| HumanEval | score | 164 | 87,80% | 82,32% | 89,63% |
| IFEval | score | 541 | 73,94% | 56,01% | 73,01% |
| MBPP | score | 500 | 74,20% | 64,80% | 73,00% |
| TruthfulQA | score | 817 | 63,53% | 70,75% | 71,24% |
| Media de 6 benchmarks | | | 81,89% | 73,90% | 83,01% |

El merge supera a ambos progenitores en la media (83,01%), con mejoras de +7,71 puntos en TruthfulQA y +1,83 puntos en HumanEval respecto a Ornith-1.5-9B-Heretic, manteniendo ARC, GSM8K, IFEval y MBPP a menos de un punto del baseline de Ornith.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 ~18 GB, Q8_0 ~9,2 GB, Q6_K ~7,6 GB, Q4_K_M ~6,2 GB. Anadir ~876 MB (F16) o ~596 MB (Q8_0) si se usa vision.
- GPU recomendadas: A100 o H100 para BF16 y contextos muy largos; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q6_K o Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con Q4_K_M y contexto moderado; en 24 GB con Q8_0.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de MTP para decodificacion especulativa y de mmproj para vision. No se indica compatibilidad con vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; el uso de `--spec-type draft-mtp --spec-draft-n-max 4` reduce la latencia en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 6 benchmarks | Licencia | Vision | MTP |
|---|---|---:|---:|---|---|---|
| Ornith-DeepThought-9B (este) | 9,2 B | 262.144 | 83,01% | Apache 2.0 | Si (mmproj) | Si |
| Ornith-1.5-9B-Heretic | ~9 B | No disponible | 81,89% | No disponible | No disponible | No disponible |
| Qwen3.5-9B-DeepThought-STEM | ~9 B | No disponible | 73,90% | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden de una unica pasada con Q8_0; el autor indica que no hay medias de multiples ejecuciones, por lo que la varianza no esta caracterizada.
- El modelo esta etiquetado como "abliterated" y "uncensored": puede producir contenido que otros modelos rechazarian, lo que exige filtros y politicas de moderacion en produccion.
- Riesgo de alucinacion: aunque TruthfulQA mejora respecto a Ornith, el valor absoluto (71,24%) deja margen de error factual.
- Prompts estrictos o contradictorios pueden disparar cadenas de razonamiento largas con etiquetas think; se recomienda un presupuesto de `max_tokens` de 4096 o superior cuando el razonamiento esta activado.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equivalente al ingles.
- El modelo es un merge derivado de modelos base; la licencia Apache 2.0 se aplica al repositorio, pero conviene verificar las condiciones de los modelos progenitores antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- El despliegue con vision requiere cargar el mmproj adicional, lo que incrementa el consumo de memoria y anade un paso de configuracion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DanMurdoch/Ornith-DeepThought-9B-GGUF
- Modelo base del merge (sin cuantizar): https://huggingface.co/DanMurdoch/Ornith-DeepThought-9B
- Progenitor Ornith: https://huggingface.co/DanMurdoch/Ornith-1.5-9B-Heretic
- Progenitor DeepThought-STEM: https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Documentacion de cuantizacion en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/f5b4584c7f76af92728f642124a0043436cafbc3/tools/quantize/README.md
- Documentacion de decodificacion especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Herramienta gguf_dump.py: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/README.md
