# mhebestadt/sqor-leadsheet-v1

## Resumen

`sqor-leadsheet-v1` es un detector de simbolos musicales de 58 clases desarrollado por `mhebestadt` y empaquetado como bundle CoreML compilado para Apple Silicon. Se integra en el motor `ToneStoryStudio/sQorEngine` para realizar reconocimiento optico de partituras (OMR) de hojas de melodia de pentagrama unico (*lead sheets*) y convertir PDFs en MusicXML 4.0, MXL, MIDI, JSON, ABC o ChordPro de forma completamente offline.

El modelo se basa en una arquitectura YOLO11s con `nms=False` y salida Float32 cruda, entrenada en modo *clean-room* con corpus de dominio publico y CC0 del dataset PDMX, reescritos con LilyPond 2.26 en cuatro fuentes musicales abiertas. El problema que resuelve es la digitalizacion fiable de partituras impresas sin depender de servicios en la nube, algo relevante para editores musicales, musicologos y desarrolladores de apps de partituras en macOS y iOS.

Con un peso de 31 MB comprimido y una latencia de aproximadamente 6,4 ms por compas en Apple M4 Pro, es un modelo pequeno y orientado a producto. Su licencia AGPL-3.0 condiciona el uso comercial y debe tenerse en cuenta antes de integrarlo en productos cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (object detection, `nms=False`, salida cruda Float32 `var_1226`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada imagen RGB 1280x320) |
| Tipos de cuantizacion | Compute Float16 en bundle CoreML compilado |
| Idiomas soportados | no disponible (OCR de letras y acordes via Apple Vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | CoreML compilado (`sqor-leadsheet-v1.mlmodelc`), 31 MB zipped / 36,1 MB unzipped, SHA-256 `d66a7fd0e4bdd3914d4bf8d82eb4b8580952cb6968b77b1617ca22e8e08a7412` |

Notas adicionales: entrada `image` de 1280x320 RGB con letterbox centrado 1:1 y pad `(114, 114, 114)`; geometria canonica de tira `staffSpace = 20px`, `height = 320px`, `staffCenterY = 172px`, `BARLINE_MARGIN = 24px`; 58 clases de simbolos de altura, ritmo, barras y roadmap; requiere macOS 13+ o iOS 16+.

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO11s adaptado a simbolos de notacion musical. Recibe tiras canonicas de un compas a `staffSpace = 20px` y predice cajas y clases entre 58 categorias (alturas, figuras ritmicas, barras de compas y simbolos de roadmap). La salida es cruda sin NMS, con deteccion postprocesada por `sQorCore` para segmentacion de compases y despliegue de forma de cancion, y por `sQorLeadSheet` para decodificacion de altura y ritmo guiada por glifos.

El entrenamiento es 100% *clean-room*: cero PDFs con copyright. La fuente es el corpus PDMX filtrado por `subset:no_license_conflict` con partituras de pentagrama unico en `publicdomain` y `cc-zero`, mas ejercicios sinteticos para simbolos raros. Todo se reescribio con GNU LilyPond 2.26 usando cuatro fuentes musicales (`emmentaler`, `gonville`, `beethoven`, `lilyjazz`) con extraccion exacta de bounding boxes SVG. El dataset consta de 25 392 recortes de un compas multi-fuente (21 816 train / 3 576 val) que cubren las 58 clases. Los acordes y letras se resuelven mediante Apple Vision OCR en lugar de por el detector.

## Capacidades

- Deteccion de 58 clases de simbolos musicales en hojas de melodia de pentagrama unico.
- Decodificacion de altura, ritmo, compases y estructura de roadmap por `sQorLeadSheet`.
- Reconocimiento de cifrado de acordes y letras via Apple Vision OCR.
- Exportacion verificada a W3C MusicXML 4.0 (validado por XSD), MXL, MIDI, JSON, ABC y ChordPro.
- Transposicion tonal programatica (`sheet.transpose(semitones:)`).
- Ejecucion 100% offline en Apple Silicon, sin llamadas a la nube ni runtime Python.
- SDK Swift empaquetado con SwiftPM (`import sQorLeadSheet`) y CLI `sqor-leadsheet`.
- No incluye capacidades de generacion de texto, razonamiento simbolico, tool calling ni agentes.

## Casos de uso

- Digitalizacion de cancioneros en PDF: lotes de *lead sheets* de dominio publico convertidos a MusicXML 4.0 sin salida a internet, apto para archivos musicales y bibliotecas.
- Edicion en MuseScore: exportar a MusicXML o MXL para reescritura directa en MuseScore 4 con la misma geometria de sistema preservada.
- Aplicaciones iOS de partituras: escaneo desde la camara o importacion de PDFs dentro de una app nativa, gracias a la latencia de ~6,4 ms por compas en M4 Pro.
- Transposicion automatica para interpretacion: usar `transpose(semitones:)` antes de exportar a ChordPro o MusicXML para adaptar tono a cantantes o instrumentos.
- Investigacion musicologica: generar MusicXML de corpus historicos de dominio publico para analisis armonico y estadistico reproducible.
- Pipeline de edicion para editoriales: preprocesar manuscritos impresos o grabados y obtener MIDI para verificacion auditiva antes de la correccion manual.
- Integracion en DAWs o herramientas de ensayo: exportar a MIDI y ABC desde una hoja escaneada para generar pistas de guia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente):

