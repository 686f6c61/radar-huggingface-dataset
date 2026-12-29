# cyttic/exp44-crnn-mishneh-pre-unlab-f2

## Resumen

exp44-crnn-mishneh-pre-unlab-f2 es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) desarrollado por el usuario cyttic, que implementa un lector de línea basado en una CRNN (red neuronal convolucional recurrente) con decodificación CTC. Se trata de un experimento aislado (exp44, run `c_f2_pre_s42`) orientado a evaluar un método de entrenamiento con páginas no etiquetadas sobre manuscritos hebreos medievales.

El modelo se ha preentrenado desde cero con 50.000 líneas sintéticas generadas localmente (conjunto `mt_glyph_c_f2_50k`) y se evalúa sobre el *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardí), con transcripciones del grupo de hebreo de la HTR Winter School 2025. Sobre las páginas de desarrollo (2 páginas, 152 líneas, decodificación greedy) alcanza un CER de 0,2180 y un WER de 0,8329.

Su relevancia es metodológica más que de producto: documenta un experimento reproducible con licencia MIT y pesos safetensors de 5,3 millones de parámetros, útil para investigadoras en HTR de escrituras históricas y para comparar estrategias de preentrenamiento sintético frente a etiquetado manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de linea, no de secuencia larga) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre escritura hebrea manuscrita) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN: extractor convolucional de características seguido de capas recurrentes y cabeza de salida entrenada con pérdida CTC para alineamiento sin segmentación a nivel de carácter. El experimento corresponde a la variante `pre` (preentrenamiento desde cero) con semilla 42 y fold 2 del conjunto sintético local `mt_glyph_c_f2_50k`, compuesto por 50.000 líneas sintéticas generadas a partir de glifos de la escritura del manuscrito.

No se indica en la información disponible el número de tokens de entrenamiento (en este dominio, líneas de texto), la composición exacta del dataset, ni si se aplicó algún tipo de ajuste posterior como RLHF o DPO (no aplicable habitualmente en HTR). La innovación propuesta es el uso de páginas no etiquetadas dentro del método "unlabelled-pages" (exp44), del que el modelo es un punto de control intermedio; los detalles del procedimiento no están publicados en la model card.

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de línea mediante CTC.
- Decodificación greedy de alineamientos carácter a carácter.
- Preentrenamiento desde cero sobre datos sintéticos, lo que permite reutilizar el punto de control como base para ajuste fino con páginas etiquetadas.
- Capacidad multilingüe: no disponible (orientado a escritura hebrea sefardí).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (no es un modelo de lenguaje generativo general).
- Modo thinking, visión general o audio: no disponible.

## Casos de uso

- Transcripción asistida de manuscritos hebreos medievales: el modelo produce transcripciones a nivel de línea con CER de 0,2180 sobre las páginas de desarrollo, lo que sirve como primer borrador para revisión humana en proyectos de digitalización como Ktiv.
- Investigación en HTR con datos limitados: permite comparar el método de páginas no etiquetadas (exp44) frente a líneas etiquetadas manualmente, con pesos MIT y tamaño reducido (5,3 M de parámetros) que facilitan la reproducibilidad.
- Generación de datos sintéticos para entrenamiento: al estar preentrenado sobre `mt_glyph_c_f2_50k`, puede usarse como punto de partida para ajuste fino con nuevos lotes sintéticos de otras manos o manuscritos.
- Evaluación de pipelines de decodificación CTC: el modelo permite medir el impacto de estrategias de decodificación (greedy frente a beam search) sobre CER y WER en escritura histórica.
- Catalogación y búsqueda en archivos: transcripciones aproximadas de líneas permiten indexar fragmentos y localizar pasajes en colecciones digitalizadas antes de la transcripción definitiva.
- Docencia y formación en HTR: por su licencia permisiva y su tamaño, es adecuado como ejemplo didáctico en cursos de humanidades digitales sobre reconocimiento de escritura histórica.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Paginas de desarrollo (2 paginas, 152 lineas, greedy) | CER | 0,2180 |
| Paginas de desarrollo (2 paginas, 152 lineas, greedy) | WER | 0,8329 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las métricas de desarrollo anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros y pesos safetensors, el modelo ocupa del orden de decenas de megabytes, por lo que la inferencia cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos GB de VRAM es suficiente. GPU de datacenter (A100, H100) innecesarias para inferencia.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: no disponibles en la model card; al ser safetensors con arquitectura CRNN, requiere cargar los pesos en el código de inferencia del proyecto (no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de HTR hebreo con los que establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-pre-unlab-f2 | 5.329.926 | no disponible | 0,2180 (dev, greedy) | MIT | Hugging Face |
| Alternativas HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- CER de 0,2180 y WER de 0,8329 sobre solo 2 páginas de desarrollo: la evaluación es muy reducida y no permite extrapolar el rendimiento a otras manos, manuscritos o condiciones de escaneo.
- Entrenado únicamente sobre escritura hebrea sefardí del *Mishneh Torah* (Or. 10037); fuera de ese dominio (otras escrituras, otros idiomas, impresos) el rendimiento es desconocido.
- No se publican las imágenes de línea ni los conjuntos sintéticos, lo que limita la reproducción exacta del experimento.
- Riesgo de error elevado en caracteres poco frecuentes y en abreviaturas propias de manuscritos hebreos.
- El modelo es un punto de control experimental (`exp44`, fold 2, semilla 42), no un modelo de producción; no hay garantía de mantenimiento ni de soporte.
- Licencia MIT: permite uso comercial, pero las transcripciones de origen están bajo CC BY-SA 4.0 y las imágenes pertenecen a la British Library / National Library of Israel (proyecto Ktiv), por lo que hay que respetar las condiciones de esas fuentes.
- No se indican sesgos conocidos ni evaluaciones de robustez; al ser un modelo de reconocimiento y no generativo, el riesgo de alucinación se manifiesta como sustituciones de caracteres plausibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f2
- Repositorio de transcripciones (HTR Winter School 2025, grupo de hebreo, CC BY-SA 4.0): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imágenes, British Library / National Library of Israel): no disponible (no se proporciona URL en la model card)
