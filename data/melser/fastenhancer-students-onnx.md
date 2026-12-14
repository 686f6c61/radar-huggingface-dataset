# melser/fastenhancer-students-onnx

## Resumen

FastEnhancer Students es una coleccion de tres modelos ONNX de mejora de voz en streaming a 48 kHz, destilados a partir de Inworld Voice Isolator como profesor y basados en la arquitectura FastEnhancer. Cada exportacion pesa aproximadamente 2 MB, lo que los hace aptos para inferencia en CPU y entornos con recursos muy limitados. El repo lo mantiene el usuario melser como espejo sin modificaciones de la version v1.4.0 publicada por nglmercer.

El modelo resuelve dos problemas clasicos del audio en produccion: supresion de ruido y dereverberacion (eliminacion de colas de eco), manteniendo la senal de voz limpia. Su interes radica en el compromiso entre calidad y coste: con un modelo de 2 MB y un hop de 320 muestras a 48 kHz, ofrece un retardo de alineacion de 1024 muestras (21,33 ms) antes de costes de dispositivo, lo que lo hace viable para microfonos en vivo, VoIP y pipelines de audio en tiempo real.

Las tres variantes (tono9, sala75 y mix90) comparten arquitectura y difieren en el equilibrio entre preservacion de voz limpia, atenuacion en salas y margen de CPU. Los datos publicados por el autor muestran valores de SI-SDR cercanos entre si (18,28 a 18,32 dB) sobre el conjunto VoiceBank-DEMAND p257.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastEnhancer (red neuronal para mejora de voz en streaming, con caches recurrentes) |
| Parametros totales | no disponible (peso aproximado de 2 MB por exportacion ONNX) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio en streaming; hop de 320 muestras a 48 kHz) |
| Tipos de cuantizacion | no disponible (exportaciones ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponibles (procesamiento de audio independiente del idioma) |
| Licencia | MIT (pesos estudiante); aviso Apache-2.0 para el profesor Voice Isolator |
| Formato de pesos | ONNX (tres ficheros: tono9.onnx, sala75.onnx, mix90.onnx) |

## Arquitectura y entrenamiento

Los modelos siguen la arquitectura FastEnhancer, disenada para mejora de voz en streaming con estado recurrente: la inferencia se realiza por hops de 320 muestras a 48 kHz y se mantienen seis tensores de cache (cache_in_N / cache_out_N) que se realimentan entre pasos. Esta estructura permite procesar audio de forma continua con un retardo de alineacion de 1024 muestras (21,33 ms) antes de sumar costes de dispositivo y procesamiento.

El entrenamiento es de destilacion: Inworld Voice Isolator actua como profesor y los tres grafos estudiante se ejecutan de forma independiente del profesor en inferencia. No se detallan en la informacion disponible el numero de tokens de audio, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de audio de este tipo). El autor indica que los pesos estudiante se publican bajo MIT y que el aviso del profesor (Apache-2.0) se incluye por separado.

## Capacidades

- Supresion de ruido en voz hablada a 48 kHz en modo streaming.
- Dereverberacion: reduccion de colas de eco y reflexiones tardias (late echo RMS entre 0,0000071 y 0,0000155 segun variante).
- Procesamiento por hops de 320 muestras con estado persistente por flujo (seis caches recurrentes).
- Tres presets con compromisos distintos: tono9 (punto de partida para voz ruidosa, pausas y colas de eco), sala75 (preservacion de voz limpia) y mix90 (margen de CPU y atenuacion en salas).
- Inferencia via ONNX Runtime CPU 1.24 o superior y via el cargador Rust de nnnoiseless.
- Entrada mono float32 normalizada a 48 kHz.
- No dispone de tool calling, agentes, vision ni capacidades multilingues: es un modelo puramente de procesamiento de audio.

## Casos de uso

- Limpieza de microfono en vivo: el modelo procesa audio por hops de 320 muestras con 21,33 ms de retardo de alineacion, adecuado para llamadas VoIP, grabacion de podcast y asistencia por voz donde el ruido de fondo degrada la inteligibilidad.
- Preprocesado para ASR: aplicar tono9 o sala75 antes de un sistema de reconocimiento de voz reduce ruido y reverberacion, mejorando la tasa de acierto en entornos de oficina o sala.
- Videollamadas y conferencias: mix90 permite atenuar la voz en salas reverberantes con menor coste de CPU, util en clientes de escritorio o navegador con presupuesto de computo ajustado.
- Pipelines de audio en servidor: al ser ONNX de 2 MB, se puede desplegar en contenedores ligeros con ONNX Runtime CPU y escalar por numero de flujos independientes (cada flujo mantiene su propio estado de caches).
- Aplicaciones embebidas y edge: el tamano reducido y la ausencia de dependencia del profesor lo hacen apto para dispositivos con poca memoria, siempre que soporten ONNX Runtime o el cargador Rust de nnnoiseless.
- Limpieza de grabaciones archivadas: el modo offline (con relleno de al menos 704 ceros, padding a hop completo y descarte de las 704 primeras muestras) permite procesar ficheros WAV preservando la longitud original.
- Evaluacion comparativa de presets: el autor recomienda escuchar las tres variantes sobre grabaciones propias antes de elegir, lo que convierte el repo en un banco de pruebas para seleccionar el preset segun el tipo de sala y ruido.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 431 ficheros VoiceBank-DEMAND p257 y benchmarks separados de sala:

