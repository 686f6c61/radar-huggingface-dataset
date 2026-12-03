# developer-ilanam/clipforge-sravaani-asr

## Resumen

ClipForge SraVaani ASR es un modelo de reconocimiento automático del habla (ASR) derivado de ARTPARK-IISc/SraVaani-1.0, desarrollado originalmente por SPIRE Lab y ARTPARK en el Indian Institute of Science (Bangalore). Este repositorio concreto, publicado por el usuario developer-ilanam, es un reempaquetado en formato ONNX con cuantización int8 del encoder, pensado para su uso dentro del editor de vídeo ClipForge, que ofrece subtitulado automático gratuito y sin conexión en inglés, hindi y guyaratí.

El modelo emplea la arquitectura SraVaani TDT (Token-and-Duration Transducer), una variante de transducer que predice simultáneamente tokens y duraciones, lo que permite decodificación no autorregresiva eficiente. El repositorio incluye el encoder cuantizado dinámicamente a int8 (639 MB frente a 1,77 GB del original) y el decoder_joint en fp32 sin modificar, junto con el tokenizer y la configuración originales.

Su relevancia actual radica en que ofrece ASR multilingüe para lenguas del subcontinente indio (hindi y guyaratí) junto con inglés, en un paquete ligero apto para CPU, con licencia MIT y ejecutable offline mediante ONNX Runtime. Es una opción práctica para aplicaciones de subtitulado en tiempo real o por lotes en entornos sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SraVaani TDT (Token-and-Duration Transducer) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 dinámica por canal (encoder, pesos MatMul/Gemm); decoder_joint en fp32 |
| Idiomas soportados | inglés (en), hindi (hi), guyaratí (gu) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.onnx, decoder_joint.onnx), tokenizer.model, config.json |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura SraVaani TDT, un transducer que combina un encoder acústico con un predictor y una red de unión (joint) que emite conjuntamente tokens y duraciones. Este diseño permite avanzar varios frames por paso de decodificación, reduciendo el coste computacional frente a transducers token-a-token clásicos. El repositorio no documenta el número de parámetros, la composición del dataset de entrenamiento ni si se emplearon técnicas de ajuste fino supervisado o preferencias; esos datos corresponden al modelo original ARTPARK-IISc/SraVaani-1.0 y no se detallan en la información disponible.

La modificación introducida en este reempaquetado es exclusivamente de despliegue: el encoder se cuantiza dinámicamente a int8 por canal sobre pesos MatMul/Gemm mediante ONNX Runtime, lo que reduce el tamaño de 1,77 GB a 639 MB y aproximadamente duplica la velocidad en CPU, manteniendo resultados equivalentes en los clips de prueba en inglés, hindi y guyaratí según el autor. El decoder_joint permanece en fp32. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal ni modos de razonamiento.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés, hindi y guyaratí.
- Decodificación TDT con predicción conjunta de tokens y duraciones, adecuada para streaming y procesamiento por lotes.
- Ejecución offline en CPU gracias al formato ONNX y a la cuantización int8 del encoder.
- Integración en pipelines de edición de vídeo para generación automática de subtítulos.
- Soporte multilingüe limitado a los tres idiomas indicados; no cubre otras lenguas del subcontinente ni lenguas europeas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada más allá del propio ASR ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado automático en editores de vídeo: el modelo genera transcripciones en inglés, hindi y guyaratí directamente en la máquina del usuario, sin subir audio a servicios en la nube, lo que encaja con el flujo de ClipForge y elimina costes por minuto de API.
- Transcripción por lotes en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU y ocupar 639 MB el encoder cuantizado, permite procesar archivos de audio en infraestructura modesta o en contenedores ligeros.
- Generación de subtítulos para contenido educativo y divulgativo en hindi y guyaratí: cubre dos lenguas con escasa representación en modelos ASR comerciales, útil para plataformas regionales.
- Accesibilidad en directo o cuasi-directo: la decodificación TDT, que avanza varios frames por paso, es adecuada para transcripciones de baja latencia en aplicaciones de subtitulado en vivo.
- Archivado y búsqueda de audio: transcribir grabaciones de reuniones, entrevistas o podcasts en inglés e hindi para indexar y buscar por texto sin depender de servicios externos.
- Prototipado e investigación en ASR multilingüe: el paquete ONNX int8 sirve como referencia para comparar latencia y precisión frente a versiones fp32 o frente a otros transducers en entornos de CPU.
- Aplicaciones de escritorio y móviles con requisitos de privacidad: al funcionar offline, el audio no sale del dispositivo, lo que facilita el cumplimiento de normativas de protección de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente indica que la versión int8 obtiene "los mismos resultados" que el modelo fp32 en sus clips de prueba en inglés, hindi y guyaratí, y que es aproximadamente el doble de rápida en CPU, sin aportar métricas de WER ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica para ejecución en CPU; para GPU, el encoder int8 ocupa 639 MB y el decoder_joint fp32 añade su propio peso (no cuantificado), por lo que el consumo total de memoria es reducido.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del paquete (0,7 GB de repositorio), es viable en tarjetas de gama media y baja, aunque el diseño apunta a CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con los ficheros encoder.onnx y decoder_joint.onnx; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: el autor afirma una mejora de aproximadamente 2x en CPU respecto a la versión fp32, sin cifras absolutas de latencia ni de RTF (factor de tiempo real).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamaño | Licencia | Formato |
|---|---|---|---|---|---|
| ClipForge SraVaani ASR (este) | SraVaani TDT, encoder int8 | en, hi, gu | 0,7 GB (repo) | MIT | ONNX |
| ARTPARK-IISc/SraVaani-1.0 | SraVaani TDT | en, hi, gu | no disponible (encoder fp32 1,77 GB) | MIT | no disponible |
| Whisper (OpenAI) | Transformer encoder-decoder | multilingüe amplio | variable por variante | MIT | múltiples (incl. ONNX) |
| IndicWhisper / modelos ASR indios | Transformer | lenguas indias | variable | variable | variable |

La comparación con Whisper es pertinente por su disponibilidad en ONNX y su cobertura multilingüe, aunque Whisper no está especializado en hindi y guyaratí y sus variantes pequeñas difieren en precisión. No se dispone de datos de benchmarks que permitan comparar WER entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre inglés, hindi y guyaratí; no se debe esperar buen rendimiento en otras lenguas.
- No se han publicado métricas de WER ni evaluaciones independientes; la afirmación de "mismos resultados" tras la cuantización proviene del propio autor y se basa en clips de prueba no especificados.
- La cuantización int8 dinámica puede degradar la precisión en audio con ruido, acentos no vistos o dominios alejados del entrenamiento; conviene validar con datos propios antes de producción.
- Riesgo de alucinación y de transcripciones erróneas en segmentos de silencio, música o habla solapada, habitual en modelos transducer.
- Sesgos potenciales derivados del dataset original de ARTPARK-IISc, no documentado en este repositorio; pueden afectar a variedades dialectales o a hablantes no nativos.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar la atribución a los autores originales (SPIRE Lab y ARTPARK, IISc Bangalore) y al exportador ONNX intermedio.
- El decoder_joint no está cuantizado, por lo que el ahorro de memoria y el incremento de velocidad se limitan al encoder.
- No se documentan requisitos de versión de ONNX Runtime ni de opsets personalizados (el tag custom_code sugiere dependencias específicas que deben verificarse antes del despliegue).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/developer-ilanam/clipforge-sravaani-asr
- Modelo original: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Exportación ONNX intermedia: https://huggingface.co/killbanhar/sravaani-onnx
