# cashinmyhouse/ReelCue

## Resumen

ReelCue (v3.0.0) es un paquete de "Skill" para agentes de codigo y scripts publicado por el autor cashinmyhouse en Hugging Face bajo el identificador `cashinmyhouse/ReelCue`. Aunque la ficha figura con el pipeline `text-to-audio` y etiquetas de audio, musica y video-scoring, la propia model card aclara que el repositorio **no distribuye pesos ni un modelo de inferencia alojado**: contiene el codigo de la Skill y los scripts para orquestar la generacion y mezcla musical de video.

Su funcion es dar a agentes como Claude Code, Codex, Cursor, Antigravity o Gemini CLI un flujo de trabajo de "direccion musical" sobre un montaje: analizar los cortes y el ritmo del video, comparar tres direcciones musicales (o nueve previsualizaciones de estilo), preservar el dialogo original y los efectos diegeticos mediante auto-ducking y carve de medios, congelar los stems aprobados y revisar un unico cue ligado a un fotograma concreto sin regenerar toda la pista.

Es relevante porque separa la direccion creativa (decisiones sobre el montaje) del motor de sintesis, que puede ser OpenAI Sound en Codex, sintesis puramente en codigo incluida en el paquete o muestras CC0 seguras para uso comercial, con renderizado local y exportacion de stems WAV de 24 bits mediante `@remotion/media` y FFmpeg.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de red neuronal: Skill de agente y scripts de orquestacion de audio) |
| Parametros totales | No disponible (sin pesos: el repositorio mide 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (documentacion en ingles y chino simplificado; capacidades de idioma del audio no especificadas) |
| Licencia | MIT para el codigo de la Skill; las previsualizaciones de escucha y los activos de terceros conservan sus propias condiciones |
| Formato de pesos | No aplica: no hay pesos. Salidas y activos en WAV de 24 bits (stems) y scripts/archivos de Skill |

## Arquitectura y entrenamiento

No se trata de un transformer ni de un modelo con parametros entrenados por el autor. ReelCue v3.0.0 es una Skill para agentes (archivo `SKILL.md` con referencias como `references/director.md`, `references/style-guide.md` y `references/execution.md`) mas un conjunto de scripts con directorio `tests/` que orquestan la produccion musical: lectura del montaje, propuesta de tres direcciones musicales, mezcla con preservacion de dialogo y efectos, congelado de stems (`--freeze`) y medicion A/B.

El motor de sintesis es intercambiable y externo a la Skill: OpenAI Sound en Codex, sintesis puramente en codigo incluida en el paquete, o muestras CC0. El renderizado ocurre en local y la exportacion se apoya en FFmpeg y en `@remotion/media` (`<ReelCueAudio />`). No se han publicado datos de entrenamiento, composicion de dataset ni fases de RLHF o DPO, porque no hay un modelo entrenado por el autor.

## Capacidades

- Analisis del montaje: observa cortes y ritmo del video antes de renderizar, y propone tres direcciones musicales o compara nueve previsualizaciones de estilo.
- Scoring ligado a fotogramas: coloca cues y efectos de sonido discretos en fotogramas exactos y permite revisar un cue aislado sin rehacer toda la pista.
- Preservacion de audio original: dialogo y efectos diegeticos protegidos con auto-ducking, carve de medios y, de forma opcional, separacion local con BS-RoFormer.
- Revisiones selectivas: congelado de stems aprobados mediante `--freeze` y medicion A/B sobre la misma ventana temporal con objetivo de diferencia igual o inferior a 0,3 LU.
- Exportacion programatica: stems WAV de 24 bits sin desplazamiento de fotograma y componente nativo `@remotion/media` sin doble ducking.
- Compatibilidad con agentes: Claude Code, Codex (OpenAI Sound), Cursor, Antigravity, Gemini CLI y Remotion; integracion por MCP y flujo de Skill.
- Gestion de capacidades del agente: comprueba por separado si el agente puede crear pistas y escuchar audio; si no puede escuchar, usa el perfil de estilo y las mediciones disponibles e informa de ello.
- Referencia de estilos: nueve previsualizaciones de diez segundos para anuncios, voz en off, vlogs y cine narrativo, con ficha de rasgos de estilo incluida en el paquete.

## Casos de uso

- Publicidad y videos promocionales: el flujo compara tres direcciones musicales antes de renderizar, de modo que el anuncio parte de una eleccion razonada sobre el ritmo de los cortes y no de reintentos a ciegas.
- Videos con voz en off: el auto-ducking y el carve de medios mantienen la locucion inteligible sin renunciar a la musica, y la medicion de loudness A/B verifica la mezcla con un objetivo de 0,3 LU.
- Cine y piezas narrativas con sonido diegetico: la preservacion de efectos originales y el ajuste de SFX por fotograma exacto permiten sincronizar golpes, puertas o pasos con la imagen.
- Revisiones de cliente en produccion: congelar stems aprobados y modificar un unico cue de cuatro segundos evita regenerar la pista completa cada vez que cambia un plano.
- Pipelines con Remotion o automatizacion de video: el componente `<ReelCueAudio />` y la exportacion de stems WAV de 24 bits se integran en renders programaticos con sincronizacion de fotograma.
- Entornos con requisitos de privacidad o presupuesto cero: el renderizado es local y la Skill es MIT sin coste; el uso de motores en la nube queda como opcion que el operador debe autorizar (permisos de transferencia de medios y posibles cargos).
- Prototipado rapido con agentes de codigo: a partir de la biblioteca de estilos y la instruccion "Copy Prompt", un agente puede arrancar un brief musical completo con el material del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo declarado por el autor es la medicion de loudness A/B con objetivo de diferencia igual o inferior a 0,3 LU sobre la misma ventana temporal, que debe verificarse en cada entrega.

## Requisitos de hardware

- VRAM: no aplica al paquete en si, ya que no contiene pesos. Si se activa la separacion local con BS-RoFormer, los requisitos dependen del modelo de separacion elegido (no especificados en la informacion disponible; se recomienda GPU con al menos 8-16 GB de VRAM para modelos tipicos de separacion vocal).
- GPU recomendadas: no disponibles. El renderizado de audio y la mezcla son principalmente carga de CPU; la GPU solo es relevante para la separacion opcional y para el render de video con Remotion.
- GPU de consumo: el flujo base (sintesis en codigo, mezcla y exportacion WAV) no requiere GPU.
- Opciones de despliegue: ejecucion local como Skill de agente; integracion en Remotion; uso con OpenAI Sound en Codex; previews en Hugging Face Spaces (`cashinmyhouse/ReelCue-Studio`) y estacion visual web en `reelcue.cashcash.dev/studio`.
- Latencia y throughput: no disponibles. El autor no publica tiempos de render ni de mezcla.

## Comparativa con modelos similares

| Aspecto | ReelCue v3.0.0 (Skill MIT) | Generadores de musica en la nube (Suno, Udio, ElevenLabs Soundtracks) |
|---|---|---|
| Naturaleza | Skill de agente y scripts; sin pesos ni inferencia alojada | Modelos de generacion musical alojados en la nube |
| Direccion antes de renderizar | Analiza cortes y ritmo y compara tres direcciones o nueve estilos | Generacion a partir de prompt, con reintentos sucesivos |
| Dialogo y efectos originales | Auto-ducking, carve de medios y separacion local opcional | Frecuentemente enmascaran el dialogo o sobrescriben el sonido en pantalla |
| Revisiones | Congelado de stems y ajuste por fotograma de un cue concreto | Cambiar unos segundos suele implicar regenerar la pista |
| Exportacion | Stems WAV de 24 bits y componente `@remotion/media` | Descarga de una pista estereo |
| Privacidad y coste | Renderizado local, Skill MIT a coste cero; Studio opcional de pago unico | Subida a la nube y creditos mensuales |
| Licencia | MIT para el codigo; activos de terceros con sus propias condiciones | Sujeta a las condiciones del proveedor |

No se dispone de datos comparativos de calidad auditiva ni de metricas objetivos frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: el repositorio no contiene pesos ni inference alojada; la calidad musical final depende del motor de sintesis que se conecte (OpenAI Sound, sintesis en codigo o muestras CC0).
- La licencia MIT cubre unicamente el codigo de la Skill; las previsualizaciones de escucha y los activos de terceros mantienen sus propias condiciones y deben revisarse por separado para uso comercial.
- Uso de modelos externos y hosts: el autor advierte de comprobar el acceso a herramientas, el permiso de transferencia de medios y los posibles cargos antes de usar hosts o modelos externos.
- El renderizado es local, pero el soporte de escucha del agente puede faltar; en ese caso el agente debe declararlo y apoyarse en el perfil de estilo y las mediciones disponibles, lo que reduce la fidelidad de la revision artistica.
- La medicion de loudness A/B con objetivo de 0,3 LU es una promesa de metodo y el autor exige verificarla en cada entrega; las metricas tecnicas no sustituyen la revision artistica.
- Si no hay disponibilidad de una partitura multipista nueva, el agente debe conservar el brief y reportar la limitacion sin sustituirla por una partitura anterior ni por una mezcla separada.
- Tras instalar o actualizar la Skill es necesario iniciar una sesion nueva del agente para que use el nuevo `SKILL.md`.
- No hay informacion publicada sobre idiomas del audio generado, sesgos, riesgo de alucinacion del agente ni metricas de rendimiento; no se han podido evaluar.
- El repositorio se actualizo por ultimo el 1 de enero de 2027 con un tamano de 0.0 GB y cero descargas registradas en el momento de la consulta, lo que indica adopcion entonces muy incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/cashinmyhouse/ReelCue
- Space de demostracion: https://huggingface.co/spaces/cashinmyhouse/ReelCue-Studio
- Repositorio y releases: https://github.com/bmz404/ReelCue/releases/latest
- Descarga de la Skill: https://reelcue.cashcash.dev/ReelCue.zip
- Sitio en ingles: https://reelcue.cashcash.dev/
- Sitio en chino: https://reelcue.cashcash.dev/zh
- Biblioteca de estilos: https://reelcue.cashcash.dev/library
- Estacion visual: https://reelcue.cashcash.dev/studio
- Demo antes/despues: https://bmz404.github.io/ReelCue/?film=before-after
- README en chino simplificado: https://huggingface.co/cashinmyhouse/ReelCue/blob/main/README.zh-CN.md
- Guia de direccion: https://huggingface.co/cashinmyhouse/ReelCue/blob/main/references/director.md
- Guia de estilos: https://huggingface.co/cashinmyhouse/ReelCue/blob/main/references/style-guide.md
- Referencia de ejecucion y revision: https://huggingface.co/cashinmyhouse/ReelCue/blob/main/references/execution.md
- Licencia: https://huggingface.co/cashinmyhouse/ReelCue/blob/main/LICENSE
- Flujo Codex y OpenAI Sound: https://reelcue.cashcash.dev/codex-openai-sound-video-scoring
- Scoring de video con Remotion: https://reelcue.cashcash.dev/remotion-video-scoring
- Comparativa con ElevenLabs Soundtracks: https://reelcue.cashcash.dev/vs-elevenlabs-soundtracks
- Comparativa con Suno y Udio: https://reelcue.cashcash.dev/vs-suno
- Precios: https://reelcue.cashcash.dev/#pricing