| Variante | p257 SI-SDR | Late echo RMS | Uso recomendado |
|---|---:|---:|---|
| tono9.onnx | 18,32 dB | 0,0000071 | Punto de partida para voz ruidosa, pausas y colas de eco |
| sala75.onnx | 18,29 dB | 0,0000110 | Comparar preservacion de voz limpia con la generacion anterior |
| mix90.onnx | 18,28 dB | 0,0000155 | Comparar margen de CPU y atenuacion de voz en salas |

El autor senala que Voice Isolator (el profesor) sigue obteniendo puntuaciones DNSMOS superiores en salas reverberantes. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos pesan aproximadamente 2 MB cada uno y estan pensados para ejecucion en CPU.
- GPU recomendadas: no disponible; el flujo documentado usa ONNX Runtime CPU 1.24 o superior.
- Cabe en cualquier GPU consumer y en CPU; el autor menciona mediciones de CPU en la guia de streaming, pero no se incluyen cifras concretas en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (CPU), cargador Rust de nnnoiseless con la feature `fastenhancer`, y ejecucion directa en Python mediante el runner de streaming del repositorio.
- Latencia: 1024 muestras de hop mas retardo de alineacion (21,33 ms a 48 kHz) antes de costes de dispositivo y procesamiento.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / hop | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastEnhancer Students (tono9/sala75/mix90) | ~2 MB por exportacion ONNX | Hop de 320 muestras a 48 kHz; retardo de alineacion de 1024 muestras | p257 SI-SDR 18,28-18,32 dB | MIT (estudiante); aviso Apache-2.0 del profesor | Hugging Face (melser/fastenhancer-students-onnx) y GitHub (hernan-lc/fastenhancer-students) |
| Inworld Voice Isolator (profesor) | no disponible | no disponible | DNSMOS superior en salas reverberantes segun el autor | Apache-2.0 | GitHub (inworld-ai/voice-isolator) |
| nnnoiseless (proyecto contenedor) | no disponible | no disponible | no disponible | no disponible | GitHub (nglmercer/nnnoiseless) |

No se dispone de datos suficientes para comparar con otros modelos de mejora de voz de la misma categoria (por ejemplo, RNNoise o DeepFilterNet); la informacion proporcionada no los menciona.

## Limitaciones y advertencias

- Las puntuaciones publicadas corresponden a conjuntos de evaluacion concretos (431 ficheros VoiceBank-DEMAND p257 y benchmarks de sala) y el propio autor advierte que no garantizan el rendimiento en microfonos en vivo.
- El profesor Voice Isolator obtiene mejores puntuaciones DNSMOS en salas reverberantes; los estudiantes son un compromiso por tamano y coste.
- Recomendacion explicita del autor: escuchar las tres variantes sobre grabaciones propias antes de elegir un preset.
- Entrada obligatoria en mono float32 normalizada a 48 kHz; no se documenta soporte para otras frecuencias de muestreo ni canales.
- Para preservar la longitud en modo offline hay que anadir al menos 704 ceros, hacer padding a hop completo y descartar las 704 primeras muestras de salida; omitir este protocolo introduce desalineacion.
- Cada flujo necesita su propio estado de caches; compartir caches entre flujos corrompe la salida.
- La licencia MIT cubre los pesos estudiante; el aviso Apache-2.0 del profesor se distribuye por separado y debe respetarse.
- El repositorio de Hugging Face es un espejo sin modificaciones de la version v1.4.0 de nglmercer; no es un proyecto oficial de Inworld.
- No se documentan sesgos, riesgos de alucinacion (no aplica a un modelo de audio) ni limitaciones de idioma, ya que el procesamiento es independiente del idioma.

## Enlaces

- Hugging Face: https://huggingface.co/melser/fastenhancer-students-onnx
- Repositorio FastEnhancer Students (v1.4.0): https://github.com/hernan-lc/fastenhancer-students/tree/ce43457df4972d99a1b379c1e97b5c6000712c89
- Arquitectura FastEnhancer: https://github.com/aask1357/fastenhancer
- Profesor Inworld Voice Isolator: https://github.com/inworld-ai/voice-isolator
- nnnoiseless: https://github.com/nglmercer/nnnoiseless
- Guia de streaming de nnnoiseless: https://github.com/nglmercer/nnnoiseless/blob/main/docs/fastenhancer.md
- Runner Python de streaming: https://github.com/hernan-lc/fastenhancer-students/blob/ce43457df4972d99a1b379c1e97b5c6000712c89/scripts/streaming.py
- Evaluacion de sala y limitaciones: https://github.com/hernan-lc/fastenhancer-students/blob/ce43457df4972d99a1b379c1e97b5c6000712c89/docs/informe-iter3-tono9.md
- Benchmarks (issue #14): https://github.com/nglmercer/nnnoiseless/issues/14
