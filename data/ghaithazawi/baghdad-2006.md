# ghaithazawi/baghdad-2006

## Resumen

`ghaithazawi/baghdad-2006` es un repositorio publicado en Hugging Face cuyo contenido no es un modelo de inteligencia artificial, sino un videojuego en primera persona titulado "Baghdad 2006". El proyecto, atribuido al usuario `ghaithazawi`, recrea el bagdad de 2006 y la provincia de Diyala durante el año en que Irak se sumió en una guerra civil sectaria, y se juega desde tres perspectivas: un soldado estadounidense, un teniente del Ejército iraquí y un sargento de la Policía iraquí.

Técnicamente, la model card describe una aplicación web construida con Three.js r187, Vite y JavaScript con módulos ES, empaquetada además como aplicación de escritorio con Electron. Incluye siete capítulos cronológicos, reglas de enfrentamiento aplicadas por el propio juego, distritos procedurales de Bagdad y Diyala, IA táctica de cobertura y maniobra, 75 personajes distintos, audio en árabe dialectal iraquí y multijugador con mapas basados en OpenStreetMap.

Su relevancia en un contexto de IA open source es nula: el repositorio no contiene pesos, tokenizador, configuración de arquitectura ni pipeline de inferencia. El tamaño del repositorio (6,8 GB) corresponde a los recursos del juego (audio, texturas y binarios), no a parámetros de un modelo. Debe tratarse como un caso de repositorio mal clasificado en la plataforma, no como un modelo evaluable para despliegue.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de IA; videojuego en Three.js r187, Vite y JavaScript con módulos ES, empaquetado con Electron) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible como modelo; la interfaz del juego existe en inglés y árabe (RTL) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio ocupa 6,8 GB de recursos del juego) |

Otros metadatos del repositorio: ID `ghaithazawi/baghdad-2006`, autor `ghaithazawi`, etiqueta `region:us`, 0 descargas, 0 likes, creado el 2026-12-08 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. La model card documenta un motor de juego propio sobre Three.js r187 (renderizado WebGL), construido con Vite y empaquetado en JavaScript con módulos ES; la versión de escritorio se distribuye como aplicación Electron con salida portable `.exe` para Windows, con soporte también en Linux.

Los componentes técnicos descritos son de ingeniería de videojuego: generación procedural de distritos (Dora, Sadr City, Karrada, Adhamiya, huertos de palmeras cerca de Baqubah, Route Irish, FOB Falcon), IA de combate con supresión, flanqueo y refuerzos en pickup, sistema de movimiento estilo *warzone* sin resistencia (sprint táctico con medidor de ráfaga, slide, slide-cancel, dolphin dive, salto y encaje en bordes de hasta 2 m, escalada automática de bordillos y escalones de hasta 45 cm), ópticas con lente picture-in-picture real (ACOG, PSO-1 en SVD y Tabuk), punto rojo M68, visión nocturna PVS-14, iluminación de arma y sistema de lean. Los personajes son 75 modelos distintos con animaciones propias en pie, agachado y tumbado, con bloqueo de pies y agarre de arma a dos manos. El audio consta de 634 líneas con voz y 3.204 grabaciones en 94 voces, con adhan en la forma suní o chií según el distrito y ambiente construido solo con elementos iraquíes.

No se documenta ningún entrenamiento con RLHF, DPO ni datos de texto a gran escala, ni innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- No hay capacidades de generación de texto, razonamiento, código, matemáticas ni visión por computador propias de un modelo de lenguaje.
- El paquete sí implementa, como software de juego: siete capítulos cronológicos de enero a octubre de 2006 con persistencia de decisiones entre capítulos y epílogo.
- Reglas de enfrentamiento y escalada de fuerza aplicadas por el motor: aviso verbal, señales, disparos de advertencia, disparo incapacitante y, solo después, disparo letal; los civiles alcanzados aparecen con nombre en el informe posterior a la acción.
- Mecánicas de detención en lugar de baja: combatientes que se rinden, detenidos esposados y casas registradas que generan inteligencia con la que desbloquear mejores desenlaces.
- Distritos procedurales con fachadas que muestran habitaciones tras las ventanas, comercios, generadores, cableado, muros de protección y daños variables por distrito.
- IA de fuego y maniobra con refuerzos, y compañeros de escuadrón y socios iraquíes que siguen al jugador y avisan de contactos.
- Vehículos: torretas de Humvee con blindaje adicional (M2 / M240B con calentamiento de cañón), convoyes, inserciones y evacuación médica en UH-60, y vehículos civiles de la Bagdad de 2006 con matrículas iraquíes de formato nacional de 2001-2008 (dígitos árabes orientales y gobernación).
- Ciudad viva: casas de té con dominó y tawla, colas en el tanoor, vendedores con carro, fútbol infantil, taxis compartidos, palomas, perros y gatos callejeros, carros de burro, toque de queda nocturno.
- Interfaz árabe completa de derecha a izquierda y subtítulos, conmutables con el inglés en cualquier momento.
- Multijugador en la aplicación de escritorio: Team Deathmatch y Free-for-all en tres mapas basados en trazados reales de Bagdad (OpenStreetMap: Al-Mutanabbi Street, Haifa Street y la retícula de Sadr City), seis facciones y chat de voz peer-to-peer con push-to-talk, canal de equipo o de proximidad, silencio y volumen por jugador, sin grabación.
- Ayuda integrada: F1 muestra las asignaciones de teclas en vivo, los pasos de escalada de fuerza, las ROE y las señales de IED; notas de campo sobre cada control la primera vez que se usa.
- Ajustes de visualización: pantalla completa o ventana, resolución de la lista del monitor o ancho × alto personalizado.

