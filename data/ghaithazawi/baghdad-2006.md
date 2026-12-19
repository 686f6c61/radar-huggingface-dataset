# ghaithazawi/baghdad-2006

## Resumen

`ghaithazawi/baghdad-2006` no es un modelo de lenguaje ni un modelo de IA: el repositorio de Hugging Face contiene el código fuente y los recursos de un videojuego en primera persona llamado *Baghdad 2006*, ambientado en Irak durante 2006. El proyecto está desarrollado por el usuario `ghaithazawi` y se distribuye como un repositorio de 5,8 GB con motor Three.js r187, Vite y JavaScript con módulos ES.

El juego propone siete capítulos cronológicos (de enero a octubre de 2006) desde tres perspectivas: un soldado del Ejército de EE. UU., un teniente del Ejército iraquí y un sargento de la Policía iraquí. Su rasgo distintivo es la simulación de reglas de enfrentamiento (ROE) y escalada de fuerza, con civiles identificados por nombre y consecuencias persistentes entre capítulos. Incluye distritos procedurales de Bagdad y Diyala, IA de combate con supresión y flanqueo, vehículos de la época, audio en árabe dialectal iraquí e inglés estadounidense, interfaz en árabe con soporte RTL y un modo multijugador de escritorio.

La ficha se redacta siguiendo la estructura solicitada, pero debe quedar claro que los campos propios de un modelo de IA (parámetros, contexto, cuantización, benchmarks, VRAM) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: videojuego en primera persona (Three.js r187 + Vite + JavaScript con módulos ES) |
| Parametros totales | No disponible (no es un modelo de IA) |
| Parametros activos | No disponible (no es un modelo de IA) |
| Longitud de contexto | No disponible (no es un modelo de IA) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (interfaz RTL y subtítulos) e inglés; voces en árabe dialectal iraquí e inglés estadounidense |
| Licencia | No disponible |
| Formato de pesos | No aplica: repositorio de código y recursos (5,8 GB); distribuciones Electron para Windows y Linux |

## Arquitectura y entrenamiento

No es un modelo entrenado. El repositorio contiene una aplicación de juego 3D construida sobre Three.js r187, empaquetada con Vite y escrita en JavaScript con módulos ES. La versión 2.0.0 se distribuye además como aplicación de escritorio Electron (instalador y `.exe` portable para Windows; AppImage y `.tar.gz` para Linux), con multijugador en LAN, pantalla completa con F11 y ajustes persistentes. Los scripts de empaquetado son `npm run dist:linux`, `npm run dist:win` y `npm run electron`.

Los recursos técnicos incluyen distritos procedurales de Bagdad y Diyala (Dora, Sadr City, Karrada, Adhamiya, palmerales de Baqubah, Route Irish, FOB Falcon), un rig de personaje compartido basado en el esqueleto Quaternius UAL con 69 clips y cuerpos MakeHuman, IK de mano izquierda en el rifle, bloqueo de pies, vehículos con matrículas iraquíes de formato nacional 2001-2008, y 534 líneas de voz con 1.366 tomas. La documentación de investigación se encuentra en `docs/research/VEHICLES_2006.md` y `docs/research/AUDIO_PROVENANCE.md`.

## Capacidades

- Campaña de siete capítulos cronológicos (enero a octubre de 2006) con tres perspectivas jugables y decisiones que persisten entre capítulos y en el epílogo.
- Sistema de reglas de enfrentamiento y escalada de fuerza aplicado por el juego: gritar, señalar, disparos de advertencia, fuego incapacitante y solo después fuego letal.
- Mecánica de detención: los combatientes pueden rendirse; los detenidos esposados y las casas registradas generan inteligencia que abre mejores resultados posteriores.
- IA de fuego y maniobra: los insurgentes suprimen, se desplazan entre disparos, combaten desde parapetos y ventanas, flanquean y reciben refuerzos en pickup; los compañeros de escuadra y socios iraquíes llaman contactos.
- Movimiento estilo Warzone: sin resistencia, sprint táctico con doble pulsación de Shift, deslizamiento y cancelación de deslizamiento, dolphin dive, salto y encaramado hasta 2 m, salto con conservación de momento y control aéreo, ascenso automático de bordillos y escalones de hasta 45 cm.
- Vista en primera persona con brazos y equipo modelados por facción, ópticas magnificadas en picture-in-picture (ACOG, PSO-1 en SVD y Tabuk), punto rojo M68, retículas centradas en cualquier resolución y FOV, inclinación, contención de la respiración, linterna y visión nocturna PVS-14.
- Vehículos: torretas de Humvee blindado (M2 / M240B con calentamiento del cañón), convoyes, inserciones y evacuación médica en UH-60, y coches de las calles de Bagdad de 2006 con matrículas iraquíes de formato nacional.
- Ciudad viva: casas de té con dominó y tawla, colas en la panadería de tanoor, vendedores con carro, fútbol infantil, taxis compartidos, palomas, perros y gatos callejeros, carros de burro, ropa tendida, generadores y toque de queda nocturno.
- Audio iraquí: árabe coloquial iraquí para personajes iraquíes, inglés estadounidense para los estadounidenses, adhan en la forma suní o chií según el distrito, ambiente construido solo con elementos iraquíes y sonidos de armas por capas.
- Interfaz en árabe con RTL completo y subtítulos, conmutables con el inglés en cualquier momento.
- Multijugador de escritorio: Team Deathmatch y Free-for-all en tres mapas construidos a partir de trazados reales de Bagdad (OpenStreetMap): calle Al-Mutanabbi, calle Haifa y la cuadrícula de Sadr City; seis facciones (EE. UU., Ejército iraquí, Policía iraquí, AQI, JAM, Ansar al-Sunna) con armas propias; LAN, en línea con código de sala o relé dedicado.
- Ayuda integrada: F1 muestra las asignaciones de teclas en vivo, los pasos de escalada de fuerza, las ROE y las señales de IED; notas de campo introducen cada control la primera vez que importa (desactivables).
- Escalado desde gráficos integrados hasta GPU de gama alta con preset de calidad automático, resolución dinámica, culling por distancia y LOD.

