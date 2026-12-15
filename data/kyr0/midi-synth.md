# kyr0/midi-synth

## Resumen

`kyr0/midi-synth` no es un modelo de lenguaje ni una red neuronal: es un repositorio de recursos de audio publicado en Hugging Face que reúne bancos de sonido SoundFont (formato SF2), bancos de instrumentos FM para chips OPL2/OPL3 y música de videojuegos en formato MIDI. Lo mantiene el desarrollador kyr0 como soporte del proyecto `defuss-midi-synth`, un sintetizador General MIDI escrito en TypeScript que funciona tanto en navegador como en renderizado offline.

El repositorio resuelve un problema de distribución: en lugar de empaquetar los bancos de sonido dentro del código del sintetizador, los sirve desde el Hub de Hugging Face (que permite peticiones cross-origin) en versiones sin comprimir y comprimidas con Brotli (`.br`), de modo que la librería cliente descarga y descomprime bajo demanda. El tamaño total del repositorio es de 0,3 GB.

Es relevante para desarrolladores de audio web, emuladores, motores de música de videojuegos y herramientas de renderizado MIDI que necesiten bancos General MIDI o bancos FM con licencias documentadas por conjunto, ya que cada banco conserva su propia licencia y los términos de uso varían entre ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de bancos de sonido (SoundFont SF2, bancos FM WOPL/IBK/BNK/TMB/OP2) y ficheros MIDI, no un modelo de IA |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta (`license: other`, `license_name: mixed`): cada conjunto tiene su propia licencia (GPL-2.0 para TimGM6mb, CC BY-SA 4.0 para OPL-3 FM 128M, licencias por banco en `fm_banks/`, sin licencia concedida para la música de Q-Pop) |
| Formato de pesos | SF2 (SoundFont), `.br` (Brotli), WOPL/WOPL3-BANK, WOPLX, IBK, BNK, TMB, OP2, MIDI |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El contenido se organiza en cuatro áreas: `soundfonts/TimGM6mb/` (SoundFont General MIDI 1.3 con 128 programas y 8 kits de percusión, 5.969.788 bytes, SHA-256 `c5378b62028c920cb11e4803327983fee2f2cdff5dc89c708e39da417e51c854`, procedente del paquete Debian `timgm6mb-soundfont_1.3.orig.tar.gz`); `soundfonts/OPL-3_FM_128M/` (SoundFont muestreado de un chip OPL3 FM, 135.020.964 bytes, SHA-256 `39bff96eee3dcfbce9665e3968701b894ca2136c7d0bd580281b2bbf59e80392`); `fm_banks/` y `fm_banks_new/` (colección de bancos de instrumentos OPL2/OPL3 de libADLMIDI, tomada de su rama master a fecha 2026-11-24); y `music/Q-Pop - Evolution im Weltraum (1993)/` (once pistas MIDI del juego de 1993).

La innovación técnica del conjunto es de empaquetado y distribución: cada banco se ofrece en versión plana y en copia `.br`, y `defuss-midi-synth` detecta y descomprime el fichero Brotli por sí mismo. El motor FM acepta únicamente ficheros WOPL binarios (`WOPL3-BANK`), como los de `fm_banks/wopl_files/`; los `.woplx` de `fm_banks_new/` usan el formato de texto de libADLMIDI y el sintetizador los rechaza por no ser WOPL.

## Capacidades

- Reproducción General MIDI con 128 programas y 8 kits de percusión mediante el SoundFont TimGM6mb.
- Síntesis FM mediante emulación de chips OPL2/OPL3 con bancos de instrumentos WOPL y formatos heredados (IBK, BNK, TMB, OP2).
- Carga de bancos de sonido remotos por URL desde el Hub de Hugging Face, con soporte de CORS.
- Descompresión Brotli integrada en el cliente para las copias `.br`.
- Renderizado offline de pistas MIDI (clase `OfflineSynth`) y síntesis en navegador (clase `MidiSynth`).
- Reproducción de música de videojuegos del conjunto Q-Pop (1993) tal como la usa la página de demostración.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: no es un modelo de lenguaje.

## Casos de uso

