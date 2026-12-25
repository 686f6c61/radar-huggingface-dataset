# etite/kinyarwanda-whisper-large-v3-turbo

## Resumen

Kinyarwanda Whisper large-v3-turbo es un modelo de reconocimiento automático del habla (ASR) especializado exclusivamente en kinyarwanda, desarrollado por ETITE Ltd. y ofrecido a través de la plataforma Yacu AI. Se trata de un ajuste fino (fine-tuning) del modelo `openai/whisper-large-v3-turbo` de OpenAI, entrenado sobre el corpus `DigitalUmuganda/Afrivoice_Kinyarwanda`, con el objetivo de resolver la transcripción de voz en kinyarwanda, un idioma con escasa cobertura en los sistemas ASR generalistas.

El modelo transcribe audio en kinyarwanda generando texto con mayúsculas y puntuación, con un WER del 4,22 % en el conjunto de prueba de educación y del 19,78 % en Common Voice 28.0. Es un modelo de distribución restringida: los archivos de pesos no están alojados públicamente en Hugging Face y solo se facilitan mediante un acuerdo comercial firmado con ETITE Ltd., ya sea a través de la API alojada de Yacu AI o mediante la entrega directa de los ficheros bajo la ETITE Model Licence Agreement.

Su relevancia actual reside en que cubre una lengua africana de bajos recursos con un rendimiento medido y reproducible, pero con restricciones comerciales estrictas y una arquitectura heredada de Whisper que impone limitaciones importantes (sin marcas de tiempo por palabra, dependencia del token de idioma `sw`, y comportamiento deficiente ante silencios si no se activa la detección de voz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) large-v3-turbo, ajustado por fine-tuning |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Fragmentos de audio de hasta 30 s (el audio más largo se corta en silencios en piezas de como máximo 30 s) |
| Tipos de cuantizacion | float32 (safetensors), CTranslate2 float16, CTranslate2 int8 |
| Idiomas soportados | Kinyarwanda (rw) únicamente; ha perdido inglés y francés |
| Licencia | etite-model-licence-agreement (licencia comercial propia de ETITE Ltd.) |
| Formato de pesos | safetensors (float32, Transformers), CTranslate2 float16 e int8 (faster-whisper) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo` (licencia MIT, con aviso en NOTICE), un transformer encoder-decoder diseñado para reconocimiento de voz. El ajuste fino se realizó sobre el conjunto de datos `DigitalUmuganda/Afrivoice_Kinyarwanda`, que incluye dominios como agricultura, educación, finanzas, gobierno y salud. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

Un detalle técnico destacable es que Whisper no dispone de un token específico para kinyarwanda, por lo que el modelo se entrenó con el token de idioma `sw` (suajili) y debe ejecutarse obligatoriamente con ese token. El modelo genera texto con mayúsculas y puntuación, con un rendimiento medido en F1 de 79-90 para puntos en habla espontánea y de 61-70 para comas. No proporciona marcas de tiempo por palabra, solo el inicio y el fin de cada fragmento. Los resultados medidos dependen de cuatro ajustes recomendados: token de idioma `sw`, ausencia de timestamps con fragmentos de hasta 30 s, decodificación greedy con temperature fallback (compression ratio 2.4, log-probability −1.0) y detección de voz activada (`vad_filter=True`).

## Capacidades

- Reconocimiento automático del habla en kinyarwanda con salida de texto con mayúsculas y puntuación.
- Transcripción de audio de cualquier duración mediante fragmentación en piezas de hasta 30 s cortadas en silencios.
- Detección de voz integrada (faster-whisper `vad_filter=True`) que evita la generación de texto inventado en silencios y ruido.
- Soporte de decodificación greedy con temperature fallback para mayor robustez.
- No soporta marcas de tiempo por palabra (solo inicio y fin de fragmento).
- No soporta otros idiomas: ha perdido inglés y francés durante el ajuste.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de llamadas de atención al cliente en kinyarwanda: el modelo puede convertir grabaciones de conversaciones en texto puntuado, útil para sistemas de registro y análisis de calidad, siempre que se active la detección de voz para evitar texto inventado en pausas.
- Subtitulado y accesibilidad de contenido audiovisual en kinyarwanda: fragmentando el audio en piezas de hasta 30 s y transcribiendo cada una, se pueden generar subtítulos en texto con mayúsculas y puntuación.
- Documentación clínica en salud: con un WER del 5,25 % en el conjunto de prueba de salud, el modelo es adecuado para transcribir consultas o informes dictados, aunque requiere revisión humana por ser texto generado automáticamente.
- Digitalización de contenidos educativos: el WER del 4,22 % en el conjunto de educación lo hace apto para transcribir clases, lecciones y materiales formativos en kinyarwanda.
- Procesamiento de audio del sector público y gubernamental: con un WER del 12,83 % en el conjunto de gobierno, puede emplearse para transcribir actas, comunicados o sesiones, con verificación posterior.
- Análisis de audio financiero: el WER del 14,16 % en el conjunto financiero permite transcribir grabaciones de servicios financieros, aunque la precisión es menor y se recomienda supervisión humana.
- Integración en pipelines de transcripción por lotes: mediante la API alojada de Yacu AI o los ficheros CTranslate2 en faster-whisper, se puede desplegar en servidores GPU o CPU según el formato elegido (float16 para GPU, int8 para CPU).

## Benchmarks y rendimiento

Los resultados se midieron con la configuración recomendada (CTranslate2 float16 en GPU, greedy con fallback, `vad_filter=True`, fragmentos largos cortados en silencios). Los conjuntos de prueba se reservaron antes del entrenamiento y ningún hablante ni frase de prueba está en los datos de entrenamiento. El rango es un intervalo de confianza del 95 % por remuestreo de hablantes; los conjuntos de Afrivoice tienen solo 12-18 hablantes cada uno, por lo que sus rangos son amplios.

| Conjunto de prueba | WER, % [rango 95%] |
|---|---|
| Common Voice 28.0 test (frases leídas) | 19,78 [18,24, 21,45] |
| Afrivoice agriculture test | 6,47 [4,31, 10,04] |
| Afrivoice education test | 4,22 [3,24, 5,66] |
| Afrivoice financial test | 14,16 [9,74, 18,59] |
| Afrivoice government test | 12,83 [7,63, 18,55] |
| Afrivoice health test | 5,25 [3,80, 6,62] |

Parte de las puntuaciones de finanzas y gobierno proviene de referencias asociadas a grabaciones incorrectas. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el formato CTranslate2 float16 está recomendado para GPU y el int8 para CPU o GPU con menos memoria.
- GPU recomendadas: no se especifican modelos concretos; el modelo se evaluó en GPU con CTranslate2 float16.
- Compatibilidad con GPU de consumo: no disponible; el formato int8 permite ejecución en CPU o en GPU con menos memoria, lo que facilita su uso en equipos modestos.
- Opciones de despliegue: Hugging Face Transformers (safetensors float32), faster-whisper con CTranslate2 float16 (GPU) o int8 (CPU), y API alojada de Yacu AI (en preparación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinyarwanda Whisper large-v3-turbo (ETITE) | no disponible | Fragmentos de 30 s | WER 4,22-19,78 % en kinyarwanda | Comercial ETITE | Solo bajo acuerdo firmado o API Yacu AI |
| openai/whisper-large-v3-turbo | no disponible | Fragmentos de 30 s | No disponible para kinyarwanda | MIT | Público en Hugging Face |
| Otros modelos ASR para kinyarwanda | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo alto de alucinación en silencios y ruido: sin detección de voz, el modelo generó texto inventado fluido en 100 de 100 clips sin habla (silencio, ruido generado y pausas cortas); con `vad_filter=True`, 97 de 100 no produjeron texto.
- Las transcripciones son generadas por máquina y así debe indicarse a quienes las lean.
- El modelo solo funciona en kinyarwanda; ha perdido inglés y francés, por lo que no debe usarse para esos idiomas.
- Puntuación débil en frases leídas: en habla espontánea los puntos tienen F1 79-90 y las comas F1 61-70, pero en frases leídas la puntuación empeora.
- No proporciona marcas de tiempo por palabra, solo inicio y fin de fragmento.
- Requiere el token de idioma `sw` (suajili) porque Whisper no tiene token de kinyarwanda; ejecutarlo con otro token degrada los resultados.
- La detección de voz tiene un coste: en grabaciones unidas de 2 a 10 minutos el WER subió 0,15 puntos [+0,03, +0,25], y en Common Voice 28.0 el WER empeoró 0,24 [+0,08, +0,46] con CTranslate2 float16, con 24 de 16.214 clips sin texto alguno.
- Restricciones de licencia: los pesos no están en el repositorio; el acceso requiere un acuerdo firmado con ETITE Ltd. bajo la ETITE Model Licence Agreement o el uso de la API bajo la ETITE Service Agreement, ambos con la ETITE Acceptable Use Policy.
- Los rangos de confianza de Afrivoice son amplios por tener solo 12-18 hablantes por conjunto de prueba.
- Parte de los resultados de finanzas y gobierno están afectados por referencias asociadas a grabaciones incorrectas.
- No se han probado voces de fondo, radio, ruido de línea telefónica ni música.
- Los conjuntos de prueba de Common Voice 28.0 miden frases leídas, donde el rendimiento es peor que en habla espontánea.

## Enlaces

- Hugging Face: https://huggingface.co/etite/kinyarwanda-whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset: https://huggingface.co/datasets/DigitalUmuganda/Afrivoice_Kinyarwanda
- Yacu AI: https://yacu.ai
- Contacto: hi@yacu.ai
