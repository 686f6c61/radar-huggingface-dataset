# luokelabs/Nemotron-3-Diarization-CoreAI-ANE

## Resumen

Nemotron-3-Diarization-CoreAI-ANE es una conversión a Core AI del modelo NVIDIA Nemotron-3-Diarization, orientada a la Apple Neural Engine (ANE) y publicada por Luoke Labs como release de investigación. El modelo realiza diarización de hablantes ("quién habló y cuándo") en modo streaming, con soporte de hasta 8 hablantes, y está cuantizado a int8 por canal (100 MB de pesos) para poder ejecutarse en macOS 27 e iOS 27 sobre Mac y iPhone.

Se apoya en una arquitectura Sortformer (transformer con memoria de hablantes, FIFO y chunks empaquetados) heredada del modelo base de NVIDIA, pero el archivo `.aimodel` no es un diarizador completo: las características mel, el apilado de tramas, la proyección, el FIFO y la caché de hablantes se ejecutan en la aplicación anfitriona. La relevancia radica en que permite diarización en dispositivo con latencia de 12-30 ms por paso (2,56 s de audio) y un consumo de unos 105 MB en ejecución, lo que habilita aplicaciones de voz en tiempo real sin enviar audio a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Sortformer con memoria de hablantes y FIFO; empaquetado en Core AI |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de streaming: 2,56 s de audio por paso, 2,88 s de latencia) |
| Tipos de cuantizacion | int8 por canal en pesos, activaciones fp16; archivos auxiliares en float32 |
| Idiomas soportados | no disponible (el modelo es de diarización de hablantes, no de ASR) |
| Licencia | openmdw-1.1 |
| Formato de pesos | Core AI (`.aimodel`), `.bin` para proyección y embedding de silencio |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del Nemotron-3-Diarization de NVIDIA, que implementa un enfoque Sortformer: un transformer que recibe tramas de audio empaquetadas junto con una caché de hablantes y un FIFO, y predice probabilidades por hablante en tramas de 80 ms (y una salida remuestreada a 10 ms). El archivo `nemotron3_fast32_int8.aimodel` contiene el transformer y su cabeza de salida, con pesos int8 por canal y activaciones fp16; `pre_encode_proj_t.bin` (float32, 1024 × 512) proyecta las tramas mel apiladas en CPU, y `learnable_sil_emb.bin` (float32, 512) es el embedding de silencio para la memoria de hablantes.

La entrada `t340` tiene forma 1 × 340 × 512 (caché de hablantes, FIFO y chunk nuevo empaquetados a la izquierda, con relleno a cero), junto con `attn_bias` (1 × 1 × 1 × 340, con −30000 en las tramas no usadas) y `output_mask` (1 × 340 × 1). Las salidas son `speaker_preds` (1 × 340 × 8, probabilidad por hablante en tramas de 80 ms) y `speaker_preds_10ms` (1 × 2720 × 8). No se han publicado datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Diarización de hablantes en streaming ("quién habló y cuándo"), hasta 8 hablantes simultáneos.
- Procesamiento por pasos de 2,56 s de audio con 2,88 s de latencia, adecuado para aplicaciones en tiempo real.
- Detección de actividad de voz (pipeline `voice-activity-detection`), con probabilidad por hablante en tramas de 80 ms y 10 ms.
- Ejecución en dispositivo sobre Apple Neural Engine en macOS 27 e iOS 27, con el mismo archivo para Mac y iPhone.
- Soporte de memoria de hablantes mediante caché y FIFO gestionados en la app anfitriona (la app de referencia usa FluidAudio).
- No incluye ASR, visión, tool calling, agentes ni capacidades multilingües documentadas.

## Casos de uso

- Transcripción de reuniones en dispositivo: el modelo segmenta quién habla en cada momento y se combina con un ASR local para producir transcripciones etiquetadas por hablante, sin enviar audio a la nube y con latencia de 2,88 s.
- Aplicaciones de voz en macOS e iOS: integrado en apps nativas con Swift, permite asignar turnos de habla en conversaciones en tiempo real (por ejemplo, en una app de notas o de grabación) con un consumo de unos 105 MB en ejecución.
- Atención al cliente con agente de voz: la diarización permite distinguir al cliente del agente en llamadas grabadas o en directo, mejorando el enrutamiento y el análisis posterior de la conversación.
- Análisis forense o de compliance de grabaciones: el modelo identifica el número y los turnos de hablantes en grabaciones de hasta 10 minutos (el consumo de memoria no creció en esa prueba), útil para auditoría de llamadas.
- Sistemas de videoconferencia o grabación de podcasts: la salida a 10 ms permite alinear los turnos de habla con subtítulos o con marcas de tiempo en la edición.
- Investigación en diarización en dispositivo: el release sirve como base para experimentos de cuantización int8 sobre ANE, con scripts de exportación y código Swift disponibles en el repositorio de demostración.
- Integración con asistentes de voz en iPhone: al ejecutarse en ANE con 57 mJ por paso en un iPhone 17 Pro Max, es viable en apps de escucha continua con bajo impacto energético.

## Benchmarks y rendimiento

Los resultados publicados corresponden al conjunto de test AMI (16 reuniones, Mix-Headset, 3 o 4 hablantes), con referencias de alineamiento forzado, sin collar y con solapamiento incluido. La métrica es DER (menor es mejor):

