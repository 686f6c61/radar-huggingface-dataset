# msingiai/dia

## Resumen

Sauti TTS es un modelo de síntesis de voz (text-to-speech) en suajili desarrollado por Msingi-AI. Se trata de un ajuste fino supervisado completo (full SFT) del modelo nari-labs/Dia-1.6B, entrenado sobre 126,11 horas de audio en suajili repartidas en 30.692 clips, seleccionados de un pool de 500 horas construido a partir de siete conjuntos de datos públicos. El modelo resuelve un problema concreto y poco cubierto: la síntesis de voz de calidad en una lengua africana de gran difusión, con soporte explícito para code-switching (inglés insertado en frases en suajili), un fenómeno habitual en el habla real que suele degradar los TTS multilingües genéricos.

Arquitectura y tamaño heredan directamente de Dia-1.6B: un transformer autorregresivo de aproximadamente 1.600 millones de parámetros con decodificador de audio que genera PCM mono a 44,1 kHz. El modelo es de voz única: no clona voces ni requiere audio de referencia, y toma texto plano en suajili para producirlo con una voz aprendida.

Su relevancia actual radica en la escasez de TTS abiertos para lenguas africanas y en la publicación de métricas de error explícitas: CER de 0,011 en suajili plano y 0,050 en code-switching sobre un conjunto curado de 48 frases, junto con un benchmark más duro de 500 frases de noticias no vistas (CER 0,060 en una sola pasada, 0,021 con reintentos). La licencia CC-BY-4.0 facilita su adopción comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con decodificador de audio (base nari-labs/Dia-1.6B) |
| Parámetros totales | 1.600 millones (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana del decodificador limitada a clips de hasta 17,5 s) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Suajili (sw); code-switching suajili-inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repositorio de 6,4 GB; librería `dia`) |
| Pipeline | text-to-speech |
| Frecuencia de salida | 44,1 kHz mono, PCM16 |
| Voz | única, sin clonación ni audio de referencia obligatorio |
| Descargas / likes | 68 / 3 |

## Arquitectura y entrenamiento

El modelo parte de Dia-1.6B, un transformer autorregresivo que modela directamente tokens de audio y produce waveform PCM a 44,1 kHz. Sobre esa base se aplicó un ajuste fino supervisado completo con 126,11 horas de habla en suajili (30.692 clips). El subconjunto de entrenamiento se extrajo de un pool de 500 horas compuesto por siete conjuntos de datos: google/WaxalNLP, google/fleurs, DigitalUmuganda/Afrivoice_Swahili, badrex/swahili-speech-400hr, michsethowusu/swahili-words-speech-text-parallel y stem-content-ai-project/swahili-speech, con cinco dominios de AfriVoice auditados por separado. Se excluyeron los clips de más de 17,5 segundos para respetar la ventana del decodificador de Dia.

Una innovación operativa destacable es el mapeo del marcador de idioma `[sw]` al byte 8, exactamente como durante el entrenamiento; el runtime mantenido (Msingi-AI/dia-infer) aplica esta normalización de forma automática, de modo que el usuario solo pasa texto plano en suajili. El modelo no emplea los marcadores de diálogo `[S1]`/`[S2]` de Dia, ya que no se usaron en el ajuste. La decodificación admite configuración de muestreo (temperatura, cfg_scale, top_p, cfg_filter_top_k) y una condición de referencia de voz que mejora la consistencia de la voz pero no constituye clonación zero-shot fiable.

## Capacidades

- Síntesis de voz en suajili a partir de texto plano, con normalización automática y marcador de idioma gestionado por el runtime.
- Code-switching suajili-inglés: pronuncia correctamente fragmentos en inglés embebidos en frases en suajili, con CER de 0,050 en ese escenario.
- Salida de audio PCM16 mono a 44,1 kHz, con streaming por WebSocket y API Python (`stream_pcm16`, `stream`).
- Voz única aprendida; no requiere audio de referencia ni clonación.
- Generación con semilla fija para reproducibilidad del muestreo (no fija la voz por sí sola).
- Condición de referencia de voz opcional para mayor consistencia entre peticiones, con ajuste de tempo que preserva el tono (`conditioned_tempo=0.9`).
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de noticias y boletines en suajili: el modelo está evaluado sobre texto de noticias no visto y mantiene un CER de 0,060 en una sola pasada, adecuado para generar audio de artículos y actualizaciones informativas.
- Asistentes de voz para atención al cliente: al ser TTS de voz única y baja latencia en GPU A10, puede integrarse en flujos de respuesta hablada para usuarios suajiparlantes en banca, telecomunicaciones o administración pública.
- Accesibilidad y lectura de pantalla: convierte contenido textual (webs, documentos, aplicaciones) en audio en suajili para personas con discapacidad visual o baja alfabetización.
- Locución de contenido educativo: narración de materiales didácticos y cursos en suajili, con soporte para términos técnicos en inglés gracias al code-switching.
- Anuncios y avisos automatizados: generación de mensajes de megafonía, transporte o servicios públicos con voz consistente y sin intervención humana.
- Doblaje y producción de audio para medios: creación de pistas de voz para vídeos, pódcast y publicaciones, con streaming en tiempo real vía WebSocket para integración en pipelines de edición.
- Pruebas de concepto y prototipado de interfaces de voz: el despliegue en Modal o local con `dia-infer` permite validar experiencias conversacionales en suajili sin infraestructura GPU propia.

