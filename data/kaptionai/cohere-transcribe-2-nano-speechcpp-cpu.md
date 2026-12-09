# kaptionai/cohere-transcribe-2-nano-speechcpp-cpu

## Resumen

Cohere Transcribe 2 Nano en formato speech.cpp GGUF Q5_K es una redistribución cuantizada del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere y empaquetado por kaptionai para su uso en CPU dentro de la aplicación de escritorio y extensión de navegador de Kaption. El modelo resuelve la transcripción en local de mensajes de voz cortos (notas de audio de WhatsApp) sin enviar el audio a servidores externos, lo que resulta relevante para aplicaciones que priorizan privacidad y funcionamiento sin conexión.

El modelo base cuenta con 455.945.095 parámetros (aproximadamente 456 millones) y está orientado a la transcripción multilingüe en 14 idiomas. Esta versión concreta emplea cuantización de 5 bits en formato Q5_K dentro del ecosistema speech.cpp, un runtime alternativo a llama.cpp especializado en modelos de voz. El repositorio ocupa 0,3 GB y el único fichero de pesos pesa 323.258.208 bytes.

La relevancia de esta ficha radica en que documenta una build de producción real: Kaption la ejecuta en CPU de escritorio con segmentación por VAD de Silero en trozos de 20 segundos, tiling de subsampling y sin cabecera de timestamps. Las mediciones publicadas sobre un Intel i5-8365U con 4 hilos indican 0,37 GB de pico de memoria y una velocidad de aproximadamente 7 veces tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automático de voz (ASR), detalles internos no disponibles en la información proporcionada |
| Parametros totales | 455.945.095 (aproximadamente 456 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la app procesa piezas de 20 s cortadas por VAD de Silero |
| Tipos de cuantizacion | Q5_K (5 bits) en formato speech.cpp GGUF; existen builds de 8 bits y de 4 bits en el ecosistema, con decoder mantenido a 5 bits o más en estas builds |
| Idiomas soportados | 14: inglés, francés, alemán, italiano, español, portugués, neerlandés, polaco, griego, árabe, japonés, chino, coreano y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (speech.cpp) |
| Tamano del fichero | 323.258.208 bytes (0,3 GB) |
| Muestreo de audio | 16 kHz mono |
| Revision del modelo base | 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza como sistema de reconocimiento automático de voz. Lo que sí se documenta es el pipeline de inferencia empleado en esta build: el audio de entrada se muestrea a 16 kHz mono, se segmenta en piezas de 20 segundos mediante detección de actividad de voz (VAD) de Silero, se aplica tiling de subsampling y se ejecuta sin cabecera de timestamps. El decoder se mantiene a 5 bits o más para evitar los problemas de bucle observados en decoders de 4 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión a GGUF procede de sakasegawa/cohere-transcribe-2.0-nano-GGUF (revisión 4155e4a616703c5ca9c62e75b3fb73c12abaaecf), con el fichero cohere-transcribe-456M-v2.0-Q5_K.gguf byte-idéntico. Esta redistribución no modifica el contenido de los pesos, solo los reempaqueta.

## Capacidades

- Transcripción automática de voz a texto en 14 idiomas.
- Funcionamiento en local sobre CPU, sin necesidad de GPU ni conexión a servicios externos.
- Procesamiento de audio de 16 kHz mono con segmentación por VAD de Silero en piezas de 20 segundos.
- Inferencia en tiempo real: aproximadamente 7 veces tiempo real en un Intel i5-8365U con 4 hilos.
- Integración en aplicaciones de escritorio (Windows/Linux) y extensión de navegador mediante el runtime speech.cpp.
- Detección del idioma de la conversación cuando la aplicación lo conoce y paso como parámetro al modelo.
- No incluye cabecera de timestamps en esta build.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de notas de voz de WhatsApp: el modelo está diseñado específicamente para este escenario, procesando mensajes cortos en local dentro de la extensión de navegador o la app de escritorio de Kaption, con la privacidad que implica no enviar el audio a la nube.
- Aplicaciones de mensajería con privacidad reforzada: cualquier cliente de chat que quiera transcribir audio en el dispositivo del usuario, sin depender de APIs externas, puede integrar esta build en CPU con un pico de memoria de 0,37 GB.
- Herramientas de accesibilidad: subtitulado y transcripción de conversaciones de voz en tiempo real para personas con dificultades auditivas, aprovechando la velocidad de 7x tiempo real en hardware de gama media.
- Asistentes de voz en escritorio: integración en aplicaciones de productividad que capturan dictado o comandos de voz y necesitan transcripción local sin latencia de red.
- Procesamiento por lotes de archivos de audio cortos: transcripción de colecciones de notas de voz o grabaciones de reuniones breves en servidores sin GPU, con un consumo de memoria inferior a 0,5 GB.
- Investigación en ASR multilingüe: evaluación de un modelo de 456 M de parámetros en 14 idiomas sobre CPU, útil para comparar calidad y velocidad frente a alternativas más grandes.
- Aplicaciones sin conexión en entornos restringidos: despliegue en equipos aislados o con conectividad limitada donde no es posible usar servicios de transcripción en la nube.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las mediciones de la build sobre un Intel i5-8365U con 4 hilos:

| Metrica | Valor |
|---|---|
| Memoria pico | 0,37 GB |
| Velocidad | Aproximadamente 7x tiempo real |
| WER (61 clips) | 3,50 |
| WER (ficheros de 5 minutos) | 3,98 |
| CER en chino con decoder de 4 bits | 168 % (frente a 57 % con 8 bits) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; esta build está pensada para CPU. El pico de memoria medido es de 0,37 GB en RAM.
- GPU recomendadas: no disponibles para esta build concreta; el runtime speech.cpp de esta versión está orientado a CPU.
- Cabe en cualquier equipo de consumo: el requisito de memoria de 0,37 GB permite ejecutarlo en portátiles y equipos de gama baja, como el Intel i5-8365U usado en las mediciones.
- Opciones de despliegue: runtime speech.cpp (formato GGUF propietario de ese ecosistema), integrado en la app de escritorio y extensión de Kaption para Windows/Linux.
- Latencia y throughput: aproximadamente 7 veces tiempo real con 4 hilos en un i5-8365U; la latencia por pieza de 20 segundos sería de unos 3 segundos en ese hardware.
- Almacenamiento: 0,3 GB para el fichero GGUF.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Esta build es una cuantización específica de speech.cpp del modelo Cohere Transcribe 2 Nano, y no se han publicado comparativas frente a alternativas como Whisper, wav2vec 2.0 u otros sistemas ASR en la información disponible. Los datos de referencia del propio modelo base (CohereLabs/cohere-transcribe-2.0-nano) tampoco se detallan en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cohere Transcribe 2 Nano (Q5_K speech.cpp) | 456 M | No disponible | Apache 2.0 | Hugging Face (este repo) |
| Alternativas ASR | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo admite 14 idiomas (inglés, francés, alemán, italiano, español, portugués, neerlandés, polaco, griego, árabe, japonés, chino, coreano y vietnamita); otros idiomas producen texto incorrecto.
- El chino presenta tasas de error superiores a las del modelo de precisión completa: los decoders de 4 bits entran en bucles en notas de voz reales en chino, con una tasa de error de caracteres del 168 % frente al 57 % con 8 bits.
- Los encoders de 3 bits pierden significado en chino y en notas muy cortas; esta build mantiene el decoder a 5 bits o más para mitigarlo.
- Las aplicaciones deben limitar la longitud de salida por segundo de audio y cortar bucles de n-gramas repetidos; Kaption aplica ambas medidas.
- No está pensado para transcripción crítica para la seguridad, identificación de hablantes ni usos excluidos por la model card del modelo base.
- No incluye cabecera de timestamps, por lo que no sirve para alineación temporal precisa.
- Kaption no está afiliado a Cohere; esta build es una redistribución de terceros.
- Riesgo de alucinación inherente a los modelos ASR en audio con ruido o idiomas no soportados, aunque no se cuantifica en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-speechcpp-cpu
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión GGUF de referencia: https://huggingface.co/sakasegawa/cohere-transcribe-2.0-nano-GGUF
- Runtime speech.cpp: https://github.com/nyosegawa/speech.cpp
