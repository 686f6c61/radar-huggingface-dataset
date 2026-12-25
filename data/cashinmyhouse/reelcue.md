# cashinmyhouse/ReelCue

## Resumen

ReelCue es un paquete de herramientas (skill) para agentes de IA orientado a la composicion musical y el diseno de sonido para video, publicado bajo el identificador `cashinmyhouse/ReelCue` en Hugging Face y distribuido en version 2.8.0. No se trata de un modelo generativo con pesos entrenados, sino de un conjunto de scripts, referencias y activos (entre ellos una libreria de nueve previsualizaciones de 10 segundos) que instruyen a un agente —citado explicitamente como Claude Code en las etiquetas— para producir bandas sonoras sincronizadas con la imagen mediante FFmpeg, Remotion y un motor de sintesis escrito en Python.

El problema que aborda es el de la puntuacion musical de video de forma reproducible y auditable: preservar el dialogo original, sincronizar efectos a fotogramas concretos, congelar pistas ya aprobadas y comparar revisiones con igualdad de sonoridad EBU R128. Su relevancia inmediata reside en el enfoque de produccion verificable: comprobaciones deterministas de audio (criptografia SHA-256 de fuentes congeladas, criticos de audio en cuatro niveles y espectrogramas de auditoria), en lugar de generacion opaca.

El repositorio en Hugging Face ocupa 0,0 GB y no contiene pesos de modelo; el pipeline declarado es `text-to-audio`, aunque la generacion musical real la ejecuta el agente mediante sintetizadores procedurales y herramientas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: skill/herramientas para agentes con motor de sintesis procedural (PolyBLEP, filtro SVF, reverb y delay) y scripts de mezcla/auditoria |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del agente anfitrion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (documentacion en ingles y chino simplificado) |
| Licencia | MIT (codigo); activos de audio con etiqueta CC0 |
| Formato de pesos | no disponible (sin pesos; el repositorio contiene scripts, referencias y previsualizaciones de audio) |

## Arquitectura y entrenamiento

ReelCue no entrena ni publica un modelo estadistico. Su "arquitectura" es un flujo de trabajo orquestado por un agente: un fichero `SKILL.md` define el procedimiento, y una serie de scripts de Python (`cue.py`, `scripts/audio_critic.py`, `scripts/synth_engine.py`) ejecutan las operaciones sobre el material audiovisual. El motor de sintesis `synth_engine.py` solo depende de `numpy` y `scipy` e implementa `synth_bass`, `synth_pluck`, `synth_pad` y efectos foley (`foley_click`, `foley_impact`, `foley_whoosh`), con osciladores PolyBLEP limitados en banda, filtro de variables de estado (SVF), humanizacion con semilla, envio de sala compartido y delay estereo sincronizado al tempo.

La capa de produccion se apoya en `mix.json` como fuente unica de enrutado (pistas `drums/bass/pad/fx/voice`), en FFmpeg para el muxing y en integracion nativa con Remotion (`@remotion/media`) y con NLE. La innovacion tecnica destacable no esta en el aprendizaje automatico, sino en la verificabilidad: congelado de pistas (`cue.py freeze --freeze drums,bass`) con comprobacion SHA-256 de las fuentes y del bus musical pre-duck, eventos ligados a numeros de fotograma exactos (el ejemplo documentado desplaza `logo_chime` +12 fotogramas a 60 fps, equivalente a +200 ms o +9.600 muestras a 48 kHz), y audicion A/B solo con ganancia igualada a 0,0 LU segun EBU R128. No se documenta entrenamiento, dataset, RLHF ni DPO porque no aplica.

## Capacidades

