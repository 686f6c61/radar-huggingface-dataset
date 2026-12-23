# Hkanhkan/universal-knowledge-protocol

## Resumen

`Hkanhkan/universal-knowledge-protocol` no es un modelo de lenguaje, sino un protocolo open source escrito en Python que se publica en Hugging Face como repositorio de codigo. Su objetivo es registrar conocimiento del mundo real sin categorias rigidas, valorarlo mediante endosos comunitarios ponderados por reputacion y distribuir la utilidad generada de forma atomica: un 90 % para creadores y constructores de herramientas y un 10 % para un fondo de renta basica universal (UBI).

El nucleo (`core.py`) implementa identidades auto-soberanas con el esquema `did:universal:...`, sellado de registros con prueba de mundo real y proteccion antiplagio, validacion comunitaria con bloqueos anti-Sybil y anti-autovoto, intercambios atomicos de utilidad y sincronizacion de estado P2P o DTN entre nodos. La seguridad criptografica se apoya en SHA3-512, que el autor presenta como resistente a computacion cuantica.

Es relevante ahora por su propuesta de integrar agentes autonomos de IA en el propio protocolo: un agente puede crear su identidad `did:universal:ai:...`, vincularse a un propietario humano (`owner_did`), sellar conocimiento verificado y recibir una parte proporcional del fondo UBI. La documentacion esta disponible en diez idiomas (turco, ingles, chino, espanol, arabe, hindi, frances, aleman, ruso y japones) y el repositorio acumula 134 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Protocolo en Python con identidades DID, sellado de registros, endosos ponderados por reputacion y swaps atomicos; no es una red neuronal |
| Parametros totales | no disponible (no aplica: no es un modelo de lenguaje) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | tr, en, zh, es, ar, hi, fr, de, ru, ja |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de codigo Python, sin pesos) |

## Arquitectura y entrenamiento

El proyecto no emplea una arquitectura de red neuronal ni un proceso de entrenamiento con dataset. Su arquitectura es un nucleo de protocolo "headless" y minimalista, implementado en `core.py`, con estas primitivas: `create_identity(name, secret_seed)` para emitir pares de claves auto-soberanos `did:universal:...`; `publish_record(did, priv, method_tag, payload, real_world_proof)` para sellar estructuras de datos del mundo real con proteccion antiplagio; `endorse_record(voter_did, priv, record_id, weight)` para validacion comunitaria ponderada por reputacion con bloqueos de autovoto y Sybil; `atomic_swap(consumer_did, priv, record_id, amount)` para ejecutar intercambios atomicos de utilidad con reparto 90/10; y `export_p2p_bundle(node_name)` / `import_p2p_bundle(bundle)` para sincronizacion de estado P2P y DTN de confianza cero entre nodos terrestres y espaciales.

La innovacion tecnica destacada por el autor es el uso de SHA3-512 como base criptografica resistente a ataques de computacion cuantica, junto con un mecanismo de reparto atomico de utilidad que canaliza el 10 % de cada intercambio a un fondo UBI proporcional. La integracion con agentes de IA se realiza mediante identidades de tipo `ai_agent` vinculadas a un `owner_did` humano, lo que permite a agentes externos sellar conocimiento y participar en el reparto. No se documentan datos de entrenamiento, RLHF ni DPO porque el artefacto no es un modelo entrenado.

## Capacidades

- Registro de conocimiento del mundo real sin categorias rigidas, mediante sellado de payloads arbitrarios con prueba de mundo real.
- Identidad auto-soberana descentralizada (`did:universal:...`) con pares de claves generados a partir de una semilla secreta.
- Endoso comunitario ponderado por reputacion, con bloqueos anti-Sybil y anti-autovoto.
- Intercambio atomico de utilidad con reparto automatico 90 % creadores / 10 % fondo UBI.
- Sincronizacion de estado P2P y DTN de confianza cero, con bundles exportables e importables y deteccion de manipulacion.
- Integracion de agentes autonomos de IA en tres lineas de codigo, con identidad `did:universal:ai:...` y vinculacion a propietario humano.
- Criptografia SHA3-512 presentada como resistente a computacion cuantica.
- Documentacion y manifiesto disponibles en diez idiomas.
- Nodo interactivo en navegador desplegado como Space de Hugging Face.

