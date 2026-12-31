# atlantica/atlantica-1.5

## Resumen

Atlantica 1.5 (`atlantica-1.5`) es un modelo de generacion de texto desarrollado por Atlantica Team, presentado como el LLM soberano marroqui de referencia para darija (en escritura arabiga y arabizi), tamazight (neo-tifinagh IRCAM, latino y arabigo), hassaniya, arabe estandar moderno, frances e ingles. El modelo se distribuye y consume principalmente como servicio gestionado a traves de la API compatible con OpenAI en `https://api.atlantica.ma/v1` y como modelo de chat por defecto de esa API.

Su relevancia radica en tres caracteristicas diferenciales: esfuerzo de razonamiento configurable (`reasoning_effort` con niveles `none`, `low`, `medium`, `high`, `xhigh` y alias `fast`, `balanced`, `deep`), integracion de un sistema de RAG marroqui (Moroccan RAG v0.7) con citas estructuradas de fuentes (`X-Atlantica-Citations`) y espacios de nombres privados por organizacion, y un regimen de Zero Data Retention con cumplimiento declarado de CSA STAR Level 1, GDPR y la Ley marroqui 09-08.

La ficha tecnica publica no detalla arquitectura, numero de parametros ni longitud de contexto, por lo que esos datos se marcan como no disponibles. El precio del servicio es de 5 MAD por millon de tokens de entrada y 18 MAD por millon de tokens de salida, con prepago en dirhams.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ary (darija), zgh, tzm, shi, rif, mey (variantes de tamazight y hassaniya), ar, fr, en |
| Licencia | atlantica-terms (licencia propietaria de Atlantica; enlace: https://atlantica.ma/terms) |
| Formato de pesos | no disponible (el modelo se consume via API compatible con OpenAI) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (tipo de transformer, si es denso o MoE, atencion lineal, decodificacion especulativa ni cualquier otra innovacion interna), ni sobre el numero de parametros totales o activos, ni sobre la longitud de contexto soportada.

Tampoco se detallan los datos de entrenamiento: numero de tokens, composicion del corpus, tecnicas de alineacion (RLHF, DPO) o proceso de ajuste. La unica informacion relacionada con el entrenamiento es la politica de Zero Data Retention, que establece que las peticiones y respuestas de la API no se almacenan ni se usan para entrenamiento. Si se documenta una innovacion a nivel de producto: el esfuerzo de razonamiento configurable por peticion, que permite al usuario elegir entre modo sin razonamiento explicito y cuatro niveles crecientes de profundidad, y la integracion de RAG marroqui con citas estructuradas devueltas en la cabecera `X-Atlantica-Citations`.

## Capacidades

- Generacion de texto en nueve codigos linguisticos: darija (arabigo y arabizi), tamazight en tres sistemas de escritura (neo-tifinagh IRCAM, latino y arabigo), hassaniya, arabe estandar moderno, frances e ingles.
- Razonamiento configurable mediante el parametro `reasoning_effort`, con cinco niveles (`none`, `low`, `medium`, `high`, `xhigh`) y alias (`fast`, `balanced`, `deep`).
- Generacion aumentada por recuperacion (RAG) especifica para contexto marroqui: Moroccan RAG v0.7 con citas de fuentes estructuradas y posibilidad de espacios de nombres privados por organizacion.
- Modo chat mediante API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integracion con SDK existentes como el cliente oficial de OpenAI para Python.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multipaso: parcialmente cubierto por los niveles de esfuerzo de razonamiento, sin documentacion adicional.
- Capacidades de vision o audio: no disponibles.
- Zero Data Retention y cumplimiento declarado de CSA STAR Level 1, GDPR y Ley marroqui 09-08.

## Casos de uso

- Atencion al cliente en darija y arabe: el modelo puede gestionar conversaciones en darija escrita en arabigo o en arabizi, algo que la mayoria de LLM generalistas no cubren de forma fiable. Se integraria en un backend con la API compatible con OpenAI y un nivel de `reasoning_effort` bajo o medio para minimizar coste y latencia.
- Asistentes publicos para administracion marroqui: gracias a Moroccan RAG v0.7 y a las citas estructuradas en `X-Atlantica-Citations`, el modelo puede responder consultas sobre normativa o servicios marroquies adjuntando las fuentes utilizadas, lo que es requisito habitual en despliegues publicos.
- Preservacion y uso de lenguas minorizadas: generacion de contenido en tamazight (neo-tifinagh, latino y arabigo) y hassaniya para medios, educacion o aplicaciones culturales, aprovechando los codigos zgh, tzm, shi, rif y mey.
- Documentacion tecnica bilingue frances-arabe: redaccion y traduccion de manuales, contratos o notas tecnicas entre frances, arabe estandar y darija, un flujo comun en empresas marroquies con clientela mixta.
- Analisis de opinion y soporte en redes sociales: clasificacion y resumen de mensajes en arabizi y darija, donde los modelos entrenados principalmente en arabe estandar tienen un rendimiento limitado por la mezcla de frances y transliteracion.
- Despliegue con requisitos de privacidad: organizaciones que necesitan Zero Data Retention y espacios de nombres privados de RAG para documentos internos, con cumplimiento declarado de GDP R y Ley 09-08.
- Automatizacion de back-office con niveles de razonamiento altos: tareas de extraccion, comparacion y sintesis sobre documentos legales o administrativos usando `reasoning_effort="high"` o `"xhigh"` cuando la precision prima sobre el coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El modelo no publica pesos ni tamano de parametros; el acceso es exclusivamente mediante API gestionada.
- GPU recomendadas: no aplica, al consumirse como servicio en `https://api.atlantica.ma/v1`.
- Compatibilidad con GPU consumer: no disponible, dado que no hay pesos descargables en la informacion proporcionada.
- Opciones de despliegue: API compatible con OpenAI (endpoint `/v1/chat/completions`), accesible desde el SDK de OpenAI para Python. No se documentan despliegues locales con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El precio publicado es de 5 MAD por millon de tokens de entrada y 18 MAD por millon de tokens de salida, con prepago en dirhams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlantica 1.5 | no disponible | no disponible | ary, zgh, tzm, shi, rif, mey, ar, fr, en | atlantica-terms (propietaria) | API compatible con OpenAI |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la documentacion; las citas de Moroccan RAG mitigan el riesgo en consultas con base documental, pero no hay datos sobre su cobertura efectiva.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada, lo que impide planificar tareas de contexto largo. El modelo esta optimizado para variantes magrebies; su comportamiento fuera de los nueve codigos listados no esta documentado.
- Restricciones de licencia: licencia propietaria `atlantica-terms` (https://atlantica.ma/terms). Es obligatorio revisar los terminos antes de cualquier uso comercial, redistribucion o integracion en producto; no es una licencia open source.
- No hay pesos publicados ni datos de arquitectura o parametros, por lo que no es posible auditar el modelo ni desplegarlo en infraestructura propia.
- El precio se fija en MAD con prepago, lo que puede introducir friccion administrativa para organizaciones fuera de Marruecos.
- En produccion: no se documentan SLA, limites de tasa ni garantias de disponibilidad, ni resultados de benchmarks que permitan comparar su calidad con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-1.5
- Sitio de Atlantica Team: https://atlantica.ma
- Playground: https://atlantica.ma/playground
- Catalogo de modelos: https://atlantica.ma/models
- Documentacion de API: https://atlantica.ma/api
- Terminos de licencia: https://atlantica.ma/terms
- Registro CSA STAR de Atlantica: https://cloudsecurityalliance.org/star/registry/atlantica
