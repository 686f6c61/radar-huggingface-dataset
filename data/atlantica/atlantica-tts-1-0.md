# atlantica/atlantica-tts-1.0

## Resumen

Atlantica TTS 1.0 es un sistema de síntesis de voz (text-to-speech) desarrollado por Atlantica, orientado específicamente al árabe marroquí (darija), a la alternancia de código darija-francés y al árabe estándar moderno (MSA). Se distribuye principalmente como API alojada compatible con el endpoint `POST /v1/audio/speech` de OpenAI, con soporte de streaming HTTP por fragmentos y síntesis en tiempo real por WebSocket. Genera audio nativo a 48 kHz en formatos mp3, wav, pcm y opus, e incluye nueve voces marroquíes curadas (cinco femeninas y cuatro masculinas).

El modelo aborda un nicho poco cubierto por los TTS multilingües convencionales: la pronunciación natural de darija sin vocalizar, la alternancia darija-francés frecuente en contextos profesionales marroquíes y el tratamiento de la shadda marroquí sin recurrir a fonética inglesa. La model card declara un frontend de normalización de texto específico para darija y un corpus de entrenamiento propio, limpio y con derechos comerciales.

La relevancia actual del modelo reside en su enfoque de soberanía lingüística y de cumplimiento: ofrece retención cero de datos (Zero Data Retention), cumplimiento del RGPD y de la Ley marroquí 09-08, y certificación CSA STAR Level 1. La información pública no detalla la arquitectura interna ni el número de parámetros, por lo que varios apartados técnicos se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (sistema TTS; no se detalla en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrada de texto hasta 5.000 caracteres con troceado automático) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ary (darija marroquí), ar (árabe estándar moderno), fr (francés, en alternancia de código con darija) |
| Licencia | atlantica-terms (licencia personalizada, enlace a https://atlantica.ma/terms) |
| Formato de pesos | no disponible (distribución vía API; salidas de audio en mp3, wav, pcm y opus) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (tipo de red, tamaño, mecanismo de atención o variante de difusión/autoregresiva). Sí detalla que el sistema incorpora un frontend de normalización de texto marroquí diseñado para preservar la cadencia natural de la darija sin vocalizar, gestionar la alternancia darija-francés (por ejemplo, términos como «le devis», «par mail», «changement», «le rendez-vous» o «le contrat») y aplicar la shadda marroquí (por ejemplo, «لمرّاكش») sin caer en fonética inglesa.

El entrenamiento se realizó sobre un corpus de voz marroquí 100 % clean-room y con derechos comerciales, compuesto por grabaciones nativas de estudio marroquíes, narración marroquí con licencia CC-BY, programas de entrevistas, pódcasts y corpus de referencia en francés y MSA. No se indica el número de horas de audio, el volumen de tokens ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en darija marroquí, darija con alternancia de código francés y árabe estándar moderno.
- Salida de audio nativa a 48 kHz en formatos mp3, wav, pcm y opus.
- Streaming HTTP por fragmentos (`stream: true`) y síntesis en tiempo real por WebSocket de baja latencia.
- Nueve voces marroquíes curadas: cinco femeninas (Salma, Bouchra, Basma, Zineb, Khadija) y cuatro masculinas (Karim, Youssef, Rachid, Amine), con estilos diferenciados (estudio, narración, conversacional, negocios, informativo).
- Frontend de normalización de texto específico para darija, alternancia de código y shadda marroquí.
- Compatibilidad con el SDK de OpenAI mediante `base_url` apuntando a la API de Atlantica.
- Troceado automático de entradas de hasta 5.000 caracteres en límites de frase naturales.
- Retención cero de datos: las entradas de texto y el audio generado no se almacenan ni se usan para entrenamiento.

## Casos de uso

- Atención al cliente automatizada en Marruecos: el modelo puede generar respuestas de voz en darija y en alternancia darija-francés para asistentes telefónicos o chatbots con voz, manteniendo un tono conversacional cálido gracias a voces como Bouchra.
- Audiolibros y narración de contenidos locales: las voces Karim y Khadija permiten narrar relatos y contenidos editoriales en darija con calidad de estudio a 48 kHz, adecuada para publicación comercial.
- Locución para medios y televisión: la voz Rachid está pensada para diálogos informativos marroquíes y alternancia darija-francés, útil para piezas de vídeo, promos y boletines.
- Asistentes de voz para servicios públicos y banca: la voz Youssef cubre árabe estándar moderno y registro formal de difusión, apropiada para mensajes institucionales y notificaciones bancarias.
- Generación de voz para pódcasts y contenido corporativo: la voz Amine ofrece un registro conversacional de negocios en darija, adecuado para pódcasts empresariales y formación interna.
- Integración en aplicaciones con streaming de baja latencia: el soporte de WebSocket y de streaming HTTP con TTFB de 68 a 145 ms en NVIDIA L4 permite construir interfaces de voz interactivas y agentes conversacionales en tiempo real.
- Accesibilidad y lectura de contenidos: la síntesis a 48 kHz y el troceado automático de hasta 5.000 caracteres facilitan la lectura en voz alta de documentos y textos largos en darija y MSA.

## Benchmarks y rendimiento

La model card incluye métricas de producción verificadas en NVIDIA L4 con salida a 48 kHz:

| Métrica | Petición única | Lote concurrente 4× |
|---|---:|---:|
| TTFB (servidor) | 68 a 145 ms | 68 a 161 ms |
| Factor de tiempo real (RTF) | 0,247 a 0,263 | 0,103 (agregado) |
| Velocidad de síntesis frente a tiempo real | 3,8× a 4,0× | 9,7× |
| Evaluación nativa ciega (revisión de hablantes marroquíes) | 4,10 / 5,00 (0 fallos) | no disponible |

No se han publicado resultados de benchmarks estándar (MOS comparativo, WER, MCD) más allá de la evaluación ciega nativa indicada.

## Requisitos de hardware

- El modelo se distribuye y consume principalmente como API alojada; no se publican pesos ni requisitos de VRAM para inferencia local.
- Las métricas de referencia se obtuvieron en GPU NVIDIA L4 con salida a 48 kHz.
- No se indica si el modelo cabe en GPU de consumo (RTX 4090, RTX 3090, etc.) ni se ofrecen opciones de despliegue local como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput conocidos: TTFB de 68 a 145 ms en petición única y RTF de 0,247 a 0,263; en lote de 4 peticiones concurrentes, RTF agregado de 0,103 y velocidad de 9,7× frente a tiempo real.
- El acceso se realiza mediante API compatible con OpenAI (`POST /v1/audio/speech`), lo que permite integrarla en clientes existentes sin infraestructura propia.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros sistemas TTS (por ejemplo, modelos multilingües de gran cobertura o TTS específicos de árabe). La model card no incluye comparaciones con alternativas. Los datos de parámetros, contexto y rendimiento de modelos competidores no están disponibles en esta ficha.

| Modelo | Idiomas | Parámetros | Contexto | Licencia | Distribución |
|---|---|---|---|---|---|
| atlantica-tts-1.0 | ary, ar, fr | no disponible | no disponible (entrada de hasta 5.000 caracteres) | atlantica-terms | API alojada |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La versión 1 solo cubre darija marroquí (con alternancia de francés) y árabe estándar moderno; el TTS en tamazight está anunciado para una versión futura y no está disponible.
- Las entradas de más de 5.000 caracteres deben dividirse en el cliente por párrafos; hasta 5.000 caracteres se trocean automáticamente en límites de frase.
- No se documentan sesgos conocidos, tasas de alucinación ni métricas de fidelidad más allá de la evaluación ciega nativa.
- La licencia es personalizada (atlantica-terms), no open source; el uso comercial está sujeto a los términos publicados en https://atlantica.ma/terms y debe revisarse antes de producción.
- El acceso es mediante API alojada con precio de 0,15 MAD por cada 1.000 caracteres, prepago en MAD y retención cero de datos; no se ofrece descarga de pesos.
- No se especifican limitaciones de idioma más allá de las indicadas, ni caveats sobre calidad en dominios muy especializados (por ejemplo, terminología técnica o nombres propios poco frecuentes).
- La información pública no permite evaluar el comportamiento del modelo ante texto mal formado, mezclas de idiomas distintas del francés o ruido en la entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-tts-1.0
- Sitio web de Atlantica: https://atlantica.ma
- Playground de voz: https://atlantica.ma/playground/voice
- Modelos: https://atlantica.ma/models
- Documentación de la API: https://atlantica.ma/api
- Términos de uso: https://atlantica.ma/terms
- Centro de confianza: https://atlantica.ma/trust
- X (Twitter): https://x.com/atlanticaAI
- Certificación CSA STAR: https://cloudsecurityalliance.org/star/registry/atlantica
