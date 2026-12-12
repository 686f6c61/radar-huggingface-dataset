# ghaithazawi/baghdad-2006

## Resumen

"Baghdad 2006" es un proyecto publicado en Hugging Face bajo el identificador `ghaithazawi/baghdad-2006` que, a tenor de su model card, no es un modelo de lenguaje ni un modelo de IA en sentido estricto, sino un videojuego en primera persona construido con tecnologías web (Three.js r187, Vite y JavaScript con módulos ES). El autor lo describe como un juego narrativo ambientado en Bagdad y Diyala durante 2006, con tres perspectivas jugables (soldado estadounidense, teniente del Ejército iraquí y sargento de la Policía iraquí) y un sistema de reglas de enfrentamiento que el propio juego impone.

El repositorio ocupa 4,9 GB, lo que es coherente con un proyecto que empaqueta assets 3D, audio (534 líneas de voz, 1.366 tomas), mapas y builds de escritorio en Electron. No hay información sobre arquitectura de red neuronal, parámetros, contexto, cuantización ni licencia, porque el contenido no corresponde a un modelo fundacional. La ficha se redacta, por tanto, describiendo lo que el autor declara y marcando como "no disponible" todo lo que no aplica o no se especifica.

Es relevante ahora únicamente como ejemplo de publicación atípica en Hugging Face (un juego, no un modelo) y para advertir a quien lo encuentre en búsquedas de modelos de que no obtendrá pesos, tokenizador ni pipeline de inferencia. Cualquier evaluación como modelo de IA carece de sentido con los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: videojuego en primera persona con Three.js r187, Vite y JavaScript ES-module; build de escritorio con Electron |
| Parametros totales | No disponible (no es un modelo de IA) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles estadounidense e ingles; interfaz y subtitulos en arabe (RTL) conmutables con ingles; arabe coloquial iraqui en las voces de personajes iraquies |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio contiene un proyecto de juego (assets, codigo y builds AppImage, tar.gz, .exe) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento que describir. El autor documenta una arquitectura de software de juego: renderizado 3D con Three.js r187, empaquetado con Vite, lógica en módulos ES, y una capa de escritorio basada en Electron que añade multijugador en LAN, pantalla completa con F11 y persistencia de ajustes. El repositorio incluye builds para Linux (AppImage y tar.gz) y Windows (instalador y portable), generados en Linux; el autor advierte que los binarios de Windows no se han probado en Windows.

Entre los detalles técnicos declarados destacan: un rig de personaje compartido (esqueleto Quaternius UAL, 69 clips, cuerpos MakeHuman) con IK de mano izquierda en el rifle y bloqueo de pies; distritos procedurales de Bagdad y Diyala; IA de fuego y maniobra para insurgentes; sistema de movimiento estilo "warzone" (sprint táctico, deslizamiento, salto con conservación de momento, escalada hasta 2 m); ópticas con lente picture-in-picture real (ACOG, PSO-1 en SVD y Tabuk); y un sistema de audio construido solo con elementos iraquíes según `docs/research/AUDIO_PROVENANCE.md`. No se documenta ningún dato de entrenamiento, dataset ni ajuste por RLHF/DPO.

## Capacidades

- Ejecución de un juego narrativo en primera persona con siete capítulos cronológicos (enero a octubre de 2006) desde tres perspectivas.
- Sistema de reglas de enfrentamiento y escalada de fuerza aplicado por el propio juego: gritar, señalizar, disparos de advertencia, fuego incapacitante y, solo después, fuego letal.
- Mecánica de detención en lugar de muerte: rendición de combatientes, detenidos esposados e interrogatorio de casas que aportan inteligencia.
- Generación procedural de distritos (Dora, Sadr City, Karrada, Adhamiya, palmerales de Baqubah, Route Irish, FOB Falcon).
- IA de combate con supresión, movimiento entre disparos, flanqueo y refuerzos en pickup.
- Movimiento avanzado: sprint táctico con medidor, deslizamiento y cancelación, salto con control aéreo, escalada y subida automática de bordillos de hasta 45 cm.
- Cámara en primera persona con brazos y equipo modelados por facción, ópticas magnificadas, punto rojo M68, inclinación, contención de respiración, linterna y visión nocturna PVS-14.
- Vehículos: torretas de Humvee (M2/M240B con calor de cañón), convoyes, inserciones y evacuación médica en UH-60, y coches de la Bagdad de 2006 con matrículas iraquíes de formato nacional 2001-2008.
- Ciudad "viva": casas de té, colas en el tanoor, vendedores con carretilla, taxis compartidos, palomas, perros y gatos callejeros, carros de burro, toque de queda nocturno.
- Audio con adhan en forma suní o chií según el distrito, sonidos de armas por capas y pasos según superficie y equipo.
- Multijugador de escritorio: Team Deathmatch y Free-for-all en tres mapas basados en calles reales de Bagdad (OpenStreetMap), con seis facciones y armas propias; LAN, online por código de sala o relay dedicado.
- Ayuda integrada: F1 muestra bindings, pasos de escalada de fuerza, ROE y señales de IED; "field notes" contextuales desactivables.
- Escalado gráfico desde gráficos integrados hasta GPUs de gama alta con preset automático, resolución dinámica, culling por distancia y LOD.

