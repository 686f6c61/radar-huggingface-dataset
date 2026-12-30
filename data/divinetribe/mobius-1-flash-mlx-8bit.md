# divinetribe/mobius-1-flash-MLX-8bit

## Resumen

MOBIUS-1 Flash es un modelo de decisión multimodal de 9.000 millones de parámetros construido sobre una arquitectura Loop Transformer: lee una entrada (texto, imagen, PDF o vídeo) una sola vez y responde a preguntas sobre ella devolviendo probabilidades, en lugar de generar texto libre. Lo desarrolla el equipo MOBIUS (repositorio original `vllm-sr/mobius-1-flash`), y esta ficha corresponde a una conversión a formato MLX en 8 bits publicada por el usuario `divinetribe` para Apple Silicon.

El interés actual reside en su enfoque: no es un chatbot, sino un clasificador de cero ejemplos (zero-shot) con nueve tipos de consulta (Choice, Yes/No, Score, Set y seis extensiones: Extract, Span, Verify, Relation, Box y Track), lo que lo sitúa en el terreno de los modelos de decisión estructurada con visión. Esta build cuantizada reduce los pesos a 9,7 GiB en disco manteniendo, según el autor de la conversión, el 100 % de coincidencia de respuestas con la referencia en FP32 sobre un conjunto de 13 peticiones (47 preguntas) y sobre una secuencia de vídeo de 14 instantes.

La relevancia práctica es que permite ejecutar un modelo de 9B multimodal con decodificación por atención delta con compuertas (gated delta attention) y atención completa alterna en hardware Apple, con una latencia de 114 ms en la primera consulta de ejemplo en un M5 Max.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Loop Transformer híbrido: 32 capas de pesos, con las capas 4 a 15 formando tres bucles de cuatro que se ejecutan dos veces (profundidad efectiva de 44 capas); atención completa bidireccional cada cuarta capa y gated delta attention en el resto |
| Parámetros totales | 9.000 millones (según la model card: "9B Loop Transformer") |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Esta build: 8 bits (MLX affine, grupos de 64) en las proyecciones y el embedding de la red de texto; el codificador de visión, las normas, las convoluciones, el readout y las extensiones permanecen en su precisión original. Otras builds publicadas: BF16 y 6 bits. Una build de 4 bits no se publicó |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX); tamaño del repositorio 10,3 GB |

## Arquitectura y entrenamiento

La red de texto tiene 32 capas de pesos. Las capas 4 a 15 se organizan en tres bucles de cuatro capas que se ejecutan dos veces con los mismos pesos, con cada vuelta recorriendo la mitad del camino mediante `x = x + 0.5 * (F(x) - x)`, de modo que el modelo opera con una profundidad efectiva de 44 capas. Cada cuarta capa usa atención completa en ambas direcciones; el resto utiliza gated delta attention, implementada como kernel de Metal en FP32 dentro de `mobius_flash_mlx/kernels.py`. El estado se lee una sola vez: cada pregunta parte de las claves, valores y memorias que dejó la entrada en cada capa y vuelta, y ve el estado completo y a sí misma, nunca a otra pregunta. La respuesta se lee en el último token de la pregunta mediante `readout.safetensors`.

El codificador de visión se distribuye en BF16 en `vision/model.safetensors`. Las normas, convoluciones, regla delta, atención de las preguntas y mezcla de los bucles se ejecutan en FP32 cuando el original lo hace en FP32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card tampoco detalla el proceso de entrenamiento del modelo base, solo la conversión a MLX, que se genera desde la build BF16 con `convert.py`.

## Capacidades

- Clasificación de cero ejemplos con probabilidad de salida en nueve tipos de consulta: Choice, Yes/No (`noul`), Score, Set, Extract, Span, Verify, Relation, Box y Track.
- Procesamiento multimodal: texto, imágenes, PDF (mediante `pypdfium2`) y vídeo (mediante `opencv-python-headless`).
- Localización espacial: tipo Box (cajas delimitadoras como fracciones del lado del fotograma) y Track sobre secuencias de vídeo (seguimiento en el tiempo, con probabilidad de visibilidad por instante).
- Extracción de entidades y spans, verificación de afirmaciones y clasificación de relaciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo está diseñado para responder preguntas puntuales sobre una entrada, no para diálogo libre).
- Capacidades multilingües: no disponibles.
- Formato de salida no generativo: devuelve probabilidades por pregunta, no texto libre.

