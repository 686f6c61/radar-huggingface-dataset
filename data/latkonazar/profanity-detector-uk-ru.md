# LatkoNazar/profanity-detector-uk-ru

## Resumen

Profanity detector para voz en ucraniano y ruso (incluido habla mixta), desarrollado por LatkoNazar. Es un modelo de deteccion de palabras malsonantes en audio que devuelve las palabras sospechosas en orden, permitiendo repeticiones, y devuelve una lista vacia en clips limpios. Se distribuye en formato ONNX (variantes INT8 y FP32) y esta pensado para ejecutarse en CPU.

El modelo parte de TinyASR de Telegram Messenger (arquitectura Zipformer congelada) y sustituye sus capas de salida originales por una cabeza de deteccion con dos salidas: logits de caracteres CTC (62 clases) y logits de presencia de profanidad. El vocabulario incluido contiene lenguaje explicito, por lo que el propio repositorio advierte de ello.

Es relevante para tareas de moderacion de audio en entornos de habla ucraniana y rusa, donde los modelos multilingues genericos suelen tener un rendimiento pobre en vocabulario soez y en cambio de codigo entre ambos idiomas. Su tamano reducido (63,42 MB en INT8, 230,20 MB en FP32) permite despliegue local sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (TinyASR congelado) + proyeccion 512 a 256 con convolucion depthwise causal residual de ancho 5; salidas CTC de caracteres y de presencia |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clip de hasta 30 segundos en modo clip; ventanas deslizantes de 320 ms en streaming) |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica de multiplicaciones matriciales) y FP32 de referencia |
| Idiomas soportados | ucraniano (uk), ruso (ru) y habla mixta |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | ONNX (grafos INT8 y FP32) |

## Arquitectura y entrenamiento

El frontend, implementado en NumPy, genera 80 bandas Mel logaritmicas. Cada grafo acepta caracteristicas de forma `[1,T,80]` y emite logits de caracteres `[1,N,62]` y logits de presencia `[1,N]`. Sobre el codificador Zipformer en-ru-uk de TinyASR (congelado) se aplica una proyeccion de 512 a 256 con una convolucion depthwise causal residual de ancho cinco. Las dos salidas predicen caracteres CTC y presencia de profanidad. En modo clip, el runtime aplica un umbral sobre el maximo de la sigmoide de presencia de 0,855. La busqueda por haz restringida reintenta busquedas agotadas y su vocabulario de 995 formas de entrenamiento limita las palabras que el modelo puede deletrear.

La cabeza seleccionada (E077, epoca 5) se entreno con 18.670 clips (31,36 horas), de los cuales 4.969 son positivos y 10.802 son ejemplos de fondo con etiquetado debil. La particion agrupada incluye voz derivada de YODAS y extractos de video online. Las etiquetas combinan transcripciones automaticas y anotaciones asistidas por modelo. El corpus de entrenamiento es mayor que el subconjunto redistribuible; el repositorio no contiene audio de entrenamiento.

## Capacidades

- Deteccion de palabras malsonantes en voz ucraniana, rusa y mixta, devolviendo las palabras en orden y conservando repeticiones.
- Modo clip: procesa hasta 30 segundos y devuelve un array JSON (lista vacia en clips limpios).
- Modo streaming: reprocesa ventanas deslizantes cada 320 ms y emite un objeto JSON por palabra detectada, por ejemplo `{"word":"блядь"}`.
- Entradas soportadas: ficheros de audio o video (requiere FFmpeg), microfono en Linux (ALSA `arecord`), stdin con PCM mono 16 kHz entero con signo de 16 bits little-endian, y API Python con arrays float32 de 16 kHz en rango nominal -1 a 1.
- Ejecucion en CPU sin GPU, con variante INT8 para descarga reducida.
- No realiza identificacion de hablantes.
- No es un modelo generativo de texto ni soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Moderacion de audio en comunidades ucranianas y rusas: el detector procesa clips de hasta 30 segundos y devuelve las palabras sospechosas en orden, lo que permite revision humana previa a sanciones en chats de voz o foros.
- Filtrado de comentarios en video bajo demanda: con FFmpeg y el modo continuo sobre ficheros MP4, se emite un JSON por palabra detectada, apto para pipelines de moderacion por lotes.
- Transcripcion asistida de contenido explicito: al devolver palabras concretas con busqueda por haz restringida a 995 formas, sirve para etiquetar fragmentos de podcasts o retransmisiones antes de su publicacion.
- Monitorizacion en directo desde microfono: el modo `--mic` con `arecord` permite alertar en tiempo real en estudios o cabinas de locucion.
- Integracion en servicios de atencion al cliente: la API Python acepta arrays float32 y permite alimentar el detector desde un pipeline de captura ya existente en CPU, sin coste de GPU.
- Control de calidad en plataformas de contenido generado por usuarios: la variante INT8 de 63,42 MB se puede empaquetar en contenedores ligeros para filtrar subidas antes del almacenamiento.
- Investigacion en cambio de codigo ucraniano-ruso: el modelo esta entrenado explicitamente con habla mixta, lo que lo hace util como linea base en estudios de deteccion de lenguaje soez bilingue.

