# hjhhmk/aiden-bot-source

## Resumen

NEXORA (publicado en Hugging Face bajo el identificador `hjhhmk/aiden-bot-source`) no es un modelo de lenguaje, sino un proyecto de bot para Discord escrito en JavaScript/Node.js. El repositorio contiene el codigo fuente de un sistema bilingue arabe-ingles que integra moderacion automatica, sistema de tiquets con transcripciones web, economia interna con tienda de roles, generacion de tarjetas graficas (rango y bienvenida) y un panel de control web con simulador de Discord. El autor declara haberlo construido desde cero tomando como referencia funcional proyectos como ProBot, Wick, AtlantaBot, TicketTool y Unbelievaboat.

El paquete ocupa aproximadamente 0,1 GB e incluye artefactos de despliegue (Dockerfile, `koyeb.yaml`, `render.yaml`, `fly.toml`) pensados para ejecutarse en plataformas gratuitas como Koyeb, Wispbyte, Render o Fly.io. No incluye pesos de red neuronal, tokenizador, configuracion de transformers ni ningun artefacto propio de un modelo de IA; el pipeline, los idiomas y la licencia no estan declarados en la model card.

Dado que no se trata de un modelo fundacional ni de un modelo ajustado, esta ficha documenta el contenido real del repositorio y marca de forma explicita como "no disponible" cualquier parametro propio de un modelo de lenguaje (arquitectura, parametros, contexto, cuantizacion, benchmarks). Cualquier evaluacion como modelo de IA resulta inaplicable con la informacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene una aplicacion Node.js, no un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible como modelo; la interfaz del bot es bilingue arabe-ingles segun la model card |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo contiene codigo fuente JS y assets PNG/GIF; ~0,1 GB) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El repositorio es una aplicacion de servidor Node.js que se ejecuta con `npm install` y `npm start`, expone un panel web en el puerto 3000 e incluye un `Dockerfile` y manifiestos de despliegue para Koyeb, Render, Fly.io y Wispbyte. La model card describe modulos funcionales: monitorizacion de audit logs para anti-raid y anti-nuke, sistema de tiquets con archivado HTML en rutas `/transcripts/TKT-...`, motor de renderizado de imagenes basado en `@resvg/resvg-js` con la fuente Cairo para soporte arabe, y un endpoint de salud `/api/health`.

El unico componente con relevancia tecnica cercana a IA es la integracion con la API de Discord para subir emojis de aplicacion automaticamente y la generacion de tarjetas PNG en tiempo de ejecucion, con un consumo de memoria declarado inferior a 120 MB. No se documentan datasets, tokens de entrenamiento, RLHF, DPO ni ninguna innovacion de inferencia (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Automatizacion de moderacion en Discord: monitorizacion de audit logs, bloqueo de baneos masivos, borrado de canales y roles, filtro de invitaciones y spam, y comando de bloqueo de emergencia `/antinuke lockdown`.
- Sistema de tiquets multi-categoria con menu desplegable, reclamacion por parte del staff y transcripcion completa accesible via web.
- Economia interna: monedero, caja fuerte, salario diario con racha, tienda de roles y minijuegos interactivos (buscaminas 4x4, maquina tragaperras, trivia).
- Generacion de imagenes: tarjetas de rango y de bienvenida en PNG con soporte tipografico arabe e ingles.
- Panel de control web con simulador de Discord, estudio de previsualizacion de tarjetas, explorador de comandos y estudio de emojis.
- Vinculacion de token de Discord desde la interfaz web y sincronizacion automatica de emojis de aplicacion.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento, porque no es un modelo de lenguaje.

## Casos de uso

- Gestion de comunidades de Discord en comunidades arabohablantes: el bot cubre moderacion, tiquets y economia en una sola instancia, lo que reduce el numero de bots a desplegar y simplifica la administracion.
- Moderacion reactiva ante raids: la monitorizacion de audit logs permite reaccionar ante baneos masivos o borrado de canales en segundos, con un comando de bloqueo total para contener incidentes.
- Soporte al usuario mediante tiquets: el flujo de apertura por menu, reclamacion por staff y transcripcion web encaja en equipos de soporte que necesitan trazabilidad de conversaciones.
- Gamificacion de comunidad: la economia con salario diario, tienda de roles y minijuegos sirve para incentivar la participacion en servidores de creadores o comunidades de estudio.
- Despliegue en infraestructura gratuita: los manifiestos incluidos permiten ejecutar el bot 24/7 en Koyeb (plan Hobby), Wispbyte, Render o Fly.io sin coste, util para proyectos personales o pruebas de concepto.
- Personalizacion grafica sin servicios externos: la generacion local de tarjetas PNG con `@resvg/resvg-js` evita depender de APIs de terceros para imagenes de bienvenida o rango.
- Base para desarrollo propio: al ser codigo fuente, un equipo puede forkearlo y adaptar los modulos de moderacion o economia a sus necesidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de red neuronal.
- Memoria RAM: la model card declara menos de 120 MB para el motor de renderizado de tarjetas; el consumo total del proceso Node.js no se especifica.
- CPU: suficiente para ejecutar Node.js y el renderizado con `@resvg/resvg-js`; no se declaran requisitos minimos.
- GPU: no necesaria.
- Despliegue: ejecucion local con `npm install` y `npm start`, o contenedor Docker en Koyeb, Wispbyte, Render o Fly.io. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA, por lo que no existe comparacion con modelos de lenguaje. Como referencia funcional, la model card cita ProBot, Wick, AtlantaBot, TicketTool y Unbelievaboat, pero no se aportan datos comparativos de parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no puede usarse para generacion de texto, razonamiento, codigo ni ninguna tarea de NLP.
- La licencia no esta declarada; no hay autorizacion explicita para uso comercial ni para redistribucion. Conviene contactar con el autor antes de reutilizar el codigo en produccion.
- El pipeline, los idiomas y los tags de Hugging Face son practicamente inexistentes (`region:us` como unico tag), lo que dificulta la trazabilidad y el versionado.
- El proyecto depende de la API de Discord y de un token de bot; la seguridad del token y de los permisos otorgados es responsabilidad del operador.
- La model card esta redactada integramente en arabe e ingles; no hay documentacion en castellano ni en otros idiomas.
- No se documentan pruebas, cobertura, auditoria de seguridad ni historial de cambios, lo que limita la confianza para despliegues en comunidades grandes.
- El uso de plataformas gratuitas (Koyeb Hobby, Wispbyte) puede implicar limites de recursos, suspensiones o cambios de politica que afecten a la disponibilidad.
- No hay evidencia de mantenimiento activo mas alla de la fecha de actualizacion del repositorio (2026-12-04).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hjhhmk/aiden-bot-source
- Koyeb: https://app.koyeb.com
- Wispbyte: https://wispbyte.com
- Render: https://render.com
- Fly.io: https://fly.io
- Documentacion de Discord Developers (API de emojis de aplicacion y audit logs): https://discord.com/developers/docs
- `@resvg/resvg-js`: https://github.com/thx/resvg-js
