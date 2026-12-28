# hynt/Qwen3-ASR-Enhanced-0.6B

## Resumen

Qwen3-ASR-Enhanced-0.6B es un ajuste fino de Qwen/Qwen3-ASR-0.6B, publicado por el usuario hynt el 25 de diciembre de 2026 con licencia Apache 2.0. Es un modelo de reconocimiento automático del habla (ASR) de 782 millones de parametros entrenado sobre 30 idiomas, con un objetivo claro: reducir la tasa de alucinacion en audio no vocal y mejorar la transcripcion del vietnamita sin degradar el resto de idiomas.

El modelo resuelve dos problemas concretos del ASR en produccion. Primero, la generacion de texto inventado cuando la entrada es silencio, ruido o musica, que pasa del 43,09 % al 1,45 % de los clips con texto inventado. Segundo, la precision en vietnamita, donde reduce el WER un 23 % relativo (de 11,88 a 9,18 en cuatro condiciones acusticas). Mantiene la misma arquitectura, tokenizador y formato de prompt del modelo base, de modo que el codigo existente de Qwen3-ASR funciona sin cambios.

Su relevancia practica esta en el despliegue: con 782 millones de parametros cabe en una GPU de consumo, se ajusto en una sola RTX 3090 en una semana y ofrece un comportamiento mucho mas silencioso ante audio sin voz, algo critico en pipelines reales donde el VAD deja pasar segmentos erroneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Qwen3-ASR (derivada de Qwen/Qwen3-ASR-0.6B; detalles internos no disponibles) |
| Parametros totales | 782.426.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 30 idiomas, entre ellos vi, en, zh, ja, ko, th, id, hi, ar, ru, es, fr, de, pt, it, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 3,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B y emplea la misma arquitectura, tokenizador y formato de prompt que el base, por lo que las integraciones existentes no requieren cambios. No se dispone de detalles adicionales sobre las capas internas ni sobre el mecanismo de atencion.

El entrenamiento consistio en un ajuste fino de todos los parametros (full-parameter fine-tuning) sobre aproximadamente 2.500 horas de voz en vietnamita procedente de noticias, pódcasts, audiolibros, conferencias, entrevistas, vlogs y conversacion; unas 500 horas adicionales en los otros 29 idiomas; y audio no vocal (silencio, ruido y musica) etiquetado con objetivo vacio, una estrategia directa para suprimir la alucinacion. Se aplico aumento de datos con ruido, reverberacion y relleno (padding). El computo fue una epoca en una unica RTX 3090 de 24 GB, en aproximadamente una semana. No se menciona uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automatico del habla en 30 idiomas con deteccion automatica de idioma o idioma forzado.
- Transcripcion robusta en vietnamita en condiciones de audio limpio, ruido a 10 dB SNR, reverberacion y audio con relleno de silencio, ruido o musica.
- Supresion eficaz de texto inventado en silencio, ruido, musica y sonidos ambientales.
- Mejor manejo de palabras extranjeras incrustadas en discurso vietnamita: la precision pasa del 45,7 % al 55,2 %.
- Deteccion de sonidos ambientales que superan un VAD (Silero VAD), con tasa de alucinacion reducida del 55,36 % al 12,50 % en segmentos erroneos.
- No se documentan funciones de tool calling, agentes ni razonamiento multi-paso: el pipeline declarado es unicamente automatic-speech-recognition.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de noticias, pódcasts y audiolibros en vietnamita: el modelo logra un WER de 7,84 en audio limpio y mantiene 9,60 con ruido a 10 dB, por lo que es adecuado para archivado y subtitulado automatico de contenido largo sin intervencion manual.
- Pipelines de subtitulado con audio de campo: la resiliencia a reverberacion (WER de 11,17 frente a 14,38 del base) lo hace apto para grabaciones de conferencias, entrevistas y vlogs con microfonos no controlados.
- Asistentes de voz y transcripcion en tiempo real: al mantenerse callado ante silencio y ruido (1,45 % de alucinacion global), evita insertar texto falso en turnos de conversacion, un fallo tipico que degrada la experiencia del usuario.
- Enrutamiento y moderacion de audio: con 1,09 % de falsa transcripcion en clips no vocales en modo de idioma automatico, sirve para clasificar llamadas o contenido audiovisual antes de derivarlo a un operador o a un sistema de revision.
- Integracion en sistemas existentes de Qwen3-ASR: al conservar arquitectura, tokenizador y prompt, puede sustituir al modelo base en un despliegue ya operativo (vLLM, TGI, llama.cpp) sin reescribir el codigo de inferencia.
- Transcripcion multilingue de bajo coste en GPU: con 782 millones de parametros y pesos safetensors de 3,1 GB, puede ejecutarse en tarjetas de consumo en entornos de desarrollo o en bordes, sin depender de un servicio en la nube.
- Procesado de audio con idiomas de baja representacion: las mayores ganancias relativas se dan en persa (-6,6 WER), macedonio (-5,1), filipino (-3,3) y rumano (-3,2), por lo que resulta util para transcripcion de contenido en estos idiomas.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy, penalizacion de repeticion 1,05 y longitud de salida limitada por la duracion del audio. En negrita, el mejor resultado.

