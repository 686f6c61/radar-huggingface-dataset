# CharlieDreemur/Recreate-AAA

## Resumen

Recreate-AAA es un sistema de generación de videojuegos a partir de vídeos de gameplay, desarrollado por el usuario CharlieDreemur y publicado en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo de lenguaje con pesos publicados, sino de un kit de herramientas y habilidades (skills) para agentes de programación como Claude Code, Codex, Cursor o Gemini CLI, que permite convertir una grabación de juego en un juego jugable en el navegador implementado con three.js. El repositorio de Hugging Face no contiene pesos del modelo (tamano del repo: 0.0 GB); el proyecto se distribuye a través de GitHub e integra el modelo de lenguaje subyacente del agente que el usuario elija.

El sistema aborda un problema concreto: los modelos de mundo generativos (Genie 3, Matrix-Game) producen visuales de alta calidad pero no generan código ni estado de juego persistente, mientras que los agentes de tipo prompt-to-game generan código jugable pero no reproducen el juego original que se les muestra. Recreate-AAA combina ambas aproximaciones: extrae información del vídeo de gameplay y genera código three.js que reproduce reglas, estado y controles, de modo que el juego resultante puede reproducirse lado a lado con el original usando la misma entrada de mando.

La relevancia actual del proyecto radica en su enfoque de "coding agent skill": el agente instala una habilidad `recording-to-game` que le permite analizar el vídeo, planificar la arquitectura del juego y escribir el código. El sistema soporta inglés y chino, y los ejemplos publicados incluyen recreaciones de Elden Ring, GTA VI, NieR:Automata, Assassin's Creed Odyssey, Black Myth: Wukong, Sekiro, Street Fighter 6, Cyberpunk 2077, Celeste y Plants vs. Zombies.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema de agente de programación sobre un LLM subyacente no especificado; genera código three.js) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio de Hugging Face no contiene pesos; tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo subyacente ni sobre el proceso de entrenamiento. El proyecto se presenta como un conjunto de instrucciones, scripts de instalación y una habilidad (`recording-to-game`) que se integra en agentes de programación existentes. El agente recibe el vídeo de gameplay, lo analiza y genera una implementación en three.js que se ejecuta en el navegador sin necesidad de servidor GPU.

La innovación técnica declarada es el bucle de comparación: la recreación se reproduce junto al vídeo original con la misma entrada de mando, ronda tras ronda, hasta que la coincidencia es satisfactoria. El sistema incluye un archivo `CLAUDE.md` que actúa como system prompt para Claude Code y Codex, y un instalador (`INSTALL.md`) que clona el repositorio en `~/Recreate-AAA` y configura la habilidad para todos los agentes de programación presentes en la máquina. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de código de videojuegos en three.js a partir de un vídeo de gameplay.
- Análisis de vídeo para extraer mecánicas, reglas de juego, estado y controles.
- Reproducción fiel de la entrada de mando original sobre la recreación generada.
- Comparación iterativa entre original y recreación para refinar la coincidencia.
- Integración con agentes de programación: Claude Code, Codex, Cursor y Gemini CLI.
- Instalación automatizada de la habilidad `recording-to-game` en la máquina del usuario.
- Ejecución del juego resultante en una pestaña del navegador, sin servidor GPU.
- Soporte de documentación y prompts en inglés y chino.
- Soporte de juegos 2D (Celeste, Plants vs. Zombies) y 3D (Elden Ring, GTA VI, Cyberpunk 2077).

## Casos de uso

