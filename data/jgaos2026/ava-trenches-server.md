# jgaos2026/ava-trenches-server

## Resumen

AVA Trenches es un servicio HTTP desplegado como Space de Hugging Face (SDK Docker) que expone una API de propuesta de comandos para el juego Trenches. Lo desarrolla el usuario jgaos2026 y se publica bajo licencia MIT. No se trata de un modelo de lenguaje: el propio autor indica que el análisis de intenciones se resuelve mediante un mapa de comandos determinista y offline, sin intervención de ningún LLM.

El servicio recibe peticiones `POST /propose` con un comando en texto y un contexto, y devuelve una acción estructurada con acción, preset, argumentos y motivo. Toda propuesta pasa por una política `authorize()` de tipo fail-closed (deniega por defecto), copiada sin modificaciones del repositorio Artificial-virtual-assistant del mismo autor en el commit 8a848d5.

Su relevancia es acotada: sirve como capa de control para un juego concreto, no como modelo generativo reutilizable. No hay información sobre arquitectura neuronal, parámetros, contexto ni datos de entrenamiento porque no existe un modelo subyacente en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio HTTP con mapa de comandos determinista, sin LLM) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no hay pesos publicados; despliegue Docker) |

## Arquitectura y entrenamiento

El componente es un servidor Docker que escucha en el puerto 7860 y expone dos rutas: `POST /propose`, que acepta un JSON con los campos `command` (cadena) y `context` (objeto) y devuelve `action`, `preset`, `args` y `reason`; y `GET /health`, que responde `{"ok": true}`. El análisis de intenciones es un mapa de comandos determinista y offline, sin modelo de lenguaje ni inferencia neuronal.

La seguridad se delega en la función `authorize()` de AVA, una política fail-closed incorporada sin modificaciones desde el repositorio github.com/jgaos2026-gif/Artificial-virtual-assistant- (commit 8a848d5). No se documentan datos de entrenamiento, proceso de ajuste (RLHF, DPO) ni innovaciones técnicas de decodificación, porque no existe entrenamiento asociado.

## Capacidades

- Análisis de intenciones sobre un conjunto cerrado de comandos: `cinema <id>`, `graphics low|medium|high|ultra`, `mission start <id>`, `weather <clear|rain|storm|fog|snow|night|dusk|dawn|overcast>`, `pause`, `resume`, `status` y `help`.
- Generación de propuestas de acción estructuradas con acción, preset, argumentos y motivo justificado.
- Aplicación de una política de autorización fail-closed sobre cada propuesta antes de devolverla.
- Endpoint de salud para comprobación de disponibilidad del servicio.
- No soporta tool calling genérico, agentes multi-paso, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües más allá de los literales de comando definidos.

## Casos de uso

- Integración en el bucle de juego de Trenches: el cliente envía el comando del jugador y el contexto de partida, y recibe una acción validada que el motor puede ejecutar sin lógica de interpretación adicional.
- Control de configuración gráfica: los comandos `graphics low|medium|high|ultra` permiten ajustar presets desde una interfaz externa con validación centralizada.
- Gestión de misiones: `mission start <id>` facilita el arranque de misiones por identificador, con rechazo automático de identificadores no autorizados por la política.
- Modificación del entorno meteorológico: el comando `weather` con ocho estados permite cambiar condiciones atmosféricas desde herramientas de administración o pruebas automatizadas.
- Automatización de pruebas de integración: el endpoint `/health` y las respuestas estructuradas de `/propose` permiten verificar en CI que la política de autorización sigue denegando comandos no permitidos.
- Panel de administración o moderación: `pause`, `resume` y `status` ofrecen control operativo del servicio con trazabilidad del motivo devuelto en `reason`.
- Asistente de ayuda embebido: el comando `help` puede alimentar una interfaz de descubrimiento de comandos disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, al no existir modelo neuronal; el consumo es el de un contenedor Docker ligero.
- GPU recomendadas: no se requiere GPU; el servicio puede ejecutarse en CPU.
- Cabe en cualquier hardware consumer, incluidos equipos sin GPU dedicada, siempre que soporten Docker.
- Opciones de despliegue: Docker (SDK del Space de Hugging Face en el puerto 7860); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; al ser un mapa de comandos determinista, la latencia esperada sería la del propio servicio HTTP, sin coste de inferencia.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos o servicios comparables de la misma categoría (API de propuesta de comandos para un juego concreto).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no generaliza a comandos fuera del mapa definido ni interpreta lenguaje natural libre.
- El conjunto de comandos es cerrado y específico del juego Trenches; cualquier extensión requiere modificar el código del servicio.
- La política `authorize()` es fail-closed, de modo que cualquier comando o contexto no contemplado se rechazará por diseño.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de calidad, al no existir componente generativo.
- La licencia MIT permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar la procedencia del código de AVA citado en el commit 8a848d5.
- El repositorio registra 0 descargas y 0 likes, y no se declaran idiomas soportados ni pipeline; la madurez y el mantenimiento del proyecto no están acreditados.
- Para producción, conviene auditar el código de `authorize()` y el mapa de comandos, y añadir autenticación, ya que la model card no menciona control de acceso en los endpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgaos2026/ava-trenches-server
- Repositorio de AVA referenciado: https://github.com/jgaos2026-gif/Artificial-virtual-assistant- (commit 8a848d5)
