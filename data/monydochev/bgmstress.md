# monydochev/bgmstress

## Resumen

bgmstress es un modelo neuronal de etiquetado de tokens (token classification) especializado en marcar el acento prosódico de cada palabra en búlgaro a partir de la oración completa. Lo desarrolla monydochev como parte del proyecto Glas BG, una iniciativa de BRAIN++ y colaboradores para construir modelos abiertos y gratuitos de lengua búlgara orientados a lectura, escucha y habla.

Su propuesta técnica es prescindir de diccionario: en lugar de consultar una base léxica, el modelo lee la oración entera y asigna a cada vocal de cada palabra una probabilidad de ser la tónica, resolviendo homógrafos que solo el contexto desambigua (ча̀са frente a часа̀). Se distribuye como un único archivo ONNX de 18 MB (`stress_small.onnx`) ejecutable con onnxruntime sobre CPU convencional, con un coste aproximado de 2 ms por oración en un portátil.

La relevancia actual reside en que cubre una tarea de normalización de texto poco atendida en búlgaro y encaja como pieza previa en pipelines de síntesis de voz (TTS) y lectura automática, donde una marca de acento incorrecta degrada directamente la naturalidad del audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal de etiquetado de tokens, exportado a ONNX) |
| Parametros totales | no disponible (archivo `stress_small.onnx` de 18 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa la oración completa) |
| Tipos de cuantizacion | no disponible (formato ONNX ya optimizado para CPU) |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX (`stress_small.onnx`) |
| Libreria | onnx / onnxruntime |
| Pipeline | token-classification |
| Tamano del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Descargas | 0 |
| Likes | 3 |
| Fecha de creacion | 2026-11-30 |
| Ultima actualizacion | 2026-12-05 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna, el número de capas, la dimensión de los embeddings ni el volumen o composición del corpus de entrenamiento. Lo que sí documenta es el comportamiento funcional: el modelo recibe la oración completa y procesa además cada palabra carácter a carácter, de modo que el contexto vecino participa en la decisión entre formas homógrafas con distinto acento. Para cada palabra de dos o más sílabas emite una distribución de probabilidad sobre sus vocales, y la vocal más probable recibe la marca.

