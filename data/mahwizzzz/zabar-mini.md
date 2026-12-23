# mahwizzzz/Zabar-Mini

## Resumen

Zabar-Mini es un modelo publicado en Hugging Face por el usuario mahwizzzz, orientado a la diacritización (zabar, zer, pesh y demás signos) de texto en urdu. Se distribuye como artefacto ONNX y está etiquetado con el idioma `ur`, lo que indica que su tarea principal es restaurar las marcas diacríticas ausentes en texto urdu, un problema habitual en corpus digitales y en OCR de baja calidad.

El modelo se publica bajo una licencia propia (`zabar-mini-model-license`) y con acceso restringido (gated), es decir, requiere aceptar las condiciones en la página de Hugging Face antes de descargar los pesos. El repositorio aparece con un tamaño de 0,0 GB y sin descargas ni likes registrados en el momento de redactar esta ficha, por lo que la información técnica disponible es muy limitada.

Por su naturaleza (ONNX, tarea de diacritización, idioma urdu), el modelo encaja en pipelines de procesamiento de texto urdu: normalización lingüística, preparación de corpus para TTS o ASR, y mejora de legibilidad en aplicaciones de OCR y edición. No hay información pública sobre arquitectura, número de parámetros ni datos de entrenamiento más allá de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizaciones concretas no especificadas) |
| Idiomas soportados | urdu (ur) |
| Licencia | zabar-mini-model-license (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la información disponible. Las etiquetas del repositorio indican únicamente que el artefacto se distribuye en formato ONNX y que la tarea es la diacritización de urdu. No constan datos sobre número de parámetros, tipo de red (transformer, CNN, híbrido u otra), longitud de contexto, volumen o composición del corpus de entrenamiento, ni sobre el uso de técnicas de ajuste como RLHF o DPO.

Tampoco se dispone de detalles sobre innovaciones técnicas (decodificación especulativa, atención lineal, cuantización específica, etc.). Cualquier afirmación sobre estos aspectos sería especulativa y no se incluye en esta ficha.

## Capacidades

- Diacritización de texto en urdu: la tarea declarada en las etiquetas del repositorio es añadir las marcas diacríticas (zabar, zer, pesh y signos asociados) a texto urdu sin vocalizar.
- Procesamiento en formato ONNX: el modelo se entrega como grafo ONNX, lo que permite su ejecución con runtimes compatibles (ONNX Runtime, etc.) en CPU o GPU.
- Idioma: únicamente urdu (`ur`); no consta soporte multilingüe.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Normalización de corpus urdu: aplicar el modelo a grandes volúmenes de texto sin diacríticos (por ejemplo, artículos de prensa o transcripciones) para obtener versiones vocalizadas antes de entrenar modelos de lenguaje o sistemas de TTS en urdu.
- Mejora de OCR en urdu: los motores de OCR suelen omitir o confundir los signos diacríticos; pasar el texto reconocido por Zabar-Mini permite restaurar la vocalización y aumentar la legibilidad del resultado.
- Preparación de datos para síntesis de voz (TTS): los sistemas TTS en urdu necesitan la vocalización para pronunciar correctamente; el modelo puede actuar como paso previo en el pipeline de generación de audio.
- Edición y publicación de contenido: integrar el modelo en herramientas de edición de texto urdu para sugerir la diacritización correcta en documentos, libros o materiales educativos.
- Enseñanza del urdu: generar versiones vocalizadas de textos didácticos para estudiantes que aún no dominan la lectura sin marcas diacríticas.
- Búsqueda y recuperación de información: normalizar consultas y documentos urdu con diacríticos para mejorar la coincidencia en motores de búsqueda o sistemas RAG sobre corpus en urdu.
- Preprocesamiento en pipelines de NLP: usar el modelo como componente previo a tareas de etiquetado morfológico, análisis sintáctico o traducción automática que se beneficien de texto vocalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio figura como 0,0 GB y no se especifican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de un artefacto ONNX de tamaño no especificado, la viabilidad en GPU de consumo no puede confirmarse con los datos disponibles.
- Opciones de despliegue: ejecución mediante ONNX Runtime (CPU o GPU) y otros runtimes compatibles con ONNX; no consta soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con modelos de diacritización de urdu. No se han identificado en la información proporcionada alternativas comparables con datos verificables de parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zabar-Mini | no disponible | no disponible | no disponible | zabar-mini-model-license | Hugging Face (gated) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos del modelo.
- Riesgo de alucinación: en tareas de diacritización, el riesgo principal es la inserción incorrecta de marcas diacríticas; no hay evaluación publicada que cuantifique la tasa de error.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente para urdu (`ur`); se desconoce la longitud máxima de entrada soportada.
- Restricciones de licencia: la licencia es `zabar-mini-model-license` y el acceso está restringido (gated); es necesario revisar y aceptar las condiciones en Hugging Face antes de cualquier uso, incluido el comercial.
- Caveats para producción: el repositorio no registra descargas ni likes, no incluye pipeline declarado y el tamaño figura como 0,0 GB, lo que sugiere que el artefacto puede no estar completo o publicado; conviene verificar la integridad de los archivos antes de integrarlo en un sistema en producción.
- Ausencia de documentación técnica: no hay model card detallada con arquitectura, datos de entrenamiento ni métricas, lo que dificulta evaluar su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/mahwizzzz/Zabar-Mini
- Referencia arXiv indicada en las etiquetas: arxiv:2612.22337 (no se ha podido verificar el contenido en la información proporcionada)