| Modelo (ANE) | DER | Missed | False alarm | Wrong speaker | Speaker count right |
|---|---:|---:|---:|---:|---:|
| Original Core ML fp16 (`fast32`) | 9,46% | 4,74 | 3,75 | 0,96 | 15 de 16 |
| Fluid Inference Core ML int8 (`fast32-split-w8a8`) | 9,52% | 5,13 | 3,48 | 0,90 | 13 de 16 |
| Este modelo Core AI int8 | 9,56% | 5,02 | 3,53 | 1,02 | 13 de 16 |

El autor indica que no hay diferencia fiable entre las dos builds int8 (0,24 puntos de diferencia, intervalo del 95% de −0,26 a +0,93) y que frente al original fp16 la diferencia es de 0,16 puntos (intervalo +0,03 a +0,36). Cada build tiene una reunión problemática (IS1009a: 19,6% frente a 14,9%; ES2004c: 6,0% frente a 7,7%). En tres grabaciones sintéticas cortas (hasta 8 hablantes o idiomas) el modelo fue ligeramente peor (8,0, 18,7 y 35,6% frente a 7,1, 17,7 y 35,3%).

Rendimiento por dispositivo:

| Dispositivo | Un paso (2,56 s de audio), mediana | Primera carga |
|---|---:|---:|
| MacBook M3 Pro | ~15 ms | 10-13 s |
| Mac mini M6 | ~12 ms | 20 s (con otras tareas) |
| iPhone 17 Pro Max (junto a ASR en vivo) | 22-26 ms | 8,4-9,0 s |

Comparativa ANE frente a GPU (mismo archivo y código):

| | M6 ANE | M6 GPU | iPhone 17 Pro Max ANE | iPhone 17 Pro Max GPU |
|---|---:|---:|---:|---:|
| Energía por paso | 148 mJ | 294 mJ | ~57 mJ | ~240 mJ |
| Potencia extra a 10× | 2,9 W | 5,7 W | 1,1 W | 4,7 W |
| Tiempo por paso a 10×, mediana | 12,2 ms | 12,6 ms | 27,9 ms | 27,2 ms |
| Tiempo por paso en tiempo real, mediana | 12,4 ms | 20,6 ms | 30 ms | 38 ms |

ANE y GPU dieron la misma decisión de hablante en el 99,8% (M6) y el 99,9% (iPhone) de las tramas de 10 ms.

## Requisitos de hardware

- VRAM/memoria: unos 105 MB en ejecución en iPhone 17 Pro Max (98 MB en Neural Engine); el pico de la app de prueba fue de 141 MB en la primera carga y 115 MB en cargas posteriores.
- GPU/SoC recomendados: Apple Neural Engine en chips M3 Pro, M6 y iPhone 17 Pro Max; la ejecución en GPU también es posible con el mismo archivo.
- No está pensado para GPUs NVIDIA ni para hardware fuera del ecosistema Apple.
- Requiere macOS 27 o iOS 27.
- Opciones de despliegue: Core AI en apps nativas Swift; el repositorio `luokelabs/roundtable-demo` incluye el código de ejecución y el script de exportación. FluidAudio se usa en la app de referencia para características mel, ajustes de streaming y memoria de hablantes.
- Latencia: 12-30 ms por paso de 2,56 s de audio; 2,88 s de latencia de streaming; primera carga de 8,4-20 s (compilación para el dispositivo) y cargas posteriores de ~0,1 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | DER (AMI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Core AI int8, ANE) | no disponible | 2,56 s por paso | 9,56% | openmdw-1.1 | Hugging Face, macOS 27/iOS 27 |
| Original Core ML fp16 (`fast32`) | no disponible | 2,56 s por paso | 9,46% | no disponible | Core ML |
| Fluid Inference Core ML int8 (`fast32-split-w8a8`) | no disponible | 2,56 s por paso | 9,52% | no disponible | Core ML |
| NVIDIA Nemotron-3-Diarization (base) | no disponible | streaming, hasta 8 hablantes | no disponible | no disponible | Hugging Face |

Fluid Inference publica 9,53% para fp16 y 9,76% para int8 en sus propias ejecuciones, según cita el autor.

## Limitaciones y advertencias

- El archivo `.aimodel` no es un diarizador completo: requiere características mel, apilado, proyección, FIFO y caché de hablantes en la app anfitriona.
- Release de investigación sin garantía de soporte ni de actualizaciones.
- Requiere macOS 27 o iOS 27, lo que limita su despliegue a versiones muy recientes del sistema.
- Solo funciona en el ecosistema Apple (ANE/GPU); no hay soporte para CUDA ni para CPUs genéricas.
- Riesgo de error en el recuento de hablantes: todos los errores de conteo fueron un hablante de más, y el resultado depende del umbral de activación (0,01 s, 0,2 s o 0,5 s dan 12, 14 o 13 reuniones correctas de 16).
- Rendimiento degradado en grabaciones sintéticas con hasta 8 hablantes o idiomas (DER de hasta 35,6%).
- Las mediciones de energía en iPhone asumen una batería de 19 Wh; el autor recomienda fiarse más de las ratios que de los valores absolutos.
- No se han documentado sesgos, idiomas soportados ni restricciones comerciales específicas más allá de la licencia openmdw-1.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/Nemotron-3-Diarization-CoreAI-ANE
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Repositorio de demostración: https://github.com/luokelabs/roundtable-demo
- FluidAudio: https://github.com/FluidInference/FluidAudio
- Corpus AMI: https://groups.lib.ed.ac.uk/ami/corpus/
- Referencias de alineamiento forzado: https://github.com/nttcslab-sp/diar-forced-alignment
