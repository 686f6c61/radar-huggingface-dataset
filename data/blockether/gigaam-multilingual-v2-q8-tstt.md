# Blockether/GigaAM-Multilingual-v2-Q8-TSTT

## Resumen

GigaAM-Multilingual-v2-Q8-TSTT es una version cuantizada a int8 del modelo de reconocimiento automatico del habla GigaAM Multilingual v2, desarrollado originalmente por SberDevices y convertido por Blockether para su uso en el motor en C99 `gigaam-tstt`. El modelo realiza reconocimiento de voz en streaming (TSTT, token-level streaming speech-to-text) sobre 21 idiomas, con un enfoque claro en eficiencia: funciona en CPU sin Python ni ONNX, en un unico fichero de 823 MB.

La propuesta es relevante porque demuestra que es posible ejecutar ASR multilingue en tiempo real en hardware modesto, con latencias de primer texto del orden de 700-1.300 ms segun el tamano de chunk (160, 320 o 640 ms) y una degradacion minima frente a float32 (172 errores frente a 175 sobre 3.722 palabras en FLEURS). No esta pensado para cargarse en Transformers, sino para el motor C propio del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR de streaming (encoder + decodificador greedy con contexto izquierdo de 32 frames); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Contexto izquierdo de 32 frames en modo streaming; no disponible como ventana de tokens |
| Tipos de cuantizacion | Int8 (encoder); el original esta en Float16 safetensors |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | `.tstt` (fichero unico de 823 MB con pesos, ambos tokenizadores y ajustes); el original en Float16 safetensors (1.575 MB) |

## Arquitectura y entrenamiento

El modelo base GigaAM Multilingual v2 fue entrenado por SberDevices y esta disenado para reconocimiento de voz en streaming con decodificacion greedy y un contexto izquierdo fijo de 32 frames. La version Q8 no ha sido reentrenada: los pesos se han convertido de Float16 a int8 mediante `tools/convert.py` del repositorio `gigaam-tstt`, de forma reproducible (ejecutar el script de nuevo produce los mismos bytes).

El motor de ejecucion introduce dos mejoras sobre la decodificacion greedy plana: antes del primer token exige que el token blank gane por un margen, lo que reduce la perdida de inicios de habla silenciosos; y tras dos segundos sin texto baja la puntuacion de blank para retomar el habla despues de pausas largas. Tambien puede devolver una segunda lectura que prefiere letras latinas cuando hay mezcla de alfabetos en modo `auto`, y expone tiempo y confianza por token mediante callback en C.

## Capacidades

- Reconocimiento automatico del habla en streaming con chunks de 160, 320 o 640 ms.
- Decodificacion de fichero completo (modo no streaming) y decodificacion incremental.
- 21 idiomas, con seleccion explicita de idioma (`--lang`) o modo `auto`.
- Salida de texto crudo y formateado.
- Marcas de tiempo opcionales por palabra y, a traves del callback C, tiempo y confianza por token.
- Deteccion de inicio de habla con margen sobre blank y recuperacion tras pausas largas.
- Lectura alternativa con preferencia por letras latinas en textos con alfabetos mixtos (modo `auto`).
- No incluye el modelo SSL, ni el modelo separado de actividad vocal (VAD), ni inferencia en GPU, ni fine-tuning.

## Casos de uso

- Subtitulado en directo en CPU: el modelo procesa audio de 16 kHz en chunks de 320 ms y emite texto parcial cada 320 ms, adecuado para subtitulado de baja latencia en servidores sin GPU.
- Transcripcion de reuniones multilingues: con 21 idiomas y modo `auto`, puede transcribir conversaciones donde los participantes cambian de idioma, y el modo con idioma fijado mejora el WER en la mayoria de filas evaluadas.
- Asistentes de voz embebidos: al ejecutarse en un binario C99 sobre arm64 o x86-64 con macOS o Linux, cabe en dispositivos de borde sin Python ni ONNX.
- Dictado por voz en aplicaciones de escritorio: el callback C con tiempo y confianza por token permite resaltar palabras de baja confianza o corregir en tiempo real.
- Analisis de llamadas y atencion al cliente: la transcripcion por fichero completo con marcas de tiempo por palabra facilita la indexacion y busqueda posterior en grabaciones.
- Pipelines de accesibilidad: generacion de subtitulos para contenido audiovisual en varios idiomas con un unico modelo de 823 MB, sin dependencias de framework.
- Prototipado de investigacion en ASR: el formato `.tstt` y el motor C permiten reproducir experimentos de cuantizacion y comparar int8 frente a float32 con los mismos clips.

## Benchmarks y rendimiento

WER en las primeras 60 frases distintas por idioma de FLEURS (sin distinguir mayusculas ni puntuacion):