- Produccion musical para video: genera puntuaciones multitrack sincronizadas con el fotograma, con mezcla separada de bateria, bajo, pad, efectos y voz.
- Preservacion del sonido original: mantiene dialogo y sonido directo mientras inserta musica y micro-foley.
- Sincronizacion precisa a imagen: fijacion de eventos discretos a numeros de fotograma bajo `events` en `mix.json`.
- Revisiones que preservan la edicion: congelado de pistas aprobadas con verificacion SHA-256 y renders siempre en directorio de salida nuevo.
- Audicion estilo DAW: solo/mute de ventanas temporales (`--from`, `--to`, `--only`) y muxing opcional con video.
- Comparacion A/B con igualdad de sonoridad: `cue.py ab` con correspondencia EBU R128 solo en ganancia, sin pitido por defecto y fronteras temporales exactas en JSON.
- Critico de audio determinista en cuatro niveles: `FAIL` (bloqueos duros probables: decodificacion, NaN, duracion, pico real codificado, lock roto), `WARN` (correlacion estereo negativa sostenida, perdida en plegado a mono, enmascaramiento de dialogo tras ducking, desequilibrio L/R), `INFO` (pistas artisticas) y `UNAVAILABLE` (comprobaciones omitidas).
- Auditoria visual: genera `audit_spectrogram.png` con lineas de corte de video, bandas de voz e informes separados de RMS y EBU R128 LUFS.
- Integracion con agentes: skill instalable con `SKILL.md`, soporte de MCP y flujo documentado para Claude Code; el agente comprueba de forma separada si puede crear pistas y si puede escuchar audio.
- Degradacion declarada: si el agente no puede escuchar los clips, utiliza perfiles de estilo y mediciones y debe declarar la limitacion en lugar de sustituir una puntuacion previa.
- Generacion de audio textual: pipeline declarado `text-to-audio` con tres direcciones musicales comparables y produccion One-Shot a partir de un brief completo.

## Casos de uso

- Puntuacion de anuncios y piezas cortas: el agente recibe el video, propone tres direcciones musicales y mezcla una banda sonora con ducking sobre la voz en off; el pipeline `text-to-audio` y las nueve previsualizaciones de 10 segundos cubren formatos publicitarios breves.
- Vlogs y contenido narrativo: la preservacion del sonido original y la separacion de buses (`drums/bass/pad/fx/voice`) permiten anadir musica sin tapar el habla, con enmascaramiento de dialogo detectado automaticamente en nivel `WARN`.
- Postproduccion con cambios tardios de montaje: al ligar efectos concretos a numeros de fotograma y congelar `drums` y `bass`, un recorte de imagen posterior desplaza solo el cue afectado y mantiene el resto bit a bit.
- Revisiones con clientes o direccion: `cue.py ab` y `cue.py audition` permiten presentar dos versiones igualadas a 0,0 LU y aislar ventanas con solo/mute sin tocar el master.
- Control de calidad en cadena de montaje: `scripts/audio_critic.py` actua como puerta automatica que distingue fallos bloqueantes (NaN, duracion, pico real codificado, lock roto) de avisos que requieren escucha humana, con espectrograma y lineas de corte como evidencia.
- Diseno de micro-foley para cine independiente: los sintetizadores `foley_click`, `foley_impact` y `foley_whoosh` con humanizacion con semilla permiten cubrir golpes y transiciones sin bancos de sonido con licencias restrictivas.
- Integracion en pipelines NLE y Remotion: la integracion nativa con `@remotion/media` y con NLE facilita renderizar audio sincronizado junto a la composicion de video en flujos programaticos.
- Prototipado de bibliotecas musicales: la libreria de previsualizaciones (ads, voiceover, vlogs, cine narrativo) sirve como referencia de estilo seleccionable mediante el boton Copy Prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta verificaciones locales de ingenieria: en v2.6.0, un desplazamiento de `logo_chime` de +12 fotogramas a 60 fps (+200 ms, +9.600 muestras a 48 kHz) con `drums` y `bass` congelados produce fuentes y bus pre-duck identicos bit a bit por SHA-256, y una pareja A/B igualada en ganancia con diferencia de 0,0 LU.

## Requisitos de hardware

- VRAM estimada: no aplica; no hay pesos de modelo que cargar en GPU.
- GPU recomendadas: no disponible; el cuello de botella es CPU (sintesis con numpy/scipy y operaciones de FFmpeg).
- GPU de consumo: no aplica.
- Entorno de ejecucion: Python con `numpy` y `scipy` como dependencias del motor de sintesis, FFmpeg para mezcla y muxing, y opcionalmente Remotion (`@remotion/media`) para la capa de composicion de video.
- Opciones de despliegue: instalacion del skill mediante el ZIP de la release y ejecucion a traves de un agente compatible (Claude Code con MCP), o uso del Web Studio en `reelcue.cashcash.dev/studio` y del Space de Hugging Face `cashinmyhouse/ReelCue-Studio`.
- Latencia y throughput: no disponibles; no se publican mediciones de rendimiento.

