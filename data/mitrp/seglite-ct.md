# mitrp/seglite-ct

## Resumen

SegLite-CT es un modelo de segmentación semántica 3D para TC (tomografía computarizada) de cuerpo entero, desarrollado por mitrp (grupo de radiología de la Universidad de Washington). Resuelve la segmentación automática de las 117 estructuras anatómicas de la tarea `total` de TotalSegmentator mediante una única red convolucional dilatada muy compacta de 4,2 millones de parámetros y 8 MB de pesos, que procesa el examen completo en una sola pasada.

Su relevancia radica en la eficiencia: frente a los 49,1 millones de parámetros del modelo TotalSegmentator de 3 mm, SegLite-CT alcanza un Dice medio de 0,812 (frente a 0,806) con un tiempo de inferencia de 0,55 s por examen y 1,0 GB de memoria pico en GPU, lo que permite ejecutarlo en cuestión de segundos en CPU o incluso en un navegador web. Se publica bajo licencia Apache 2.0 y está orientado exclusivamente a investigación, no a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional dilatada 3D (compacta, una sola pasada sobre el volumen) |
| Parametros totales | 4,2 M (variante 3 mm); 4,26 M (variante 1,5 mm con etapa de detalle) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen 3D; procesa el volumen completo de TC) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de imagen; no disponible en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`: `seglite_ct_3mm.pt`, `seglite_ct_1p5mm_adapter.pt`) |

## Arquitectura y entrenamiento

SegLite-CT emplea una red convolucional dilatada 3D de diseño compacto que segmenta el volumen completo de TC en una única pasada, sin necesidad de parches ni ensamblaje posterior. La variante de 1,5 mm añade a la red de 3 mm una etapa de detalle de dos convoluciones (4,26 M de parámetros en total) para mejorar la precisión en los bordes. El modelo predice las 117 etiquetas anatómicas de la tarea `total` de TotalSegmentator y devuelve un único fichero NIfTI multilabel en la rejilla de vóxeles de la entrada.

El entrenamiento se realizó sobre la partición de entrenamiento del conjunto de datos público TotalSegmentator CT, utilizando sus segmentaciones de referencia. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de segmentación). La innovación técnica principal es la reducción de parámetros en más de un orden de magnitud respecto al modelo de referencia manteniendo el solapamiento volumétrico.

## Capacidades

- Segmentación semántica 3D de cuerpo entero de 117 estructuras anatómicas en TC.
- Procesamiento del examen completo en una sola pasada, sin parcheado.
- Salida en formato NIfTI multilabel en la rejilla de vóxeles original.
- Ejecución en GPU (menos de un segundo), en CPU (unos segundos) y en navegador web.
- Dos variantes: 3 mm (4,2 M parámetros) y 1,5 mm con etapa de detalle (4,26 M parámetros).
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingües.

## Casos de uso

- Segmentación automatizada en investigación radiológica: procesar lotes de TC de cuerpo entero en CPU o GPU para obtener las 117 etiquetas de TotalSegmentator en menos de un segundo por examen, facilitando estudios de cohortes grandes.
- Preprocesado en pipelines de análisis de imagen médica: generar máscaras de órganos como paso previo a cálculo de volúmenes, radiómica o registro de imágenes, aprovechando la salida NIfTI en la rejilla original.
- Despliegue en entornos con recursos limitados: ejecutar la segmentación en equipos sin GPU (unos segundos por examen) o en portátiles y móviles mediante la demo en navegador, útil para prototipado y docencia.
- Control de calidad y verificación de datos de entrenamiento: comparar segmentaciones de referencia con las predicciones del modelo para detectar anomalías en conjuntos de datos de TC.
- Investigación en métodos compactos de segmentación: servir de línea base eficiente (4,2 M de parámetros) para comparar técnicas de compresión o destilación en imagen médica 3D.
- Integración en herramientas de anotación asistida: preanotar estructuras anatómicas en visores web para que el personal investigador revise y corrija, reduciendo el tiempo de etiquetado manual.

## Benchmarks y rendimiento

Resultados sobre las 89 exploraciones de la partición de test del dataset TotalSegmentator CT, a resolución nativa (media sobre 117 estructuras; tiempo mediano por examen en una GPU):

| Modelo | Parametros | Dice | Surface Dice (3 mm) | Tiempo | Memoria GPU pico |
|---|---|---|---|---|---|
| TotalSegmentator 3 mm | 49,1 M | 0,806 | 0,933 | 13,5 s | 5,0 GB |
| SegLite-CT 3 mm | 4,2 M | 0,812 | 0,902 | 0,55 s | 1,0 GB |
| SegLite-CT 1,5 mm | 4,26 M | 0,842 | 0,907 | 0,67 s | 1,9 GB |
| TotalSegmentator 1,5 mm | No disponible | 0,930 | 0,957 | 86 s | 9,0 GB |

El solapamiento volumétrico (Dice) de SegLite-CT 3 mm es comparable al de TotalSegmentator 3 mm, mientras que la precisión de bordes (Surface Dice) es inferior. Ambas variantes quedan por debajo de la configuración TotalSegmentator 1,5 mm, que sigue siendo la opción recomendada cuando la precisión en los bordes es crítica.

## Requisitos de hardware

- VRAM estimada: 1,0 GB de memoria GPU pico para la variante 3 mm y 1,9 GB para la variante 1,5 mm (datos del autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta tiempos medianos de 0,55 s y 0,67 s por examen en una GPU no especificada.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual con 2 GB o más de VRAM (por ejemplo, gamas RTX 30/40 o inferiores).
- Opciones de despliegue: paquete Python `seglite-ct` (instalable desde GitHub) con carga de pesos vía `huggingface_hub`; ejecución en `device="cuda"` o `device="cpu"`; demo en navegador web. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación de imagen).
- Latencia y throughput: menos de un segundo por examen en GPU y unos segundos en CPU (sin cifra exacta publicada para CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Dice | Surface Dice (3 mm) | Tiempo | Memoria GPU pico | Licencia |
|---|---|---|---|---|---|---|
| TotalSegmentator 3 mm | 49,1 M | 0,806 | 0,933 | 13,5 s | 5,0 GB | No disponible |
| SegLite-CT 3 mm | 4,2 M | 0,812 | 0,902 | 0,55 s | 1,0 GB | Apache 2.0 |
| SegLite-CT 1,5 mm | 4,26 M | 0,842 | 0,907 | 0,67 s | 1,9 GB | Apache 2.0 |
| TotalSegmentator 1,5 mm | No disponible | 0,930 | 0,957 | 86 s | 9,0 GB | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo médico y no debe emplearse para diagnóstico, decisiones de tratamiento ni ningún uso clínico.
- Precisión de bordes inferior a TotalSegmentator 1,5 mm (Surface Dice 0,902-0,907 frente a 0,957); no recomendado cuando la delimitación precisa de contornos es crítica.
- Entrenado únicamente con la partición de entrenamiento de TotalSegmentator CT; el rendimiento fuera de esa distribución (otras modalidades, protocolos o poblaciones) no está documentado.
- No se detallan sesgos conocidos ni tasas de fallo en la información disponible.
- No se especifican requisitos de cuantización ni formatos alternativos de pesos; solo se ofrecen ficheros PyTorch `.pt`.
- Licencia Apache 2.0 permite uso comercial del software, pero la restricción de uso investigador de la model card prevalece para aplicaciones clínicas.

## Enlaces

- Hugging Face: https://huggingface.co/mitrp/seglite-ct
- Paper: https://arxiv.org/abs/2612.32524
- Código y paquete Python: https://github.com/uw-rad-mitrp/seglite-ct
- Demo en navegador: https://uw-rad-mitrp.github.io/seglite-ct/
