# atlantica/atlantica-tts-1.0

## Resumen

Atlantica TTS 1.0 (`atlantica-tts-1.0`) es un sistema de síntesis de voz (text-to-speech) desarrollado por Atlantica para dariya marroquí, dariya con alternancia de código (code-switching) con francés y árabe estándar moderno (MSA). Genera audio a 48 kHz con tres voces de estudio marroquíes (`karim`, `khadija` y `rachid`) y está pensado para despliegue en producción mediante una API compatible con el endpoint `POST /v1/audio/speech` de OpenAI.

El modelo resuelve un hueco específico: la mayoría de los TTS multilingües tratan el árabe marroquí como una variante menor del árabe estándar y fallan ante la mezcla natural de dariya y francés presente en el habla cotidiana marroquí (por ejemplo, «le devis», «par mail», «changement»). Atlantica incorpora un frontend de normalización de texto marroquí que preserva la cadencia de la dariya sin vocalizar y gestiona esa alternancia de código sin caer en la fonética inglesa.

Es relevante ahora porque combina baja latencia (TTFB de 68 a 145 ms en NVIDIA L4), streaming por chunks y por WebSocket, y un marco de cumplimiento declarado (retención cero de datos, CSA STAR Level 1, RGPD y Ley marroquí 09-08), lo que lo orienta a casos de uso empresariales en Marruecos. La información disponible no detalla la arquitectura interna ni el número de parámetros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema text-to-speech; no se detalla el tipo de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entradas de hasta 5000 caracteres troceadas automáticamente; entradas mayores deben dividirse en cliente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Dariya marroquí (`ary`), árabe estándar moderno (`ar`), francés (`fr`) en alternancia de código con dariya |
| Licencia | `atlantica-terms` (licencia propietaria; enlace: https://atlantica.ma/terms) |
| Formato de pesos | no disponible (la distribución disponible es vía API; formatos de salida de audio: `mp3`, `wav`, `pcm`, `opus`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo (tipo de red, número de parámetros, mecanismo de síntesis ni códecs vocales). Lo que sí se documenta es el frontend de normalización de texto: procesa dariya no vocalizada, alternancia dariya-francés y shadda marroquí específica (el ejemplo citado es «لمرّاكش») preservando la cadencia natural y evitando el fallback a fonética inglesa.

El entrenamiento se realizó sobre un corpus de voz marroquí declarado como «100 % clean-room» y seguro para uso comercial, compuesto por grabaciones de estudio marroquíes nativas, narración marroquí con licencia CC-BY, talk shows, pódcastes y corpus de locución en francés y árabe estándar moderno. No se indica el número de horas de audio, el volumen de tokens ni si hubo etapas de ajuste fino con preferencias humanas (RLHF/DPO). Tampoco se menciona ninguna innovación técnica adicional más allá del streaming por chunks y por WebSocket.

## Capacidades

- Síntesis de voz en dariya marroquí, dariya con alternancia de código en francés y árabe estándar moderno.
- Salida de audio nativa a 48 kHz en formatos `mp3`, `wav`, `pcm` y `opus`.
- Tres voces de estudio: `karim` (masculina, narración y storytelling), `khadija` (femenina, narración y dariya de estudio) y `rachid` (masculina, estilo presentador de televisión y diálogo dariya/francés).
- Streaming HTTP por chunks (`stream: true`) y síntesis en tiempo real por WebSocket de baja latencia.
- API compatible con OpenAI (`POST /v1/audio/speech`) y SDK de Python de OpenAI mediante `base_url` personalizada.
- Listado programático de voces mediante `GET /v1/audio/voices?model=atlantica-tts-1.0`.
- Troceado automático de entradas de hasta 5000 caracteres en límites de frase naturales del marroquí.
- No se documentan capacidades de clonación de voz, control de emoción, ni soporte de tamazight (anunciado como hoja de ruta).

## Casos de uso

- Atención al cliente telefónica o por chat de voz en Marruecos: el modelo maneja de forma nativa la mezcla de dariya y francés que aparece en consultas reales (facturas, citas, contratos) y ofrece TTFB de 68 a 145 ms, adecuado para respuestas conversacionales percibidas como inmediatas.
- Lectura de notificaciones y avisos transaccionales: avisos de envío, recordatorios de pago o confirmaciones de reserva en dariya y francés, generados con las tres voces para adaptar el tono al canal (narración en `karim`, atención en `khadija`).
- Audiolibros y narración de contenido editorial marroquí: la voz `karim` está orientada a storytelling y narración; el troceado automático hasta 5000 caracteres por petición permite procesar capítulos por párrafos con streaming.
- Locución para medios y publicidad local: la voz `rachid` está perfilada como presentador de televisión y diálogo dariya/francés, con salida a 48 kHz apta para producción de audio.
- Asistentes de voz integrados en aplicaciones móviles: el streaming por WebSocket permite empezar a reproducir audio antes de completar la síntesis, reduciendo la latencia percibida en interfaces conversacionales.
- Accesibilidad y lectura de pantalla en árabe estándar moderno: el soporte de MSA cubre la lectura de documentos formales, prensa y contenido administrativo marroquí.
- Integración en pipelines existentes basados en OpenAI: al exponer `POST /v1/audio/speech`, se puede sustituir el proveedor de TTS cambiando únicamente `base_url` y la clave, sin reescribir el código cliente.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a mediciones de producción en NVIDIA L4 con salida a 48 kHz, no a benchmarks académicos de calidad de voz:

| Metrica | Peticion unica | Lote concurrente 4x |
|---|---:|---:|
| Time-to-First-Byte (TTFB, servidor) | 68 a 145 ms | 68 a 161 ms |
| Real-Time Factor (RTF, menor es mejor) | 0.247 a 0.263 | 0.103 (agregado) |
| Velocidad de sintesis frente a tiempo real | 3.8x a 4.0x | 9.7x |
| Evaluacion nativa (revision ciega por hablantes marroquies) | 4.10 / 5.00 (0 fallos) | no disponible |

No se han publicado resultados de benchmarks estandarizados (como MOS de corpus de referencia, WER de reconocimiento sobre el audio generado o comparativas con otros TTS) en la información disponible.

## Requisitos de hardware

- El modelo se distribuye y consume como servicio gestionado en la API de Atlantica; la información disponible no publica pesos descargables, por lo que no hay requisitos de VRAM para inferencia local.
- Las mediciones publicadas corresponden a NVIDIA L4 con salida a 48 kHz; no se indican otras GPU probadas ni requisitos mínimos de memoria.
- No hay datos sobre si el modelo cabe en GPU de consumo (RTX 4090, etc.), ya que no se han publicado pesos ni tamaño en parámetros.
- Opciones de despliegue documentadas: API HTTP compatible con OpenAI (`https://api.atlantica.ma/v1`), streaming por chunks y WebSocket en tiempo real. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento conocido: TTFB de 68 a 145 ms en petición única, RTF de 0.247 a 0.263 (3.8x a 4.0x tiempo real) y RTF agregado de 0.103 con lote de 4 peticiones concurrentes (9.7x tiempo real) en NVIDIA L4.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia de categoría, la única alternativa mencionada indirectamente es la de los TTS multilingües genéricos que cubren árabe estándar pero no dariya con alternancia de código, sin datos de rendimiento comparativos aportados por el autor.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atlantica-tts-1.0 | no disponible | no disponible (entradas de hasta 5000 caracteres) | TTFB 68-145 ms; RTF 0.247-0.263; 4.10/5 en evaluacion nativa | atlantica-terms (propietaria) | API gestionada |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura lingüística restringida en la versión 1: solo dariya marroquí (con alternancia de código en francés) y árabe estándar moderno. El tamazight está anunciado para una versión futura y no está soportado.
- Entradas superiores a 5000 caracteres deben dividirse en cliente por párrafos; el troceado automático solo aplica hasta ese límite.
- Solo hay tres voces disponibles (`karim`, `khadija`, `rachid`), lo que limita la variedad en producciones con múltiples personajes o turnos.
- No se publica información sobre sesgos del modelo, riesgo de alucinación en la locución (por ejemplo, pronunciación incorrecta de nombres propios o cifras), ni sobre el comportamiento ante texto fuera de dominio.
- La licencia es propietaria (`atlantica-terms`) con enlace a https://atlantica.ma/terms: es imprescindible revisar las condiciones de uso comercial, redistribución y atribución antes de integrar el modelo en producción.
- El uso está sujeto a los términos de la API gestionada y al Trust Center de Atlantica; los textos de entrada y el audio generado se declaran con retención cero de datos.
- La evaluación de calidad disponible (4.10/5.00) procede de una revisión ciega de hablantes nativos marroquíes realizada por el propio autor, sin protocolo público detallado ni comparación con líneas base.
- El modelo tiene 0 descargas y 0 «likes» en Hugging Face en la fecha de la ficha, por lo que no existe validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-tts-1.0
- Sitio de Atlantica: https://atlantica.ma
- Playground de voz: https://atlantica.ma/playground/voice
- Catálogo de modelos: https://atlantica.ma/models
- Documentación de la API: https://atlantica.ma/api
- Términos de uso (licencia): https://atlantica.ma/terms
- Trust Center: https://atlantica.ma/trust
- Registro CSA STAR de Atlantica: https://cloudsecurityalliance.org/star/registry/atlantica
- Contacto: contact@atlantica.ma