## Comparativa con modelos similares

| Aspecto | ReelCue v2.8.0 | Modelos text-to-audio con pesos (p. ej. familia MusicGen) | Librerias de sintesis procedural (p. ej. scripts Csound/SuperCollider) |
|---|---|---|---|
| Naturaleza | Skill/herramientas para agentes, sin pesos | Modelo neuronal generativo | Codigo de sintesis determinista |
| Parametros | no disponible | Decenas a miles de millones segun variante | no aplica |
| Contexto | Depende del agente anfitrion | Ventanas de generacion por segundos de audio | no aplica |
| Sincronizacion a fotograma | Si, ligada a numeros de fotograma y eventos | No de forma nativa | Requiere implementacion manual |
| Auditoria verificable | Si (SHA-256, critico de cuatro niveles, LUFS/RMS, espectrograma) | no disponible | Depende del script |
| Licencia | MIT en codigo; etiqueta CC0 en activos | Variable segun modelo | Variable |
| Disponibilidad | Hugging Face, GitHub, Space y Web Studio | Amplia en Hugging Face | Repositorios dispersos |

Las filas correspondientes a modelos neuronales y librerias procedurales no se basan en datos publicados en la informacion disponible; son categorias de referencia para contextualizar la ficha.

## Limitaciones y advertencias

- No es un modelo generativo: no existen pesos ni cuantizaciones; la calidad musical depende del motor de sintesis procedural y de las instrucciones del agente que lo orquesta.
- La capacidad de escuchar es condicional: si el agente anfitrion no dispone de entrada de audio, las comprobaciones artisticas quedan mitigadas mediante perfiles de estilo y mediciones, y la limitacion debe declararse.
- El repositorio en Hugging Face pesa 0,0 GB y registra 0 descargas: el proyecto es muy reciente (creado el 22 de diciembre de 2026, actualizado el 24 de diciembre de 2026) y no existe historial publico de uso en produccion.
- Las previsualizaciones de la libreria son solo de referencia; su uso como sustitucion de una composicion original podria no estar alineado con el flujo previsto por el autor.
- El repositorio no declara idiomas soportados; la documentacion disponible esta en ingles y chino simplificado, lo que limita la operacion con instrucciones en castellano sin adaptacion.
- La licencia del codigo es MIT, pero la etiqueta CC0 en activos debe verificarse archivo por archivo antes de un uso comercial.
- El critico de audio distingue explicitamente entre comprobaciones automaticas y escucha humana: los niveles `WARN` e `INFO` no sustituyen una revision artistica.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de robustez, al no existir un modelo estadistico subyacente con comportamiento probabilistico documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cashinmyhouse/ReelCue
- Space asociado: https://huggingface.co/spaces/cashinmyhouse/ReelCue-Studio
- Repositorio en GitHub: https://github.com/bmz404/ReelCue
- Descarga del skill (ZIP): https://reelcue.cashcash.dev/ReelCue.zip
- Releases y notas: https://github.com/bmz404/ReelCue/releases/latest
- Licencia: https://github.com/bmz404/ReelCue/blob/main/LICENSE
- Documentacion en chino simplificado: https://github.com/bmz404/ReelCue/blob/main/README.zh-CN.md
- Flujo del director: https://github.com/bmz404/ReelCue/blob/main/references/director.md
- Guia de estilos: https://github.com/bmz404/ReelCue/blob/main/references/style-guide.md
- Ejecucion y revision: https://github.com/bmz404/ReelCue/blob/main/references/execution.md
- Web Studio: https://reelcue.cashcash.dev/studio
- Biblioteca de previsualizaciones: https://reelcue.cashcash.dev/library
- Demo antes/despues: https://bmz404.github.io/ReelCue/?film=before-after