Alucinacion en audio no vocal (porcentaje de clips con texto generado; menor es mejor):

| Audio | Base (vi / auto) | SFT (vi / auto) |
|---|---|---|
| Silencio o casi silencio | 41,00 % / 15,00 % | **1,00 % / 1,00 %** |
| Ruido bajo | 44,00 % / 16,00 % | **1,00 % / 0,00 %** |
| Ruido medio | 38,00 % / 12,00 % | **3,00 % / 3,00 %** |
| Ruido alto | 29,00 % / 14,00 % | **3,00 % / 3,00 %** |
| Musica | 56,67 % / 2,67 % | **0,00 % / 0,00 %** |
| Total | 43,09 % / 11,09 % | **1,45 % / 1,27 %** |
| ESC-50, clips completos (366) | 60,38 % / 1,09 % | **2,73 % / 1,09 %** |
| ESC-50, segmentos aceptados por VAD (56) | 55,36 % / 10,71 % | **12,50 % / 7,14 %** |

Vietnamita (`vi_test_multi_domain`, 2.070 enunciados, ~5 h):

| Condicion | Base WER / CER | SFT WER / CER |
|---|---|---|
| Limpio | 10,23 / 6,06 | **7,84 / 4,91** |
| Ruido (10 dB SNR) | 12,47 / 7,61 | **9,60 / 6,06** |
| Reverberacion | 14,38 / 8,85 | **11,17 / 7,15** |
| Con relleno de silencio, ruido o musica | 10,46 / 6,19 | **8,13 / 5,07** |
| Todas las condiciones | 11,88 / 7,18 | **9,18 / 5,80** |
| Precision en palabras clave (↑) | 69,3 % | **75,6 %** |

Otros idiomas (`multilang_test_set`: FLEURS, Common Voice 17, MLS, LibriSpeech, AISHELL-1, ReazonSpeech y Zeroth-Korean; 29 idiomas, 65 subconjuntos, 32.407 enunciados). Media de 29 idiomas: 23,84 (base) frente a **23,36** (SFT).

| Idioma | Fuentes | Enunciados | Metrica | Base | SFT |
|---|---|---|---|---|---|
| Ingles | CV17, LibriSpeech, FLEURS | 1.547 | WER | **4,93** | 5,33 |
| Portugues | CV17, MLS, FLEURS | 1.519 | WER | **8,50** | 9,06 |
| Espanol | CV17, MLS, FLEURS | 1.508 | WER | **5,52** | 5,87 |
| Italiano | CV17, MLS, FLEURS | 1.465 | WER | **8,17** | 8,80 |
| Aleman | CV17, MLS, FLEURS | 1.462 | WER | **8,28** | 9,15 |
| Polaco | CV17, MLS, FLEURS | 1.358 | WER | **25,97** | 27,73 |
| Tailandes | CV17, FLEURS | 1.321 | CER | **8,58** | 9,19 |
| Frances | CV17, MLS, FLEURS | 1.276 | WER | **8,85** | 9,42 |
| Japones | CV17, ReazonSpeech, FLEURS | 1.250 | CER | 13,24 | **13,23** |
| Chino | AISHELL-1, FLEURS | 1.245 | CER | 7,06 | **6,50** |
| Danes | CV17, FLEURS | 1.230 | WER | **36,69** | 37,38 |
| Hungaro | CV17, FLEURS | 1.205 | WER | 57,24 | **56,03** |
| Rumano | CV17, FLEURS | 1.183 | WER | 41,13 | **37,93** |
| Persa | CV17, FLEURS | 1.171 | WER | 53,78 | **47,23** |
| Finés | CV17, FLEURS | 1.139 | WER | 47,93 | **47,69** |
| Macedonio | CV17, FLEURS | 1.111 | WER | 36,47 | **31,36** |
| Ruso | CV17, FLEURS | 1.075 | WER | **10,69** | 11,46 |
| Sueco | CV17, FLEURS | 1.059 | WER | **35,43** | 35,94 |
| Turco | CV17, FLEURS | 1.043 | WER | **17,73** | 18,13 |

