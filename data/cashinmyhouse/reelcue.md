# cashinmyhouse/ReelCue

## Resumen

ReelCue es un motor de scoring de vídeo con sincronización por fotograma (frame-locked) y un espacio de trabajo MCP local para mezcla multipista, distribuido por el autor cashinmyhouse bajo licencia MIT. No es un modelo generativo de audio en el sentido clásico: la model card describe un sistema que analiza cortes y picos de movimiento de un vídeo fotograma a fotograma y, a partir de ese análisis, orquesta por código samples de instrumentos de estudio (batería, percusión, bajo, guitarra, metales, sintetizador, foley) con licencias comerciales seguras o CC0 para renderizar stems multipista nativos.

El objetivo declarado es evitar los artefactos de separación de stems con IA y el envío de vídeo a la nube, añadiendo ducking automático de diálogo. Se distribuye como un repositorio que replica una "agent skill" de código abierto (SKILL.md, scripts, references, agents) pensada para integrarse en agentes de programación como Claude Code, Codex, Cursor, Antigravity o Gemini CLI, más un puente MCP local vía npm (`npx reelcue-bridge`) y una demo interactiva en Hugging Face Spaces.

El repositorio de Hugging Face tiene un tamaño de 0,0 GB, sin descargas ni likes, y no publica arquitectura de red neuronal, número de parámetros ni contexto. La relevancia actual reside en su enfoque de orquestación determinista de audio para vídeo integrada en flujos de agentes, no en un modelo de pesos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se describe red neuronal; el sistema orquesta samples por código) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 0,0 GB; contiene SKILL.md, scripts, references y agents) |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de red neuronal ni un proceso de entrenamiento con tokens, RLHF o DPO. El sistema se presenta como un motor de scoring de vídeo que primero escanea cortes y picos de movimiento fotograma a fotograma y después orquesta samples de instrumentos por código para renderizar stems multipista nativos (drums, percussion, bass, guitar, brass, synth, foley).

Los componentes distribuidos en el repositorio son una agent skill (`SKILL.md`, `scripts/`, `references/`, `agents/`) y un puente MCP local en npm (`npx reelcue-bridge`, endpoint `http://127.0.0.1:8765/mcp`) para integrarse en Claude Code, Cursor, Codex, Antigravity CLI y Gemini CLI. Se menciona el uso de ffmpeg en las etiquetas y la ausencia de subida de vídeo a la nube, pero no se detallan innovaciones técnicas como decodificación especulativa ni attention linear.

## Capacidades

- Análisis de vídeo fotograma a fotograma para detectar cortes y picos de movimiento.
- Scoring de vídeo sincronizado a los cortes detectados (frame-locked).
- Orquestación por código de samples de instrumentos con licencias comerciales seguras o CC0.
- Renderizado de stems multipista nativos: drums, percussion, bass, guitar, brass, synth y foley.
- Ducking automático de diálogo.
- Procesamiento local sin subida de vídeo a la nube.
- Integración como agent skill en Claude Code, Codex, Cursor, Antigravity y Gemini CLI.
- Servidor MCP local accesible en `http://127.0.0.1:8765/mcp`.
- Demo interactiva de 9 pistas en Hugging Face Spaces sin login.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling genérico ni multilingüismo más allá de las etiquetas del repositorio.

## Casos de uso

- Scoring automático de vídeo corto para redes sociales: el sistema detecta los cortes y picos de movimiento y coloca samples de batería, bajo y sintetizador sincronizados a esos eventos, lo que permite generar bandas sonoras ajustadas al ritmo del montaje sin edición manual.
- Producción de vídeo publicitario con stems separados: al renderizar pistas independientes (drums, bass, guitar, brass, synth, foley) se pueden ajustar niveles, silenciar instrumentos o reutilizar stems en versiones alternativas del anuncio.
- Integración en pipelines de agentes de programación: mediante la agent skill y el puente MCP local, un agente como Claude Code o Cursor puede ejecutar el scoring de un vídeo dentro de un flujo automatizado de edición.
- Mezcla con diálogo en vídeos corporativos o formatos talking-head: el ducking automático de diálogo baja la música cuando hay voz, lo que simplifica la mezcla final sin herramientas de automatización manual.
- Flujos con requisitos de privacidad o compliance: al no subir el vídeo a la nube, encaja en entornos donde el material no puede salir de la máquina local.
- Creación de contenido con licencias comerciales seguras: el uso de samples CC0 o con licencia comercial segura reduce el riesgo legal en monetización de vídeo.
- Prototipado rápido de bandas sonoras en un Space de Hugging Face sin login: permite evaluar el resultado de 9 pistas antes de instalar el puente MCP local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se distribuyen pesos de modelo; el repositorio ocupa 0,0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: puente MCP local vía `npx reelcue-bridge` (endpoint `http://127.0.0.1:8765/mcp`), agent skill en Claude Code, Codex, Cursor, Antigravity CLI y Gemini CLI, y demo en Hugging Face Spaces. Se menciona ffmpeg en las etiquetas del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReelCue | Orquestación por código de samples de estudio con sincronización a cortes de vídeo y MCP local | No disponible | No disponible | MIT | Repo HF (0,0 GB), GitHub, Space y npm |
| Suno | Generación de música por IA en la nube | No disponible | No disponible | Propietaria | Servicio comercial |
| Udio | Generación de música por IA en la nube | No disponible | No disponible | Propietaria | Servicio comercial |

La model card enlaza una guía comparativa propia frente a Suno y Udio (`https://reelcue.cashcash.dev/vs-suno`). No se dispone de datos independientes de parámetros, contexto ni rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No se publican arquitectura de red neuronal, número de parámetros ni longitud de contexto; el sistema no es un modelo de pesos entrenados al uso.
- El repositorio de Hugging Face tiene 0,0 GB, 0 descargas y 0 likes, por lo que no hay evidencia pública de uso ni validación por la comunidad.
- Los idiomas soportados no están disponibles; no se documenta soporte multilingüe.
- No hay benchmarks públicos que respalden las afirmaciones de calidad frente a Suno o Udio.
- La dependencia de samples de instrumentos con licencias CC0 o comerciales seguras implica revisar la licencia de cada sample utilizado en producción.
- El proyecto combina piezas MIT (repositorio y skill) con un producto de pago (early bird de 5 USD, primeras 500 plazas) y un estudio web; conviene verificar qué componentes son realmente abiertos y cuáles son servicio.
- No se detalla el riesgo de alucinación ni sesgos, al no tratarse de un modelo generativo de lenguaje.
- La integración MCP expone un endpoint local en `127.0.0.1:8765`; en entornos compartidos debe revisarse el control de acceso.
- El autor publica la ficha con fecha de creación 2026-12-22, lo que puede indicar metadatos no convencionales; conviene contrastar con el repositorio de GitHub antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cashinmyhouse/ReelCue
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/cashinmyhouse/ReelCue-Studio
- Homepage: https://reelcue.cashcash.dev/
- Web Studio: https://reelcue.cashcash.dev/studio
- Repositorio GitHub: https://github.com/bmz404/ReelCue
- Guía comparativa vs Suno y Udio: https://reelcue.cashcash.dev/vs-suno
- Guía de configuración MCP local: https://reelcue.cashcash.dev/mcp-video-scoring
- Soluciones: https://reelcue.cashcash.dev/solutions
- Perfil del autor: https://cashcash.dev/
- X / Twitter del autor: https://x.com/cashinmyhouse
