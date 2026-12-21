# Gurbani-AI-sevadaar/sttm-asr-conformer-v5

## Resumen

sttm-asr-conformer-v5 es un modelo de reconocimiento automático del habla (ASR) en punyabí escrito en gurmukhi, desarrollado por Gurbani-AI-sevadaar y especializado en grabaciones de kirtan, sehaj path y nitnem (recitaciones y cantos sij). Se trata de un fine-tune de sttm-asr-conformer-v4 al que se han añadido aproximadamente 940 horas de kirtan depurado, con una arquitectura Conformer de 120 millones de parámetros que incluye cabecera CTC y cabecera RNNT.

El modelo resuelve un problema concreto: transcribir audio religioso en punyabí, un dominio con vocabulario, pronunciación y acústica muy específicos que los modelos ASR generalistas cubren mal. Su relevancia actual radica en que sustituye a las versiones v3 y v4 de la misma familia y se presenta como la opción recomendada frente al modelo Whisper de la misma organización, con exportaciones ONNX que permiten ejecutarlo en CPU de teléfono o portátil.

La entrada es audio mono a 16 kHz en clips de hasta 30 segundos y la salida es texto en gurmukhi sin puntuación. No es un modelo de streaming: para audio en directo debe decodificarse mediante ventana deslizante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabecera CTC y cabecera RNNT, basado en IndicConformer |
| Parametros totales | 120 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clips de hasta 30 s de audio a 16 kHz) |
| Tipos de cuantizacion | FP32 e INT8 (pesos de 8 bits solo en capas MatMul); no hay FP16 |
| Idiomas soportados | punyabí (pa), escritura gurmukhi |
| Licencia | Apache 2.0 |
| Formato de pesos | NeMo (.nemo), ONNX (CTC y RNNT), tokens.txt (256 tokens punyabí + blank) |

## Arquitectura y entrenamiento

El modelo es un Conformer de 120 M de parámetros con dos cabeceras de decodificación: CTC y RNNT. Se entrenó como fine-tune de sttm-asr-conformer-v4 añadiendo unas 940 horas de kirtan depurado. Los conjuntos de datos declarados incluyen gurbani-kirtan-v4-sgpc, gurbani-kirtan-v4-mixed, gurbani-kirtan-v3, gurbani-kirtan-v2, gurbani-sehaj-path-v3-pangati, gurbani-sehajpath-v2 y gurbani-nitnem-bani-v4. No se detalla en la información disponible el número total de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación práctica del modelo es la doble exportación: la cabecera CTC se exporta a ONNX en FP32 (460 MB) e INT8 (177 MB), con un vocabulario de 256 tokens punyabí más blank idéntico al de v3 y v4, lo que permite sustituir directamente las exportaciones anteriores. La cabecera RNNT también se exporta a ONNX (encoder de 460 MB más decoder/joint de 17 MB), aunque según la model card no se ha evaluado a través de ONNX. No existe archivo FP16 porque la conversión generaba un archivo que onnxruntime no podía cargar.

## Capacidades

- Transcripción de voz a texto en punyabí (gurmukhi) sin puntuación.
- Reconocimiento especializado en kirtan, sehaj path y nitnem.
- Decodificación CTC y RNNT (la RNNT ofrece mejor precisión en kirtan y sehaj path).
- Ejecución en CPU mediante ONNX Runtime, con variante INT8 para dispositivos pequeños.
- Entrada de audio mono a 16 kHz, clips de hasta 30 segundos.
- No es un modelo de streaming; el audio en directo requiere decodificación por ventana deslizante.
- No dispone de soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de grabaciones de kirtan: el modelo convierte grabaciones de cantos sij en texto gurmukhi para indexación o búsqueda, con una WER del 34,0 % en RNNT sobre el conjunto de test de kirtan, el mejor resultado de la familia.
- Digitalización de sehaj path: transcripción de lecturas completas del Guru Granth Sahib para generar versiones textuales consultables, con una WER del 20,2 % en RNNT y CER del 7,3 %.
- Aplicaciones móviles de nitnem: la exportación ONNX INT8 de 177 MB permite ejecutar la transcripción en CPU de teléfono, con una WER del 0,7 % en CTC sobre el conjunto de nitnem.
- Emparejamiento de audio con shabad y línea: combinado con el starter shabad matcher de la organización, el texto transcrito se mapea a la línea correspondiente del shabad, útil para aplicaciones de seguimiento de recitación.
- Subtitulado de retransmisiones religiosas: transcripción de emisiones de kirtan en directo mediante ventana deslizante, aunque con la latencia inherente a un modelo no streaming.
- Investigación lingüística y archivística: generación de corpus anotados de punyabí religioso para estudios de pronunciación o para entrenar modelos posteriores.
- Integración en pipelines de accesibilidad: conversión de audio devocional en texto para personas con discapacidad auditiva en contextos comunitarios.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de gurbani-asr-v4-eval (grabaciones no vistas por ninguno de los tres modelos), clips completos, decodificación greedy y sin modelo de lenguaje. WER / CER en porcentaje.

