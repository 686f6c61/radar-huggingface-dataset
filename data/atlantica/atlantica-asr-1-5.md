# atlantica/atlantica-asr-1.5

## Resumen

Atlantica ASR 1.5 (`atlantica-asr-1.5`) es un modelo de reconocimiento automático del habla (ASR) desarrollado por Atlantica Team, orientado a darija marroquí, árabe estándar moderno, code-switching árabe-francés y tamazight marroquí en sus variedades Tachelhit, Tarifit, Atlas Central y amazigh estándar. El modelo se distribuye exclusivamente como servicio gestionado a través de una API alojada compatible con OpenAI en `https://api.atlantica.ma/v1`; los pesos no son públicos.

La propuesta diferencial es cubrir el hueco de ASR para lenguas de Marruecos con soporte de streaming en tiempo real, preservación de code-switching darija-francés y salida simultánea en tres alfabetos para tamazight (latino, neotifinagh IRCAM y árabe marroquí). La versión 1.5 mantiene el alias retrocompatible `atlantica-asr-1.0` y añade mejoras en la tasa de error de palabra y en la supresión de alucinaciones en silencios.

El modelo se posiciona como una pieza de "soberanía de IA" para el mercado marroquí, con cumplimiento GDPR, ley marroquí 09-08 y certificación CSA STAR Level 1, y una tarifa plana de 0,08 MAD por minuto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ary (darija marroquí), zgh (amazigh estándar), tzm (Atlas Central), shi (Tachelhit), rif (Tarifit), ar (árabe), fr (francés), en (inglés) |
| Licencia | atlantica-terms (propietaria, solo API) |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de red, número de parámetros, mecanismo de atención o si emplea un encoder acústico con decoder autoregresivo o un modelo de tipo transducer). Tampoco se detallan los datos de entrenamiento, el número de horas de audio, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La model card destaca como innovaciones técnicas el soporte de streaming en tiempo real vía WebSocket (`WSS /v1/realtime`), la preservación de code-switching darija-francés en línea, la supresión de alucinaciones en segmentos de silencio (0,0 % en las trampas de no-habla evaluadas) y la generación determinista de tres alfabetos para tamazight mediante la librería `AtlanticaAI/Tifinagh`.

## Capacidades

- Transcripción por lotes de audio en darija marroquí, árabe estándar moderno y code-switching árabe-francés.
- Streaming en tiempo real mediante WebSocket (`WSS /v1/realtime`).
- Reconocimiento de tamazight en Tachelhit (`shi`), Tarifit (`rif`), Atlas Central (`tzm`) y amazigh estándar (`zgh`).
- Salida simultánea en tres alfabetos para tamazight: latino, neotifinagh IRCAM y árabe marroquí, seleccionable mediante el parámetro `script`.
- Entrada de audio en formatos wav, mp3, ogg, m4a, webm y flac hasta 25 MB, con normalización automática.
- Supresión de alucinaciones en segmentos de silencio (0,0 % en el conjunto de trampas de no-habla reportado).
- API compatible con OpenAI SDK (`audio.transcriptions.create`).
- Soporte de audio telefónico de 8 kHz.
- No se mencionan capacidades de tool calling, razonamiento multi-paso ni agentes, al tratarse de un modelo ASR.

## Casos de uso

- Transcripción de notas de voz en darija: la API acepta mp3 u ogg hasta 25 MB y devuelve texto en darija preservando mezclas con francés, adecuado para aplicaciones de mensajería donde el usuario dicta en lengua coloquial.
- Atención al cliente telefónica en Marruecos: el modelo soporta audio de 8 kHz y streaming en tiempo real, lo que permite transcribir llamadas en directo con code-switching árabe-francés para agentes virtuales o sistemas de análisis de calidad.
- Subtitulado y archivado de contenido audiovisual en tamazight: la salida en tres alfabetos (latino, neotifinagh y árabe) cubre las necesidades de medios públicos y organismos oficiales que publican en IRCAM Neo-Tifinagh.
- Sistemas de accesibilidad para hablantes de lenguas minoritarias: dictado y transcripción en Tachelhit, Tarifit y Atlas Central para aplicaciones de lectura de pantalla o generación de actas.
- Análisis de llamadas en contact centers: la API por lotes permite procesar grabaciones almacenadas para extraer transcripciones y alimentar motores de búsqueda o clasificación de motivos de llamada.
- Investigación lingüística sobre darija y tamazight: el acceso a transcripciones normalizadas y a tres alfabetos facilita la construcción de corpus anotados y estudios de variación dialectal.
- Integración en pipelines existentes con SDK de OpenAI: al ser compatible con `base_url` de OpenAI, se puede sustituir el endpoint de transcripción sin reescribir el código cliente.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER/CER, menor es mejor):

