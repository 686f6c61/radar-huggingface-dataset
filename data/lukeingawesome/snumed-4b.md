# lukeingawesome/SNUMED-4B

## Resumen

SNUMED-4B es un modelo vision-language de dominio médico desarrollado por el equipo SNUMED (iRAIL lab y colaboradores) para la MMBU Challenge (Track 3). Se construye sobre el modelo de lenguaje MedGemma 1.5 4B de Google, al que se somete a un ajuste fino completo, y se le sustituye la torre de visión original por un codificador médico propio basado en MedSigLIP-448 (reentrenado con datos del equipo, 264 tokens por imagen) más un conector MLP. El resultado es un modelo de 4.340.981.185 parámetros, justo por debajo del límite de 4,66 B de la Track 3.

El modelo está especializado en tareas de imagen médica a texto: responde preguntas sobre imágenes clínicas y devuelve la respuesta como un único objeto JSON, con cajas de detección en píxeles de la imagen original. Los pesos publicados son una media uniforme (soup) de continuaciones ajustadas de una misma ejecución base, combinando entrenamiento con respuestas gold y destilación de conocimiento desacoplada (DKD) desde el modelo SNUMED-31B del propio equipo.

Es relevante porque muestra una receta completa de adaptación de un VLM médico open-weight a un formato de tarea estructurado y auditable, con pesos en bfloat16, procesador propio y métricas de memoria y latencia publicadas. No obstante, se distribuye únicamente para uso de investigación y no es un dispositivo médico ni debe emplearse en decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer: MedGemma 1.5 4B (lenguaje) + MedSigLIP-448 (visión, patch 14, readout de 8 queries) + conector MLP (norm, 2 proyecciones, type embeddings, MLP residual con compuerta x2) |
| Parametros totales | 4.340.981.185 (lenguaje: 3.880.263.168; visión: 428.573.504; conector: 32.144.513) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (uso de investigación; restricciones adicionales por las licencias de los datasets de entrenamiento) |
| Formato de pesos | safetensors (902 tensores, todos en bfloat16; 8,68 GB en disco) |

## Arquitectura y entrenamiento

El modelo combina un modelo de lenguaje MedGemma 1.5 4B con ajuste fino completo y una torre de visión propia. La torre original de MedGemma se elimina y se sustituye por un codificador MedSigLIP-448 (patch 14) con un readout de 8 queries, seguido de un conector multimodal que incluye normalización, dos proyecciones, embeddings de tipo y dos MLP residuales con compuerta. Cada imagen se representa con 264 tokens soft. El procesador aplica plantilla de chat de MedGemma parcheada para renderizar imágenes antes que texto, inserta una línea con el tamaño de la imagen en píxeles, redimensiona a 448x448 en RGB con recorte previo del lado largo a 512 px y escala a [-1, 1]. No se usa el procesador de imagen de Gemma 3 incluido en el repositorio.

El entrenamiento emplea exclusivamente datasets públicos de imagen médica convertidos al formato de pregunta/respuesta de MMBU, sin datos clínicos privados. Parte de la soup se entrenó con destilación de conocimiento desacoplada (DKD, Zhao et al. 2022) desde SNUMED-31B: probabilidades top-64 del profesor en 23.024 filas etiquetadas del pool de entrenamiento (aproximadamente la mitad son imágenes que ninguno de los dos modelos vio durante el entrenamiento), aplicadas solo cuando la respuesta del profesor coincidía con la etiqueta gold y mezcladas con entrenamiento sobre respuestas gold. El conjunto público de MMBU nunca se usó como dato de entrenamiento, aunque sí como conjunto de auditoría, y sus resultados públicos informaron algunas decisiones de receta. Los pesos se exportaron con transformers 5.22.1, torch 2.11.0+cu128 y Python 3.12.3.

## Capacidades

- Generación de texto condicionada por imagen médica (pipeline image-text-to-text).
- Respuesta estructurada: la salida es un único objeto JSON, con cajas de detección `[x, y, w, h]` en píxeles de la imagen original.
- Localización y detección de hallazgos sobre imágenes clínicas mediante las cajas de detección del JSON.
- Preguntas de tipo tarea (task questions) y preguntas de contexto (context questions), con latencias diferenciadas en la evaluación del autor.
- Procesamiento de imágenes en RGB con redimensionado a 448x448 y representación de 264 tokens por imagen.
- Soporte de plantilla de chat con mensaje de sistema opcional.
- Generación greedy configurada en `generation_config.json`.
- Capacidades multilingües: no disponible.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Modo thinking, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación en visión médica: el modelo sirve como línea base reproducible para experimentos de VLM médico en formato JSON, con receta de entrenamiento, procesador y pesos documentados.
- Evaluación comparativa en la MMBU Challenge: el paquete está preparado para el arnés del organizador (`AutoProcessor` y `AutoModelForImageTextToText` con `trust_remote_code=True`), lo que facilita la carga y la verificación de resultados.
- Detección y localización de hallazgos en imágenes: la salida JSON con cajas `[x, y, w, h]` en píxeles de la imagen original permite integrar el modelo en pipelines de anotación asistida sobre imágenes médicas públicas.
- Destilación y ajuste fino posterior: al ser un fine-tune completo de MedGemma 1.5 4B con pesos en bfloat16 y sin upcast al cargar, es un punto de partida manejable para experimentos de adaptación con recursos limitados (9,0 GB de memoria GPU en pico).
- Auditoría de duplicados y solapamiento de datos: el equipo documenta una auditoría de casi duplicados (hash de imagen, pHash y emparejamiento por grupos) que sirve de referencia metodológica para otros proyectos con datos médicos públicos.
- Prototipado de asistentes de pregunta-respuesta sobre imagen clínica en entornos de investigación: con alrededor de 0,5 s por pregunta de tarea y 2,5 s por pregunta de contexto (batch 1), encaja en flujos interactivos de laboratorio.
- Validación de formato estructurado: útil para probar extracción de JSON y localización espacial en modelos pequeños antes de escalar a modelos mayores como SNUMED-31B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Por la regla anti-colusión de la MMBU Challenge (Regla 14), el equipo no publica puntuaciones ni análisis del conjunto de desarrollo antes del cierre del reto; los resultados se añadirán después del 31 de diciembre de 2026. El archivo `MMBU_EVAL.md` contiene ejemplos de comprobación de carga solicitados por el organizador.

