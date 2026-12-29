# ghaithazawi/baghdad-2006

## Resumen

Baghdad 2006 es un videojuego en primera persona desarrollado con Three.js r187, Vite y JavaScript en módulos ES, ambientado en Bagdad y Diyala durante 2006, el año en que Irak se sumió en una guerra civil sectaria. El jugador encarna sucesivamente a un soldado estadounidense, un teniente del Ejército iraquí y un sargento de la Policía iraquí, con reglas de enfrentamiento aplicadas de forma efectiva y civiles con nombre propio en lugar de objetivos genéricos.

El proyecto se publica en el repositorio de Hugging Face `ghaithazawi/baghdad-2006` (7,7 GB), con 0 descargas y 0 likes en el momento de la consulta, creado el 8 de diciembre de 2026 y actualizado el 24 de diciembre de 2026. No es un modelo de inteligencia artificial: la model card describe un juego con siete capítulos cronológicos, once vehículos conducibles, 75 personajes distintos, 634 líneas de voz en 94 voces y 3.204 grabaciones de audio, además de un modo multijugador con Team Deathmatch y Free-for-all sobre tres mapas basados en trazados reales de Bagdad extraídos de OpenStreetMap.

Su relevancia actual es documental y técnica: demuestra cómo un proyecto web puro (Three.js + Vite, sin motores nativos) puede abordar un juego en primera persona con IA de combate, física vehicular y contenido histórico sensible. No obstante, al no proporcionar pesos, arquitectura ni datos de entrenamiento, no existe información para evaluarlo como modelo de lenguaje o de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene un videojuego en JavaScript con Three.js r187 y Vite, no un modelo de IA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y arabe (interfaz y subtitulos en arabe con direccion derecha-izquierda conmutables con ingles; voces en arabe coloquial iraqui e ingles estadounidense) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio ocupa 7,7 GB; el contenido es codigo, recursos y documentacion del juego) |

## Arquitectura y entrenamiento

No disponible. La model card no describe ninguna arquitectura de red neuronal, conjunto de datos de entrenamiento, proceso de ajuste (RLHF, DPO u otros) ni innovacion en inferencia. El unico detalle tecnico de construccion es que el juego se implementa con Three.js r187, Vite y JavaScript con modulos ES sin transpilacion a otros lenguajes.

Los elementos tecnicos documentados pertenecen al propio juego: siete capitulos cronologicos de enero a octubre de 2006 con continuidad de decisiones entre capitulos y epilogo; guardado automatico por puntos de control con F5 y F9; once vehiculos con modelo fisico propio (cuerpo, cabina, motor, caja de cambios, peso, muelles, agarre, combustible, blindaje y sonido); IA de fuego y maniobra con supresion, flanqueo y refuerzos en pickup; movimiento al estilo warzone con deslizamiento, salto, escalada hasta 2 m y escalonado automatico de bordillos y escalones de hasta 45 cm; 75 personajes con rasgos y vestimenta de 2006; y audio de 634 lineas en 94 voces.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas: no disponible (no es un modelo de lenguaje).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: interfaz y subtitulos en arabe con conmutacion a ingles; doblaje en arabe coloquial iraqui para personajes iraquies e ingles estadounidense para los estadounidenses.
- Vision por computador: no disponible.
- Contenido jugable: siete capitulos con tres perspectivas, todos desbloqueados desde el inicio y con briefing que indica las decisiones previas asumidas.
- Reglas de enfrentamiento aplicadas por el juego: gritar, senalar, disparos de advertencia, fuego de inhabilitacion y solo despues fuego letal; los civiles heridos se nombran en la revision posterior a la accion.
- Detencion en lugar de abatimiento: los combatientes pueden rendirse y los detenidos esposados y las casas registradas generan inteligencia que abre mejores desenlaces.
- Conduccion de once vehiculos, incluidos Humvee y Ford F-350 del Ejercito iraqui con ametralladora operable, y taxis Chevrolet Caprice de Bagdad.
- Multijugador: Team Deathmatch y Free-for-all en tres mapas (Al-Mutanabbi Street, Haifa Street y la cuadricula de Sadr City) a partir de trazados reales de OpenStreetMap, con seis facciones.
- Opciones de pantalla: pantalla completa o ventana, lista de resoluciones de la pantalla o ancho y alto personalizados.

## Casos de uso

