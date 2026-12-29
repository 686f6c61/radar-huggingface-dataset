# cyttic/exp44-crnn-mishneh-pre-k9-f2-seed44

## Resumen

`exp44-crnn-mishneh-pre-k9-f2-seed44` es un modelo de reconocimiento de texto manuscrito (HTR) entrenado por el usuario cyttic como parte del experimento `exp44`, que evalúa un método de anotación basado en páginas sin etiquetar. Se trata de un lector CRNN con capa CTC, entrenado desde cero sobre 50.000 líneas sintéticas (conjunto local `mt_glyph_d_f2_50k`) y evaluado sobre un manuscrito hebreo medieval: el *Mishneh Torah* conservado en la British Library (Or. 10037), en escritura sefardí del siglo XV.

El modelo resuelve la transcripción automática de líneas manuscritas en hebreo, un dominio con escasez de datos etiquetados donde los enfoques sintéticos y de preentrenamiento resultan relevantes. Su interés radica en documentar la ejecución `d_f2_pre_s44` (preentrenamiento desde cero, semilla 44, fold 2) del método de páginas sin etiquetar, con métricas publicadas sobre dos páginas de desarrollo. El repositorio tiene 5.329.926 parámetros en formato safetensors y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con capa CTC (lector de líneas de texto manuscrito) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; el entrenamiento y la evaluación se centran en hebreo manuscrito |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (red convolucional recurrente) con decodificación CTC, orientada a la transcripción de líneas de imagen a secuencia de caracteres. El entrenamiento parte desde cero (pretrain from scratch) sobre 50.000 líneas sintéticas generadas en el conjunto local `mt_glyph_d_f2_50k`, correspondiente al fold 2 y a la semilla 44 de la ejecución `d_f2_pre_s44`.

La evaluación se realizó sobre dos páginas de desarrollo del *Mishneh Torah* (British Library, Or. 10037; 152 líneas) con decodificación greedy, obteniendo CER 0,2811 y WER 0,8961. No se dispone de información sobre el número total de tokens o épocas, la composición detallada del dataset sintético ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea mediante decodificación CTC.
- Transcripción de escritura hebrea sefardí de época medieval (siglo XV).
- Entrenamiento sobre datos sintéticos, lo que permite generar corpus de entrenamiento sin anotación manual.
- Decodificación greedy sobre las líneas de imagen.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo de pensamiento.
- No se documenta soporte multilingüe más allá del hebreo del corpus evaluado.

## Casos de uso

- Digitalización de manuscritos hebreos medievales: el modelo transcribe líneas de imagen a texto, sirviendo como base para proyectos de preservación y acceso a fondos como la colección Ktiv.
- Investigación en HTR con datos escasos: permite reproducir la ejecución `d_f2_pre_s44` y comparar el método de páginas sin etiquetar frente a enfoques supervisados.
- Generación de transcripciones preliminares para revisión humana: con un CER de 0,2811 sobre desarrollo, las salidas pueden usarse como borrador que un filólogo corrige.
- Experimentación con preentrenamiento sintético: las 50.000 líneas sintéticas pueden reutilizarse para evaluar el impacto del dominio sintético en la transcripción de escritura histórica.
- Línea base de referencia en benchmarks de HTR hebreo: sus métricas CER/WER permiten comparar futuras iteraciones del mismo pipeline.
- Integración en pipelines de anotación asistida: el modelo puede ejecutarse por lotes sobre imágenes de líneas para acelerar la creación de conjuntos etiquetados.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Desarrollo (2 paginas, 152 lineas, Mishneh Torah, decodificacion greedy) | CER | 0,2811 |
| Desarrollo (2 paginas, 152 lineas, Mishneh Torah, decodificacion greedy) | WER | 0,8961 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 5.329.926 parámetros, la inferencia en precisión estándar es muy ligera y cabe holgadamente en cualquier GPU de consumo, aunque no se publican mediciones.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente.
- Cabe en GPU consumer: sí, por el reducido número de parámetros, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: no disponible. El repositorio solo publica pesos en safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (HTR hebreo con CRNN-CTC) ni métricas de alternativas.

## Limitaciones y advertencias

- El CER de 0,2811 y el WER de 0,8961 sobre desarrollo indican un rendimiento bajo para transcripción automática sin revisión humana; el WER cercano a 0,9 implica que la mayoría de las palabras presentan errores.
- La evaluación se limita a dos páginas (152 líneas) y a una única decodificación greedy, por lo que la generalización a otros manuscritos o escribas no está demostrada.
- El modelo está especializado en escritura hebrea sefardí del siglo XV; su comportamiento en otros idiomas, alfabetos o épocas no está documentado.
- El entrenamiento se basa en datos sintéticos; puede existir una brecha de dominio entre las líneas sintéticas y manuscritos reales.
- Las imágenes de líneas y los conjuntos sintéticos no se publican en el repositorio, lo que dificulta la reproducción exacta del entrenamiento.
- Riesgo de sesgo ligado al corpus de una única obra y manuscrito; no se documentan análisis de sesgo.
- Licencia MIT: permite uso comercial y modificación, pero las transcripciones de referencia (CC BY-SA 4.0) y las imágenes de la British Library y Ktiv tienen sus propias condiciones de uso que deben respetarse.
- No se documentan restricciones adicionales de uso en producción, pero la precisión actual limita su empleo sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f2-seed44
- Repositorio de transcripciones (HTR Winter School 2025, grupo hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