## Benchmarks y rendimiento

Evaluacion en CPU sobre la misma particion agrupada de validacion de 4.671 clips (7,75 horas, 1.243 positivos, 2.045 palabras etiquetadas), con el mismo umbral para ambas variantes. Esta particion influyo en el desarrollo y puede haber solapamiento de hablantes entre grupos.

| Metrica offline | FP32 | INT8 |
|---|---:|---:|
| Precision por clip | 99,50% | 99,41% |
| Recall por clip | 95,74% | 95,41% |
| F1 de presencia por clip | 97,58% | 97,37% |
| Cota superior de F1 de conteo | 94,37% | 94,31% |
| F1 ponderado por similitud | 82,96% | 83,12% |
| F1 de palabra exacta | 54,73% | 55,58% |
| Palabras falsas por hora de clips negativos | 1,14 | 1,33 |

La metrica de presencia mide si el clip produjo alguna palabra. El F1 de conteo acredita el minimo entre conteo de referencia y predicho por clip, sin atender a tiempo ni deletreo. El F1 ponderado por similitud acredita parcialmente pares ordenados por similitud de edicion. El F1 exacto exige palabras coincidentes en orden. FP32 emitio seis palabras falsas e INT8 siete sobre 5,27 horas negativas. Un control separado de 64 clips dio 91,80% de F1 de presencia y 48,00% de F1 exacto en ambas variantes. En streaming, ambas variantes perdieron una repeticion en un flujo de 19,32 segundos con 12 palabras de referencia. Las tasas de falsa alarma en flujo continuo y la latencia de entrega de palabras no estan verificadas.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecucion en CPU.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Cabe en GPU de consumo: no aplica, al ser un modelo de CPU con grafos ONNX de 63,42 MB (INT8) y 230,20 MB (FP32).
- Opciones de despliegue: paquete Python `profanity_detector` con ONNX Runtime; descarga selectiva via `huggingface_hub` (`snapshot_download` con `allow_patterns`) o `hf download` para el repositorio completo; requiere Python 3.12, FFmpeg para ficheros y ALSA `arecord` para microfono en Linux.
- Latencia y throughput: no disponibles. El streaming reprocesa ventanas deslizantes cada 320 ms; la latencia de entrega de palabras no esta verificada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo declara como base a TelegramMessenger/TinyASR, pero no se ofrecen datos de rendimiento de otros detectores de profanidad en ucraniano o ruso para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El detector puede inventar palabras, omitir profanidad o confundir deletreos; el F1 de palabra exacta es de 54,73% en FP32 y 55,58% en INT8.
- La particion de validacion influyo en el desarrollo y los hablantes pueden solaparse entre grupos, por lo que las metricas pueden estar optimistas.
- Las tasas de falsa alarma en flujo continuo y la latencia de entrega de palabras no estan verificadas.
- El vocabulario de entrenamiento de 995 formas limita las palabras que el modelo puede deletrear.
- No identifica hablantes; se recomienda revisar el audio antes de tomar decisiones de moderacion.
- El repositorio incluye vocabulario explicito y no contiene audio de entrenamiento.
- Licencia GPL-3.0-or-later sin garantia: el uso en productos propietarios puede verse afectado por obligaciones de copyleft; los componentes de terceros conservan sus avisos.
- El modelo solo cubre ucraniano, ruso y habla mixta; no hay soporte documentado para otros idiomas.
- El umbral de presencia de 0,855 esta fijado en el runtime de modo clip; cambiarlo puede alterar precision y recall.

## Enlaces

- Hugging Face: https://huggingface.co/LatkoNazar/profanity-detector-uk-ru
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR/blob/444b8ff30da9237f4b0e9532bf483d158dde40cb/README.md
- Fuentes de conversion, pesos upstream y dependencias: `source/README.md` dentro del repositorio
- Licencia: `LICENSE` dentro del repositorio