| Benchmark | Atlantica ASR | Jais-ASR | Diferencia |
|---|---:|---:|---:|
| Darija marroquí, Casablanca (60 clips), WER | 44,9 % | 55,0 % | -10,1 pts |
| Darija marroquí, Casablanca (60 clips), CER | 16,2 % | 20,6 % | -4,4 pts |
| Telefonía marroquí 8 kHz (12 clips), WER | 51,4 % | 64,0 % | -12,6 pts |
| Árabe estándar moderno (20 clips), CER | 1,7 % | 3,0 % | -1,3 pts |
| Trampas de alucinación en no-habla (6 clips) | 0,0 % (0/6) | 16,7 % (1/6) | -16,7 pts |

Para tamazight, la model card reporta 0,0 % de bucles de repetición con salida simultánea en tres alfabetos sobre Common Voice y dialectos regionales, sin cifras de WER/CER desglosadas.

## Requisitos de hardware

- Al ser un servicio solo API, no se requiere hardware local para la inferencia: el cómputo se ejecuta en la infraestructura de Atlantica.
- No aplica VRAM estimada ni GPU recomendadas, ya que los pesos no se distribuyen.
- No es posible desplegar el modelo en vLLM, llama.cpp, Ollama ni TGI al no publicarse los pesos.
- El cliente solo necesita conectividad HTTPS/WSS y una clave de API (`ATLANTICA_API_KEY`).
- No se publican cifras de latencia ni throughput del endpoint.
- El límite de tamaño de audio por petición es de 25 MB.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Idiomas foco | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlantica ASR 1.5 | Solo API (OpenAI-compatible) | Darija, árabe, francés, tamazight | Audio hasta 25 MB, streaming WSS | atlantica-terms (propietaria) | Servicio gestionado |
| Jais-ASR | Pesos y servicio (referencia comparativa en la model card) | Árabe, darija | no disponible | no disponible | no disponible |
| Whisper (OpenAI) | Pesos abiertos | Multilingüe generalista | Ventana de 30 s | MIT (según versión) | Pesos públicos |
| MMS (Meta) | Pesos abiertos | Multilingüe, incluye lenguas minoritarias | no disponible | CC-BY-NC (según variante) | Pesos públicos |

La comparativa con Jais-ASR procede de los propios datos del autor; no se han verificado de forma independiente. Frente a Whisper y MMS, la ventaja declarada de Atlantica ASR 1.5 es la cobertura específica de darija con code-switching y de tamazight con tres alfabetos, a cambio de no ofrecer pesos descargables.

## Limitaciones y advertencias

- Modelo propietario: los pesos no se publican y el uso está sujeto a los términos de Atlantica (`https://atlantica.ma/terms`); no es posible el despliegue on-premise ni el ajuste fino.
- Los WER en darija son altos en términos absolutos (44,9 % en Casablanca y 51,4 % en telefonía 8 kHz), lo que limita su uso en producción sin revisión humana en escenarios sensibles.
- Los benchmarks publicados son de tamaño reducido (60, 12, 20 y 6 clips) y proceden del propio autor; la generalización a otros dominios y acentos no está verificada.
- No se detalla la arquitectura ni el volumen de entrenamiento, lo que dificulta evaluar riesgos de sesgo y cobertura dialectal.
- El límite de 25 MB por petición restringe la transcripción de audios largos a un único envío.
- Dependencia de un proveedor único y de conectividad a `api.atlantica.ma`; no hay alternativa local.
- La tarifa (0,08 MAD/min) y las condiciones de retención cero de datos deben verificarse en los términos vigentes antes de integrar en producción.
- No se han encontrado en la búsqueda web referencias independientes al modelo; los enlaces devueltos corresponden a entidades homónimas sin relación (salón Atlantica, Atlantica infraestructuras energéticas, Atlantica Online, concesionario náutico).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-asr-1.5
- Sitio del autor: https://atlantica.ma
- Playground de voz: https://atlantica.ma/playground/voice
- Catálogo de modelos: https://atlantica.ma/models
- Documentación de API: https://atlantica.ma/api
- Space interactivo: https://huggingface.co/spaces/atlantica/atlantica-voice
- Perfil en X: https://x.com/atlanticaAI
- Términos de uso: https://atlantica.ma/terms
- Trust Center: https://atlantica.ma/trust
- Librería Tifinagh: https://github.com/AtlanticaAI/Tifinagh
- Contacto: contact@atlantica.ma