## Casos de uso

- Investigación sobre narrativa interactiva y ética en videojuegos bélicos: el sistema de ROE y escalada de fuerza permite estudiar cómo los jugadores toman decisiones bajo restricciones legales y morales, con civiles nombrados y revisión posterior a la acción.
- Educación y divulgación histórica sobre la Guerra de Irak: los capítulos cronológicos y los eventos reales de fondo (bombardeo de la mezquita de Samarra, Operación Together Forward, ataques con mortero a los FOB) sirven como material didáctico con personajes y unidades ficticias.
- Desarrollo de motores 3D en web: el proyecto demuestra un FPS completo sobre Three.js r187 con Vite y módulos ES, útil como referencia de arquitectura, gestión de recursos y empaquetado con Electron.
- Prototipado de IA de combate: la IA de supresión, flanqueo y refuerzos en pickup, junto con los compañeros que siguen al jugador, puede reutilizarse como base para estudiar comportamiento táctico en entornos simulados.
- Localización y accesibilidad en árabe: la interfaz RTL completa conmutables con inglés y los subtítulos sirven como ejemplo de implementación de UI bilingüe en aplicaciones 3D.
- Multijugador en red local: el modo LAN con relé integrado y anuncio de partidas en la red local es aplicable a entornos educativos o talleres sin conexión a internet.
- Documentación de procedencia de recursos: los documentos `docs/research/VEHICLES_2006.md` y `docs/research/AUDIO_PROVENANCE.md` muestran un método reproducible para documentar la procedencia de activos históricos y sonoros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento mencionado en la model card es cualitativo: el juego escala desde gráficos integrados hasta GPU de gama alta mediante preset de calidad automático, resolución dinámica, culling por distancia y LOD. No se proporcionan cifras de FPS ni de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo de IA). El repositorio ocupa 5,8 GB.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que escala desde gráficos integrados hasta GPU de gama alta.
- Cabe en GPU de consumo: sí, según la afirmación de escalado a gráficos integrados, aunque no se detallan los ajustes mínimos.
- Opciones de despliegue: aplicación de escritorio Electron (instalador y portable `.exe` para Windows; AppImage y `.tar.gz` para Linux), o ejecución desde el código con Vite y Node.js (`npm run electron`, `npm run dist:linux`, `npm run dist:win`).
- Latencia y throughput estimados: no disponibles.
- Puertos de red para multijugador: TCP 27960 y UDP 47806.
- Nota de estado: la build de Linux está probada en ejecución; las builds de Windows se producen en Linux y aún no se han ejecutado en Windows.

## Comparativa con modelos similares

No disponible. No es un modelo de IA y no se han proporcionado modelos comparables en la información. Como referencia de categoría, el proyecto se sitúa entre videojuegos bélicos en primera persona con simulación de ROE y aplicaciones 3D web basadas en Three.js, pero no se ofrecen datos de comparación.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal. Los campos de parámetros, contexto, cuantización y benchmarks no aplican.
- Licencia no disponible: no se indica la licencia del repositorio, por lo que el uso comercial y la redistribución no están claramente autorizados.
- Contenido sensible: el juego trata la guerra sectaria en Irak de 2006, con eventos reales de fondo (bombardeo de la mezquita de Samarra, Operación Together Forward, ataques con mortero). La model card indica que la violencia se muestra sin gore ni glorificación, pero el tema requiere advertencia.
- Builds de Windows sin probar: se producen en Linux y no se han ejecutado en Windows, por lo que pueden presentar fallos.
- Sin datos de idiomas ni de pipeline en los metadatos de Hugging Face; la información de idiomas procede únicamente de la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni de validación por la comunidad.
- Fechas de creación y actualización en 2026: deben tratarse con cautela.
- No se dispone de información sobre sesgos, alucinación ni limitaciones de contexto porque no aplican a un videojuego.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ghaithazawi/baghdad-2006
- Documentación de instalación mencionada en la model card: `docs/INSTALL.md` (ruta relativa dentro del repositorio)
- Investigación sobre vehículos: `docs/research/VEHICLES_2006.md` (ruta relativa dentro del repositorio)
- Procedencia del audio: `docs/research/AUDIO_PROVENANCE.md` (ruta relativa dentro del repositorio)
- No se han encontrado otros enlaces (paper, blog, demo o repositorio externo) en la información disponible.