## Casos de uso

- Enrutado de tickets de soporte: con un tipo Choice se asigna cada mensaje de cliente al equipo correcto ("returns" frente a "billing") con una probabilidad asociada, lo que permite fijar umbrales de derivación automática sin fine-tuning por vez primera.
- Moderación y verificación de contenido: con preguntas Yes/No (`noul`) se obtiene la probabilidad de que una imagen o un texto cumpla una condición ("¿enseña contenido violento?"), integrable en pipelines de filtrado como puntuación continua.
- Extracción de campos en facturas y PDF: los tipos Extract y Span recuperan datos concretos de un PDF procesado con `pypdfium2` sin necesidad de plantillas, útil para digitalización de documentos administrativos.
- Detección y seguimiento de objetos en vídeo: el tipo Track se evaluó sobre un clip de 14 instantes devolviendo cajas y probabilidad de visibilidad, aplicable a análisis de grabaciones de vigilancia o conteo de objetos.
- Clasificación de imágenes con localización: el tipo Box permite saber no solo si aparece un objeto (el ejemplo de la card detecta el telescopio espacial Hubble en una fotografía) sino dónde aparece.
- Verificación factual y relación de pares: los tipos Verify y Relation sirven para comprobar si una afirmación es sostenida por un documento o si dos entidades mantienen una relación determinada en un corpus.
- Puntuación de similitud o calidad: el tipo Score permite ordenar candidatos de forma consistente y compararlos mediante una probabilidad normalizada, sin depender de embeddings separados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Lo que sí reporta es una comparación de la fidelidad de la conversión frente a la referencia en PyTorch FP32 sobre 13 peticiones (47 preguntas) y sobre un clip de vídeo:

| Build | Misma respuesta que la referencia | Choice / Yes-No / Score | Diferencia media de probabilidad | Diferencia máxima de probabilidad |
| --- | ---: | ---: | ---: | ---: |
| MLX FP32 (verificación del port) | 47/47 | 39/39 | 0,0001 | 0,0023 |
| MLX BF16 | 47/47 | 39/39 | 0,0012 | 0,0174 |
| MLX 8-bit (esta build) | 47/47 | 39/39 | 0,0015 | 0,0220 |
| MLX 6-bit | 47/47 | 39/39 | 0,0039 | 0,0360 |
| 4-bit (no publicada) | 46/47 | 38/39 | 0,0180 | 0,2142 |
| Referencia PyTorch BF16 (escala) | 47/47 | 39/39 | 0,0009 | 0,0119 |

Vídeo (clip del alce, Track sobre 14 instantes más una pregunta Choice y una Yes/No):

| Build | Visibilidad correcta | Cambio máximo en probabilidad de visibilidad | Cambio máximo en borde de caja | Resto de respuestas iguales |
| --- | ---: | ---: | ---: | ---: |
| MLX BF16 | 14/14 | 0,015 | 0,013 | 2/2 |
| MLX 8-bit | 14/14 | 0,015 | 0,016 | 2/2 |
| MLX 6-bit | 14/14 | 0,023 | 0,014 | 2/2 |
| 4-bit (no publicada) | 14/14 | 0,044 | 0,209 | 2/2 |
| Referencia PyTorch BF16 | 14/14 | 0,006 | 0,007 | 2/2 |

Los bordes de las cajas se expresan como fracción del lado del fotograma. La build de 4 bits mantuvo 46 de 47 respuestas (97,9 %; falló en hubble / color), por debajo del umbral del 99 % que el autor de la conversión fijó para publicar, y por eso no está disponible.

## Requisitos de hardware