| Metrica | Valor |
|---|---|
| Bar Alignment (accuracy) | 99,8 |
| Pitch-Seq F1 | 97,8 |
| Onset + Pitch F1 | 96,0 |
| Full Note F1 | 95,3 |
| Chord Symbol F1 | 90,6 |
| Lyric Token F1 | 87,8 |
| W3C MusicXML 4.0 XSD Pass Rate | 100,0 |
| Validation Peak mAP50-95 (4 fuentes LilyPond) | 97,68 (Precision 97,3 / Recall 98,6) |

Dataset evaluado: PDMX Held-Out Test Split (84 PDFs Gold-Tier generados con MuseScore 4.6.5, cross-engraver OOD). Caso destacado en la model card: *The Bells of St. Mary's* (CC0), con 34/34 compases alineados (100,0%), 8/8 saltos de sistema preservados y 100,0% de Full Note F1.

## Requisitos de hardware

- VRAM no aplica: es un bundle CoreML de 36,1 MB descomprimido orientado a memoria unificada de Apple Silicon.
- Requiere macOS 13+ o iOS 16+ sobre Apple Silicon (M-series); no funciona en Linux ni Windows.
- Latencia declarada: aproximadamente 6,4 ms por compas en Apple M4 Pro.
- Despliegue via SwiftPM con `sQorEngine` (`sQorCore`, `sQorLeadSheet`) o mediante el CLI `sqor-leadsheet`.
- No disponible soporte para vLLM, llama.cpp, Ollama ni TGI: no es un modelo de lenguaje ni de pesos tipo GGUF/safetensors.
- Throughput estimado: no disponible (depende del motor Swift y del tamaño del PDF).

## Comparativa con modelos similares

No hay comparativa directa publicada en la informacion disponible. Alternativas del ecosistema OMR (Audiveris, oemer, homr) operan sobre imagenes de partituras completas y no sobre tiras de compas CoreML; la model card no aporta numeros comparativos con ellas.

| Modelo | Arquitectura | Contexto / entrada | Licencia | Formatos |
|---|---|---|---|---|
| `sqor-leadsheet-v1` | YOLO11s CoreML | tira de compas 1280x320 | AGPL-3.0 | CoreML |
| Alternativas OMR (Audiveris, oemer, homr) | no disponible en esta ficha | partitura completa | no disponible | varios |

## Limitaciones y advertencias

- Disenado exclusivamente para *lead sheets* de pentagrama unico; no cubre partituras multi-pentagrama, gran pentagrama de piano ni orquestales.
- Los resultados de benchmark son OOD cross-engraver frente a MuseScore 4.6.5, pero el entrenamiento se circunscribe a LilyPond 2.26 y a cuatro fuentes concretas; rendimiento en otras fuentes impresas o manuscritos no esta documentado.
- Sin marcas de tempo en la hoja, el motor asume 120 BPM por defecto.
- Acordes y letras dependen de Apple Vision OCR; su F1 (Chord Symbol 90,6 y Lyric Token 87,8) es la parte mas debil del pipeline y puede degradarse con tipografias poco habituales.
- Licencia AGPL-3.0: obliga a liberar el codigo derivado en red; el uso en productos cerrados comerciales exige revision legal.
- Requiere plataforma Apple (macOS 13+ / iOS 16+) y compilacion Swift; despliegue en servidores Linux no esta soportado.
- No se han publicado datos sobre sesgos musicales (generos, idiomas de letras) ni riesgos especificos de alucinacion en deteccion.
- El repositorio reporta 0 descargas y 0 likes en el momento de redactar; ecosistema joven y comunidad reducida.

## Enlaces

- [Hugging Face: mhebestadt/sqor-leadsheet-v1](https://huggingface.co/mhebestadt/sqor-leadsheet-v1)
- [Repositorio SDK ToneStoryStudio/sQorEngine](https://github.com/ToneStoryStudio/sQorEngine)
- [PDMX corpus (referenciado en la model card)](https://pdmx.synchroma.org) — enlace no confirmado en la informacion disponible
- [GNU LilyPond 2.26](https://lilypond.org) — herramienta citada para la reescritura del corpus
- [MuseScore 4](https://musescore.org) — herramienta citada para reescritura y validacion
- [Spec MusicXML 4.0 (W3C)](https://www.w3.org/2021/06/musicxml40/) — enlace de referencia no confirmado en la fuente
