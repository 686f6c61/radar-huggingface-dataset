# ioprlef/Piano-Bell-Salamander-Piano

## Resumen

Piano Bell — Salamander Grand Piano V3 Sample Pack es un paquete de muestras de audio preprocesadas en formato OGG, no un modelo de inteligencia artificial. Lo publica el usuario ioprlef en Hugging Face como artefacto de soporte para Piano Bell, un sintetizador MIDI que se ejecuta en el navegador (repositorio `lyteenb/Piano-Bell`), con el formato de manifiesto `piano-bell-salamander-v3` y `schemaVersion: 3`.

El contenido son grabaciones del Salamander Grand Piano V3 (un Yamaha C5) realizadas por Alexander Holm, empaquetadas en OGG a partir de los paquetes `@audio-samples/piano-velocity{1..16}`, `piano-release`, `piano-pedals` y `piano-harmonics` 1.0.5 (wrapper MIT). Los ficheros OGG se copian sin modificar y el sintetizador los decodifica bajo demanda, cacheándolos en la Cache Storage del navegador.

Es relevante ahora para desarrolladores de audio web que necesiten un piano muestreado de calidad con carga perezosa y dos niveles de fidelidad (Fast y High) sin depender de un backend. El repositorio ocupa 0,1 GB y contiene 598 ficheros (77,47 MB) bajo licencia CC BY 3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (paquete de muestras de audio, no modelo neuronal) |
| Parametros totales | no disponible (no es un modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica (codificacion OGG/Vorbis) |
| Idiomas soportados | no aplica |
| Licencia | CC BY 3.0 (muestras); wrapper `@audio-samples` MIT |
| Formato de pesos | OGG (598 ficheros, 77,47 MB) |
| Instrumento | Salamander Grand Piano V3 (Yamaha C5), grabado por Alexander Holm |
| Raices de velocidad | 30 raices en tercera menor, A0–C8 (MIDI 21–108) |
| Capas de velocidad | Fast: 8 (v1, v3, v5, v7, v9, v11, v13, v16); High: 16 (v1–v16) |
| Frecuencia de decodificacion | Fast: 32 kHz; High: 44,1 kHz |
| Cola natural | Fast: 6–10 s; High: 12–18 s |
| Ruidos de release | 88 teclas cromaticas (`rel1..rel88`, MIDI 21–108) |
| Mecanica de pedal | 4 muestras (`pedalD1`, `pedalD2`, `pedalU1`, `pedalU2`) |
| Armonicos | 23 raices en tercera menor, A0–D#6 (MIDI 21–87), prefijo `harmS` |
| Tamano del repo | 0,1 GB |
| Manifiesto | `piano-bell-salamander-v3`, `schemaVersion: 3` |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento: es un conjunto de muestras PCM codificadas en OGG/Vorbis. La organizacion sigue un esquema de muestreo por capas de velocidad y raices de tono en intervalos de tercera menor, de modo que el sintetizador aplica desplazamiento de tono (pitch shifting) entre raices contiguas. Se incluyen ademas muestras de release por tecla, ruidos de mecanica de pedal y armonicos para enriquecer el timbre en pasajes sostenidos.

La innovacion practica no esta en el modelo sino en el empaquetado: dos niveles de calidad (Fast con 8 capas y decodificacion a 32 kHz; High con 16 capas y 44,1 kHz), decodificacion bajo demanda por capa de velocidad y raiz, cache en Cache Storage del navegador y fallback automatico a manifiestos v2. El origen y el mirror por defecto son `https://huggingface.co/ioprlef/Piano-Bell-Salamander-Piano/resolve/main/` y `https://hf-mirror.com/ioprlef/Piano-Bell-Salamander-Piano/resolve/main/`. La regeneracion local se hace con `node scripts/models/prepare_salamander_piano.mjs`.

## Capacidades

- Reproduccion de piano muestreado con 16 capas de velocidad (High) u 8 (Fast).
- Cobertura completa A0–C8 (MIDI 21–108) mediante 30 raices en tercera menor.
- Ruidos de release por tecla para evitar cortes artificiales al soltar.
- Mecanica de pedal (pulsacion y liberacion) con cuatro muestras dedicadas.
- Armonicos adicionales (`harmS`) para notas sostenidas y resonancia.
- Carga perezosa por capa de velocidad y raiz, con cache en el navegador.
- Compatibilidad con Web Audio y sintetizadores MIDI en cliente.
- Fallback a manifiestos v2 para compatibilidad retroactiva.
- No incluye generacion de texto, vision, tool calling ni razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Sintetizador de piano en navegador: integrar el manifiesto `piano-bell-salamander-v3` en Piano Bell para cargar capas de velocidad bajo demanda y decodificar en Web Audio sin backend.
- Aplicaciones de practica musical online: usar el tier Fast (32 kHz, 8 capas, cola de 6–10 s) para reducir el tiempo de carga inicial en conexiones lentas.
- Edicion o render offline de MIDI: emplear el tier High (44,1 kHz, 16 capas, cola de 12–18 s) para obtener mayor fidelidad dinamica en exportaciones.
- Educacion musical interactiva: reproducir escalas y arpegios sobre A0–C8 con ruidos de release por tecla que evitan artefactos al soltar notas.
- Simulacion de pedal en interpretaciones: usar `pedalD1`, `pedalD2`, `pedalU1` y `pedalU2` para modelar el comportamiento del pedal de sostenido.
- Investigacion en sintesis por muestreo: comparar pitch shifting entre raices de tercera menor y evaluar el impacto de los armonicos `harmS` en la resonancia.
- Demos y prototipos web: distribuir el paquete (77,47 MB) via Hugging Face o su mirror para pruebas de audio en cliente sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un paquete de muestras de audio, no aplican metricas de modelos de lenguaje (MMLU, HumanEval, GSM8K). Los unicos datos de rendimiento disponibles son de empaquetado: 598 ficheros, 77,47 MB, 30 raices de velocidad, 88 ruidos de release, 4 muestras de pedal y 23 raices de armonicos.

## Requisitos de hardware

- VRAM: no aplica; el recurso relevante es memoria del navegador y almacenamiento en Cache Storage.
- GPU: no requerida; la decodificacion OGG y la sintesis Web Audio se ejecutan en CPU.
- Compatibilidad con equipos de consumo: si, cualquier navegador moderno con Web Audio y Cache Storage.
- Despliegue: servidor estatico o CDN; el paquete se sirve desde Hugging Face o desde el mirror `hf-mirror.com`.
- Tamano en disco: 77,47 MB para el paquete completo; el tier Fast reduce el volumen descargado al usar 8 capas y 32 kHz.
- Latencia y throughput: no disponibles; dependen del navegador, del dispositivo y de la politica de precarga del sintetizador.
- Regeneracion local: Node.js con `node scripts/models/prepare_salamander_piano.mjs`.

## Comparativa con modelos similares

| Paquete | Formato | Capas de velocidad | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piano Bell — Salamander Grand Piano V3 (este) | OGG, 77,47 MB | 8 (Fast) / 16 (High) | A0–C8, 30 raices | CC BY 3.0 | Hugging Face y mirror |
| Salamander Grand Piano V3 original (Alexander Holm) | Grabaciones originales | no disponible en la informacion | no disponible en la informacion | CC BY 3.0 | archive.org |
| `@audio-samples/piano-velocity1..16` | OGG | 16 | no disponible en la informacion | MIT (wrapper) | npm |

No se dispone de datos comparativos de rendimiento subjetivo ni de latencia entre estos paquetes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni realiza razonamiento; cualquier evaluacion como modelo de lenguaje carece de sentido.
- Requiere atribucion a Alexander Holm bajo CC BY 3.0; el aviso completo esta en `LICENSE.txt` del repositorio.
- El wrapper `@audio-samples` es MIT, pero las muestras subyacentes mantienen CC BY 3.0; hay que respetar ambas condiciones.
- El pitch shifting entre raices de tercera menor puede introducir diferencias timbricas frente a un muestreo cromatico completo.
- Los ficheros OGG se copian sin modificar; cualquier mejora de calidad debe hacerse en el pipeline de preparacion.
- El tier Fast (32 kHz) reduce fidelidad en frecuencias altas respecto al tier High (44,1 kHz).
- El rendimiento depende del navegador y del soporte de Cache Storage; en entornos restringidos la cache puede no persistir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se declaran idiomas ni pipeline en los metadatos de Hugging Face, lo que refleja que no es un modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/ioprlef/Piano-Bell-Salamander-Piano
- Mirror: https://hf-mirror.com/ioprlef/Piano-Bell-Salamander-Piano/resolve/main/
- Repositorio Piano Bell: https://github.com/lyteenb/Piano-Bell
- Grabaciones originales: https://archive.org/details/SalamanderGrandPianoV3
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