## Benchmarks y rendimiento

| Conjunto / escenario | CER | WER |
|---|---:|---:|
| Suajili plano (48 frases curadas, con reintentos) | 0,011 | 0,054 |
| Code-switching (48 frases curadas) | 0,050 | 0,286 |
| Noticias no vistas, 500 frases, una sola pasada | 0,060 | no disponible |
| Noticias no vistas, 500 frases, con reintentos | 0,021 | no disponible |
| Test CER declarado en model-index | 1,1 (escala del autor, no verificada) | no disponible |

Nota: las cifras de suajili plano proceden de un juez ASR ajustado a suajili y las de code-switching de un juez ASR multilingüe. El valor 1,1 del model-index figura como no verificado y su escala no coincide con las tasas de error de la model card; conviene usar las tablas de la model card como referencia. No se han publicado comparaciones con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 6,4 GB, por lo que en fp16 se requiere del orden de 3-4 GB de pesos más overhead de decodificación, y en fp32 aproximadamente el doble.
- GPU recomendadas: A10G suficiente para uso en tiempo real con streaming; se recomienda una GPU CUDA de clase A10 para generación local con rendimiento en tiempo real.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras consumer; el autor solo valida A10/A10G.
- Despliegue: runtime Msingi-AI/dia-infer (Python 3.11, `uv`), con opción Modal (serverless, volumen persistente de pesos) o generación local; endpoint HTTP `/generate` y WebSocket `/tts` para streaming.
- Latencia y throughput: no se publican cifras concretas; el autor indica tiempo real en A10G y recomienda mantener el contenedor caliente para reutilizar el modelo compilado.
- La primera puesta en marcha descarga el checkpoint y compila Dia, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| msingiai/dia (Sauti TTS) | 1.600 M | clips de hasta 17,5 s | suajili, code-switching con inglés | CC-BY-4.0 | Hugging Face, runtime dia-infer |
| nari-labs/Dia-1.6B (base) | 1.600 M | clips cortos, diálogo multi-hablante | inglés principalmente | no disponible en la información | Hugging Face |
| TTS multilingües genéricos | variable | variable | decenas de idiomas, cobertura débil en suajili | variable | variable |

No se dispone de datos de benchmarks comparativos con otros TTS en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Voz única: no clona voces ni permite seleccionar hablantes arbitrarios; la condición de referencia es una mitigación limitada, no clonación zero-shot.
- Las métricas de la tabla principal (CER 0,011) provienen de 48 frases curadas con reintentos ASR de hasta 4 intentos; en texto no visto el CER sube a 0,060 en una sola pasada, por lo que se recomienda usar el bucle de reintentos en producción.
- El WER en code-switching es alto (0,286) pese al buen CER; la inteligibilidad de palabras concretas puede resentirse.
- Riesgo de alucinación acústica: como todo TTS autorregresivo, puede producir pronunciaciones inestables o artefactos, especialmente en salidas cortas con condición de referencia.
- Limitación de longitud: clips de más de 17,5 segundos quedaron excluidos del entrenamiento, lo que acota la duración fiable de las locuciones.
- Cobertura lingüística restringida al suajili y al code-switching con inglés; no se documentan otros idiomas.
- Licencia CC-BY-4.0: permite uso comercial con atribución; debe conservarse la atribución a Msingi-AI y a nari-labs/Dia-1.6B.
- No se documentan sesgos demográficos ni de género; al ser voz única, la diversidad de hablantes es nula por diseño.
- Requiere el runtime específico `dia-infer` y el mapeo `[sw]` al byte 8; usar otro código de inferencia puede degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msingiai/dia
- Modelo base: https://huggingface.co/nari-labs/Dia-1.6B
- Runtime de inferencia: https://github.com/Msingi-AI/dia-infer
- Conjuntos de datos: https://huggingface.co/datasets/google/WaxalNLP, https://huggingface.co/datasets/google/fleurs, https://huggingface.co/datasets/DigitalUmuganda/Afrivoice_Swahili, https://huggingface.co/datasets/badrex/swahili-speech-400hr, https://huggingface.co/datasets/michsethowusu/swahili-words-speech-text-parallel, https://huggingface.co/datasets/stem-content-ai-project/swahili-speech
