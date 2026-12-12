# axom-ai/axomai-voice-puhor

## Resumen

AxomAI Voice Puhor es un modelo de síntesis de voz (text-to-speech) desarrollado por axom-ai, orientado específicamente al assamés, una lengua indoaria hablada principalmente en el estado de Assam (India). El modelo se presenta como parte de una iniciativa de "IA soberana" y se distribuye bajo acceso restringido en Hugging Face, con licencia de tipo "other" que requiere aceptar condiciones adicionales.

Técnicamente se apoya en la arquitectura F5-TTS, un sistema de TTS basado en flow matching con un backbone de tipo Diffusion Transformer (DiT), que combina generación no autorregresiva con clonación de voz zero-shot. El checkpoint publicado contiene aproximadamente 350 millones de parámetros en formato safetensors, con un repositorio de 12,3 GB que presumiblemente incluye pesos del vocoder y artefactos auxiliares.

La relevancia del modelo radica en su especialización lingüística: la mayoría de sistemas TTS comerciales cubren mal las lenguas de bajos recursos como el assamés, y este modelo declara explícitamente un enfoque de "zero-hallucination" en la síntesis, un problema recurrente en TTS neuronales donde el modelo inserta o omite contenido respecto al texto de entrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | F5-TTS (flow matching con backbone Diffusion Transformer, DiT) |
| Parámetros totales | 350.681.834 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | assamés (as) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 12,3 GB |
| Acceso | gated (restringido) |

## Arquitectura y entrenamiento

El modelo sigue la familia F5-TTS, un esquema de síntesis de voz no autorregresivo que formula la generación de mel-espectrogramas como un problema de flow matching. El backbone es un Diffusion Transformer (DiT) que predice el campo de flujo entre ruido y la distribución objetivo de espectrogramas, condicionado por el texto y, en escenarios de clonación, por una referencia de audio. Este diseño elimina la necesidad de alineamientos explícitos entre texto y audio y permite clonación de voz zero-shot sin ajuste fino.

No se dispone de información detallada sobre el corpus de entrenamiento: no se especifican horas de audio, número de hablantes, composición del dataset ni si se aplicaron etapas de RLHF o ajuste preferencial (poco habituales en TTS). Tampoco hay datos sobre el vocoder empleado ni sobre el proceso de alineación o normalización textual para assamés. Los tags del repositorio mencionan "zero-hallucination" como propiedad declarada, pero no se documenta la técnica concreta que la sustenta.

## Capacidades

- Síntesis de voz en assamés a partir de texto.
- Clonación de voz zero-shot mediante audio de referencia (capacidad inherente a la arquitectura F5-TTS; no confirmada explícitamente en la información disponible).
- Generación no autorregresiva, lo que en principio permite inferencia por lotes con mayor paralelismo que modelos autorregresivos.
- Propiedad declarada de "zero-hallucination": menor tendencia a insertar, omitir o repetir contenido respecto al texto de entrada.
- Integración con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no aplica (modelo TTS).
- Capacidades multimodales de visión o audio de entrada más allá de la referencia de voz: no disponible.
- Multilingüismo: limitado al assamés según los metadatos.

## Casos de uso

- Locución de contenidos informativos en assamés: el modelo puede generar narraciones para noticias, boletines o podcasts dirigidos a hablantes de assamés, un mercado desatendido por los TTS comerciales mayoritarios.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de documentos, webs y aplicaciones en assamés, aprovechando la orientación monolingüe del modelo para una pronunciación más natural.
- Preservación lingüística y archivo sonoro: generación de material audio para diccionarios, materiales educativos y corpus de lenguas de bajos recursos, donde la clonación zero-shot permite recrear voces de referencia con pocos segundos de audio.
- Asistentes de voz para administración pública regional: atención telefónica o interfaces de voz en assamés para servicios locales, con la ventaja de que el modelo opera íntegramente sobre pesos abiertos y puede desplegarse on-premise.
- Doblaje y localización de vídeo: sustitución de pistas de voz en contenido audiovisual para audiencias de Assam, usando la clonación para mantener la identidad vocal del hablante original.
- Educación y e-learning: generación automática de pistas de audio para cursos y materiales didácticos en assamés, reduciendo el coste de producción de locuciones profesionales.
- Investigación en TTS para lenguas de bajos recursos: el checkpoint sirve como base para experimentos de adaptación a lenguas relacionadas (bengalí, oriya) mediante ajuste fino, dado su tamaño moderado de 350 M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 350 M de parámetros, los pesos en precisión nativa (fp32) ocuparían aproximadamente 1,4 GB; en fp16, unos 0,7 GB. El repositorio de 12,3 GB sugiere artefactos adicionales (vocoder, checkpoints múltiples u optimizadores), por lo que el consumo real puede ser mayor.
- GPU recomendadas: no disponible. Por tamaño, el modelo debería caber holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: previsiblemente sí, aunque no hay confirmación oficial.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo TTS, los runners habituales serían los propios de F5-TTS o frameworks de inferencia de audio. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Arquitectura | Licencia | Acceso |
|---|---|---|---|---|---|
| AxomAI Voice Puhor | 350 M | assamés | F5-TTS (flow matching + DiT) | other (gated) | Restringido |
| F5-TTS (original) | ~336 M | inglés, chino | F5-TTS (flow matching + DiT) | MIT (código) / CC-BY-NC (pesos, según versión) | Abierto |
| XTTS-v2 (Coqui) | ~467 M | 17 idiomas | Autoregresivo + VQ-VAE | Coqui Public Model License (no comercial) | Abierto |
| Bark (Suno) | ~1,2 B (aprox.) | multilingüe | Autoregresivo (transformer + EnCodec) | MIT | Abierto |

La comparación con alternativas específicas para assamés no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y exige aceptar condiciones en Hugging Face antes de descargarlo; no es posible su uso inmediato sin aprobación.
- Licencia "other": las condiciones concretas no están detalladas en la información disponible; es imprescindible revisarlas antes de cualquier uso comercial.
- Cobertura monolingüe: solo assamés; el uso con texto en otras lenguas o con mezcla de código (code-switching) puede degradar gravemente la calidad.
- Sin benchmarks publicados: no hay métricas objetivas (MOS, WER, similitud de hablante) que permitan evaluar su calidad frente a alternativas.
- Riesgo de alucinación y artefactos: aunque el modelo declara "zero-hallucination", todo TTS neuronal puede producir omisiones, repeticiones o prosodia anómala en entradas fuera de distribución (números, siglas, nombres propios).
- Sesgos de voz: al desconocerse la composición del corpus, no puede evaluarse el sesgo de género, edad o variantes dialectales del assamés representadas.
- Clonación de voz: la capacidad de clonación zero-shot plantea riesgos de suplantación y requiere consentimiento explícito y controles de uso en producción.
- Documentación escasa: sin información sobre el vocoder, el preprocesado de texto ni los requisitos de hardware, la integración en producción exige trabajo de validación propio.
- Madurez: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso comunitario ni de soporte activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axom-ai/axomai-voice-puhor
- Repositorio F5-TTS (arquitectura base): https://github.com/SWivid/F5-TTS
- Paper F5-TTS: https://arxiv.org/abs/2410.06885
- Organización axom-ai en Hugging Face: https://huggingface.co/axom-ai
