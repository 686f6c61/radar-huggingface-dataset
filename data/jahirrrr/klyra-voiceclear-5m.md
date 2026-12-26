# Jahirrrr/Klyra-VoiceClear-5M

## Resumen

Klyra-VoiceClear-5M es un modelo de restauracion de voz desarrollado por Polyvor Labs que opera en el pipeline audio-to-audio. Se trata de un enhancer neuronal extremadamente ligero, con 2,22 millones de parametros, disenado para inferencia en tiempo real sobre CPU y dispositivos edge. Pese al "5M" de su nombre comercial, los metadatos del Hub registran 2.221.284 parametros en los pesos completos, y el repositorio ocupa 0,1 GB.

El modelo resuelve un problema clasico de produccion de audio: limpiar grabaciones de voz procedentes de microfonos economicos o entornos reverberantes. Su propuesta principal es una restauracion "4 en 1" en una sola pasada hacia delante, que combina reduccion de ruido, dereverberacion, ecualizacion y recuperacion de ancho de banda de microfonos baratos, y un leve enmascaramiento de clipping. Todo ello de forma agnostica al idioma, porque trabaja exclusivamente en el dominio STFT complejo a 24 kHz.

Su relevancia actual radica en el presupuesto computacional: con exportaciones ONNX de 8,54 MB en FP32 y 6,74 MB en INT8, y un factor de tiempo real medido de 0,2163 sobre audio de 10 segundos a 24 kHz, el modelo puede ejecutarse en tiempo real en CPU sin GPU. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal causal que opera en dominio Complex STFT a 24 kHz (detalles de bloques no disponibles) |
| Parametros totales | 2.221.284 (segun metadatos de pesos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio-to-audio sin ventana de contexto de texto; procesa audio a 24 kHz) |
| Tipos de cuantizacion | FP32 y INT8 (exportaciones ONNX) |
| Idiomas soportados | Agnóstico al idioma (el autor cita indonesio e ingles como ejemplos; no se publica lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La model card describe un modelo causal de enhancement de voz que procesa la senal en el dominio Complex STFT a 24 kHz. La calificacion de "causal" implica que la salida en cada instante depende solo de muestras pasadas y presentes, lo que habilita el procesamiento en streaming con baja latencia. La model card no detalla la topologia interna (numero de capas, tipo de bloques convolucionales o recurrentes, ni tamaño de la ventana STFT y hop), por lo que esos datos deben considerarse no disponibles.

El entrenamiento se evalua sobre el split `test.clean` de LibriTTS-R, lo que indica que el benchmark de referencia emplea voz limpia degradada sinteticamente con ruido a distintos niveles de SNR. No se especifica el corpus de entrenamiento, el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o similares, que en un modelo de restauracion de audio no serian el mecanismo habitual. La model card tampoco documenta innovaciones tecnicas adicionales mas alla del procesamiento en dominio STFT complejo y la restauracion conjunta de cuatro degradaciones en una sola pasada.

## Capacidades

- Reduccion de ruido (denoising) con ganancias de SI-SDRi de +7,02 dB a 0 dB de SNR, +5,29 dB a 5 dB y +3,54 dB a 10 dB.
- Dereverberacion de audio de voz.
- Restauracion de ecualizacion y ancho de banda para microfonos economicos.
- Enmascaramiento leve de clipping.
- Procesamiento agnostico al idioma, al operar solo sobre caracteristicas acusticas en el dominio STFT.
- Inferencia causal apta para streaming en tiempo real.
- Salida a 24 kHz.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de texto; corresponde a un modelo puramente de audio.

## Casos de uso

- Limpieza de voz en llamadas VoIP y videoconferencia: al ser causal y con RTF de 0,2163 en CPU, puede insertarse en la ruta de audio del cliente o del servidor para eliminar ruido y reverberacion en conversaciones en vivo sin anadir latencia perceptible.
- Restauracion de podcasts grabados con microfonos economicos: el modo de ecualizacion y recuperacion de ancho de banda corrige grabaciones de baja calidad, y el "podcast-ifier" del autor apunta precisamente a este escenario.
- Transcripcion automatica (ASR) en pipelines de produccion: como preprocesador de audio antes de un modelo de reconocimiento de voz, mejora la relacion senal-ruido y puede reducir errores de transcripcion en entornos ruidosos.
- Gestion de ruido en dispositivos edge: el export ONNX INT8 de 6,74 MB cabe en memorias muy reducidas y permite ejecutar la restauracion en tiempo real en hardware sin GPU, como microcontroladores de gama alta, Raspberry Pi o moviles.
- Acondicionamiento de audio para modelos de reconocimiento de hablante y biometria de voz: la dereverberacion y la limpieza estabilizan las caracteristicas acusticas utilizadas por extractores de embeddings de hablante.
- Limpieza de datasets de grabacion para entrenamiento de modelos de voz: puede aplicarse en lote sobre corpus ruidosos para homogeneizar la calidad de la senal antes de entrenar modelos TTS o ASR.
- Restauracion de grabaciones de campo y entrevistas: con el procesamiento por lotes de audio de 24 kHz, se pueden recuperar testimonios grabados con equipos de baja calidad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `LibriTTS-R test.clean`:

| Escenario | Metrica | Valor |
|---|---|---|
| SNR 0 dB | SI-SDRi | +7,02 dB |
| SNR 5 dB | SI-SDRi | +5,29 dB |
| SNR 10 dB | SI-SDRi | +3,54 dB |
| Clean pass-through | SI-SDR de salida | 48,78 dB |
| Rendimiento CPU | RTF sobre 10 s a 24 kHz | 0,2163 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Tampoco se documentan metricas perceptuales como PESQ, STOI o DNSMOS.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU en tiempo real, con RTF de 0,2163 sobre audio de 10 segundos a 24 kHz.
- Huella de memoria: pesos ONNX de 8,54 MB en FP32 y 6,74 MB en INT8, mas el coste de las transformadas STFT/ISTFT, muy inferior a 1 GB de RAM incluso con buffers de streaming.
- GPU: no requiere GPU; en caso de usarla, cualquier GPU consumer moderna (RTX 3060 o superior) seria ampliamente suficiente, aunque no se publican metricas de latencia en GPU.
- Cabe en cualquier GPU consumer y en hardware edge sin GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo exportado), y por extension cualquier runtime compatible con ONNX; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de audio de este tipo.
- Latencia y throughput: el RTF de 0,2163 implica aproximadamente 0,216 segundos de computo por cada segundo de audio, es decir, mas de 4 veces tiempo real en CPU; no se publican cifras de latencia por fotograma ni throughput en audio por segundo.