| Idioma | Ajuste | Fichero completo | 640 ms | 320 ms | 160 ms |
|---|---|---:|---:|---:|---:|
| Polaco | `auto` | 6,27 % | 8,80 % | 10,30 % | 10,49 % |
| Polaco | `pl` | 5,90 % | 8,43 % | 10,11 % | 10,77 % |
| Ingles | `auto` | 4,90 % | 6,17 % | 6,56 % | 7,59 % |
| Ingles | `en` | 4,90 % | 6,09 % | 6,25 % | 7,19 % |
| Aleman | `auto` | 3,31 % | 5,18 % | 6,48 % | 6,84 % |
| Aleman | `de` | 3,46 % | 4,97 % | 6,12 % | 6,62 % |

Comparativa int8 frente a float32 en el mismo motor y con `auto`:

| Idioma | Palabras | Fichero completo, float32 | Fichero completo, int8 | 320 ms, float32 | 320 ms, int8 |
|---|---:|---:|---:|---:|---:|
| Polaco | 1.068 | 5,90 % (63 errores) | 6,27 % (67 errores) | 10,49 % (112 errores) | 10,30 % (110 errores) |
| Ingles | 1.265 | 4,74 % (60 errores) | 4,90 % (62 errores) | 6,64 % (84 errores) | 6,56 % (83 errores) |
| Aleman | 1.389 | 3,53 % (49 errores) | 3,31 % (46 errores) | 6,41 % (89 errores) | 6,48 % (90 errores) |

En total sobre 3.722 palabras: 172 errores con float32 y 175 con int8 en fichero completo; 285 y 283 respectivamente a 320 ms.

Tiempo mediano hasta el primer texto (tiempo de audio desde el inicio del habla, sin incluir computo):

| Idioma | Ajuste | 640 ms | 320 ms | 160 ms |
|---|---|---:|---:|---:|
| Polaco | `auto` | 1.120 ms | 920 ms | 870 ms |
| Polaco | `pl` | 940 ms | 810 ms | 730 ms |
| Ingles | `auto` | 1.030 ms | 830 ms | 780 ms |
| Ingles | `en` | 1.010 ms | 810 ms | 690 ms |
| Aleman | `auto` | 1.340 ms | 1.180 ms | 1.130 ms |
| Aleman | `de` | 1.110 ms | 1.010 ms | 960 ms |

Los autores del modelo original reportan 3,40 % para polaco, 5,42 % para ingles y 3,16 % para aleman en fichero completo, pero con otros datos y reglas de evaluacion, por lo que no son directamente comparables con la tabla anterior. Solo se han medido polaco, ingles y aleman; no hay resultados para los otros 18 idiomas.

## Requisitos de hardware

- VRAM: no aplica en el modo previsto; el modelo se ejecuta en CPU. El fichero de pesos ocupa 823 MB.
- GPU recomendadas: no disponible; el proyecto no incluye inferencia en GPU.
- CPU: arm64 o x86-64 con macOS o Linux y un compilador de C.
- Opciones de despliegue: motor C99 `gigaam-tstt` (unica via soportada; no carga en Transformers). El modelo original puede ejecutarse con PyTorch/Transformers u ONNX.
- Latencia: tiempo mediano hasta el primer texto de 690-1.340 ms segun idioma, ajuste y chunk; el chunk de 320 ms se recomienda como valor por defecto.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-Multilingual-v2-Q8-TSTT | no disponible (fichero int8 de 823 MB) | Streaming con chunks de 160/320/640 ms y contexto izquierdo de 32 frames | 21 | MIT | Hugging Face + motor C `gigaam-tstt` |
| GigaAM Multilingual v2 (original) | no disponible (Float16 de 1.575 MB) | Mismos chunks y contexto | 21 | MIT | Hugging Face; PyTorch/Transformers u ONNX |
| Whisper (variantes de OpenAI) | no disponible en la informacion proporcionada | No orientado a streaming nativo | Multilingue | MIT | Hugging Face, multiples runtimes |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no se incluye comparacion numerica.

## Limitaciones y advertencias

- Solo se han medido tres idiomas (polaco, ingles y aleman); el rendimiento en los otros 18 es desconocido.
- La muestra de evaluacion es de 60 clips por idioma, por lo que diferencias de pocas palabras pueden ser ruido estadistico.
- Los chunks mas cortos (160 ms) reducen el tiempo hasta el primer texto pero aumentan el WER; 320 ms es el compromiso recomendado.
- El primer texto emitido puede ser una palabra incorrecta.
- No incluye el modelo SSL, el VAD separado, inferencia en GPU ni soporte de fine-tuning.
- No carga en Transformers; requiere el motor C `gigaam-tstt` y entrada WAV a 16 kHz.
- El proyecto no esta afiliado a los autores originales (SberDevices); la licencia MIT se hereda del modelo base.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo ASR, los errores se manifiestan como sustituciones, omisiones e inserciones de palabras.

## Enlaces

- Hugging Face: https://huggingface.co/Blockether/GigaAM-Multilingual-v2-Q8-TSTT
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio del motor: https://github.com/Blockether/gigaam-tstt
- Script de conversion: https://github.com/Blockether/gigaam-tstt/blob/main/tools/convert.py
- Notas de experimentos: https://github.com/Blockether/gigaam-tstt/blob/main/docs/experiments.md
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
