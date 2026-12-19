# kkamranxyz/tawqit-letters

## Resumen

`tawqit-letters` es un modelo de reconocimiento automático del habla (ASR) especializado en recitación del Corán, desarrollado por el usuario `kkamranxyz` como componente del motor `tawqit`. Su función concreta es la alineación forzada a nivel de letra: recibe audio de 16 kHz de una recitación sin indicación previa de qué versículo se está recitando y emite una predicción cada 40 ms sobre la letra árabe que se está pronunciando (30 letras más un token en blanco).

Técnicamente es un modelo Conformer-CTC derivado de `Abdou/quran-asr-small`, reentrenado para resistir cortes arbitrarios en el audio (el modelo original se entrenaba con ayahs completas y tendía a omitir o retrasar letras en los bordes) y para funcionar mejor con grabaciones de teléfono y de salas. Se distribuye únicamente en formato ONNX cuantizado a int8, con un tamaño de fichero de 36 MB.

Su relevancia radica en que resuelve un problema de infraestructura para aplicaciones de recitación coránica: obtener marcas temporales precisas por letra y por palabra sin necesidad de saber qué se recita de antemano, con una tasa de acierto del 99,96 % de palabras encontradas sobre un conjunto de evaluación de 238 pasajes de 8 recitadores no vistos en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 16 kHz, predicción cada 40 ms) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`, 36 MB) |

## Arquitectura y entrenamiento

El modelo es un Conformer con cabeza CTC, heredado de `Abdou/quran-asr-small` y afinado posteriormente. La salida es un alfabeto de 31 símbolos: 30 letras árabes más un token en blanco, con una emisión de predicción cada 40 ms. El modelo se distribuye acompañado de `tokens.txt` (el alfabeto) y `delays.json`, un fichero que codifica en segundos cuánto tarda el modelo en marcar cada sonido respecto al inicio real del mismo, de modo que el motor `tawqit` pueda corregir ese retardo sistemático.

El reentrenamiento se realizó sobre tres fuentes: recitaciones de EveryAyah (16 recitadores, la misma lista de entrenamiento de `quran-asr-small`; el sitio no declara licencia para sus grabaciones), recitaciones telefónicas de `tarteel-ai/tlog` (CC BY 4.0) y respuestas de sala de OpenSLR 28 (Apache-2.0) para simular acústica de habitaciones reales. Solo cubre la riwayah Hafs. No se proporcionan datos sobre número de tokens de entrenamiento, composición exacta del dataset ni si hubo etapas de ajuste con RLHF o DPO.

## Capacidades

- Reconocimiento de letras árabes en recitación coránica con resolución temporal de 40 ms.
- Alineación forzada sin indicación previa del versículo: el modelo identifica qué se recita y dónde.
- Robustez ante cortes arbitrarios en el audio, mejorada respecto al modelo base.
- Mayor tolerancia a grabaciones de teléfono y a ruido de fondo.
- Salida compatible con CTC, adecuada para pipelines de decodificación con corrección de retardos vía `delays.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio generativo).
- Capacidad multilingüe limitada al árabe; no hay soporte declarado para otras lenguas.

## Casos de uso

- Sincronización de audio con texto coránico en aplicaciones de lectura: el modelo permite marcar cada letra y palabra en el tiempo sobre una grabación del usuario, habilitando resaltado en tiempo real del texto mientras se recita, gracias a la resolución de 40 ms por emisión.
- Corrección y evaluación de recitación (tajwid): al disponer de marcas temporales por letra, un sistema puede comparar la duración y la secuencia emitida frente a la esperada y señalar omisiones, sustituciones o pausas anómalas.
- Generación de subtítulos y transcripciones alineadas para vídeos de recitación: el modelo produce la secuencia de letras y sus tiempos, que se pueden agrupar en palabras y versículos para publicar transcripciones sincronizadas.
- Indexación y búsqueda de archivos de audio coránico: dado un corpus de grabaciones sin metadatos, el modelo permite localizar qué versículos se recitan y en qué instante, facilitando la construcción de índices consultables.
- Aplicaciones móviles de recitación con detección de posición: al ejecutarse como ONNX int8 de 36 MB, puede integrarse en dispositivos con recursos limitados para seguir la recitación del usuario sin conexión.
- Segmentación automática de grabaciones largas: el modelo detecta bordes de ayah y pausas con una precisión del 87 al 95 % dentro de 20 ms en audio limpio, lo que permite trocear automáticamente una recitación completa en unidades de versículo.
- Investigación en fonética y prosodia árabe: la salida por letra con marcas temporales sirve como base para estudios de duración vocálica, asimilación y fenómenos de recitación, siempre dentro de la riwayah Hafs.

