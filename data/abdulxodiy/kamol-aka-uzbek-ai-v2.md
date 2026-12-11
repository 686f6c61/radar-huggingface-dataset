# Abdulxodiy/kamol-aka-uzbek-ai-v2

## Resumen

Kamol Aka AI v2.0 es un modelo de reconocimiento automatico del habla (ASR) especializado en uzbek, publicado por el desarrollador Abdulxodiy bajo licencia Apache 2.0. Se trata de un ajuste fino de la familia Whisper (arquitectura encoder-decoder transformer de OpenAI) orientado a transcribir habla coloquial y dialectal de las distintas regiones de Uzbekistan, incluyendo el valle de Fergana, Samarcanda-Bujara, Kashkadaria-Surkhandaria, Jorazm y Karakalpakstan. El modelo tiene 808.878.080 parametros (aproximadamente 809 millones) y se distribuye en formato safetensors en FP16, con un tamano de repositorio de 2,4 GB.

La propuesta diferencial del modelo es doble: por un lado, cubrir las variantes dialectales del uzbek que los corpus estandar no recogen; por otro, aplicar una normalizacion estricta de digitos, de modo que los numeros se transcriben siempre con caracteres aritmeticos del 0 al 9 en lugar de con palabras. Esta segunda caracteristica lo hace especialmente util en dominios donde la exactitud numerica es critica (transcripcion de direcciones, importes, telefonos o identificadores).

El entrenamiento se declara en dos fases: una primera sobre mas de 35.000 horas del Uzbek Speech Corpus (habla literaria y general) y una segunda sobre UzbekVoice Multi-Dialect, CommonVoice y el citado modulo de normalizacion estricta de digitos. El modelo esta pensado para integrarse en pipelines de speech-to-text en uzbeko y se ofrece tambien una variante cuantizada en int8 para Faster-Whisper, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 808.878.080 (aprox. 809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no declarada en la model card) |
| Tipos de cuantizacion | FP16 (safetensors) e int8 (Faster-Whisper) |
| Idiomas soportados | uzbeko (uz), incluyendo dialectos regionales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y faster_whisper_int8 |
| Tamano del repositorio | 2,4 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper: un encoder transformer que procesa espectrogramas mel del audio y un decoder autorregresivo que genera la transcripcion token a token. Con 809 millones de parametros se situa en el rango de las variantes medianas de Whisper, lo que equilibra calidad de transcripcion y coste de inferencia. La model card no detalla la configuracion exacta de capas, dimensiones ocultas ni el numero de cabezas de atencion, por lo que esos datos deben considerarse no disponibles.

El entrenamiento se describe en dos etapas. La primera utiliza mas de 35.000 horas del Uzbek Speech Corpus, orientado a habla literaria y general. La segunda incorpora UzbekVoice Multi-Dialect, CommonVoice y un procedimiento de normalizacion estricta de digitos. No se especifica en la informacion disponible si hubo RLHF, DPO ni tecnicas de decodificacion especulativa, ni se detalla la composicion exacta del dataset mas alla de las fuentes citadas. La innovacion principal declarada es la cobertura dialectal y la conversion forzada de numeros a digitos aritmeticos.

## Capacidades

- Transcripcion de voz a texto en uzbeko, con soporte declarado para dialectos regionales (Tashkent, valle de Fergana, Samarcanda-Bujara, Kashkadaria-Surkhandaria, Jorazm y Karakalpakstan).
- Normalizacion estricta de numeros: los digitos se emiten como caracteres del 0 al 9 en lugar de palabras.
- Procesamiento de habla coloquial y conversacional, no solo de lectura de textos.
- Inferencia en FP16 mediante transformers y en int8 mediante Faster-Whisper.
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio adicional ni modo de razonamiento extendido.
- Capacidad multilingue limitada al uzbeko segun la model card.

## Casos de uso

- Transcripcion de reuniones y entrevistas en uzbeko: el modelo puede convertir audio multi-turno en texto con digitos exactos, util para actas donde aparecen cifras, fechas o importes.
- Atencion al cliente por voz: integrado en un pipeline ASR previo a un LLM, permite transcribir llamadas de hablantes de distintos dialectos y extraer numeros de pedido o telefonos sin ambiguedad.
- Digitalizacion de archivos orales regionales: su cobertura dialectal lo hace adecuado para proyectos de preservacion de habla de Karakalpakstan, Jorazm o el valle de Fergana.
- Subtitulado automatico de contenido audiovisual uzbeko: la salida con digitos aritmeticos simplifica el post-procesado y la sincronizacion de subtitulos.
- Extraccion de datos en entornos sanitarios o administrativos: transcripcion de historiales dictados donde las dosis, codigos o identificadores numericos deben quedar literales.
- Despliegue en dispositivos con recursos limitados: la variante int8 para Faster-Whisper permite ejecutar el modelo en CPU o GPU de gama media para dictado en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 1,6-2 GB solo para pesos, mas memoria para activaciones y buffers de audio; se recomienda al menos 4-6 GB para un margen comodo.
- VRAM estimada en int8 (Faster-Whisper): aproximadamente 0,8-1 GB para pesos, con un consumo total tipico por debajo de 3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano y resultan sobredimensionadas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas, e incluso en CPU con la variante int8.
- Opciones de despliegue: transformers (FP16), Faster-Whisper (int8), y potencialmente llama.cpp u Ollama no aplican por ser un modelo de audio; vLLM y TGI no estan orientados a Whisper de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kamol Aka AI v2.0 | 809 M | no disponible | uzbeko y dialectos | Apache 2.0 | Hugging Face |
| OpenAI Whisper medium | 769 M | ventana estandar de Whisper | multilingue (99 idiomas) | MIT | Abierto |
| OpenAI Whisper small | 244 M | ventana estandar de Whisper | multilingue | MIT | Abierto |
| Vosk uzbeko | no disponible | no disponible | uzbeko | Apache 2.0 | Abierto |

La comparacion con Whisper medium es la mas directa por tamano, aunque Kamol Aka AI esta especializado en uzbeko y dialectos, mientras que Whisper medium es multilingue y generico. Frente a Vosk, la propuesta de Kamol Aka AI anade la normalizacion estricta de digitos y cobertura dialectal declarada. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para uzbeko; no se garantiza su comportamiento en otros idiomas.
- No hay benchmarks publicados, por lo que la calidad real de transcripcion y la robustez dialectal no estan verificadas de forma independiente.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios largos o habla solapada, comun en modelos Whisper.
- La normalizacion estricta de digitos puede producir errores en contextos donde el numero hablado no deberia convertirse (por ejemplo, nombres propios o expresiones idiomaticas).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no documenta sesgos conocidos ni limitaciones de dominio; conviene realizar una evaluacion propia antes de produccion.
- No se especifican requisitos de atribucion adicionales ni restricciones de uso mas alla de la licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdulxodiy/kamol-aka-uzbek-ai-v2
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