| Conjunto de test | Cabecera | v3 | v4 | v5 |
|---|---|---|---|---|
| Kirtan (255 clips) | CTC | 62,0 / 27,0 | 51,8 / 22,5 | 44,5 / 19,6 |
| Kirtan | RNNT | 57,2 / 32,6 | 43,7 / 27,6 | 34,0 / 20,8 |
| Sehaj path (453 clips) | CTC | 33,1 / 11,8 | 27,1 / 8,9 | 23,5 / 7,8 |
| Sehaj path | RNNT | 28,1 / 12,6 | 22,7 / 8,0 | 20,2 / 7,3 |
| Nitnem (1.975 clips) | CTC | 69,1 / 35,6 | 5,6 / 1,8 | 0,7 / 0,4 |
| Nitnem | RNNT | 60,3 / 44,7 | 1,6 / 0,8 | 0,4 / 0,3 |

Además, la model card indica que la exportación ONNX CTC obtiene una WER del 45,7 % en kirtan en INT8 y del 44,3 % en FP32, frente al 44,5 % del modelo completo con CTC greedy. La comparación con sttm-asr-whisper-small-v3 (242 M de parámetros) sobre el mismo conjunto de test aparece iniciada en la model card, pero los valores no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo completo tiene 120 M de parámetros; el archivo ONNX FP32 ocupa 460 MB y el INT8 177 MB, por lo que la memoria necesaria es del orden de esos tamaños más los buffers de inferencia.
- GPU recomendadas: no se especifican; al ser un modelo pequeño y con exportación ONNX, está pensado para CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU de teléfono o portátil con la variante INT8.
- Opciones de despliegue: NVIDIA NeMo para el archivo .nemo; ONNX Runtime para los archivos ONNX; el proyecto gurbani-shabad-matcher como punto de partida para emparejamiento con shabad.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que la variante INT8 es aproximadamente un 50 % más rápida en CPU que la FP32, con unas 1,5 puntos de WER peor en kirtan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / uso | Kirtan WER (RNNT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sttm-asr-conformer-v5 | 120 M | clips de 30 s, no streaming | 34,0 % | Apache 2.0 | Hugging Face, ONNX y NeMo |
| sttm-asr-conformer-v4 | no disponible | clips de 30 s, no streaming | 43,7 % | no disponible | Hugging Face |
| sttm-asr-conformer-v3 | no disponible | clips de 30 s, no streaming | 57,2 % | no disponible | Hugging Face |
| sttm-asr-whisper-small-v3 | 242 M | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de streaming: el audio en directo debe decodificarse con ventana deslizante, lo que añade latencia.
- La entrada está limitada a clips de hasta 30 segundos y audio mono a 16 kHz.
- La salida es texto en gurmukhi sin puntuación.
- El rendimiento en kirtan es notablemente peor que en nitnem (WER del 34,0 % frente al 0,4 % en RNNT), por lo que el uso en producción con kirtan requiere revisión humana o un matcher posterior.
- Solo soporta punyabí en gurmukhi; no hay capacidades multilingües.
- La variante INT8 pierde unas 1,5 puntos de WER en kirtan respecto a FP32.
- No hay archivo FP16 disponible.
- La cabecera RNNT exportada a ONNX no ha sido evaluada a través de ONNX según la model card.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados en el model-index.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación más allá de los propios de un modelo ASR.
- La licencia Apache 2.0 permite uso comercial, aunque no se detallan restricciones adicionales sobre los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v5
- Modelo base v4: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v4
- Modelo v3: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v3
- Modelo Whisper de la misma organización: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-whisper-small-v3
- Conjunto de evaluación: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-asr-v4-eval
- Starter shabad matcher: https://github.com/Gurbani-ASR/gurbani-shabad-matcher
- Exportación ONNX INT8: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v5/resolve/main/onnx-pa-only/int8/indicconformer-pa-ctc.onnx
- Exportación ONNX FP32: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v5/resolve/main/onnx-pa-only/fp32/indicconformer-pa-ctc.onnx
- Vocabulario de tokens: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v5/resolve/main/onnx-pa-only/tokens.txt
