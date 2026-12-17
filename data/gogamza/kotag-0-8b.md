# gogamza/kotag-0.8b

## Resumen

kotag-0.8B es un modelo de etiquetado de secuencias (token classification) en coreano, desarrollado por gogamza y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino de parámetros completos (full-parameter fine-tuning) sobre el modelo base Qwen/Qwen3.5-0.8B, con 752.393.024 parámetros de pesos y una arquitectura derivada de Qwen3.5 de tipo transformer con atención lineal (el modelo base emplea kernels de flash-linear-attention).

Su rasgo diferencial es que no genera texto: en una sola pasada hacia adelante (forward pass) aplica una cabeza de lectura compartida de 255 opciones que etiqueta cada carácter o palabra y puntúa candidatos de texto completo. Esta cabeza permite resolver tareas de espaciado de palabras (word spacing), corrección de espaciado, corrección ortográfica, enmascaramiento de datos personales (PII) y más de 15 tareas NLP guiadas por instrucciones. Es la base de PyKoSpacing KoSpacing v2 (`Spacing`, `fix()`, `spell()`).

El modelo es relevante porque demuestra un enfoque alternativo a la generación autoregresiva para tareas de etiquetado estructurado: consigue 18 ms por frase en GPU NVIDIA GB10 (0 tokens generados) frente a 586 ms del Qwen3.5-0.8B generativo, con una mejora sustancial en F1 de espaciado (0.849 frente a 0.326). El repositorio ocupa 13.5 GB e incluye pesos en safetensors, una cabeza de lectura (`readout.safetensors`), configuración de decisión (`decision_config.json`) y scripts auxiliares (`kotag.py`, `spell.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (Qwen3_5TextModel), con atención lineal y cabeza de lectura compartida de 255 opciones |
| Parametros totales | 752.393.024 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos en safetensors; se menciona `dtype='bfloat16'` en CPU y float32/bfloat16 en GPU) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `readout.safetensors` y `decision_config.json`) |

## Arquitectura y entrenamiento

kotag-0.8B parte de Qwen/Qwen3.5-0.8B, un modelo transformer de 0.8B parámetros con atención lineal (el README recomienda instalar `flash-linear-attention` para kernels rápidos en GPU NVIDIA). El ajuste fino es de parámetros completos y sustituye la generación autoregresiva por una cabeza de lectura lineal compartida de 255 opciones, sin sesgo, que se aplica sobre el estado oculto del modelo. Esta cabeza etiqueta cada unidad (carácter o palabra) con un código de opción y puntúa candidatos de texto completo, todo en una única pasada hacia adelante.

El empaquetado de la rama `main` elimina los pesos multimodales de visión no utilizados (`visual.*`, -201.21 MB) y conserva el vocabulario completo de 248.077 tokens y los pesos de lenguaje de forma declarada sin pérdida (`max|Δprob| = 0.000000e+00`). Incluye además una caché de prefijos LRU multi-tarea (`prefix_cache_size=8` en `kotag.py`). Para cargadores antiguos sin parchear se ofrece la revisión `v1.6`, con la configuración multimodal original de 1.71 GB. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Etiquetado de secuencias a nivel de carácter o palabra en coreano mediante una única pasada, sin generación de texto.
- Espaciado de palabras (word spacing): inserción de espacios en texto sin separadores.
- Reparación de espaciado (`fix()`): corrección de espaciado ruidoso conservando los espacios válidos.
- Corrección ortográfica (`spell()`): detección y corrección de errores de escritura, con modos seguro y general.
- Enmascaramiento de PII: detección de 7 tipos de datos personales en diálogos.
- Reconocimiento de entidades nombradas (NER): nombres de persona, lugares, fechas y períodos mediante criterios configurables.
- Más de 15 tareas NLP guiadas por instrucciones (instruction-steered) con preguntas zero-shot personalizadas.
- Soporte de análisis de sentimiento mediante mapas de calor (heatmaps) en la demo web.
- Integración con PyKoSpacing v2 (`Spacing`, `fix()`, `spell()`) y API directa mediante `kotag.py` y `spell.py`.
- Caché de prefijos LRU multi-tarea para acelerar peticiones repetidas.

## Casos de uso

- Normalización de texto coreano en pipelines de preprocesado: el modelo inserta espacios en texto sin separadores (Word F1 0.849 en Wikipedia) en una sola pasada de 18 ms, lo que lo hace adecuado para procesar grandes volúmenes de texto antes de tareas de tokenización o análisis.
- Corrección ortográfica en editores y correctores: `spell()` corrige errores de escritura con Edit F1 0.955 en datos curados y 0.907 en errores reales no vistos, manteniendo el 98.5% del texto limpio sin cambios (99.2% en modo seguro), lo que permite integrarlo en correctores de texto sin degradar el contenido válido.
- Enmascaramiento de PII en atención al cliente: con un 94.8% de filas completas correctas en diálogos KDPII y un recall de caracteres del 99.0%, el modelo puede anonimizar conversaciones antes de almacenarlas o enviarlas a sistemas externos.
- Extracción de entidades en documentos: el ejemplo del README etiqueta nombres de persona, lugares y fechas en una frase coreana mediante criterios B-/I- configurables, útil para indexación y extracción de metadatos.
- Reparación de espaciado en texto OCR o transcripciones: `fix()` alcanza Word F1 0.917 y precisión de edición 0.949 en texto con espaciado ruidoso, por lo que es adecuado para limpiar salidas de OCR o ASR.
- Clasificación y etiquetado zero-shot personalizado: la cabeza de 255 opciones permite definir criterios propios por instrucciones, lo que habilita tareas de etiquetado ad hoc sin reentrenamiento.
- Análisis de sentimiento y visualización: la demo web incluye mapas de calor de sentimiento, útil para revisión cualitativa de reseñas o comentarios.
- Integración en aplicaciones de escritura: la demo `demo_writer.py` expone una interfaz asíncrona de procesador de textos con API en el puerto 7870, pensada para asistencia de escritura en tiempo real.

## Benchmarks y rendimiento

| Capacidad | Benchmark | Resultado v1.6 | Comparación / notas |
|---|---|---|---|
| Espaciado de palabras | Wikipedia (sin espacios) | Word F1 0.849 | KoSpacing v1: 0.824 |
| Reparación de espaciado (`fix()`) | Wikipedia (espaciado ruidoso) | Word F1 0.917 | Precisión de edición 0.949; KoSpacing v1: 0.820 |
| Ortografía (general) | Test sintético (1.000 frases) | Edit F1 0.722 | Precisión 0.843; texto limpio conservado 98.5% (modo seguro 99.2%) |
| Ortografía (real y curado) | Curado (45) / errores reales no vistos (380) | Edit F1 0.955 / 0.907 | Ediciones en dominio formal -37.0% frente a v1.5 (sin reglas heurísticas) |
| Enmascaramiento de PII | Diálogos KDPII (7 tipos) | Fila completa 94.8% | Recall de caracteres 99.0%; KLUE-NER nombres Span F1 0.857 |
| Velocidad en GPU | Frase individual (NVIDIA GB10) | 18 ms (0 tokens) | 33× más rápido que el Qwen/Qwen3.5-0.8B generativo (586 ms, F1 0.326) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 752M parámetros, en bfloat16 los pesos ocupan aproximadamente 1.5 GB (el README indica 1,504.82 MB para el modelo de texto empaquetado), por lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: NVIDIA GB10 (medida de referencia del autor, 18 ms por frase); el README menciona ejecución en CPU con `dtype='bfloat16'` o `float32`, y `--device cpu` en las demos.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos (aproximadamente 1.5 GB en bfloat16).
- Opciones de despliegue: `transformers>=5.17` con `AutoModel` y `AutoTokenizer`, scripts `kotag.py` y `spell.py`, PyKoSpacing v2 (`backend='v2'`), y demos web con la biblioteca estándar (`examples/demo.py` en el puerto 7880, `demo_spell.py` en el 7860, `demo_writer.py` en el 7870). Para kernels rápidos en GPU NVIDIA se recomienda `flash-linear-attention` (requiere `Python.h`; omitir en CPU).
- Latencia y throughput estimados: 18 ms por frase individual en NVIDIA GB10; no se proporcionan cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kotag-0.8B | 752.393.024 | no disponible | Espaciado Word F1 0.849; PII 94.8%; 18 ms/frase | Apache 2.0 | Hugging Face (`gogamza/kotag-0.8b`) |
| Qwen/Qwen3.5-0.8B (generativo) | 0.8B | no disponible | Espaciado F1 0.326; 586 ms/frase | no disponible en la información | Hugging Face |
| KoSpacing v1 | no disponible | no disponible | Espaciado Word F1 0.824; reparación 0.820 | no disponible en la información | PyKoSpacing (GitHub) |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en coreano (`language: ko`); no se declara soporte para otros idiomas.
- Al no generar texto, no sirve para tareas generativas (resúmenes, diálogo abierto, código); su salida son etiquetas y puntuaciones sobre opciones predefinidas.
- La corrección ortográfica en test sintético general obtiene Edit F1 0.722, inferior a los resultados en dominio curado (0.955) y errores reales no vistos (0.907); conviene usar el modo seguro (`detect_threshold=0.35`, `keep_bias=0.5`) en producción.
- El enmascaramiento de PII alcanza 94.8% de filas completas, por lo que existe un margen de error del 5.2% que debe contemplarse en flujos con requisitos regulatorios estrictos.
- La rama `main` ha eliminado los pesos de visión; los cargadores antiguos sin parchear requieren la revisión `v1.6` (configuración multimodal de 1.71 GB).
- El repositorio ocupa 13.5 GB, muy por encima del tamaño de los pesos, lo que implica coste de almacenamiento y descarga.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de alucinación (el modelo no genera texto, por lo que el riesgo de alucinación se traslada a falsos positivos o negativos en el etiquetado).
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones de atribución y las del modelo base Qwen/Qwen3.5-0.8B.

## Enlaces

- Hugging Face: https://huggingface.co/gogamza/kotag-0.8b
- README en coreano: README_ko.md (en el repositorio de Hugging Face)
- PyKoSpacing (GitHub): https://github.com/haven-jeon/PyKoSpacing
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Documentación de prompts del proyecto: PROMPT.md (en el repositorio)
- Demos web incluidas en el repositorio: `examples/demo.py`, `examples/demo_spell.py`, `examples/demo_writer.py`
- Ejemplo de uso con transformers puro: `examples/transformers_only.py`