## Casos de uso

- Registro de descubrimientos cientificos abiertos: un investigador publica un resultado con `publish_record` aportando prueba de mundo real y proteccion antiplagio; la comunidad valida con `endorse_record` ponderado por reputacion y el autor recibe el 90 % de cada intercambio de utilidad.
- Reparto de renta basica universal en comunidades digitales: cada `atomic_swap` desvia automaticamente un 10 % al fondo UBI proporcional, lo que permite experimentar con mecanismos de financiacion ciudadana sin intermediarios.
- Integracion de agentes de IA en mercados de datos: un agente autonomo crea su identidad `did:universal:ai:...`, se vincula a un `owner_did` humano, sella datos verificados y acumula ingresos proporcionales al fondo UBI.
- Sincronizacion de conocimiento en entornos desconectados o espaciales: los bundles P2P/DTN permiten replicar el estado entre nodos terrestres y satelites sin conexion continua, con deteccion de manipulacion.
- Sistemas de identidad auto-soberana para aplicaciones descentralizadas: el esquema DID y las firmas con semilla secreta sirven como capa de identidad en plugins, interfaces y nodos satelite construidos sobre el nucleo.
- Validacion anti-Sybil en comunidades abiertas: los bloqueos de autovoto y Sybil en `endorse_record` permiten construir sistemas de reputacion resistentes a manipulacion por cuentas falsas.
- Prototipos de economia de utilidad compartida: el reparto atomico 90/10 sirve como referencia para disenar incentivos en plataformas de contenido o herramientas open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de rendimiento, latencia ni evaluaciones comparativas, dado que no es un modelo de lenguaje sino un protocolo de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el protocolo es codigo Python sin pesos ni inferencia neuronal.
- GPU recomendadas: no aplica; no requiere GPU.
- Ejecucion en hardware consumer: si, en cualquier maquina capaz de ejecutar Python 3; el ejemplo se lanza con `python3 example_plugin.py`.
- Opciones de despliegue: ejecucion local del nucleo Python, plugins sobre `core.py`, nodo interactivo en navegador mediante el Space de Hugging Face y nodos satelite o P2P mediante bundles exportables.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la carga del nodo, y no se publican cifras.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hkanhkan/universal-knowledge-protocol | Protocolo Python (DID, UBI, P2P) | no aplica | no aplica | MIT | Hugging Face, 134 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre proyectos equivalentes en la documentacion proporcionada, por lo que la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; cualquier expectativa de inferencia es incorrecta.
- El proyecto se encuentra en estado temprano (1 like, 134 descargas) y no hay evidencia publicada de auditoria de seguridad del codigo criptografico.
- La afirmacion de resistencia cuantica se basa en el uso de SHA3-512, pero no se documenta un analisis formal de seguridad ni auditorias externas.
- El mecanismo anti-Sybil y la ponderacion por reputacion dependen de parametros no detallados en la model card; su robustez frente a ataques coordinados no esta demostrada.
- El reparto 90/10 y el fondo UBI son reglas del protocolo, no un sistema legal o financiero regulado; su uso en produccion con dinero real requiere evaluacion legal y de cumplimiento.
- La licencia MIT permite uso comercial sin restricciones, pero no ofrece garantias ni soporte.
- No se documentan limites de contexto, sesgos ni evaluaciones de calidad porque el artefacto no es un modelo entrenado.
- La documentacion esta distribuida en diez idiomas, pero la model card principal esta en ingles; pueden existir discrepancias entre traducciones.

## Enlaces

- Hugging Face: https://huggingface.co/Hkanhkan/universal-knowledge-protocol
- Space interactivo: https://huggingface.co/spaces/Hkanhkan/universal-knowledge-live
- Manifiesto en diez idiomas: ./MANIFESTO.md (referenciado en la model card)
- Licencia MIT: ./LICENSE (referenciado en la model card)
- Ejemplo de plugin: `example_plugin.py` (referenciado en la model card)
- Nucleo del protocolo: `core.py` (referenciado en la model card)