- Recreación de prototipos jugables a partir de referencias en vídeo: un estudio puede grabar una mecánica de un juego existente y obtener un prototipo funcional en three.js para evaluar la jugabilidad antes de invertir en un motor completo.
- Docencia y aprendizaje de desarrollo de videojuegos: el agente genera código comentado y estructurado que sirve como material de estudio de mecánicas concretas (combate, exploración, puzles).
- Pruebas de concepto para pitches de publishers: convertir un vídeo de referencia en una demo jugable en el navegador que se puede compartir por enlace sin instalación.
- Investigación en agentes de programación: el proyecto sirve como banco de pruebas para evaluar la capacidad de un agente de analizar vídeo, planificar una arquitectura de juego y escribir código funcional de forma iterativa.
- Generación de minijuegos para webs y campañas de marketing: a partir de un vídeo de referencia, producir un juego ligero en three.js que se ejecute en el navegador del visitante sin backend.
- Recreación de mecánicas clásicas para preservación: reconstruir niveles o sistemas de juegos antiguos (Celeste, Plants vs. Zombies) en código abierto y ejecutable en navegador moderno.
- Benchmarking interno de agentes de código: comparar el rendimiento de Claude Code, Codex, Cursor y Gemini CLI sobre la misma tarea de recreación y medir la fidelidad del resultado con la misma secuencia de entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye comparaciones cualitativas con modelos de mundo (Genie 3, Matrix-Game) y agentes prompt-to-game (OpenGame), pero sin métricas numéricas. Los únicos datos cuantitativos publicados son tiempos de recreación en un caso concreto: Celeste, capítulo 1, reconstruido en 2 h 21 min.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al proyecto en sí; depende del modelo de lenguaje subyacente que utilice el agente de programación elegido (Claude Code, Codex, Cursor o Gemini CLI).
- GPU recomendadas: no se especifican; el juego generado se ejecuta en el navegador del cliente, por lo que no requiere GPU en servidor.
- Cabe en consumer GPU: el juego resultante se ejecuta en una pestaña del navegador, por lo que no necesita GPU dedicada en el servidor. El agente de programación puede requerir acceso a un modelo en la nube o local según la herramienta elegida.
- Opciones de despliegue: instalación mediante `INSTALL.md` sobre un agente de programación; el juego generado se sirve como página web estática con three.js.
- Latencia y throughput estimados: no disponibles; el tiempo de generación depende del agente y del modelo subyacente. El único dato publicado es la recreación de Celeste en 2 h 21 min.

## Comparativa con modelos similares

| Sistema | Recrea el juego mostrado | Visuales AAA | Código y estado persistentes | Entrada de mando original | Ejecución en navegador sin GPU | Licencia |
|---|---|---|---|---|---|---|
| **Recreate-AAA** | Sí | Sí | Sí | Sí | Sí | Apache 2.0 |
| World models (Genie 3, Matrix-Game) | No | Sí | No | No | No | Parcial / no especificada |
| Prompt-to-game agents (OpenGame) | No | No | Sí | No | Sí | Abierta |

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos del modelo (0.0 GB); el proyecto se distribuye vía GitHub y depende de un agente de programación externo.
- No se especifica qué modelo de lenguaje subyacente se utiliza; el rendimiento y los requisitos dependen enteramente del agente elegido (Claude Code, Codex, Cursor, Gemini CLI).
- La fidelidad de la recreación es cualitativa y se valida por comparación visual e iteración; no hay métricas objetivas publicadas.
- Solo se declaran soporte para inglés y chino; no se garantiza funcionamiento correcto en otros idiomas.
- El proyecto está orientado a la generación de código three.js; no se documentan capacidades de otros motores o plataformas.
- Riesgo de que el agente genere código incompleto o incorrecto en mecánicas complejas; el bucle de comparación mitiga pero no elimina este riesgo.
- No hay información sobre sesgos del modelo subyacente ni sobre evaluación de seguridad del código generado.
- La licencia Apache 2.0 permite uso comercial, pero el código generado puede incorporar elementos visuales o mecánicas de juegos propietarios mostrados en el vídeo; la responsabilidad legal sobre posibles infracciones de propiedad intelectual recae en el usuario.
- El proyecto es reciente (creado el 30 de noviembre de 2026, actualizado el 2 de diciembre de 2026) y cuenta con 0 descargas y 8 likes, por lo que su madurez y soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieDreemur/Recreate-AAA
- Sitio web oficial: https://recreate-aaa.github.io/
- Repositorio GitHub: https://github.com/Recreate-AAA/Recreate-AAA
- Instalador: https://raw.githubusercontent.com/Recreate-AAA/Recreate-AAA/main/INSTALL.md
- Demo jugable Elden Ring: https://recreate-aaa.github.io/games/elden/
- Demo jugable NieR:Automata: https://recreate-aaa.github.io/games/nier/
- Demo jugable Black Myth: Wukong: https://recreate-aaa.github.io/games/wukong/
- Vídeo promocional: https://recreate-aaa.github.io/docs/media/recreateaaa-promo.mp4
