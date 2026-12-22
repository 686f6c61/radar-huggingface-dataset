# honeybadger85/stt_be_fastconformer_hybrid_large_pc-gguf

## Resumen

Conversión a GGUF del modelo de reconocimiento automático del habla (ASR) `stt_be_fastconformer_hybrid_large_pc` de NVIDIA, especializado en bielorruso. El autor de la conversión es honeybadger85, que lo publica para su uso con `transcribe.cpp` y la aplicación Hex. Se trata de un modelo FastConformer híbrido (CTC + RNN-T) del que se ha conservado únicamente la cabeza RNN-T, con los pesos cuantizados a 8 bits (Q8_0).

El modelo resuelve la transcripción de audio en bielorruso, un idioma con pocos recursos ASR comparado con inglés o español, y lo hace en un formato (GGUF) pensado para inferencia local eficiente en CPU o GPU de consumo. El repositorio ocupa aproximadamente 0,1 GB, lo que facilita el despliegue en entornos con recursos limitados.

Es relevante ahora porque demuestra la tendencia de portar modelos ASR de NVIDIA (familia NeMo/FastConformer) a formatos cuantizados y ligeros, ampliando el acceso a transcripción de calidad en idiomas minoritarios sin depender de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido (CTC + RNN-T); esta conversión conserva solo la cabeza RNN-T |
| Parametros totales | 114.110.465 (metadatos del Hub, modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada en la información) |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | Bielorruso (be) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un FastConformer híbrido de NVIDIA, una arquitectura de conformer optimizada para ASR que combina atención y convoluciones, con dos cabezas de decodificación (CTC y RNN-T). La conversión de honeybadger85 descarta la cabeza CTC y conserva solo el decodificador RNN-T, cuantizando los pesos a 8 bits en formato GGUF para ejecutarse con `transcribe.cpp` y Hex.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO. El modelo base de NVIDIA se distribuye bajo licencia CC BY 4.0, y la conversión mantiene esa misma licencia.

## Capacidades

- Reconocimiento automático del habla (ASR) en bielorruso.
- Transcripción de audio a texto mediante decodificación RNN-T.
- Ejecución local en formato GGUF cuantizado a 8 bits.
- Compatibilidad con `transcribe.cpp` y la aplicación Hex.
- No se documentan capacidades de traducción, diálogo, tool calling ni agentes en la información disponible.
- No se documenta soporte multilingüe: el modelo está orientado exclusivamente al bielorruso.

## Casos de uso

- Transcripción de reuniones y notas de voz en bielorruso: el modelo convierte audio en texto de forma local, adecuado para entornos donde no se quiere enviar datos a la nube.
- Subtitulado de vídeo y podcast en bielorruso: integrable en pipelines de postproducción para generar subtítulos automáticos con un WER reportado del 11,34 % en FLEURS.
- Archivado y digitalización de grabaciones históricas en bielorruso: al ocupar 0,1 GB, puede desplegarse en máquinas modestas para procesar lotes de audio.
- Aplicaciones de accesibilidad para hablantes de bielorruso: transcripción en tiempo casi real en dispositivos de consumo gracias a la cuantización Q8_0.
- Integración en herramientas de escritorio como Hex: el modelo se importa con un comando y se usa directamente para dictado o transcripción.
- Investigación lingüística y corpus en bielorruso: útil para generar transcripciones de referencia en estudios de ASR de bajos recursos.
- Sistemas de atención al ciudadano en bielorruso: transcripción de llamadas o mensajes de voz para su posterior análisis o búsqueda.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| FLEURS bielorruso (primeras 200 frases de test), WER | 11,34 % |
| FLEURS bielorruso (primeras 200 frases de test), CER | 4,35 % |

Los resultados provienen del proyecto `belarusian-asr` de Yauhen Bichel, según indica la model card. No se han publicado en la información disponible resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 0,1 GB en Q8_0, por lo que la huella de memoria es muy reducida (del orden de cientos de MB incluyendo buffers de decodificación).
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU de consumo reciente (por ejemplo, RTX 3060 o superior) es más que suficiente, y también funciona en CPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del archivo.
- Opciones de despliegue: `transcribe.cpp` y Hex (según la model card). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| honeybadger85/stt_be_fastconformer_hybrid_large_pc-gguf | 114.110.465 (base) | no disponible | WER 11,34 % / CER 4,35 % en FLEURS be (200 frases) | CC BY 4.0 | GGUF, Hugging Face |
| nvidia/stt_be_fastconformer_hybrid_large_pc | 114.110.465 | no disponible | no disponible en la información | CC BY 4.0 | Modelo base original de NVIDIA |
| Otras alternativas ASR en bielorruso | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con otros modelos ASR en bielorruso.

## Limitaciones y advertencias

- Solo soporta bielorruso; no está entrenado ni validado para otros idiomas.
- El WER del 11,34 % se ha medido sobre las primeras 200 frases de FLEURS, una muestra limitada; el rendimiento en dominios distintos (audio con ruido, acentos, habla espontánea) no está documentado.
- Al conservar solo la cabeza RNN-T, se pierde la decodificación CTC del modelo original; no se documenta el impacto de esta decisión en la precisión.
- Riesgo de alucinación en audio de baja calidad o silencios: no se documentan mecanismos de mitigación.
- La cuantización Q8_0 puede introducir una ligera degradación respecto al modelo original en precisión de pesos; no se reporta comparativa directa.
- Licencia CC BY 4.0: permite uso comercial con atribución a NVIDIA y al autor de la conversión; es necesario cumplir las condiciones de atribución.
- El modelo tiene muy pocas descargas (6) y 0 likes en el momento de la consulta, lo que indica una validación comunitaria escasa.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/honeybadger85/stt_be_fastconformer_hybrid_large_pc-gguf
- Modelo base: https://huggingface.co/nvidia/stt_be_fastconformer_hybrid_large_pc
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Hex: https://github.com/anomalyco/hex
- Benchmark belarusian-asr: https://github.com/YauhenBichel/belarusian-asr
- Conversor: https://github.com/murlakatam/transcribe.cpp/tree/be-fastconformer