## Benchmarks y rendimiento

Evaluación sobre 238 pasajes de 8 recitadores no vistos en entrenamiento, sin indicación previa de la posición en el Corán:

| Metrica | quran-asr-small | tawqit-letters |
|---|---|---|
| Palabras encontradas (de 10.959) | 10.936 | 10.955 |
| Palabras correctas con baja confianza | 2,2 % | 0,2 % |
| Con ruido de fondo: fin de ayah dentro de 20 ms | 75 % | 81 % |

Además, las marcas temporales caen dentro de 20 ms del inicio o fin real del sonido en bordes de ayah y pausas en un 87 a 95 % de los casos sobre audio limpio. Cada cifra es reproducible mediante scripts incluidos en el directorio `experiments/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX int8 ocupa 36 MB, por lo que la inferencia cabe en CPU y en cualquier GPU con unos pocos cientos de MB libres.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier modelo actual, e incluso en dispositivos móviles o de borde.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo) y el motor `tawqit` del repositorio del autor. No se distribuyen pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| tawqit-letters | no disponible | emision cada 40 ms | 10.955/10.959 palabras; 0,2 % dudosas | MIT | ONNX int8 |
| Abdou/quran-asr-small | no disponible | no disponible | 10.936/10.959 palabras; 2,2 % dudosas | no disponible | no disponible |
| Otros modelos ASR arabes generalistas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible frente a su modelo base `Abdou/quran-asr-small`, del que hereda arquitectura y licencia. No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Cobertura restringida a la riwayah Hafs; otras lecturas o riwayat no están soportadas.
- Solo árabe; no se declara soporte multilingüe.
- El modelo está especializado en recitación coránica y no es un ASR general: su uso fuera de ese dominio no está evaluado.
- Riesgo de alucinación en el sentido de inserciones o sustituciones de letras cuando el audio es ambiguo o muy ruidoso, aunque el autor reporta una tasa de palabras dudosas del 0,2 % en su conjunto de evaluación.
- Las grabaciones de EveryAyah utilizadas en entrenamiento no tienen licencia declarada por el sitio; esto puede afectar a la redistribución del modelo en contextos corporativos.
- La licencia MIT cubre el modelo, pero no necesariamente los datos de entrenamiento subyacentes.
- El retardo sistemático de las marcas temporales debe corregirse con `delays.json`; sin esa corrección, las marcas no son fiables a nivel de milisegundo.
- No hay información sobre sesgos demográficos, de género o de acento más allá de los 16 recitadores de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkamranxyz/tawqit-letters
- Modelo base: https://huggingface.co/Abdou/quran-asr-small
- Demo: https://huggingface.co/spaces/kkamranxyz/tawqit
- Dataset de tiempos: https://huggingface.co/datasets/kkamranxyz/tawqit-quran-timings
- Modelo de bordes: https://huggingface.co/kkamranxyz/tawqit-edges
- Código: https://github.com/spa5k/tawqit
- Dataset de recitaciones telefónicas: https://huggingface.co/datasets/tarteel-ai/tlog
- OpenSLR 28: https://www.openslr.org/28/
- EveryAyah: https://everyayah.com
