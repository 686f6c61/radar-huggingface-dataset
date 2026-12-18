# debdut/koyal-kn-120m-fp16

## Resumen

koyal-kn-120m-fp16 es un modelo de reconocimiento automático del habla (ASR) para kannada, distribuido en precisión fp16 por el usuario debdut y derivado de `adalat-ai/koyal-kn-120m-1.0`. Emplea una arquitectura híbrida Conformer con cabezales de decodificación TDT (Token-and-Duration Transducer) y CTC, con 17 capas, dimensión de modelo de 512 y 80 canales mel como entrada de audio. El repositorio ocupa 0,2 GB y contiene 119.809.670 parámetros.

El modelo resuelve la transcripción de audio offline en kannada (escritura kannada) a 16 kHz mono, preservando puntuación y numerales. Su relevancia actual radica en que cubre un idioma de bajos recursos con un tamaño compacto (120M de parámetros) y un rendimiento declarado de 126,4x RTFx, lo que permite ejecución en CPU o GPU de gama baja. La model card reporta un WER global del 15,57 % y un CER del 3,82 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.809.670 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | fp16 (variante publicada); no se detallan otras cuantizaciones |
| Idiomas soportados | Kannada (escritura kannada) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un híbrido Conformer con decodificación TDT-CTC. La entrada son características mel de 80 canales con un factor de submuestreo (striding) de x4, y la red tiene 17 capas con dimensión de modelo 512. El cabezal TDT predice simultáneamente tokens y duraciones en el rango 0-4, mientras que el cabezal CTC actúa como complemento de decodificación. El modelo es offline y opera sobre audio mono a 16 kHz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card indica únicamente que el modelo fue convertido y cuantizado desde `adalat-ai/koyal-kn-120m-1.0`, y que preserva la decodificación TDT greedy y la ortografía rica (puntuación y numerales).

## Capacidades

- Reconocimiento automático del habla offline en kannada, con salida en escritura kannada.
- Decodificación TDT greedy, con predicción de duraciones entre 0 y 4.
- Preservación de puntuación y numerales en la transcripción.
- Procesamiento de audio mono a 16 kHz.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en kannada: el modelo procesa audio offline a 16 kHz y genera texto con puntuación, adecuado para archivar actas o subtítulos en contextos de baja conectividad.
- Subtitulado de vídeo y audio para medios en kannada: con un RTFx de 126,4x, permite transcribir horas de material en tiempos reducidos sobre hardware modesto.
- Atención al cliente en kannada: integrado en un pipeline de ASR para transcribir llamadas o mensajes de voz antes de pasarlos a un sistema de análisis o respuesta.
- Documentación clínica o legal dictada: la preservación de numerales y puntuación facilita la generación de registros con cifras y separadores correctos.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en tiempo casi real en dispositivos de gama baja gracias a su tamaño de 120M de parámetros.
- Investigación en ASR de bajos recursos: punto de partida para fine-tuning o evaluación comparativa en kannada, con un modelo compacto y de carga rápida (0,10 s).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 15,57 % |
| CER global | 3,82 % |
| RTFx | 126,4x |
| Tamano en disco | 240,0 MB |
| Tiempo de carga | 0,10 s |
| Memoria pico | 703,0 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Memoria pico declarada: 703,0 MB, por lo que cabe en cualquier GPU consumer con al menos 1 GB de VRAM libre.
- Tamaño en disco: 240,0 MB en fp16.
- Tiempo de carga: 0,10 s.
- Throughput: RTFx de 126,4x, lo que indica procesamiento muy superior al tiempo real.
- Despliegue: la model card muestra el uso mediante el binario `KoyalBench` (`swift/IndicFlexBench/.build/release/KoyalBench`) y descarga con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) o incluso CPU es suficiente.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, por categoría (ASR compacto para un idioma de bajos recursos), alternativas habituales serían modelos tipo Whisper small/medium o IndicWav2Vec, pero no se han aportado datos de rendimiento para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-kn-120m-fp16 | 119,8M | no disponible | WER 15,57 %, CER 3,82 %, RTFx 126,4x | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado únicamente en kannada, no cubre otros idiomas ni variantes dialectales no representadas en el dataset original.
- Riesgo de alucinación: propio de modelos ASR; en audio ruidoso o con acentos atípicos puede generar transcripciones erróneas, reflejado en el WER del 15,57 %.
- Limitaciones de idioma: solo kannada (escritura kannada); no soporta code-switching ni otros idiomas.
- Limitaciones de audio: solo audio offline, mono y a 16 kHz; no se documenta soporte para streaming ni para otras frecuencias de muestreo.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial sin consultar el repositorio original `adalat-ai/koyal-kn-120m-1.0`.
- Caveat de producción: el modelo es una conversión fp16 de un modelo base; conviene verificar que la cuantización no degrade el WER/CER reportados en el modelo original.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-kn-120m-fp16
- Modelo original: https://huggingface.co/adalat-ai/koyal-kn-120m-1.0