El pipeline incluye una etapa de normalización previa que convierte números, fechas, horas, unidades y abreviaturas a su forma hablada (por ejemplo, «15 март 2027 г.» se expande a «петна̀йсти март две хѝляди два̀йсет и сѐдма годѝна»), con acentos fijos para las palabras generadas por el normalizador. La versión 0.2.2, publicada el 2026-12-05, eliminó los modelos de tamaño medio y grande y conservó únicamente el pequeño (18 MB), porque según el autor el pequeño generaliza mejor sobre texto nuevo. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Asignación de acento prosódico a cada palabra de dos o más sílabas en búlgaro, considerando la oración completa.
- Desambiguación de homógrafos dependientes de contexto (ча̀са / часа̀, Бо̀рис / Борѝс).
- Normalización de texto previa: números, fechas, horas, unidades, abreviaturas de direcciones, importes con céntimos, números de teléfono por grupos y símbolos (`=`, `#`, `@`).
- Tres estilos de marca de acento: acento grave (U+0300, por defecto), acento agudo (U+0301) y signo `+` delante de la vocal tónica.
- Respeto de marcas introducidas por el usuario: una palabra ya marcada con `+` o con acento no se modifica.
- Salida estructurada por palabra mediante `analyze()`, con índice de la vocal tónica, origen de la marca (`model`, `yours`, `fixed`) y probabilidades por vocal.
- Ejecución íntegra en CPU con onnxruntime, sin GPU ni diccionario externo.
- Funcionamiento offline una vez descargado el repositorio, indicando la ruta local del modelo.
- Interfaz de línea de comandos (`bgmstress`) y API de Python (`from bgmstress import Stress`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Síntesis de voz en búlgaro (TTS): el modelo actúa como etapa de preprocesado antes del sintetizador para colocar la marca de acento en cada palabra; el propio autor lo integra en bgmtts. Es adecuado porque resuelve el acento léxico y contextual con 99,2 % de acierto por palabra en su conjunto de evaluación.
- Lectura automática de documentos: al normalizar números, fechas, horas y abreviaturas a su forma hablada y añadir el acento, permite generar guiones de locución para noticias, informes o avisos.
- Accesibilidad y lectores de pantalla: la salida acentuada puede alimentar un motor de voz para usuarios con discapacidad visual que consumen texto búlgaro en pantalla.
- Corrección y enriquecimiento de corpus: `analyze()` devuelve las probabilidades por vocal, lo que permite filtrar palabras de baja confianza y priorizar su revisión manual en la construcción de diccionarios o datasets anotados.
- Transcripción y subtitulado: en la fase de postprocesado de ASR, aplicar el acento a la transcripción mejora la legibilidad y prepara el texto para una relectura sintética.
- Integración en herramientas de edición de texto búlgaro: un corrector o editor puede marcar automáticamente las palabras ambiguas y dejar que el usuario fije el acento con `+`, respetando siempre la marca manual.
- Procesado por lotes en servidores sin GPU: con 2 ms por oración en CPU, es viable acentuar grandes volúmenes de texto en infraestructura convencional sin coste de acelerador.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision por palabra (solo modelo) | 99,2 % | Conjunto retenido de oraciones búlgaras leídas |
| Latencia | ~2 ms por oración | Modelo pequeño, CPU de portátil con onnxruntime |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecutarse en CPU mediante onnxruntime.
- Tamaño en disco: 18 MB para `stress_small.onnx`.
- GPU recomendadas: no se requiere GPU; no se documentan requisitos para aceleración.
- Cabe en cualquier equipo convencional, incluidos portátiles y entornos sin acelerador.
- Opciones de despliegue: onnxruntime (CPU), paquete Python `bgmstress` instalable desde el wheel publicado en el repositorio, uso por línea de comandos y demo en navegador en Hugging Face Spaces.
- Latencia estimada: aproximadamente 2 ms por oración con el modelo pequeño en un portátil.
- Throughput: no disponible de forma explícita; a partir de la latencia indicada, del orden de varios cientos de oraciones por segundo en CPU en condiciones ideales.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bgmstress (small) | Acento léxico en búlgaro | no disponible (ONNX de 18 MB) | no disponible | MIT | Hugging Face, wheel Python, demo web |
| bgmtts | Síntesis de voz en búlgaro | no disponible | no disponible | no disponible | Hugging Face |
| Diccionarios de acento búlgaro (aproximaciones basadas en léxico) | Acento léxico | no aplica | no aplica | variable | fuentes diversas |

No se dispone en la información proporcionada de modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento que permitan una comparación cuantitativa. La ventaja diferencial documentada frente a enfoques de diccionario es la resolución de homógrafos por contexto y la cobertura de palabras no vistas.

## Limitaciones y advertencias

- Nombres propios raros y palabras cuyo acento depende de información externa a la oración pueden marcarse de forma incorrecta; el autor recomienda fijarlos manualmente con `+`.
- Las palabras en alfabeto latino se dejan sin marca de acento.
- Las palabras monosílabas no reciben marca.
- El estilo `plus` omite la marca en palabras de una sola sílaba.
- Solo se soporta búlgaro; no hay capacidades multilingües documentadas.
- El modelo se limita a la tarea de acentuación y normalización: no genera texto ni responde preguntas.
- La licencia MIT permite uso comercial, pero no se documentan garantías de precisión en dominios especializados (terminología técnica, nombres extranjeros).
- Los modelos de tamaño medio y grande fueron retirados en la versión 0.2.2; no hay alternativa de mayor capacidad en el repositorio.
- El repositorio registra 0 descargas y 3 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada y poca validación externa.
- No se han publicado detalles de sesgos, composición del dataset de entrenamiento ni evaluaciones por subconjunto (dominio, longitud de oración, palabras desconocidas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monydochev/bgmstress
- Demo en navegador: https://huggingface.co/spaces/monydochev/bgmstress-demo
- Proyecto Glas BG: https://brainplusplus.bg/bg/glas-bg/
- Modelo relacionado bgmtts: https://huggingface.co/monydochev/bgmtts
- Wheel de instalación: https://huggingface.co/monydochev/bgmstress/resolve/main/bgmstress-0.2.2-py3-none-any.whl
