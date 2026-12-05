# davitlive5/sonabo-v1

## Resumen

sonabo-v1 es un modelo de síntesis de voz (text-to-speech) especializado en armenio oriental, desarrollado por Davit Ghazaryan (usuario davitlive5) como parte de un esfuerzo open source por dotar a ese idioma de infraestructura de voz. Se trata de un fine-tune del modelo base Qwen3-TTS-12Hz-0.6B-Base de Alibaba Qwen, que no soporta armenio de forma nativa; este ajuste le permite leer texto armenio con una tasa de error de palabra (WER) de en torno al 5 % en una prueba de ida y vuelta mediante ASR, además de clonar voces y emitir audio en streaming.

El modelo combina un componente de generación (talker) de aproximadamente 0,6 mil millones de parámetros con un tokenizador de voz a 12,5 Hz, y produce audio mono a 24 kHz. Su interés práctico radica en que un único modelo cubre armenio, inglés y ruso, lo que permite atender a usuarios de las tres lenguas en un mismo sistema, y en que ofrece latencia muy baja (unos 30 ms hasta el primer audio reproducible con una sola GPU y vLLM-Omni).

La relevancia actual del modelo está en cubrir un hueco real: el armenio oriental tiene muy pocos recursos de TTS abiertos, y este checkpoint llega con licencia Apache-2.0, capacidades de clonación a partir de 3-30 segundos de audio de referencia y un modo de streaming pensado para producción. El repositorio ocupa 2,5 GB y acumula 174 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (talker autoregresivo + tokenizador/codec de voz a 12,5 Hz) |
| Parametros totales | 914.643.008 (0,91 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | armenio oriental (hy-AM) principal; tambien lee ingles y ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria qwen-tts) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Clonacion de voz | x-vector (embedding de hablante) a partir de 3-30 s de audio de referencia |
| Streaming | si (vLLM-Omni o API de streaming de qwen-tts) |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-Base |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

sonabo-v1 es un fine-tune del checkpoint Qwen3-TTS-12Hz-0.6B-Base. La arquitectura base de Qwen3-TTS separa la generacion de codigos de voz (componente talker, de unos 0,6 B de parametros) de un codec o tokenizador de voz que opera a 12,5 Hz; el audio resultante se decodifica a 24 kHz mono. El ajuste se realizo sobre el modelo base para incorporar armenio oriental, idioma que el original no soporta.

El autor no detalla en la model card el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. Si se documentan las decisiones de inferencia que afectan al rendimiento: el modo `non_streaming_mode=True` (se entrega la frase completa al modelo aunque el audio se emita frame a frame), la clonacion mediante x-vector en lugar de clonacion en contexto, y la normalizacion previa del texto con el modulo `hy_norm` (digitos, fechas, horas, moneda, porcentajes y abreviaturas). El autor indica que el modelo fue entrenado con texto escrito con palabras completas, de ahi la necesidad de normalizar.

Una innovacion practica destacable es el uso de un *chunk ramp* en el servidor vLLM-Omni (`codec_chunk_ramp: [4, 6, 10, 16, 25]`), que hace que el primer audio se envie tras 4 frames de codec en lugar de 25, eliminando un hueco inicial de unos 230 ms. El modelo mantiene ademas gran parte del rendimiento del base en ingles y ruso, lo que sugiere que el ajuste no provoco un olvido catastrofico severo en esas lenguas.

## Capacidades

- Sintesis de voz en armenio oriental (hy-AM) a partir de texto, con WER de ida y vuelta en torno al 5 %.
- Lectura de texto en ingles y ruso, con degradacion moderada respecto al modelo base.
- Clonacion de voz zero-shot a partir de 3-30 segundos de audio limpio de un unico hablante, sin necesidad de transcripcion (modo x-vector).
- Streaming de audio con baja latencia (unos 30 ms hasta el primer audio reproducible en una sola GPU).
- Normalizacion de texto integrada (`hy_norm`) para numeros, fechas, horas, moneda, porcentajes y abreviaturas comunes.
- Soporte de multiples voces y textos largos mediante el script `inference.py` (division por frases).
- Deteccion automatica de idioma (`language="Auto"`) o seleccion explicita.
- Salida en PCM16 LE mono a 24 kHz, apta para reproduccion directa o envio por red.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de sintesis de voz.

## Casos de uso