- Reproductor MIDI en navegador: cargar `soundfonts/TimGM6mb/TimGM6mb.sf2.br` mediante `MidiSynth.create` y reproducir ficheros MIDI estándar sin empaquetar el banco en el bundle de la aplicación.
- Renderizado offline de pistas: usar `OfflineSynth.create` con el SoundFont remoto para convertir MIDI a audio en un pipeline de servidor o en un service worker.
- Emulación de música de videojuegos DOS: cargar `soundfonts/OPL-3_FM_128M/OPL-3_FM_128M.sf2.br`, activar `useEngine('fm')` y cargar un banco WOPL como `fm_banks/wopl_files/fatman-4op.wopl.br` para aproximar el sonido de una Sound Blaster 16.
- Preservación y estudio de bancos FM históricos: los bancos de `fm_banks/` provienen de juegos y drivers de DOS y Windows, útiles para documentar instrumentación de época.
- Demostración y pruebas de motores de síntesis: la música de Q-Pop sirve como conjunto de prueba reproducible para comparar motores FM y SoundFont.
- Integración en herramientas de composición: un editor MIDI web puede resolver los bancos desde el Hub en lugar de alojarlos en su propio servidor, reduciendo el tamaño del despliegue.
- Distribución de bancos con licencias separadas: al mantener cada licencia junto a sus ficheros, un proyecto puede incluir solo los conjuntos cuyos términos le resulten aceptables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: la síntesis General MIDI y FM se ejecuta en CPU, en navegador o en Node.js mediante `defuss-midi-synth`.
- VRAM estimada: no aplica.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer, incluidos dispositivos móviles, siempre que el navegador soporte las APIs de audio empleadas por la librería.
- Opciones de despliegue: la librería `defuss-midi-synth` (paquete npm, módulos `defuss-midi-synth/offline` y navegador) apuntando a las URLs del Hub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. Como referencia de tamaño, el SoundFont TimGM6mb ocupa 5,97 MB sin comprimir y el OPL-3 FM 128M unos 135 MB, por lo que la carga inicial del segundo puede ser notable en redes lentas.

## Comparativa con modelos similares

| Proyecto | Tipo | Tamano | Licencia | Notas |
|---|---|---|---|---|
| `kyr0/midi-synth` | Bancos SF2 + FM + MIDI para sintetizador web | 0,3 GB (repo) | Mixta, por conjunto | Incluye copias Brotli y bancos de libADLMIDI |
| FluidR3_GM / MuseScore_General | SoundFont General MIDI | Cientos de MB | MIT / otras segun version | Solo SoundFont, sin bancos FM ni MIDI |
| libADLMIDI (repositorio original) | Biblioteca de síntesis OPL2/OPL3 y bancos | Variable | GPL-2.0 / LGPL | Origen de los bancos FM incluidos aquí; este repo es un espejo parcial |
| GeneralUser GS | SoundFont General MIDI | ~30 MB | Licencia propia permisiva | Alternativa ligera a TimGM6mb |

## Limitaciones y advertencias

- No es un modelo de IA: cualquier expectativa de inferencia de lenguaje, visión o agentes no aplica.
- Licencias heterogéneas: el código de `defuss-midi-synth` es MIT, pero ninguno de los ficheros del repositorio lo es. TimGM6mb es GPL-2.0, OPL-3 FM 128M es CC BY-SA 4.0 y los bancos de `fm_banks/` tienen términos por banco.
- `fm_banks_new/greyzone/` contiene bancos recopilados por los autores de libADLMIDI sin permiso explícito de sus autores; sus términos de uso son inciertos hasta que se conceda licencia. Para distribuciones que excluyan esos ficheros existen los reemplazos de `fm_banks_new/placeholders/`.
- La música de Q-Pop no tiene licencia concedida: los derechos permanecen en los compositores y editores, por lo que no debe redistribuirse ni usarse comercialmente.
- Los ficheros `.woplx` de `fm_banks_new/` no son compatibles con `loadFmBank`, que solo acepta WOPL binario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas definidos; no hay evidencia de uso en producción.
- El tamaño de 0,3 GB y la presencia de bancos de licencia incierta complican su uso directo en productos comerciales sin una auditoría previa de cada conjunto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kyr0/midi-synth
- Proyecto defuss-midi-synth: https://github.com/kyr0/defuss-midi-synth
- libADLMIDI (origen de los bancos FM): https://github.com/Wohlstand/libADLMIDI
- Paquete Debian timgm6mb-soundfont: https://packages.debian.org/timgm6mb-soundfont
