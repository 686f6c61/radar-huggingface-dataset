# HyperionGrayAI/cybermodels-web-defense-2.4t

## Resumen

HyperionGrayAI/cybermodels-web-defense-2.4t es un adaptador LoRA (PEFT) especializado en seguridad defensiva de aplicaciones web, desarrollado por Hyperion Gray como parte de la familia Cybermodels v0.3. Se construye sobre el modelo base `hyperiongray/qwennifer-flash-2.4t` y afina su conocimiento en politicas de respuesta HTTP, cookies de sesion, cabeceras de cache, privacidad y configuracion de transporte en el navegador.

El adaptador se entrena con una tecnica propietaria denominada GPUless native averaged MeZO combinada con pTPU VNNI, con adaptacion sparse de rango 4 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. El repositorio incluye el adaptador en safetensors, la configuracion PEFT, un indice SQLite FTS5 de referencia offline, resultados de evaluacion held-out y metadatos de procedencia.

Su relevancia radica en la combinacion de un alcance estrictamente defensivo con evaluacion RAG integrada: el modelo esta pensado para complementarse con recuperacion documental (FTS5) y obtener respuestas tecnicas verificables sobre hardening web, con licencia Apache 2.0 y despliegue ligero al ser un adaptador LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base `hyperiongray/qwennifer-flash-2.4t`; rango 4 con adaptacion sparse en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 2,4 T segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), mas `adapter_config.json`, `references.sqlite`, `eval/scores.json`, `release.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 aplicado sobre un modelo base denominado `qwennifer-flash-2.4t`, con adaptacion sparse especifica sobre la capa `lm_head`. El entrenamiento emplea una tecnica descrita por el autor como GPUless native averaged MeZO (zeroth-order optimization sin GPU) junto con pTPU VNNI, un esquema de aceleracion en CPU con instrucciones VNNI. El proceso garantiza ausencia de fuga de pasajes entre los splits de entrenamiento y evaluacion (zero passage leakage).

El alcance tematico es estrictamente defensivo: politicas de respuesta HTTP orientadas al navegador, cookies de sesion, caching, privacidad y ajustes de transporte. El repositorio incluye un indice SQLite FTS5 de referencia offline que permite construir un pipeline RAG local sin dependencias externas, lo que refuerza la orientacion a respuestas tecnicas verificables.

## Capacidades

- Generacion de texto tecnico en ingles sobre seguridad defensiva de aplicaciones web.
- Respuestas sobre politicas HTTP, cabeceras de seguridad, cookies de sesion, caching y transporte.
- Integracion con recuperacion documental mediante el indice FTS5 incluido (patron RAG local).
- Especializacion en conocimiento de seguridad defensiva y sistemas, con alcance acotado por diseno.
- Soporte de despliegue ligero en CPU gracias al entrenamiento GPUless y a la naturaleza LoRA del adaptador.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de cabeceras HTTP: el modelo puede responder preguntas sobre configuracion de cabeceras como Content-Security-Policy, HSTS o X-Frame-Options, apoyandose en el indice FTS5 de referencia para citar politicas concretas.
- Revision de configuracion de cookies: util para consultar atributos Secure, HttpOnly, SameSite y su impacto en la seguridad de sesiones, con respuestas grounded en la base documental incluida.
- Politicas de caching y privacidad: permite generar recomendaciones sobre Cache-Control, Vary y cabeceras relacionadas con privacidad en respuestas orientadas a navegador.
- Asistente interno para equipos de desarrollo: integrado en un pipeline RAG local (FTS5 + adaptador LoRA) para consultar guias de hardening sin salida a servicios externos, gracias a la naturaleza offline del indice.
- Formacion y documentacion tecnica: generacion de explicaciones sobre transporte seguro (TLS, redirecciones, HSTS) dentro de material formativo de seguridad defensiva.
- Base para pipelines de evaluacion de configuracion web: el adaptador puede combinarse con el modelo base para tareas de analisis de politicas de respuesta en revisiones automatizadas, siempre con validacion humana.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion held-out sin fuga de pasajes entre entrenamiento y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 121 | 38,84 % | 39,67 % | 4,222 | 4,034 |
| Con recuperacion FTS5 (`test-rag`) | 322 | 70,81 % | 70,81 % | 1,816 | 1,750 |

La mejora del adaptador LoRA es marginal en Top-1 y moderada en NLL; el mayor salto de rendimiento proviene de la recuperacion FTS5 (+32 puntos porcentuales de Top-1 frente a la condicion sin retrieval).

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un adaptador LoRA sobre un modelo base de 2,4 T (segun su nombre), el requisito real depende del despliegue del modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo en modo GPUless (CPU con pTPU VNNI), lo que sugiere viabilidad de inferencia en CPU.
- Cabe en GPU consumer: no disponible; depende del modelo base, no del adaptador.
- Opciones de despliegue: PEFT (libreria declarada en el repo); despliegue completo del modelo base con vLLM, llama.cpp, Ollama o TGI: no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa fiable. El modelo se posiciona como adaptador LoRA especializado en seguridad defensiva web sobre `qwennifer-flash-2.4t`, categoria para la que no hay alternativas documentadas en el material disponible.

## Limitaciones y advertencias

- Alcance estrictamente defensivo: el modelo no esta orientado a tareas ofensivas ni a conocimiento general fuera de seguridad defensiva y sistemas.
- Solo ingles: el modelo no soporta castellano ni otros idiomas segun los metadatos.
- Mejora marginal del adaptador sin RAG: en `test-closed` la mejora Top-1 es de menos de un punto porcentual; el rendimiento depende fuertemente de la recuperacion FTS5.
- Riesgo de alucinacion en preguntas fuera del dominio o sin contexto recuperado; se recomienda usar siempre con el indice FTS5 y validacion humana.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `qwennifer-flash-2.4t` puede tener condiciones propias no detalladas en la informacion disponible; conviene verificarlas antes de produccion.
- Longitud de contexto, cuantizaciones y requisitos de hardware no documentados: cualquier despliegue en produccion requiere evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-web-defense-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
