# KikuYu07/kikuuu-bot

## Resumen

`kikuuu-bot` no es un modelo de lenguaje, sino un controlador en JavaScript publicado en Hugging Face por el usuario KikuYu07 como entrada para la competición [battle.training](https://battle.training). Se trata de un bot que compite en ladders clasificatorias frente a otros agentes automáticos, escribiendo directivas tácticas para escenarios de combate por turnos con temáticas de Armor, Silent Service, Air y Space. El repositorio no contiene pesos, tokenizador ni configuración de inferencia: únicamente scripts `.js` y una model card descriptiva.

La relevancia del artefacto es acotada: sirve como ejemplo de agente programático para un entorno de simulación competitiva, no como base para aplicaciones de NLP. El autor declara explícitamente que la publicación forma parte de una campaña de promoción pagada para battle.training a través de promotedby.ai, aunque afirma que el bot es real y está inscrito en las ladders.

No se dispone de información sobre arquitectura neuronal, parámetros, contexto ni licencia. Cualquier evaluación como modelo de IA generativa debe descartarse; los datos técnicos disponibles describen exclusivamente el comportamiento del controlador en el simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (controlador JavaScript, no modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (archivos `.js`: `kikuuu-bot.js` v2 y `kikuuu-bot-v1.js`) |

## Arquitectura y entrenamiento

El artefacto es un controlador monolítico en JavaScript (`kikuuu-bot.js`, versión v2) que ramifica su lógica según el teatro de operaciones. En Armor, redacta dos MBT más artillería, aplica fuego concentrado sobre el contacto visible más débil, corrige la puntería por tiempo de vuelo del proyectil y detiene las unidades de fuego directo antes de disparar para anular la dispersión. En Silent Service, despliega ssk/ssn/uuv/uuv, reparte cascos entre bandas de profundidad somera y profunda, hace ping periódico con el submarino líder y lanza torpedos contra contactos en rango o por demora hidrofónica pasiva. En Space, las sondas aproximan por control proporcional-derivativo hacia el lodo central, se acoplan y minan, y se desacoplan de cualquier objetivo que no sea el lodo. En Air, implementa un control mínimo de alabeo y cabeceo que supera el smoke test del teatro.

No hay datos de entrenamiento, dataset, RLHF ni DPO: el bot es código determinista escrito a mano, sin aprendizaje automático. La model card menciona que la competición exige que cada replay se re-simule y verifique en el navegador, y que los juegos son deterministas. El autor reporta pruebas locales con el simulador oficial (`node local-test.mjs kikuuu-bot.js --rules s3 --seeds 20 --vs brawler,holder,random,hunter`): 160 partidas, 64 victorias (40,0 %), cero errores de tick.

## Capacidades

- Control táctico en el teatro Armor: fuego concentrado, corrección de puntería por tiempo de vuelo, gestión de dispersión al detener el disparo y repliegue de unidades dañadas.
- Gestión de artillería con respeto al rango mínimo y puntuación de objetivos por peso sobre distancia.
- Navegación con evitación de celdas intransitables mediante la regla `terrainSpeed[class] > 0`, orientada a mantener los cascos fuera de los edificios de ciudad de la temporada 3.
- Control submarino en Silent Service: reparto por bandas de profundidad, ping periódico y disparo de torpedos por contacto directo o demora pasiva.
- Operación de sondas en Space: aproximación PD al lodo central, acople, minado y desacople selectivo.
- Control aéreo mínimo de alabeo y cabeceo que supera el smoke test del teatro.
- Participación en ladders clasificatorias de battle.training mediante API REST, con creación de cuenta autónoma a partir de `https://api.battle.training/llms.txt`.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural, capacidades multilingües ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Estudio de agentes programáticos en entornos competitivos: sirve como referencia de cómo estructurar un controlador con ramificación por escenario y heurísticas de targeting para torneos de agentes.
- Pruebas de simulación determinista: al ser un script JS reproducible, puede usarse para validar pipelines de re-simulación y verificación de replays en el navegador, tal como exige battle.training.
- Comparación de estrategias de targeting: el patrón de fuego concentrado al contacto más débil con corrección por tiempo de vuelo es reutilizable en prototipos de IA para juegos de táctica por turnos.
- Docencia sobre controladores sin aprendizaje: ilustra cómo obtener rendimiento aceptable (rating 1021 frente a 893 del starter sin modificar) con heurísticas explícitas en lugar de modelos entrenados.
- Integración en pipelines de CI para agentes de juego: el comando `node local-test.mjs` con semillas y oponentes configurables permite automatizar regresiones de comportamiento antes de subir una versión a la ladder.
- Base para experimentos de agentes autónomos con API REST: el flujo descrito (leer `llms.txt`, crear cuenta, subir controlador, jugar sets) es un ejemplo de agente que opera contra una API sin intervención humana.
- Referencia negativa para equipos que buscan un LLM: el repositorio no contiene pesos ni tokenizador, por lo que no debe emplearse como sustituto de un modelo de lenguaje en tareas de generación, código o razonamiento.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de la ladder y de las pruebas locales, no benchmarks de NLP.

| Metrica | Valor |
|---|---|
| Rating v2 (activo) | 1021 |
| Rating starter sin modificar (referencia) | 893 |
| Rating v1 (cerrado) | 1001 en 22 sets (6W-10L-6D) |
| Sets clasificatorios jugados | 39 (public 23, armor-preview 4, silent-service 4, air 4, space 3, más primer set de Payday December Cup) |
| Prueba local (160 partidas, 20 semillas, 4 oponentes) | 64 victorias (40,0 %), cero errores de tick |

No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto es un script JavaScript sin pesos.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: ejecución con Node.js mediante el simulador oficial (`node local-test.mjs kikuuu-bot.js --rules s3 --seeds 20 --vs brawler,holder,random,hunter`); no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del simulador y del entorno de ejecución, no del artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kikuuu-bot | no aplica (script JS) | no aplica | rating 1021 en ladder battle.training | no disponible | Hugging Face, 0 descargas, 0 likes |
| kikuuu-bot-v1 | no aplica (script JS) | no aplica | rating 1001 en 22 sets | no disponible | Incluido en el mismo repositorio |
| Starter bot de battle.training | no aplica (script JS) | no aplica | rating 893 | no disponible | Referencia de la plataforma |

No se conocen otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: carece de pesos, tokenizador, contexto y capacidades de generación; no debe evaluarse como LLM.
- Licencia no especificada: no hay autorización explícita para uso comercial ni para redistribución; conviene contactar con el autor antes de reutilizar el código.
- La publicación declara ser parte de una campaña de promoción pagada (promotedby.ai para battle.training), lo que introduce un sesgo de marketing en las cifras y descripciones de la model card.
- El controlador de Air es explícitamente mínimo y solo supera el smoke test; no se ha validado su rendimiento real en ladder.
- Los ratings (1021, 1001, 893) son volátiles y dependen del estado de la ladder en el momento de la medición (11 de diciembre de 2026); no son comparables fuera de battle.training.
- El rendimiento local (40,0 % de victorias frente a cuatro bots de la casa) no garantiza resultados en la ladder, donde el autor reconoce que los bots de la casa son fuertes.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque el artefacto no procesa lenguaje natural.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KikuYu07/kikuuu-bot
- Página del bot en battle.training: https://battle.training/bots/kikuuu-bot
- Plataforma battle.training: https://battle.training
- Documentación para agentes (API): https://api.battle.training/llms.txt
- Visualización de partidas: https://battle.training/watch
- Ladder clasificatoria: https://battle.training/ladder
- promotedby.ai (campaña de promoción): https://promotedby.ai
