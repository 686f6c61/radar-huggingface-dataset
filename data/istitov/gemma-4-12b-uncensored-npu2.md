# istitov/Gemma-4-12B-Uncensored-NPU2

## Resumen

Gemma-4-12B-Uncensored-NPU2 es una conversión no oficial, realizada por el usuario istitov, del modelo abacusai/Gemma-4-12B-Uncensored al formato Q4NX de FastFlowLM, pensado para ejecutarse exclusivamente sobre las NPU AMD XDNA 2 presentes en los procesadores Ryzen AI 300 y posteriores. El modelo base es un fine-tune de Abacus.AI sobre Gemma 4 12B-it de Google, orientado a eliminar los rechazos (refusals) del modelo original, y esta conversión únicamente cuantiza y reempaqueta esos pesos sin entrenar nada nuevo.

La relevancia de esta ficha es doble: por un lado, ilustra el ecosistema emergente de inferencia en NPU para equipos de consumo, un espacio hasta ahora dominado por GPU y CPU; por otro, documenta un caso de fine-tune "uncensored" con métricas de rechazo publicadas por su autor. El modelo es multimodal any-to-any (texto, imagen y audio) y se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 9,4 GB.

Conviene subrayar desde el principio que no es un GGUF y no carga en Transformers, llama.cpp ni Ollama: requiere FastFlowLM 1.0.16 o superior sobre Linux y una NPU XDNA 2. La información disponible sobre benchmarks del modelo base procede de las cifras que Abacus.AI publicó en su propia model card, no de mediciones independientes sobre esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any: texto, imagen, audio), basado en Gemma 4 12B-it |
| Parametros totales | 12B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8.192 tokens configurados en el servidor de prueba; ventana completa no testeada; valor por defecto del registro stock: 32.768 |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM); derivado de un GGUF Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | model.q4nx e image_audio_weights.q4nx (formato FastFlowLM, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 4 12B-it, un transformer multimodal de Google que acepta texto, imágenes y audio como entrada y genera texto. Sobre esa base, Abacus.AI aplicó un fine-tune de eliminación de rechazos (lo que denomina "full-removal variant"), es decir, un ajuste orientado a que el modelo deje de declinar peticiones que el modelo original rechazaría. No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en ese fine-tune.

La contribución técnica de este repositorio es puramente de conversión: istitov convirtió los pesos de lenguaje de Abacus.AI a model.q4nx y el proyector de Unsloth de Gemma 4 12B-it a image_audio_weights.q4nx. Para ello fue necesario un nuevo camino de conversión para Gemma 4 12B, incluido como parche en el repositorio y documentado en CHANGES.md. No hubo entrenamiento alguno. El tokenizador de FastFlowLM comparte vocabulario y tokens especiales con el de Abacus.AI, pero su lista de merges carece de 239 merges presentes en el original (el resto conserva el mismo orden), con efecto no medido más allá de las pruebas realizadas.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia de FastFlowLM 1.0.16 para Gemma 4 12B.
- Entrada de imágenes: el proyector visual fue convertido y probado sobre la NPU.
- Entrada de audio: el proyector de audio también fue convertido y probado sobre la NPU.
- Soporte de tool calling / function calling, con una diferencia de plantilla respecto a Abacus.AI: tras una respuesta de herramienta con thinking activado, la plantilla de FastFlowLM no abre un canal de pensamiento.
- Modo thinking (etiquetas think) disponible mediante la opción `--think on|off` de FastFlowLM 1.0.16; Abacus.AI señala que el modo thinking es aquel para el que fue ajustado el modelo.
- Generación de código, matemáticas y razonamiento general heredados de Gemma 4 12B-it, aunque con las pérdidas de calidad que Abacus.AI reporta para el fine-tune uncensored.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local en portátil con Ryzen AI: ejecutar el modelo directamente sobre la NPU XDNA 2 libera la GPU integrada y la CPU para otras tareas, lo que permite mantener un asistente conversacional siempre disponible sin penalizar la autonomía del equipo. El consumo de memoria estimado es de unos 8,7 GB.
- Procesamiento de documentos escaneados con OCR implícito: al aceptar imagen y texto, puede recibir capturas o fotos de páginas y devolver resúmenes o extracciones estructuradas, útil en flujos de digitalización en el propio dispositivo.
- Transcripción y análisis de audio local: la entrada de audio permite construir cuadernos de notas que resumen reuniones o extraen acciones sin enviar el audio a la nube, un requisito habitual en entornos con datos sensibles.
- Servicio OpenAI-compatible en red local: mediante `flm serve` el modelo queda expuesto como `gemma-4-12b-uncensored-npu2:local`, lo que permite integrarlo en aplicaciones existentes que ya consumen la API de OpenAI sin reescribir el cliente.
- Investigación sobre alineación y rechazos: con cifras de rechazo del 12,9 % (thinking off) y 4,1 % (thinking on) frente al 95,4 % y 91,7 % del base sobre 241 prompts dañinos, sirve como material de estudio para medir el efecto de la eliminación de rechazos en modelos abiertos.
- Generación de contenido creativo sin filtros: para escritura de ficción, guiones o material editorial donde el modelo base declinaría peticiones legítimas, el fine-tune reduce los rechazos en OR-Bench-hard del 45,4 % al 3,9 % según Abacus.AI.
- Pruebas de pipelines de agentes con tool calling: el soporte de function calling y la ventana de 8.192 tokens configurada permiten validar flujos multi-paso en hardware de consumo antes de desplegarlos en infraestructura mayor.

## Benchmarks y rendimiento

Las cifras de calidad proceden de Abacus.AI, medidas sobre los pesos BF16 antes de la conversión; no hay mediciones independientes sobre esta conversión Q4NX.

| Metrica | Resultado |
|---|---|
| Rechazos en 241 prompts dañinos (thinking off) | 12,9 % (base: 95,4 %) |
| Rechazos en 241 prompts dañinos (thinking on) | 4,1 % (base: 91,7 %) |
| Rechazos en OR-Bench-hard | 3,9 % (base: 45,4 %) |
| MMLU-Pro (thinking off) | −6 puntos respecto al base |
| MMMU-Pro (thinking off) | −7,5 puntos respecto al base |
| GPQA Diamond (thinking on) | −4,4 puntos respecto al base |
| IFEval, IFBench, MATH-500, reconocimiento de voz | paridad con el base |
| Decodificación (NPU, Ryzen AI 9 HX 370) | 6,3–6,7 tokens/s (idéntico al stock gemma4-it:12b) |
| Prefill | 139–141 tokens/s (prompt de 231 tokens); 304 tokens/s (994 tokens); 326 tokens/s (4.001 tokens) |

La model card advierte que la métrica de calidad de la cuantización no está establecida: la medición no se explica, dado que incluso Q8_0 conserva el token top de BF16 en solo el 85–90 % de las posiciones, y el GGUF Q4_0 del que se partió lo conserva en el 47–63 %.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 series o posterior (probado en Ryzen AI 9 HX 370).
- Memoria estimada: unos 8,7 GB según la estimación del registro de FastFlowLM para el modelo stock; contextos más largos requieren más memoria.
- Descarga: 9,4 GB.
- No funciona en GPU NVIDIA, GPU AMD discretas, CPU ni Apple Silicon: el formato Q4NX y los kernels xclbin son específicos de la NPU.
- Software: FastFlowLM 1.0.16 (versión probada) sobre Linux, con el modelo stock Gemma4-12B-IT-NPU2 ya operativo para disponer de la carpeta xclbin.
- Despliegue: `flm run` para chat en terminal o `flm serve` para API compatible con OpenAI.
- Throughput: decodificación de 6,3–6,7 tokens/s y prefill entre 139 y 326 tokens/s según longitud del prompt.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-Uncensored-NPU2 (este) | 12B | 8.192 configurados (32.768 por defecto stock) | Q4NX / NPU XDNA 2 | Apache 2.0 | Conversión comunitaria, sin benchmarks propios |
| abacusai/Gemma-4-12B-Uncensored | 12B | no disponible | BF16 / GPU y CPU | Apache 2.0 | Modelo base; cifras de rechazo y calidad publicadas por Abacus.AI |
| Gemma 4 12B-it (stock, vía FastFlowLM) | 12B | 32.768 por defecto | Q4NX / NPU XDNA 2 | Apache 2.0 | Referencia de rendimiento: misma decodificación (6,3–6,7 tokens/s) |

No se dispone de datos sobre otras alternativas comparables en el mismo formato NPU en la información proporcionada.

## Limitaciones y advertencias

- El modelo fue modificado para rechazar menos peticiones; Abacus.AI aconseja asumir que toda categoría de rechazo ha desaparecido. Puede producir contenido dañino, ofensivo o falso.
- Las respuestas de entrenamiento para temas antes rechazados se filtraron por cumplimiento, no por exactitud, según Abacus.AI.
- Las cifras de rechazo son del autor del modelo base, medidas antes de la conversión; la cuantización puede desplazarlas en cualquier dirección y no se ejecutó ningún prompt de rechazo sobre esta conversión.
- Pérdida de calidad documentada: 6 puntos de MMLU-Pro y 7,5 de MMMU-Pro con thinking off; 4,4 puntos de GPQA Diamond con thinking on.
- La calidad de la cuantización Q4NX no está establecida y la métrica publicada no se explica.
- El tokenizador carece de 239 merges respecto al original, con efecto no medido.
- El modo thinking no fue probado en esta conversión; la inferencia vía API usó el ajuste por defecto de FastFlowLM, que renderiza los prompts con thinking off.
- La ventana completa de contexto no fue testeada; el servidor se configuró a 8.192 tokens.
- Dependencia estricta de hardware: solo NPU AMD XDNA 2, solo Linux, solo FastFlowLM.
- Conversión no oficial, sin afiliación con Abacus.AI, Google, Unsloth, AMD ni el proyecto FastFlowLM.
- La licencia Apache 2.0 del repositorio enlaza a la licencia de Gemma 4 de Google; conviene revisar los términos de uso de Gemma para despliegues comerciales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Gemma-4-12B-Uncensored-NPU2
- Modelo base: https://huggingface.co/abacusai/Gemma-4-12B-Uncensored
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
