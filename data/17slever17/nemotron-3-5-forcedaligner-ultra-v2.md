# 17slever17/Nemotron-3.5-ForcedAligner-Ultra-V2

## Resumen

Nemotron-3.5-ForcedAligner-Ultra-V2 es un sistema de alineamiento forzado (forced alignment) a nivel de palabra desarrollado por el usuario 17slever17. Su funcion es recibir un audio junto con una transcripcion ya existente y devolver las marcas temporales de inicio y fin de cada palabra, lo que lo hace util para subtitulado, anotacion de corpus de voz y sincronizacion de transcripciones. No es un modelo de reconocimiento automatico del habla en sentido estricto: no transcribe, sino que alinea un texto dado contra la senal acustica.

La V2 parte del encoder acustico y los componentes de timestamps CTC de NVIDIA-Nemotron-3.5-Transcribe-30B-A4B, y se construye como un fine-tune de la primera generacion (Nemotron-3.5-ForcedAligner-Ultra). La novedad principal es una Dense Boundary Head condicionada por palabra, decodificacion CTC consciente de fronteras y fusion adaptativa, que reducen el error medio de frontera aproximadamente un 18,2 % respecto a la version anterior en el benchmark pareado de 47.995 palabras.

El modelo tiene 784.514.789 parametros (unos 784,5 M) y un repositorio de 1,7 GB en formato safetensors. Esta afinado para nueve idiomas y hereda soporte de otros 31 idiomas del modelo upstream de NVIDIA. Se distribuye bajo licencia OpenMDW-1.1 y su publico objetivo son equipos que necesitan timestamps de palabra precisos y robustos, incluido el caso de habla solapada con transcripciones diarizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder acustico con adaptador CTC y cabezas de frontera (Dense Boundary Head y Start/End Local Heads); pipeline nemo_speechlm |
| Parametros totales | 784.514.789 (unos 784,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 9 idiomas de fine-tune (en, es, fr, de, it, ko, ja, zh, ru) mas 31 idiomas upstream (ar, bn, bg, hr, cs, da, nl, et, fi, el, he, hi, hu, id, lv, lt, mt, mr, pl, pt, ro, sk, sl, sv, tl, ta, te, th, tr, uk, vi) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema reutiliza el encoder acustico congelado de la version Ultra, junto con el adaptador CTC y las Start/End Local Heads. Sobre esa base, la V2 anade una Dense Boundary Head condicionada por palabra, decodificacion CTC consciente de fronteras y un mecanismo de fusion adaptativa para refinar los limites de palabra. El modelo CTC opera sobre una rejilla de 40 ms, mientras que la Dense Boundary Head y las Local Heads trabajan con caracteristicas acusticas de 10 ms. Todo el alineamiento se resuelve con un unico encoder acustico, sin depender de un modelo ASR adicional ni de un alineador forzado externo.

Para el alineamiento con etiquetas de hablante se incorpora soporte mejorado de hablantes de corta duracion y una busqueda CTC condicionada por duracion que reduce las palabras anormalmente estiradas. El modelo base es un fine-tune del Nemotron-3.5-ForcedAligner-Ultra, que a su vez se apoya en los componentes de NVIDIA-Nemotron-3.5-Transcribe-30B-A4B. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Alineamiento forzado a nivel de palabra: recibe audio y transcripcion y devuelve fronteras de inicio y fin por palabra.
- Alineamiento de transcripciones diarizadas, incluido el caso de habla solapada entre hablantes.
- Soporte de code-switching (cambio de idioma dentro de una misma locucion), segun las etiquetas del modelo.
- Alineamiento robusto en condiciones variadas de audio y calidad de transcripcion.
- Cobertura multilingue: 9 idiomas afinados y 31 adicionales heredados del modelo upstream.
- Generacion de timestamps para preparacion de subtitulos y anotacion de datos de voz.
- No realiza transcripcion libre: depende de que se le proporcione el texto a alinear.

## Casos de uso

- Preparacion de subtitulos: dado un video con su transcripcion, el modelo genera las marcas temporales de cada palabra para construir subtitulos sincronizados con precision de decenas de milisegundos, aprovechando la rejilla de 10 ms de las cabezas de frontera.
- Anotacion de corpus de voz: en proyectos de datos para entrenamiento ASR, permite alinear transcripciones existentes con el audio y producir etiquetas de palabra con bajo error de frontera.
- Sincronizacion de guiones y locuciones: en doblaje o audiodescripcion, alinea el guion con la pista de audio para detectar desviaciones de ritmo o palabras omitidas.
- Alineamiento de reuniones diarizadas: con transcripciones etiquetadas por hablante, el modelo asigna tiempos a cada palabra incluso en conversaciones con habla solapada, gracias al soporte de hablantes de corta duracion y a la busqueda CTC condicionada por duracion.
- Control de calidad de transcripciones: comparar la transcripcion con el audio alineado para detectar palabras mal transcritas o segmentos donde el texto no encaja con la senal.
- Investigacion linguistica y fonetica: extraer duraciones de palabra y patrones temporales en corpus multilingues para estudios de ritmo, pausas o velocidad de habla.
- Pipelines de accesibilidad: generar subtitulos y transcripciones sincronizadas para contenido audiovisual en varios idiomas, con la posibilidad de cubrir los 9 idiomas afinados y los 31 heredados.

## Benchmarks y rendimiento

Los resultados publicados se refieren a un cohorte pareado de 47.995 inicios de palabra y comparan la V2 con la version Ultra. Se reportan errores medios absolutos (MAE) de frontera.

| Metrica | Ultra | Ultra-V2 |
|---|---|---|
| START MAE (47.995 palabras) | 23,371 ms | 22,075 ms |
| END MAE (47.995 palabras) | 34,179 ms | 25,002 ms |
| Error medio de frontera | referencia | 18,2 % menor |
| Extension erronea maxima de palabra | 8,355 s | 1,405 s |
| END MAE en mezclas sinteticas de dos hablantes (6.083 palabras) | 105,462 ms | 50,004 ms |

No se han publicado en la informacion disponible resultados frente a otros alineadores forzados de terceros (por ejemplo, Montreal Forced Aligner o WhisperX), ni metricas de MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 784,5 M de parametros en safetensors, los pesos ocupan aproximadamente 1,6 GB en precision de 16 bits; en fp32 serian unos 3,1 GB. La VRAM total dependera del backend y de la longitud del audio procesado.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son adecuadas.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas consumer modernas con 6 GB o mas de VRAM.
- Opciones de despliegue: el modelo usa el pipeline nemo_speechlm y pesos safetensors, por lo que el despliegue natural es mediante la libreria NeMo de NVIDIA. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-ForcedAligner-Ultra-V2 | 784,5 M | no disponible | Alineamiento forzado con encoder CTC y cabezas de frontera | openmdw-1.1 | Hugging Face |
| Nemotron-3.5-ForcedAligner-Ultra | no disponible | no disponible | Alineamiento forzado, generacion anterior | openmdw-1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | 30B (A4B MoE) | no disponible | Transcripcion ASR con componentes CTC | no disponible | Hugging Face |

No se dispone de datos de rendimiento de alineadores de terceros en la informacion proporcionada, por lo que la comparativa cuantitativa se limita a las dos generaciones del propio modelo.

## Limitaciones y advertencias

- Depende de la transcripcion suministrada: si el texto no coincide con el audio o el tokenizador no cubre ciertos caracteres, el alineamiento puede degradarse.
- Los resultados deben validarse en los idiomas, condiciones acusticas y calidades de transcripcion concretas antes de desplegar en produccion.
- La evaluacion principal cubre nueve idiomas; los 31 idiomas heredados del upstream no estan evaluados de forma especifica en esta ficha.
- Existe riesgo de alineamientos erroneos en audio ruidoso, habla muy rapida o transcripciones de baja calidad.
- El benchmark publicado usa un cohorte historico de validacion, no un test ciego nuevo, lo que puede sobreestimar la mejora real.
- No se detallan sesgos conocidos ni restricciones especificas de uso comercial mas alla de la licencia OpenMDW-1.1; conviene revisar los terminos de dicha licencia antes de un uso comercial.
- No se especifican requisitos de contexto maximo ni limites de duracion de audio en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/17slever17/Nemotron-3.5-ForcedAligner-Ultra-V2
- Modelo base (generacion anterior): https://huggingface.co/17slever17/Nemotron-3.5-ForcedAligner-Ultra
- Modelo upstream de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Matriz de soporte de idiomas de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B#language-support-matrix