- Estudio de narrativa interactiva sobre conflictos: los siete capitulos con continuidad de decisiones y epilogo permiten analizar como se transmiten las consecuencias de las decisiones en un conflicto sectario real.
- Simulacion y docencia sobre reglas de enfrentamiento: el juego aplica de forma efectiva la escalada de fuerza y registra los civiles afectados, lo que sirve para ilustrar el coste de las decisiones operativas.
- Investigacion historica y documental: los capitulos se apoyan en eventos reales (atentado de la mezquita de Samarra, Operacion Together Forward, ataques con mortero a las FOB) y en documentacion de vehiculos de 2006 (`docs/research/VEHICLES_2006.md`, `docs/research/VEHICLES_11.md`) y de procedencia de audio (`docs/research/AUDIO_PROVENANCE.md`).
- Desarrollo web con render 3D en el navegador: el proyecto es un caso practico de juego en primera persona con Three.js r187, Vite y modulos ES, con optica con imagen en imagen real, vision nocturna PVS-14 y resolucion configurable.
- Reconstruccion de entornos urbanos: los distritos de Bagdad y Diyala (mercado de Dora, Sadr City, Karrada, Adhamiya nocturna, palmerales cerca de Baqubah, Route Irish, FOB Falcon) se construyen a escala real a partir de fotografias, con rotulos en arabe legibles.
- Localizacion arabe-ingles: la interfaz y los subtitulos admiten direccion derecha-izquierda y conmutacion de idioma, un escenario util para probar flujos de localizacion en productos web.
- Educacion sobre conduccion y fisica vehicular: los once vehiculos con pesos, muelles, agarre, dano independiente en neumaticos, motor, deposito y cristales permiten experimentar con modelos fisicos simples en el navegador.
- Multijugador de pequeno formato: Team Deathmatch y Free-for-all sobre mapas derivados de OpenStreetMap con seis facciones ofrecen un entorno para evaluar netcode en JavaScript.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El proyecto no es un modelo de IA y la model card no incluye metricas de rendimiento, latencia, throughput ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos de modelo; 7,7 GB corresponden a codigo, recursos y documentacion del juego).
- GPU recomendadas: no disponible. Al ejecutarse en el navegador sobre Three.js, el rendimiento depende de la GPU del cliente, pero no se documentan requisitos minimos ni recomendados.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: cliente web servido estaticamente con Vite; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI porque no aplica.
- Latencia y throughput estimados: no disponible. La model card menciona completitud de rendering y ajuste ocular entre luz y sombra, pero sin cifras de fotogramas por segundo.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: carece de pesos, licencia declarada, idiomas de modelo y parametros; no debe considerarse equivalente a un LLM o a un modelo multimodal.
- Licencia no disponible: no se puede asumir uso comercial, modificacion ni redistribucion; el repositorio no declara condiciones de uso.
- Contenido sensible: el juego recrea un conflicto real de 2006 (guerra civil sectaria, atentado de la mezquita de Samarra, asesinatos de escuadrones de la muerte, ataques con mortero). Aunque la model card indica que las unidades y los personajes son ficticios y que no hay gore ni glorificacion, el material puede resultar ofensivo o perturbador para determinados publicos.
- Riesgo de simulacion de sesgos: la representacion de facciones, milicias y civiles puede reproducir marcos narrativos discutibles; no hay evaluacion independiente ni datos de validacion.
- Idiomas: la informacion solo menciona arabe coloquial iraqui e ingles estadounidense; no se documenta soporte para otros idiomas en texto o audio.
- Requisitos no documentados: no hay especificacion de navegadores compatibles, sistema operativo, memoria RAM ni GPU minima, lo que dificulta planificar produccion.
- Repositorio sin traccion: 0 descargas, 0 likes, pipeline no disponible y sin README de modelo convencional, por lo que no hay evidencia de mantenimiento ni de soporte.
- Texto de la model card cortado en la fuente: la seccion de multijugador termina de forma incompleta al mencionar las seis facciones, lo que deja la lista de facciones y detalles adicionales sin confirmar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ghaithazawi/baghdad-2006
- Documentacion citada en la model card: `docs/research/VEHICLES_2006.md`, `docs/research/VEHICLES_11.md`, `docs/research/AUDIO_PROVENANCE.md`
- No se han encontrado en la informacion disponible enlaces a paper, blog, repositorio de codigo fuente, demo ni pagina del autor.
