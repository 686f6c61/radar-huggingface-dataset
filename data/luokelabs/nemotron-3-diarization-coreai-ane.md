# luokelabs/Nemotron-3-Diarization-CoreAI-ANE

## Resumen

Nemotron-3-Diarization-CoreAI-ANE es una conversión a Core AI del modelo NVIDIA Nemotron 3 Diarization, orientada a la Apple Neural Engine (ANE) y con pesos cuantizados a int8 (aproximadamente 100 MB). Lo publica Luoke Labs como release de investigación y resuelve el problema de la diarización de hablantes ("quién habla y cuándo") en streaming, con soporte de hasta 8 hablantes simultáneos. Su relevancia radica en que un único fichero funciona tanto en macOS como en iOS, lo que permite integrar diarización local en aplicaciones de Mac y iPhone sin depender de la nube.

El modelo no es un diarizador completo: la extracción de características mel, el apilado de tramas, la proyección, el búfer FIFO y la caché de hablantes se ejecutan en la aplicación anfitriona. En la demo de referencia (roundtable-demo) esas piezas provienen de FluidAudio, con pasos de 2,56 s de audio y una latencia de 2,88 s. Requiere macOS 27 o iOS 27.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de salida para predicción de hablantes (formato Sortformer); red exportada como modelo Core AI |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 340 tramas empaquetadas (caché de hablantes, FIFO y chunk nuevo); 2,56 s de audio por paso con la configuración fast32 |
| Tipos de cuantizacion | Pesos int8 por canal, activaciones fp16; ficheros auxiliares en float32 |
| Idiomas soportados | no disponible (el modelo procesa audio; en las mediciones se usaron grabaciones en 5 y 8 idiomas) |
| Licencia | OpenMDW License Agreement, versión 1.1 |
| Formato de pesos | `.aimodel` (Core AI) más dos ficheros `.bin` en float32 (`pre_encode_proj_t.bin` de 1024 × 512 y `learnable_sil_emb.bin` de 512) |

## Arquitectura y entrenamiento

La red es un transformer con cabeza de salida que produce probabilidades por hablante a partir de un tensor de entrada empaquetado de forma 1 × 340 × 512 (caché de hablantes, FIFO y chunk nuevo alineados a la izquierda, con relleno a cero). La entrada incluye además una máscara de atención (`attn_bias`, 0 para tramas usadas y −30000 para el resto) y una máscara de salida (`output_mask`). Las salidas son `speaker_preds` (1 × 340 × 8, probabilidad por hablante en tramas de 80 ms) y `speaker_preds_10ms` (1 × 2720 × 8, las mismas predicciones en tramas de 10 ms). La proyección de tramas mel apiladas (`pre_encode_proj_t.bin`) y el embedding de silencio (`learnable_sil_emb.bin`) se ejecutan en CPU y forman parte del pipeline del anfitrión.

No se dispone de información sobre el entrenamiento original: número de tokens o horas de audio, composición del dataset, ni si hubo ajuste con RLHF o DPO. La conversión a Core AI se reconstruye a partir de los pesos fp16 de la conversión Core ML de Fluid Inference (`Nemotron3Diarizer_fast32.mlmodelc`) mediante el script `tools/export_diarizer.py`, y la cuantización a int8 por canal es obra de Luoke Labs.

## Capacidades

- Diarización de hablantes en streaming, con hasta 8 hablantes simultáneos.
- Predicción de actividad de voz y asignación de hablante por trama, con resolución de 80 ms y 10 ms.
- Procesamiento por pasos de 2,56 s de audio con una latencia de 2,88 s en la configuración fast32.
- Ejecución local en Apple Neural Engine, con un único fichero compartido entre macOS 27 e iOS 27.
- Entrada con caché de hablantes y búfer FIFO, lo que permite mantener el estado entre pasos de streaming.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es un modelo exclusivamente de audio.

## Casos de uso

- Transcripción con etiquetas de hablante en apps de notas de reunión para Mac y iPhone: el modelo asigna cada trama de audio a uno de hasta 8 hablantes, de modo que el texto transcrito por el reconocedor de voz se puede anotar con el hablante correspondiente en tiempo real.
- Subtitulado en directo de entrevistas y podcasts: con pasos de 2,56 s y 2,88 s de latencia, encaja en un pipeline de streaming donde cada segmento se etiqueta antes de mostrarse.
- Grabación de clases o paneles con varios participantes: la caché de hablantes mantiene la identidad entre pasos, lo que permite distinguir ponentes a lo largo de sesiones largas sin reiniciar el estado.
- Análisis de llamadas y atención al cliente en el dispositivo: al ejecutarse en ANE sin enviar audio a la nube, permite separar agente y cliente en grabaciones locales con requisitos de privacidad.
- Investigación en procesamiento de voz: el release incluye el script de exportación y los ficheros auxiliares, lo que facilita reproducir la conversión y comparar variantes de cuantización.
- Integración en aplicaciones Swift existentes: el repositorio roundtable-demo aporta el código Swift de ejecución, por lo que el modelo se puede incorporar a un proyecto macOS/iOS sin escribir el pipeline desde cero.
- Evaluación comparativa de despliegues en ANE frente a Core ML: las mediciones publicadas (tiempo por paso y carga inicial) sirven para decidir entre ambas rutas en un producto.