- **Atencion al cliente telefonica en armenio, ingles y ruso**: un mismo modelo puede atender llamadas en las tres lenguas, con clonacion de la voz de un agente humano para mantener la identidad de marca. La latencia de 30 ms hasta el primer audio y el streaming por frames lo hacen apto para conversacion en tiempo real.
- **Sistemas de anuncios y avisos automatizados**: lectura de numeros de turno, tiempos de espera y fechas en entornos como bancos, hospitales o administraciones publicas. La normalizacion de digitos, fechas y horas y el WER del 5 % en el conjunto especifico de numeros y fechas lo respaldan.
- **Accesibilidad para personas con discapacidad visual**: conversion de articulos, documentos o interfaces web al armenio hablado, con la posibilidad de usar la voz del propio usuario clonada a partir de una grabacion breve.
- **Doblaje y localizacion de contenido audiovisual**: generacion de pistas de voz en armenio para videos, cursos o audiolibros, manteniendo la voz del narrador original mediante clonacion x-vector.
- **Asistentes de voz integrados en aplicaciones moviles o de escritorio**: el modelo funciona con una GPU de al menos 6 GB de VRAM y puede desplegarse con vLLM-Omni o con la API de `qwen-tts`; incluso corre en CPU, aunque por debajo de tiempo real.
- **Sistemas de respuesta vocal interactiva (IVR) multilingues**: el soporte de armenio, ingles y ruso en un solo checkpoint simplifica el enrutamiento de llamadas y reduce el numero de modelos desplegados.
- **Investigacion en tecnologias del habla para armenio**: al ser Apache-2.0 y estar basado en un modelo abierto, sirve como punto de partida para nuevos fine-tunes, evaluaciones o comparaciones con otros sistemas de TTS para la lengua.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). La inteligibilidad se mide transcribiendo el audio generado con el modelo ASR Lapillus-v2 y calculando el WER frente al texto de entrada; la naturalidad con UTMOS (escala 1-5) y la similitud de voz con la similitud coseno de embeddings de hablante basados en WavLM.

| Voz | WER ↓ | CER ↓ | UTMOS ↑ | Similitud de hablante ↑ |
|---|---|---|---|---|
| Voz femenina | 4,91 | 1,10 | 3,71 | 0,847 |
| Voz masculina | 4,27 | 1,00 | 4,09 | 0,855 |
| Conjunto de numeros y fechas (femenina) | 5,00 | 1,95 | no disponible | no disponible |

Conjunto de evaluacion: 112 frases por voz (habla leida, dominios mixtos, no vistas en entrenamiento) mas 20 frases cargadas de numeros, fechas y horas.

Comparativa de otras lenguas (WER de ida y vuelta, menor es mejor):

| Modelo | Ingles | Ruso |
|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base (sin armenio) | 3,12 | 16,85 |
| sonabo-v1 | 3,75 | 23,60 |

Velocidad de servicio (medida en un checkpoint anterior con la misma arquitectura; RTX 5070 de 12 GB, vLLM-Omni 0.32, PCM en streaming):

| Streams concurrentes | Tiempo hasta el primer audio (mediana / peor caso) | Factor de tiempo real por stream |
|---|---|---|
| 1 | 30 / 35 ms | 0,14 |
| 8 | 70 / 154 ms | 0,26 |
| 16 | 144 / 405 ms | 0,41 |
| 32 | 476 / 826 ms | 0,68 |

Ajustes de evaluacion: prompt de voz x-vector, `non_streaming_mode=True`, temperatura 0,9. El autor advierte de que parte del WER restante procede del propio modelo ASR.

## Requisitos de hardware