Datos de verificación publicados por el autor: el paquete todo-bfloat16 frente a la ruta de evaluación del equipo (pesos de encoder y conector en fp32) da respuestas idénticas en 118/128 ítems de verificación, 2.878/3.103 salidas de tarea y 3.062/3.103 salidas de contexto idénticas en el conjunto público completo; el resto son pequeños desplazamientos de cajas o etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,0 GB de memoria GPU en pico según la evaluación del autor, con pesos en bfloat16 y batch 1.
- GPU recomendadas: el autor probó el modelo en una B300 (2026-12-10) con transformers 5.22.1, torch 2.14.1+cu130 y Python 3.12.3; no se indican otras GPU recomendadas.
- GPU de consumo: no disponible; con 9,0 GB de pico en bfloat16, el modelo no cabe en GPU de consumo de 8 GB y requeriría al menos 12 GB en ese formato, aunque no hay datos publicados de ejecución en ese tipo de tarjeta.
- Opciones de despliegue: `transformers` con `AutoProcessor` y `AutoModelForImageTextToText`, `trust_remote_code=True` y `dtype=torch.bfloat16`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,5 s por pregunta de tarea y 2,5 s por pregunta de contexto (batch 1, GPU compartida).
- Notas de ejecución: al cargar se desactiva cuDNN fused SDPA en todo el proceso (`torch.backends.cuda.enable_cudnn_sdp(False)`, config `mmbu_disable_cudnn_sdp`); los demás kernels SDPA siguen disponibles. En CUDA la pasada se ejecuta bajo `torch.autocast(bfloat16)`. No se hace upcast al cargar (`_keep_in_fp32_modules_strict = []`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SNUMED-4B | 4,34 B | No disponible | health-ai-developer-foundations (investigación) | Hugging Face (28 descargas, 0 likes) | Fine-tune completo de MedGemma 1.5 4B con encoder MedSigLIP-448 propio y salida JSON |
| google/medgemma-1.5-4b-it | No disponible en la información | No disponible | No disponible en la información | Hugging Face (modelo base) | Modelo base sobre el que se construye SNUMED-4B |
| google/medsiglip-448 | No disponible en la información | No disponible | No disponible en la información | Hugging Face (modelo base) | Codificador de visión base reentrenado por el equipo |
| SNUMED-31B | 31 B (según el autor) | No disponible | No disponible en la información | No disponible en la información | Modelo profesor usado para la destilación DKD |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico y no debe emplearse en decisiones clínicas.
- Licencia `health-ai-developer-foundations` con términos enlazados por el autor; además, varios datasets de entrenamiento son no comerciales, solo investigación, share-alike o sin derivados, lo que restringe el uso de los pesos en consecuencia.
- Sin puntuaciones de benchmarks publicadas antes del cierre de la MMBU Challenge (31 de diciembre de 2026), por lo que no hay evidencia pública de rendimiento frente a alternativas.
- Riesgo de alucinación no cuantificado en la información disponible; en dominio médico cualquier salida debe ser revisada por personal cualificado.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- El conjunto público de MMBU se usó como auditoría y sus resultados informaron decisiones de receta (elección de receta final, selección del modelo de Track 3 y corrección del formato de contexto), lo que introduce un posible sesgo de selección.
- La auditoría de casi duplicados detectó 248 filas de entrenamiento con solapamiento (el texto proporcionado se interrumpe en ese punto).
- Requiere `trust_remote_code=True` y desactiva cuDNN fused SDPA en todo el proceso al cargar, lo que afecta a cualquier otro modelo ejecutado en el mismo proceso.
- El procesador no usa el `preprocessor_config.json` de Gemma 3 guardado en el repositorio; hay que usar la clase de procesador del modelo.
- La salida es un único objeto JSON con cajas en píxeles de la imagen original; cualquier redimensionado previo de la imagen por parte del usuario altera las coordenadas.
- Las diferencias entre el paquete bfloat16 y la ruta de evaluación en fp32 producen pequeños desplazamientos de cajas o etiquetas en una minoría de ítems (10 de 128 en verificación; 225 de 3.103 en tarea y 41 de 3.103 en contexto sobre el conjunto público).
- Modelo con muy poca tracción pública (28 descargas, 0 likes) y creado en diciembre de 2026; sin validación independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/lukeingawesome/SNUMED-4B
- Términos de licencia health-ai-developer-foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Modelo base de lenguaje: https://huggingface.co/google/medgemma-1.5-4b-it
- Modelo base de visión: https://huggingface.co/google/medsiglip-448
- Referencia de destilación DKD (Zhao et al. 2022): no disponible en la información proporcionada