## Casos de uso

- No aplica como modelo de IA para atención al cliente, generación de código, agentes, RAG, clasificación ni extracción de información: el repositorio no contiene pesos ni API de inferencia.
- Uso real documentado es como videojuego narrativo en primera persona sobre el conflicto iraquí de 2006, con tres protagonistas jugables y siete capítulos.
- Uso educativo o de divulgación histórica: los eventos de fondo (atentado de la mezquita de Samarra, Operación Together Forward, asesinatos de escuadrones de la muerte, ataques con mortero a las FOB) son reales aunque las unidades y personajes son ficticios, lo que permite presentar el conflicto con contexto documentado.
- Estudio de diseño de sistemas de moral en videojuegos: la escalada de fuerza obligatoria y la persecución de civiles con nombre propio en el informe posterior a la acción son un mecanismo evaluable de diseño de consecuencias.
- Estudio de generación procedural urbana en WebGL: los distritos de Bagdad y Diyala se generan en tiempo real con variación de daños, fachadas y mobiliario urbano sobre Three.js r187.
- Referencia para localización árabe RTL en aplicaciones web y de escritorio: la interfaz y los subtítulos se conmutan entre inglés y árabe con dirección de lectura correcta.
- Evaluación de multijugador peer-to-peer para portales/relays en LAN, con anuncio de partidas en red local y código de sala para juego online.
- Base para simulaciones de toma de decisiones tácticas en entornos sintéticos, si se desacoplara el motor de juego, aunque actualmente no ofrece API documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de IA en la información disponible. No existe información de MMLU, HumanEval, GSM8K ni métricas de inferencia porque el repositorio no contiene un modelo.

Únicos datos de rendimiento publicados en la model card: escalado con preajuste de calidad automático, resolución dinámica, culling por distancia y LOD, con el objetivo de funcionar desde gráficos integrados hasta GPUs de gama alta. No se aportan cifras de FPS ni de latencia.

## Requisitos de hardware

- No hay requisitos de VRAM ni de GPU para inferencia de modelos: el repositorio no contiene un modelo desplegable.
- Requisitos de ejecución del juego: el propio software escala con preajuste de calidad automático, resolución dinámica, culling y LOD, y la model card afirma que funciona desde gráficos integrados hasta GPUs de gama alta, sin cifras concretas.
- Distribución de escritorio: un `.exe` portable para Windows y versión para Linux (aplicación Electron), con soporte de pantalla completa F11 y ajustes persistentes.
- Despliegue de servidores de inferencia (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Multijugador: LAN con relé anunciado en la red local, juego online mediante código de sala o relé dedicado; la model card está truncada en la sección de puertos y cortafuegos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no existe categoría de modelos comparables porque el repositorio no contiene un modelo de IA. Como comparación de tipo de artefacto, se trata de un videojuego web/escritorio, no de un modelo con parámetros, contexto o licencia de pesos.

| Aspecto | ghaithazawi/baghdad-2006 | Modelos de IA de la misma plataforma |
|---|---|---|
| Tipo de artefacto | Videojuego (Three.js r187 + Electron) | Pesos de modelo de lenguaje o multimodal |
| Parámetros | No disponible | No aplica a este repositorio |
| Contexto | No disponible | No aplica a este repositorio |
| Licencia | No disponible | No disponible en este repositorio |
| Despliegue | Ejecutable de escritorio, navegador, LAN/online | vLLM, llama.cpp, TGI, Ollama |

## Limitaciones y advertencias

- El repositorio está mal clasificado en Hugging Face: no contiene un modelo de IA, por lo que no puede descargarse ni usarse como tal en pipelines de inferencia.
- La licencia no está especificada en los metadatos ni en la model card, lo que supone un riesgo legal para cualquier reutilización de los recursos (audio, texturas, voz).
- La model card contiene afirmaciones sobre investigación y procedencia documentadas en rutas del repo (`docs/research/VEHICLES_2006.md`, `docs/research/AUDIO_PROVENANCE.md`, `docs/MULTIPLAYER.md`) que no pueden verificarse desde los metadatos pública de Hugging Face.
- El texto de la model card está truncado en la sección de ejecución de la aplicación de escritorio (puertos y cortafuegos), por lo que las instrucciones de red están incompletas.
- El contenido aborda hechos violentos reales de la guerra de Irak en 2006; la model card indica que las unidades y personajes son ficticios y que la violencia se muestra sin gore ni glorificación, pero conviene advertir a audiencias sensibles.
- 0 descargas y 0 likes indican ausencia de validación comunitaria; el proyecto no ha sido auditado por terceros en la plataforma.
- Riesgo de alucinación: no aplica, no hay un modelo generativo. Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/ghaithazawi/baghdad-2006
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