- **VRAM estimada**: el autor recomienda una GPU con al menos 6 GB de VRAM. El repositorio ocupa 2,5 GB en safetensors; en bfloat16 el modelo completo ronda los 1,8 GB de pesos, por lo que 6 GB deja margen para el codec, el contexto y el buffering.
- **GPU recomendadas**: cualquier GPU moderna con 6 GB o mas. El autor midio el rendimiento en una RTX 5070 de 12 GB; tambien son adecuadas RTX 3060/4060/4070/4080/4090, A100, H100 o L40S para despliegues con mayor concurrencia.
- **Consumer GPU**: si, cabe en GPUs de consumo con 6 GB o mas (por ejemplo RTX 3060, RTX 4060, RTX 4070). En CPU funciona, pero por debajo de tiempo real.
- **Opciones de despliegue**: vLLM-Omni (recomendado para produccion, con streaming y concurrencia), la libreria `qwen-tts` en Python, y el servidor compatible con la API `/v1/audio/speech`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: con una RTX 5070 de 12 GB y vLLM-Omni, 30 ms de mediana hasta el primer audio con 1 stream (factor de tiempo real 0,14), y hasta 32 streams concurrentes con 476 ms de mediana y factor 0,68. El *chunk ramp* reduce el hueco inicial de unos 230 ms a practicamente cero.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sonabo-v1 | 0,91 B | Armenio oriental, ingles, ruso | Si (x-vector, 3-30 s) | Apache-2.0 | Hugging Face (davitlive5/sonabo-v1) |
| Qwen3-TTS-12Hz-0.6B-Base | ~0,6 B (talker) | Sin armenio; ingles y ruso entre otros | Si (en contexto y x-vector) | Apache-2.0 (segun el modelo base) | Hugging Face (Qwen) |
| Lapillus-v2 / Lapillus-v3 | no disponible | Armenio (ASR, no TTS) | No aplica | no disponible | Hugging Face (davitlive5) |

El modelo base Qwen3-TTS es la referencia directa: mismo esqueleto, sin soporte de armenio y con mejor WER en ingles (3,12 frente a 3,75) y ruso (16,85 frente a 23,60). Los modelos Lapillus del mismo autor son de reconocimiento de voz, no de sintesis, por lo que solo sirven como herramienta de evaluacion (Lapillus-v2 se usa para medir el WER). No se dispone de datos publicos de otros sistemas TTS abiertos para armenio oriental en la informacion proporcionada, por lo que la comparativa con alternativas especificas de la lengua queda como no disponible.

## Limitaciones y advertencias

- **Sesgos**: el modelo se entrena con voces de referencia aportadas por el usuario; no se documentan sesgos de genero, edad o acento, pero la calidad depende fuertemente de la grabacion de referencia (3-30 s limpios de un unico hablante).
- **Alucinacion y errores de pronunciacion**: el WER de ida y vuelta es de en torno al 5 % en el conjunto de evaluacion y del 5 % en numeros y fechas; parte de ese error procede del ASR de evaluacion, pero sigue habiendo margen de error en palabras poco frecuentes, nombres propios y prestamos.
- **Dependencia critica de los ajustes**: en el modo de streaming de texto por defecto (sin `non_streaming_mode=True`), el WER sube hasta aproximadamente el 50 % en armenio, porque el idioma usa cerca de 1 token BPE por caracter y el texto se queda atras respecto al audio. Es imprescindible usar el modo no streaming de texto y normalizar la entrada con `hy_norm`.
- **Clonacion en contexto peor**: la clonacion con audio de referencia mas transcripcion (in-context) dio un WER de en torno al 12 % en armenio, claramente peor que el modo x-vector; el autor recomienda este ultimo.
- **Idiomas**: el foco es el armenio oriental (hy-AM); no se documenta soporte de armenio occidental ni de otras lenguas distintas de ingles y ruso, y el rendimiento en ruso empeora respecto al base (23,60 frente a 16,85).
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-TTS y, sobre todo, contar con consentimiento explicito del hablante cuya voz se clona; el repositorio no incluye voces de referencia por este motivo.
- **Produccion**: no se documentan cuantizaciones ni soporte de llama.cpp, Ollama o TGI; el despliegue recomendado es vLLM-Omni, y en CPU el modelo funciona por debajo de tiempo real. Las cifras de latencia y throughput proceden de un checkpoint anterior con la misma arquitectura, no del checkpoint final.
- **Datos de entrenamiento opacos**: no se publica el volumen de datos, la composicion del corpus ni el proceso de alineacion o RLHF, lo que dificulta evaluar riesgos de contaminacion o de cobertura limitada de dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davitlive5/sonabo-v1
- Modelo base Qwen3-TTS-12Hz-0.6B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo ASR Lapillus-v2 (usado para evaluar el WER): https://huggingface.co/davitlive5/Lapillus-v2
- Modelo ASR Lapillus-v3: https://huggingface.co/davitlive5/Lapillus-v3
- Paper de referencia citado en los tags (arxiv:2601.15621): https://arxiv.org/abs/2601.15621