## Casos de uso

- Estudio de diseño de mecánicas de ROE en videojuegos: el proyecto implementa un sistema de escalada de fuerza verificable y puede servir de referencia para prototipar reglas de enfrentamiento en otros títulos.
- Docencia sobre representación histórica en medios interactivos: los siete capítulos y el epílogo permiten analizar cómo un juego narra un conflicto sectario con personajes ficticios sobre eventos reales.
- Investigación sobre entornos 3D procedurales: los distritos generados y el rig compartido con IK de mano izquierda son un caso práctico de generación de escenarios urbanos con Three.js.
- Prototipado de interfaces bilingües árabe-inglés: la UI RTL conmutable y los subtítulos ofrecen un ejemplo de localización bidireccional en aplicaciones web.
- Evaluación de pipelines de empaquetado web a escritorio: los builds con Vite + Electron para Linux y Windows documentan el flujo `npm run dist:linux`, `npm run dist:win` y `npm run electron`.
- Referencia para audio procedural y ambiental: la construcción de ambientes solo con elementos iraquíes y el adhan por distrito sirven de base para diseñar paisajes sonoros geolocalizados.
- Pruebas de rendimiento en gráficos integrados: el preset automático, la resolución dinámica y el LOD permiten estudiar estrategias de degradación gráfica en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM de inferencia: no es un modelo de IA. Los requisitos son los de un juego web o de escritorio.
- Navegador de escritorio con WebGL2 (requisito declarado en la model card).
- Builds de escritorio: AppImage y tar.gz para Linux (probados), instalador y portable .exe para Windows (generados en Linux, no probados en Windows según el autor).
- Puertos de red declarados para el multijugador de escritorio: TCP 27960 y UDP 47806.
- Escalado declarado desde gráficos integrados hasta GPUs de gama alta mediante preset automático, resolución dinámica, culling por distancia y LOD.
- No se especifican GPU recomendadas, latencia ni throughput.
- Opciones de despliegue: navegador con WebGL2 o aplicación Electron; no aplican vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque el artefacto no es un modelo de IA; la comparación con modelos fundacionales no procede.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no incluye pesos, tokenizador, pipeline de inferencia ni API de generación; quien lo descargue esperando un modelo de IA no obtendrá nada utilizable como tal.
- Licencia no disponible: no se puede determinar si el uso comercial, la redistribución o la modificación están permitidos; conviene contactar con el autor antes de reutilizar assets o código.
- Contenido sensible: el juego trata la guerra civil sectaria iraquí de 2006, con eventos reales (atentado de la mezquita de Samarra, Operation Together Forward, escuadrones de la muerte, ataques de mortero) y personajes ficticios; requiere criterio editorial y puede resultar inapropiado en determinados contextos.
- Los binarios de Windows no se han probado en Windows según el autor; pueden presentar fallos no documentados.
- El multijugador depende de puertos concretos (TCP 27960, UDP 47806) y puede requerir configuración de cortafuegos.
- El rendimiento depende del navegador y de WebGL2; en equipos sin aceleración gráfica la experiencia puede degradarse pese al preset automático.
- No hay información sobre sesgos, alucinación ni limitaciones de contexto o idioma porque no aplican a un modelo de IA; la fidelidad histórica y la representación de facciones son responsabilidad del autor y no están auditadas en la información disponible.
- El repositorio ocupa 4,9 GB, lo que puede ser problemático en entornos con cuotas de almacenamiento o ancho de banda limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ghaithazawi/baghdad-2006
- Documentación de instalación citada en la model card: `docs/INSTALL.md`
- Investigación sobre vehículos citada: `docs/research/VEHICLES_2006.md`
- Procedencia del audio citada: `docs/research/AUDIO_PROVENANCE.md`
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.