- Weights en disco: 9,7 GiB para esta build de 8 bits; repositorio completo 10,3 GB.
- Memoria máxima medida en el conjunto de prueba: 11,7 GB (la fotografía y el PDF son los casos más exigentes) en un Apple M5 Max con 128 GB.
- Requisito exclusivo de Apple Silicon: la librería es MLX, por lo que solo funciona en chips Apple (M1 o superior); no hay rutas CUDA publicadas para esta build.
- Latencia: 114 ms en el primer ejemplo de la card en caliente (2 preguntas, 173 tokens); 1,8 s en la fotografía con 7 preguntas incluyendo Box en la primera ejecución. Son ejecuciones individuales, no promediadas.
- Throughput: no disponible.
- Opciones de despliegue: el runner propio `mobius_flash_mlx` (instalable con `pip install mlx numpy pillow tokenizers huggingface_hub`), lanzado con `python -m mobius_flash_mlx . request.json`. No se documenta vLLM, llama.cpp, Ollama ni TGI para esta build; el modelo original en PyTorch puede cargarse con `trust_remote_code`.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. El formato de decisión (probabilidades por pregunta estructurada en nueve tipos, con seguimiento en vídeo y cajas) no coincide con el de clasificadores de visión-lenguaje habituales ni con LLM generativos. Las alternativas directamente publicadas de este mismo modelo son:

| Modelo | Cuantización | Pesos en disco | Fidelidad frente a FP32 (47 preguntas) | Licencia | Disponibilidad |
| --- | --- | ---: | ---: | --- | --- |
| divinetribe/mobius-1-flash-MLX-bf16 | BF16 | No disponible | 47/47, diferencia media 0,0012 | Apache-2.0 | Pública |
| divinetribe/mobius-1-flash-MLX-8bit | 8 bits | 9,7 GiB | 47/47, diferencia media 0,0015 | Apache-2.0 | Pública (esta ficha) |
| divinetribe/mobius-1-flash-MLX-6bit | 6 bits | No disponible | 47/47, diferencia media 0,0039 | Apache-2.0 | Pública |
| vllm-sr/mobius-1-flash | FP32/BF16 (PyTorch) | No disponible | Referencia | Apache-2.0 | Pública |

## Limitaciones y advertencias

- Es un modelo de decisión, no un generador: no produce texto libre ni mantiene conversaciones; si se necesita un asistente generativo hay que usar otro modelo.
- Las preguntas son independientes entre sí: cada consulta ve el estado de la entrada y a sí misma, nunca a otra pregunta, por lo que no se puede construir un encadenamiento conversacional con el contexto de preguntas anteriores.
- Cuantización: la build de 8 bits cambia probabilidades hasta 0,022 respecto a la referencia FP32, comparable al ruido que introduce ejecutar PyTorch en BF16 (0,0119), pero superior al de la build BF16 (0,0174). No es recomendable pasar a precisión más baja que 6 bits, ya que la build de 4 bits se descartó por reducir la coincidencia al 97,9 %.
- Hardware restringido: solo funciona en Apple Silicon; las métricas de velocidad y memoria son de un único M5 Max con 128 GB, sin promediar y sin datos de otros chips.
- Idiomas: la model card no declara idiomas soportados, por lo que no hay garantía de funcionamiento fuera del inglés.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; al devolver probabilidades, el riesgo se traslada a la calibración de umbrales, que el usuario debe fijar.
- Licencia Apache-2.0 con cláusula de atribución del original: el aviso de licencia y `NOTICE` reconocen al equipo MOBIUS como autor del modelo y de los pesos, y a `divinetribe` como autor únicamente del runner y de la conversión.
- Proyecto sin adopción pública a fecha de creación (0 descargas, 0 likes), por lo que no hay evidencia comunitaria de robustez en producción ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face (esta build): https://huggingface.co/divinetribe/mobius-1-flash-MLX-8bit
- Modelo base original: https://huggingface.co/vllm-sr/mobius-1-flash
- Build MLX BF16: https://huggingface.co/divinetribe/mobius-1-flash-MLX-bf16
- Build MLX 6 bits: https://huggingface.co/divinetribe/mobius-1-flash-MLX-6bit
- Repositorio de código, paper, demos y blog: no disponibles en la información proporcionada
