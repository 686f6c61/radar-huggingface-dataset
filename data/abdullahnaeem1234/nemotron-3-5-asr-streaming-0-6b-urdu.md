# abdullahnaeem1234/nemotron-3.5-asr-streaming-0.6b-urdu

## Resumen

`abdullahnaeem1234/nemotron-3.5-asr-streaming-0.6b-urdu` es un modelo de reconocimiento automático del habla (ASR) en urdu, obtenido mediante ajuste fino de `nvidia/nemotron-3.5-asr-streaming-0.6b`. Lo publica el usuario `abdullahnaeem1234` y está orientado a transcripción en tiempo real con baja latencia, usando una arquitectura FastConformer con decodificación RNNT y streaming cache-aware.

El modelo resuelve la transcripción de voz en urdu, un idioma de bajos recursos, con un tamaño de 0,6 mil millones de parámetros que permite despliegue en hardware modesto. Su relevancia radica en que combina streaming de baja latencia con un ajuste específico para urdu, lo que lo hace apto para agentes de voz y aplicaciones de transcripción en directo.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion RNNT y streaming cache-aware |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | OpenMDW-1.1 (acceso restringido, gated) |
| Formato de pesos | no disponible (repositorio NeMo, 5,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer, un codificador convolucional-aumentado de tipo Transformer optimizado para reconocimiento de voz, combinado con un decodificador RNNT (Recurrent Neural Network Transducer). El modo streaming cache-aware permite procesar audio de forma incremental con latencia reducida, manteniendo cachés de estado entre fragmentos.

Se trata de un ajuste fino del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` sobre datos de urdu. No se dispone de información sobre el número de tokens de audio, la composición del dataset de ajuste ni sobre el uso de técnicas de regularización o aumento de datos. Tampoco se documenta si hubo etapas adicionales de entrenamiento o destilación.

## Capacidades

- Reconocimiento automático del habla en urdu con salida de texto.
- Streaming en tiempo real con baja latencia mediante caché de estado (cache-aware streaming).
- Decodificación RNNT, adecuada para transcripción continua sin segmentación previa.
- Orientado a agentes de voz y aplicaciones de transcripción en directo.
- No se documentan capacidades de traducción, diarización, puntuación, timestamps ni detección de idioma.
- No se documenta soporte de tool calling ni de razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripción en directo de llamadas de atención al cliente en urdu: el modo streaming cache-aware permite emitir texto parcial mientras el usuario habla, con latencia baja y sin esperar a que termine la locución.
- Subtitulado de vídeo y audio en urdu: el modelo puede procesar flujos de audio continuos y generar transcripciones incrementales para plataformas de vídeo o retransmisiones.
- Agentes de voz en urdu: integrado en un pipeline de voz a texto, alimenta a un LLM que responde al usuario; el tamaño de 0,6B reduce el coste de inferencia en servidores modestos.
- Dictado y notas de voz: aplicaciones móviles o de escritorio que convierten grabaciones de voz en urdu en texto editable.
- Análisis de archivos de audio de centros de contacto: transcripción por lotes de grabaciones para búsqueda, cumplimiento normativo o análisis de calidad.
- Accesibilidad: generación de subtítulos automáticos para contenidos en urdu dirigidos a personas con discapacidad auditiva.
- Investigación en ASR de bajos recursos: punto de partida para experimentos de ajuste fino o evaluación en urdu con un modelo base abierto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| Common Voice Urdu (197 hablantes held-out) | WER (normalizado) | 17,59 |
| Common Voice Urdu (197 hablantes held-out) | CER (normalizado) | 6,63 |
| UrduSpeech (60 hablantes held-out) | WER (normalizado) | 28,49 |
| UrduSpeech (60 hablantes held-out) | CER (normalizado) | 16,86 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6B parámetros en precisión completa (FP32) serían unos 2,4 GB de pesos, y en FP16/BF16 alrededor de 1,2 GB, a lo que hay que sumar el estado de caché del streaming.
- GPU recomendadas: no disponible; por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: NeMo (librería declarada en el repositorio). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR NeMo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-3.5-asr-streaming-0.6b-urdu | 0,6B | no disponible | WER 17,59 (Common Voice Urdu) | OpenMDW-1.1 | Gated en Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b (base) | 0,6B | no disponible | no disponible | no disponible | no disponible |
| Otros modelos ASR en urdu | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial; no se detallan restricciones específicas en la información disponible.
- Los resultados de benchmarks están declarados por el autor y no están verificados (`verified: false`).
- El modelo está ajustado exclusivamente para urdu; no se documenta soporte multilingüe.
- El WER en UrduSpeech (28,49) es notablemente superior al de Common Voice Urdu (17,59), lo que sugiere variabilidad según el dominio y los hablantes.
- No se documentan sesgos conocidos, pero al tratarse de un ajuste sobre datos de urdu de bajos recursos, es probable que el rendimiento varíe con acentos, dialectos y calidad de audio.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto incorrecto en segmentos con ruido o silencio; no se documenta mecanismo de mitigación.
- No se documentan requisitos de hardware oficiales ni latencias medidas; las estimaciones de VRAM son aproximadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/abdullahnaeem1234/nemotron-3.5-asr-streaming-0.6b-urdu
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
