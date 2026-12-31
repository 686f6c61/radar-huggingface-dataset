# atlantica/atlantica-asr-1.5

## Resumen

Atlantica ASR 1.5 (`atlantica-asr-1.5` / `atlantica-asrt-1.5`) es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el Atlantica Team, orientado al arabe marroqui (darija), al code-switching arabe/frances y a las lenguas amaziges de Marruecos (tachelhit, tarifit, atlas central y amazige estandar). Se distribuye en dos identificadores: `atlantica-asr-1.5` como modelo unificado y `atlantica-asrt-1.5` como especialista en las tres grafias del amazige.

El modelo resuelve un nicho poco cubierto por los ASR generalistas: la transcripcion de audio con cambio de idioma frecuente y la salida determinista en tres sistemas de escritura (latino, neo-tifinagh IRCAM y arabe). Soporta entrada de audio en `wav`, `mp3`, `ogg`, `m4a`, `webm` y `flac` de hasta 25 MB, con modo de transcripcion de fichero y modo de streaming en tiempo real.

Es relevante ahora porque la mayoria de los sistemas ASR comerciales tienen una cobertura muy debil de la darija y practicamente nula del amazige en tifinagh, y este modelo se ofrece mediante API con retencion cero de datos (Zero Data Retention), cumplimiento GDPR y Ley marroqui 09-08, y certificacion CSA STAR Level 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (audio de hasta 25 MB por fichero) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ary (darija), zgh, tzm, shi, rif, ar, fr, en |
| Licencia | atlantica-terms (https://atlantica.ma/terms) |
| Formato de pesos | no disponible (distribucion mediante API) |
| Entradas de audio | wav, mp3, ogg, m4a, webm, flac (hasta 25 MB) |
| Idiomas principales | tachelhit, tarifit, atlas central y amazige estandar |
| Grafias de salida | latino, neo-tifinagh IRCAM, arabe |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se especifica si es un transformer encoder-decoder, un modelo basado en Conformer o una arquitectura hibrida, ni el numero de parametros. Tampoco se publican datos sobre el corpus de entrenamiento, el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

Las innovaciones tecnicas que si se documentan son de producto y de tratamiento de datos: salida determinista en tres sistemas de escritura (latino, neo-tifinagh IRCAM y arabe), soporte explicito de code-switching arabe/frances, modo de streaming en tiempo real y politica de Zero Data Retention, por la que el audio no se almacena ni se usa para entrenamiento. La API admite parametros de idioma (`language=zgh`) y de grafia (`script=tifinagh`) para forzar la salida deseada.

## Capacidades

- Transcripcion de voz a texto en darija (ary), arabe estandar (ar), frances (fr) e ingles (en).
- Transcripcion de lenguas amaziges: tachelhit (shi), tarifit (rif), atlas central (tzm), shi y zgh.
- Salida determinista en tres grafias: latino, neo-tifinagh IRCAM y arabe.
- Manejo de code-switching arabe/frances dentro de la misma locucion.
- Modo de transcripcion por fichero (hasta 25 MB) y modo de streaming en tiempo real.
- Entrada en multiples formatos de audio: wav, mp3, ogg, m4a, webm y flac.
- Identificador especializado `atlantica-asrt-1.5` para las tres grafias del amazige.
- API REST con autenticacion por bearer token y parametros de idioma y grafia.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes multi-paso.

## Casos de uso

- Atencion ciudadana en Marruecos: transcripcion de llamadas y mensajes de voz en darija y amazige para servicios publicos, eligiendo la grafia de salida (arabe o tifinagh) segun el destinatario.
- Subtitulado de contenido audiovisual marroqui: generacion de subtitulos en tiempo real para videos con mezcla de arabe y frances, con salida en la grafia que requiera la plataforma.
- Documentacion de lenguas minoritarias: transcripcion de grabaciones de campo en tachelhit o tarifit directamente a neo-tifinagh IRCAM, reduciendo el trabajo manual de transliteracion.
- Centros de contacto y banca: transcripcion de llamadas de clientes en darija con retencion cero de datos, lo que facilita el cumplimiento de la Ley 09-08 y del GDPR.
- Accesibilidad en dispositivos: dictado de voz en movil para usuarios que escriben en darija o en amazige, con salida en la grafia nativa del usuario.
- Actas y reuniones bilingues: transcripcion de reuniones con participantes que alternan frances y arabe, con menor coste que un ASR generalista que degrada en el cambio de idioma.
- Busqueda y analitica de audio: indexacion de archivos de audio historicos (flac, wav) con etiquetado por idioma para construir un indice de busqueda textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo se ofrece mediante API gestionada (`https://api.atlantica.ma/v1/audio/transcriptions`), por lo que no requiere VRAM en local para su uso estandar.
- No se especifican parametros del modelo ni tipos de cuantizacion, por lo que no es posible estimar VRAM para inferencia local.
- No se publican pesos descargables ni formatos (safetensors, GGUF), por lo que no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Limite de fichero de audio: 25 MB por peticion.
- Precio de referencia de la API: 8 MAD por cada 100 minutos de transcripcion de fichero y 12 MAD por cada 100 minutos en streaming en tiempo real.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes de modelos comparables en la informacion proporcionada: la model card no publica parametros, contexto ni benchmarks que permitan una comparacion cuantitativa con otros ASR especializados en darija o amazige.

| Modelo | Parametros | Contexto | Idiomas clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atlantica-asr-1.5 | no disponible | no disponible | ary, zgh, tzm, shi, rif, ar, fr, en | atlantica-terms | API y Hugging Face |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican datos de arquitectura, parametros, datos de entrenamiento ni benchmarks, lo que impide evaluar su calidad frente a alternativas.
- El limite de 25 MB por audio restringe la duracion maxima de una transcripcion en una sola peticion.
- No se documentan sesgos conocidos del modelo, pero al tratarse de un ASR sobre lenguas con poca representacion digital cabe esperar mayor tasa de error en variedades dialectales no cubiertas y en vocabulario tecnico.
- Riesgo de alucinacion en segmentos con ruido, silencio o audio de baja calidad, comun en modelos ASR; no hay datos publicados sobre su mitigacion.
- La licencia es `atlantica-terms`, no abierta; el uso comercial y la redistribucion quedan sujetos a los terminos publicados en https://atlantica.ma/terms.
- El uso se presta via API, lo que introduce dependencia del proveedor y del precio en MAD (8 MAD / 100 min en fichero, 12 MAD / 100 min en streaming).
- No hay informacion sobre pesos descargables, por lo que no se puede garantizar despliegue on-premise ni auditoria completa del modelo.
- La certificacion CSA STAR Level 1 y el cumplimiento declarado de GDPR y Ley 09-08 deben verificarse en la documentacion del proveedor antes de usarlo con datos personales sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-asr-1.5
- Terminos de licencia: https://atlantica.ma/terms
- Atlantica Team: https://atlantica.ma
- Voice Playground: https://atlantica.ma/playground/voice
- Catalogo de modelos: https://atlantica.ma/models
- Documentacion de la API: https://atlantica.ma/api
- Registro CSA STAR: https://cloudsecurityalliance.org/star/registry/atlantica
- Los demas resultados de busqueda web encontrados (salon-atlantica.fr, atlantica.com, atlanticaagricola.com, atlanticabretagne.com) corresponden a entidades no relacionadas con el modelo y se descartan.