## Comparativa con modelos similares

La model card no incluye comparativa con modelos alternativos y en la informacion disponible no hay datos de rendimiento de terceros para comparar directamente.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-VoiceClear-5M | 2,22 M | No disponible | SI-SDRi +7,02 dB (SNR 0 dB) en LibriTTS-R test.clean | Apache 2.0 | Hugging Face (ONNX, safetensors) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No disponible.

## Limitaciones y advertencias

- El nombre comercial ("5M") no coincide con el numero de parametros registrado en el Hub (2,22 M); conviene verificarlo en integraciones que dependan del tamano real.
- No se documentan sesgos conocidos, pero al ser agnostico al idioma y entrenado presumiblemente sobre voz humana, el rendimiento en idiomas no representados en los datos de entrenamiento es incierto.
- Riesgo de artefactos en la senal: los modelos de enhancement pueden introducir distorsion o atenuacion de componentes de voz en condiciones de ruido no vistas durante el entrenamiento; la model card no documenta analisis de artefactos.
- El modelo es causal, lo que favorece el streaming pero limita el acceso a contexto futuro del audio; en procesamiento por lotes puede obtener peor calidad que modelos no causales.
- La evaluacion se limita a libriTTS-R test.clean con ruido sintetico a 0, 5 y 10 dB de SNR; no hay datos sobre ruido real de campo, musica de fondo, viento ni ruido industrial.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero no se detallan condiciones adicionales ni atribuciones requeridas mas alla de las de la propia licencia.
- Solo se evalua audio a 24 kHz; el comportamiento con otras frecuencias de muestreo depende de un remuestreo previo no documentado.
- No se publican casos de uso ni advertencias especificas para produccion fuera de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jahirrrr/Klyra-VoiceClear-5M
- Organizacion / autor: https://huggingface.co/Jahirrrr
- Otras referencias (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
