# cyttic/exp44-crnn-mishneh-ft-k2-f2-seed43

## Resumen

`cyttic/exp44-crnn-mishneh-ft-k2-f2-seed43` es un modelo de reconocimiento de texto manuscrito (HTR) de tipo CRNN con decodificación CTC, desarrollado por el usuario `cyttic` en el marco del experimento exp44 (método de páginas sin etiquetar) y entrenado como ajuste fino desde `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed43` con semilla 43 y partición (fold) 2. El problema que resuelve es la transcripción automática de líneas manuscritas del *Mishneh Torah* (Londres, British Library, Or. 10037, escritura sefardí del siglo XV).

Es relevante en el ámbito de la HTR hebrea porque aplica el método de páginas sin etiquetar sobre un corpus muy pequeño: únicamente 153 líneas transcritas de 2 páginas. El modelo arroja sobre las páginas de desarrollo (2 páginas, 152 líneas, decodificación greedy) un CER de 0,0380 y un WER de 0,1723. Con 5.329.926 parámetros de pesos, es un modelo pequeño, apto para GPU de consumo, y se publica con licencia MIT.

No se dispone de información pública sobre arquitectura interna detallada, longitud de contexto, cuantizaciones ni datos de benchmarks adicionales más allá de las métricas de desarrollo reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre escritura hebrea manuscrita sefardí del siglo XV) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional recurrente (CRNN) con cabeza CTC, orientada a reconocer líneas de texto manuscrito como secuencia de caracteres. Se trata de un ajuste fino del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed43`, con semilla 43 y partición 2, dentro del método experimental exp44 de páginas sin etiquetar.

Los datos de entrenamiento son 153 líneas transcritas procedentes de 2 páginas del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV, escritura sefardí). Las transcripciones provienen de la HTR Winter School 2025, grupo de hebreo (liderado por Bianca Plattner), con licencia CC BY-SA 4.0; las imágenes proceden del proyecto "Ktiv" (British Library / National Library of Israel). Ni las imágenes de línea ni los conjuntos sintéticos están publicados en el repositorio. No consta uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Reconocimiento óptico de texto manuscrito (HTR) a nivel de línea mediante decodificación CTC.
- Transcripción de manuscritos hebreos en escritura sefardí del siglo XV.
- Evaluación sobre líneas individuales, con métricas CER y WER.
- Entrenamiento y ajuste fino con muy pocos datos etiquetados (153 líneas).
- No se reportan capacidades de razonamiento, generación de código, matemáticas, visión general, tool calling ni agentes.

## Casos de uso

- Transcripción asistida de manuscritos hebreos de archivo: el modelo convierte imágenes de líneas en texto para agilizar la catalogación en bibliotecas y proyectos de digitalización como Ktiv.
- Investigación filológica sobre el *Mishneh Torah*: permite obtener borradores de transcripción de páginas no etiquetadas que después se revisan manualmente, reduciendo el coste de transcripción.
- Generación de datos para modelos mayores: las transcripciones producidas pueden servir como pseudo-etiquetas para entrenar o evaluar modelos HTR de mayor tamaño.
- Evaluación de metodologías de aprendizaje con pocos datos: el checkpoint documenta el rendimiento del método exp44 sobre 153 líneas etiquetadas, útil para reproducir experimentos de HTR.
- Integración en pipelines de humanidades digitales: al ser un modelo de 5,3 millones de parámetros en safetensors, puede ejecutarse en segundo plano en infraestructura modesta para procesar lotes de líneas.
- Comparación entre semillas y particiones (seed 43, fold 2): sirve como referencia en estudios de estabilidad de entrenamiento HTR con datos limitados.
- Prototipado de lectores CTC para nuevas colecciones manuscritas: el modelo puede usarse como punto de partida para ajuste fino sobre otros manuscritos de escritura sefardí.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Decodificacion |
|---|---|---|---|
| CER | 0,0380 | Desarrollo (2 páginas, 152 líneas) | Greedy |
| WER | 0,1723 | Desarrollo (2 páginas, 152 líneas) | Greedy |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Con 5,3 millones de parámetros, el modelo ocupa una fracción mínima de VRAM (del orden de decenas de MB en precisión completa); la memoria efectiva dependerá sobre todo del tamaño de las imágenes de línea de entrada.
- Es apto para GPU de consumo de gama baja y media (p. ej., RTX 3060, RTX 4090) y, en principio, ejecutable en CPU para inferencia offline.
- No se han documentado opciones de despliegue concretas (vLLM, llama.cpp, Ollama, TGI); al ser un CRNN con pesos safetensors, requiere un cargador específico del proyecto o un pipeline personalizado.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Licencia | Rendimiento documentado |
|---|---|---|---|---|
| exp44-crnn-mishneh-ft-k2-f2-seed43 | 5,3 M | HTR línea / CRNN CTC | MIT | CER 0,0380; WER 0,1723 (dev) |
| exp44-crnn-mishneh-pre-k2-f2-seed43 (checkpoint base) | no disponible | HTR línea / CRNN CTC | no disponible | no disponible |
| Otros modelos HTR generalistas | no disponible | HTR línea | variable | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 153 líneas de 2 páginas: la generalización a otros manuscritos, escribas o épocas puede degradarse notablemente.
- Las métricas reportadas (CER 0,0380, WER 0,1723) se han medido en el mismo conjunto de desarrollo pequeño (2 páginas), por lo que hay riesgo de sobreajuste y de sobreestimación del rendimiento real.
- Riesgo de errores de carácter y de palabra en pasajes difíciles; se recomienda revisión humana en producción.
- No se reportan sesgos conocidos ni evaluación multilingüe; no debe asumirse soporte fuera de la escritura hebrea sefardí del manuscrito de referencia.
- Restricción relevante de licencia de datos: las transcripciones de origen (HTR Winter School 2025, grupo de hebreo) están bajo CC BY-SA 4.0, lo que puede condicionar el uso y la redistribución de derivados aunque el modelo se publique con MIT. Conviene revisar la compatibilidad de licencias antes de uso comercial.
- Las imágenes de entrenamiento no están publicadas, lo que dificulta la reproducción completa del experimento.
- No se ofrecen garantías de mantenimiento del checkpoint ni versiones actualizadas más allá del 28 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k2-f2-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f2-seed43
- Transcripciones HTR Winter School 2025 (hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imágenes de manuscritos): no disponible