El desglose completo por lengua se corta en la informacion disponible; los idiomas de baja representacion ganan y los de alta representacion pierden entre 0,3 y 0,9 puntos de WER en la mayoria de los casos (polaco +1,8, arabe +1,6).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; con 782 millones de parametros y pesos safetensors de 3,1 GB, la inferencia en precision completa requiere holgadamente menos de 8 GB, y con cuantizacion en 8 o 4 bits puede operar en el rango de 1 a 3 GB.
- GPU recomendadas por el propio autor: se uso una RTX 3090 (24 GB) para el ajuste fino; para inferencia no especifica GPU recomendada.
- Cabe en GPU de consumo: si, dado el tamano de 0,78 GB de parametros; la RTX 3090 usada para entrenamiento es sobradamente suficiente y tarjetas inferiores (RTX 3060, RTX 4060) deberian bastar dependiendo de la cuantizacion, aunque no hay cifras verificadas.
- Opciones de despliegue: la model card no las enumera; por compatibilidad de arquitectura con Qwen3-ASR y formato safetensors son razonables vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF, pero no hay documentacion confirmada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hynt/Qwen3-ASR-Enhanced-0.6B | 782,4 M | No disponible | Alucinacion 1,45 %; WER vi 9,18; media 29 idiomas 23,36 | Apache 2.0 | Hugging Face (169 descargas, 8 likes) |
| Qwen/Qwen3-ASR-0.6B (base) | 0,6 B | No disponible | Alucinacion 43,09 %; WER vi 11,88; media 29 idiomas 23,84 | No disponible en la informacion | Hugging Face |
| Terceros alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es contra su propio modelo base: el ajuste mejora el vietnamita y la supresion de alucinaciones, empeora ligeramente el resto de idiomas de alto recurso y mantiene el resto de capacidades, a cambio de la misma huella de parametros.

## Limitaciones y advertencias

- Riesgo de alucinacion reducido pero no eliminado: en segmentos erroneos aceptados por VAD sobre ESC-50, la tasa de texto inventado es del 12,50 % en modo de idioma forzado.
- Degradacion en idiomas de alta representacion: ingles (4,93 a 5,33), portugues (8,50 a 9,06), espanol (5,52 a 5,87), italiano (8,17 a 8,80), aleman (8,28 a 9,15), polaco (25,97 a 27,73) y arabe (+1,6 WER). Si el caso de uso principal es ingles o espanol sin presencia de vietnamita, el modelo base puede ser preferible.
- El ajuste esta orientado al vietnamita: las ganancias en los otros 29 idiomas son marginales en promedio y concentradas en idiomas de baja representacion.
- Errores altos en algunas lenguas: hungaro (56,03 WER), persa (47,23), finés (47,69) y danes (37,38), lo que desaconseja su uso como unico componente en productos dirigidos a esos idiomas.
- No hay informacion sobre sesgos, longitud de contexto, cuantizaciones soportadas ni rendimiento en dominios especializados distintos de los evaluados.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no se documentan restricciones adicionales, pero conviene revisar la licencia del modelo base.
- El modelo fue publicado hace pocos dias (25 de diciembre de 2026), tiene solo 169 descargas y 8 likes, y no cuenta con validacion de terceros ni con un informe de evaluacion independiente.
- Restricciones de seguridad no documentadas: no se describe filtrado de contenido ni comportamiento ante entradas de audio maliciosas.

## Enlaces

- Hugging Face: https://huggingface.co/hynt/Qwen3-ASR-Enhanced-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
