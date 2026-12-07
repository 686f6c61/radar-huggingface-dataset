# DOAIxILPRL-KU/nepalienglish-codemix-model-small

## Resumen

El modelo `nepalienglish-codemix-model-small` es un ajuste fino (fine-tuning) de `openai/whisper-small` especializado en reconocimiento automático del habla (ASR) para conversaciones con code-switching entre nepalí (`ne`) e inglés (`en`). Lo desarrolla el grupo DOAIxILPRL-KU, y su relevancia radica en que aborda un escenario lingüístico poco cubierto por los modelos ASR generalistas: el habla mezclada de dos idiomas dentro de una misma frase, algo muy habitual en contextos urbanos y educativos de Nepal, pero que degrada notablemente el rendimiento de Whisper estándar.

Con 241.734.912 parámetros (aproximadamente 242 millones), se sitúa en la gama "small" de la familia Whisper, lo que lo hace viable para inferencia en hardware modesto. El modelo se distribuye con pesos en formato safetensors, licencia MIT, y su acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Aunque el número de descargas (58) y de "likes" (2) es reducido, el modelo resulta interesante como referencia para quien necesite transcribir audio bilingüe nepalí-inglés o como punto de partida para fine-tunings similares en otros pares de idiomas con code-mixing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, variante small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper small procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | nepalí (ne), inglés (en), con code-switching ne-en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con atención estándar diseñado para ASR y traducción de voz. Whisper procesa el audio como espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y genera texto de forma autorregresiva. El ajuste fino conserva esta arquitectura y modifica los pesos para adaptarse al dominio bilingüe nepalí-inglés.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento (número de horas de audio, composición, proporción de cada idioma, presencia de etiquetas de cambio de código), ni sobre si se aplicaron técnicas de aumento de datos, especificación de idioma forzada o entrenamiento con tokens de cambio de código explícitos. Tampoco se documentan innovaciones técnicas adicionales más allá del propio fine-tuning supervisado sobre el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en audio con mezcla de nepalí e inglés.
- Transcripción de conversaciones donde el hablante alterna entre ambos idiomas dentro de una misma intervención.
- Manejo de audio en formato estándar compatible con la pipeline de Whisper (16 kHz, mono).
- Capacidad multilingüe limitada a los dos idiomas del ajuste (ne, en); no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- No se documenta modo "thinking", visión ni audio-to-audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones bilingües en Nepal: el modelo puede procesar audio donde los participantes alternan nepalí e inglés, algo frecuente en entornos académicos y empresariales, y generar una transcripción unificada sin necesidad de segmentar manualmente por idioma.
- Subtitulado de contenido audiovisual: para vídeos, pódcasts o clases grabadas en nepalí con préstamos e incisos en inglés, el ajuste fino permite generar subtítulos más fieles que Whisper small estándar.
- Atención al cliente en centros de llamadas: permite transcribir conversaciones de soporte donde el agente habla inglés y el cliente nepalí (o viceversa), facilitando el análisis de calidad y la generación de actas.
- Documentación clínica o legal dictada: en contextos donde profesionales nepalíes dictan informes mezclando terminología inglesa con estructura nepalí, el modelo puede reducir errores de transcripción respecto al modelo base.
- Investigación lingüística sobre code-switching: sirve como herramienta para generar corpus transcritos de habla mezclada y estudiar patrones de cambio de código en nepalí-inglés.
- Prototipado de asistentes de voz locales: al tener solo ~242 M de parámetros y licencia MIT, puede desplegarse en entornos con recursos limitados para aplicaciones de dictado o búsqueda por voz en nepalí-inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~242 M de parámetros, en precisión FP16 requiere aproximadamente 0,5 GB de VRAM para los pesos, más overhead de activaciones y buffers de audio; en la práctica cabe holgadamente en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU con latencia mayor.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM; incluso en iGPU o CPU puede ejecutarse con tiempos de inferencia aceptables para audio corto.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers, servidores de inferencia compatibles con Whisper (por ejemplo, implementaciones basadas en Faster-Whisper o Whisper.cpp si se convierte el modelo), y despliegue vía Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la duración del audio (Whisper procesa en ventanas de 30 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DOAIxILPRL-KU/nepalienglish-codemix-model-small | 241.734.912 | ventanas de 30 s (Whisper) | ne, en (code-mixing) | MIT | gated en Hugging Face |
| openai/whisper-small | ~244 M | ventanas de 30 s | multilingüe (~99 idiomas) | MIT | abierto en Hugging Face |
| openai/whisper-base | ~74 M | ventanas de 30 s | multilingüe | MIT | abierto en Hugging Face |
| openai/whisper-medium | ~769 M | ventanas de 30 s | multilingüe | MIT | abierto en Hugging Face |

El modelo se diferencia de Whisper small estándar por su especialización en code-switching nepalí-inglés, a costa de perder la cobertura multilingüe amplia del original. Frente a Whisper base o medium, la comparación relevante es de tamaño y recursos: este ajuste mantiene el coste de whisper-small pero con un dominio mucho más estrecho.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización en pipelines de CI/CD.
- Dominio limitado: solo se ha ajustado para nepalí e inglés con code-switching; su rendimiento en otros idiomas o en audio monolingüe no está documentado y probablemente sea inferior al de Whisper small original.
- Riesgo de alucinación: como todo modelo generativo de ASR, puede producir transcripciones plausibles pero incorrectas, especialmente en audio con ruido, acentos marcados o segmentos de baja calidad.
- Sesgos: no se documentan análisis de sesgo por género, edad, dialecto o región; el dataset de ajuste podría sobrerrepresentar ciertos registros del nepalí o del inglés.
- Sin datos de evaluación: la ausencia de benchmarks publicados impide cuantificar la mejora frente al modelo base; conviene validar con un conjunto propio antes de usarlo en producción.
- Licencia MIT: permite uso comercial, pero al derivar de Whisper conviene revisar las condiciones del modelo base y del acceso gated.
- Limitaciones de contexto: Whisper procesa audio en ventanas de 30 s; para audio largo es necesario segmentar y gestionar la continuidad entre ventanas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DOAIxILPRL-KU/nepalienglish-codemix-model-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