## Benchmarks y rendimiento

Tasa de error de diarización (menor es mejor) en un M3 Pro, comparada con la build int8 de Core ML de FluidAudio (`fast32-split-w8a8`):

| Grabación | Core ML int8 | Este modelo |
|---|---:|---:|
| 5 idiomas, 8 hablantes, 141 s | 7,1 % | 8,0 % |
| Concurso televisivo, 158 s | 17,7 % | 18,7 % |
| 8 idiomas, 83 s | 35,3 % | 35,6 % |

El autor advierte de que son solo tres grabaciones cortas de voces sintéticas, con casi ningún solapamiento de habla, y que no son comparables con las cifras publicadas por NVIDIA.

Tiempos medidos por el autor:

| Dispositivo | Un paso (2,56 s de audio), mediana | Primera carga |
|---|---:|---:|
| MacBook, M3 Pro | unos 15 ms | 10–13 s |
| Mac mini, M6 | unos 12 ms | 20 s (con otros procesos en ejecución) |
| iPhone 17 Pro Max, junto a reconocimiento de voz en vivo | 22–26 ms | 8,4–9,0 s |

Las cargas posteriores en los Mac tardaron menos de 0,1 s.

## Requisitos de hardware

- Ejecución en Apple Neural Engine; el fichero `.aimodel` no se puede usar en GPU NVIDIA ni en CPU x86.
- Tamaño del repo: 0,1 GB; pesos int8 de aproximadamente 100 MB, más dos ficheros float32 auxiliares.
- Dispositivos medidos: MacBook con M3 Pro, Mac mini con M6 e iPhone 17 Pro Max.
- Requiere macOS 27 o iOS 27.
- Despliegue mediante Core AI en la aplicación anfitriona; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia de 2,88 s con la configuración fast32 y throughput de un paso de 2,56 s cada 12–26 ms según dispositivo.
- El autor recomienda usar prioridad alta (`userInitiated`): con prioridad por defecto o baja se observaron llamadas de unos 94 ms durante unos minutos en el M3 Pro, frente a 18 ms con prioridad alta.

## Comparativa con modelos similares

| Modelo | Formato / plataforma | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3-Diarization-CoreAI-ANE (este) | Core AI / ANE, macOS 27 e iOS 27 | int8 por canal, activaciones fp16 | OpenMDW 1.1 | Hugging Face, release de investigación |
| Nemotron-3-Diarization (NVIDIA) | Pesos originales | no disponible | OpenMDW 1.1 | Hugging Face |
| Nemotron-3-Diarization Core ML (Fluid Inference) | Core ML | int8 (`fast32-split-w8a8`) | OpenMDW 1.1 | Hugging Face |

Frente a la build Core ML de Fluid Inference, este modelo es más lento por paso en M6 (12 frente a 9 ms) y en iPhone 17 Pro Max (22–26 frente a 17–20 ms), pero ofrece un único fichero para ambas plataformas y una primera carga más rápida en los Mac (unos 12 s frente a 41–54 s en M3 Pro). No hay datos publicados de parámetros totales ni de comparación con otros diarizadores.

## Limitaciones y advertencias

- Release de investigación de Luoke Labs, sin garantía de soporte ni de actualizaciones.
- No probado en reuniones reales ni en un benchmark estándar como AMI; las mediciones proceden de tres grabaciones sintéticas cortas.
- El conteo de hablantes puede ser peor que en fp16. Para la build int8 de Core ML, Fluid Inference reporta un 75,0 % de reuniones AMI con el número correcto de hablantes frente al 93,8 % en fp16; el autor no ha medido este aspecto en su build.
- El fichero no es un diarizador completo: requiere implementar en el anfitrión las características mel, el apilado, la proyección, el FIFO y la caché de hablantes.
- La compilación anticipada con `coreai-build` no está probada; la normalización usada (`amax().clamp_min()`) falló al compilar para ANE de esa forma en otro modelo del mismo autor.
- En un disco casi lleno, una carga falló con un error de Core AI; se resolvió con una caché de compilación nueva.
- Riesgo de alucinación no aplicable (no genera texto), pero sí de errores de asignación de hablante, especialmente con solapamiento de voz o audio de baja calidad.
- Licencia OpenMDW 1.1: conviene revisar sus términos antes de un uso comercial en producción.
- Dependencia de versiones de sistema muy recientes (macOS 27 / iOS 27), lo que restringe el parque de dispositivos compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/Nemotron-3-Diarization-CoreAI-ANE
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Conversión Core ML de Fluid Inference: https://huggingface.co/FluidInference/nemotron-3-diarization-coreml
- Demo con código Swift y script de exportación: https://github.com/luokelabs/roundtable-demo
- Script de exportación: https://github.com/luokelabs/roundtable-demo/blob/main/tools/export_diarizer.py
- FluidAudio: https://github.com/FluidInference/FluidAudio
- Licencia OpenMDW 1.1: https://huggingface.co/luokelabs/Nemotron-3-Diarization-CoreAI-ANE/blob/main/LICENSE
