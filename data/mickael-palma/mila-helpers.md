# mickael-palma/mila-helpers

## Resumen

Mila helpers es un repositorio de programas auxiliares y modelos Core ML precompilados para Mila, una aplicacion de partituras para macOS. No se trata de un modelo de lenguaje ni de un modelo fundacional generativo: es un conjunto de utilidades de inferencia musical (separacion de pistas, transcripcion de piano, bajo, bateria y guitarra, deteccion de ritmo, transcripcion de letras y conversion de voz a canto) empaquetadas para ejecutarse exclusivamente sobre Apple Silicon con macOS 15 o superior, usando unicamente Core ML y Accelerate.

El repositorio lo mantiene mickael-palma y actua como canal de distribucion: la aplicacion Mila descarga los ficheros en una revision fijada y verifica cada uno contra el SHA-256 declarado en `manifest.json`. Los modelos subyacentes son de terceros (Transkun 2.0, Beat This, dettato, Guitar-Transcription CNN-MTL, w2v-bert 2.0 music lyrics CTC, htdemucs y BS-RoFormer, entre otros), convertidos a Core ML sin alterar el valor de los pesos.

La relevancia es practica: permite instalar capacidades de analisis musical en una app de escritorio sin requerir Xcode, Swift ni Python, y sin redistribuir pesos cuya licencia no lo permita (en esos casos se publica solo una plantilla que el usuario rellena en su Mac a partir del checkpoint original). El tamano total del repositorio es de 2,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo de redes: transformer hibrido (htdemucs), CNN-MTL (guitarra), semi-CRF (Transkun), CTC sobre w2v-bert 2.0 (letras), BS-RoFormer y GAME 1.0; todas convertidas a Core ML |
| Parametros totales | no disponible (no se declara el recuento por modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos Core ML y safetensors sin cuantizacion declarada |
| Idiomas soportados | no disponible (la transcripcion de letras depende del modelo CTC subyacente) |
| Licencia | mixta (`license: other`, `license_name: mixed`); cada componente tiene su propia licencia (MIT, Apache-2.0, GPL-3.0, CC BY-NC-SA 4.0, sin licencia declarada) |
| Formato de pesos | Core ML (`.mlmodel`/`.mlpackage`), safetensors y plantillas sin pesos en `templates/` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: agrupa conversiones. Cada componente conserva la arquitectura de su autor original. `models/piano-listener/` contiene la red de transcripcion de piano de Transkun 2.0 (semi-CRF a nivel de evento, Yan y Duan, NeurIPS 2021) junto con sus pesos en safetensors. `models/beat-listener/` aloja Beat This `final0` (CPJKU). `models/band-listener/` incluye dettato y dettato-drums (kobimusic). `models/guitar-listener/` es la CNN-MTL de Guitar-Transcription (fold 2), que estima el traste de cada cuerda a partir de espectros constant-Q armonicos y Mel. `models/w2v-bert-music-lyrics/` es un CTC sobre w2v-bert 2.0 para letras musicales. `models/htdemucs/` y `models/htdemucs_ft-bass/` son Hybrid Transformer Demucs de Meta.

Las conversiones se generan con el script `coreml.py` de cada helper mediante el constructor MIL de coremltools, a partir de los pesos publicados por los autores, sin modificar su valor. Para los modelos cuya licencia impide la copia (BS-RoFormer-SW, los expertos Finest de BS-RoFormer y GAME 1.0 large de OpenVPI) se publican solo plantillas en `templates/`: la red Core ML con el fichero de pesos vacio y una receta que indica que tensor del autor va en cada posicion. El helper descarga el checkpoint original desde su fuente fijada, verifica su SHA-256 y rellena la plantilla en la maquina del usuario mediante `mila-stems --prepare` y `mila-voice --prepare`. El autor indica que cada plantilla se comprobo para no contener ningun valor numerico de los autores. La compilacion corresponde al commit `4794bb4b` de Mila.

## Capacidades

- Separacion de pistas (stems) mediante htdemucs, htdemucs_ft (modelo de bajo) y, previa preparacion, BS-RoFormer-SW y sus expertos Finest (Leap Xe, MVSep Mega-53 drums, anvuew FT1).
- Transcripcion de piano con Transkun 2.0, incluyendo ventanas de analisis y bandas Mel leidas desde safetensors.
- Deteccion de ritmo (beats) con Beat This `final0`.
- Transcripcion de bajo y bateria con dettato y dettato-drums.
- Transcripcion de guitarra por cuerda y traste con CNN-MTL.
- Transcripcion de letras musicales con CTC sobre w2v-bert 2.0.
- Conversion de voz a canto (voice) con GAME 1.0 large de OpenVPI, previa preparacion de la plantilla.
- Ejecucion sin dependencias de terceros: los helpers usan solo frameworks de Apple (Core ML y Accelerate), sin Xcode, Swift ni Python en el lado del usuario.
- Verificacion de integridad mediante SHA-256 por fichero contra `manifest.json`.
- No incluye generacion de texto, razonamiento, codigo, tool calling ni capacidades multimodales fuera del audio.

## Casos de uso

- Separacion de pistas para produccion musical: un usuario de Mila puede aislar voces, bajo, bateria y otros instrumentos de una mezcla usando htdemucs y los expertos BS-RoFormer, con la ventaja de que todo el procesamiento ocurre en local sobre Apple Silicon.
- Transcripcion de piano a partitura: Transkun 2.0 convierte grabaciones de piano en eventos de nota, adecuado para digitalizar interpretaciones sin pasar por herramientas externas.
- Analisis ritmico para DJs y productores: Beat This `final0` extrae la rejilla de beats para alinear bucles, calcular BPM o sincronizar ediciones.
- Transcripcion de bajo y bateria en contextos de aprendizaje: dettato y dettato-drums permiten obtener lineas de bajo y patrones de bateria de una grabacion para su estudio o reescritura.
- Transcripcion de guitarra para tablaturas: la CNN-MTL estima traste por cuerda a partir de espectros constant-Q y Mel, util para generar tablaturas aproximadas de grabaciones.
- Generacion de letras sincronizadas: el CTC sobre w2v-bert 2.0 permite alinear letras con el audio, aprovechable en apps de karaoke o subtitulado musical.
- Conversion de voz a canto: GAME 1.0 large, tras la preparacion local de la plantilla, permite transformar una voz hablada o cantada en una voz objetivo, con aplicaciones en demos y prototipos creativos.
- Integracion en flujos de escritorio sin entorno de desarrollo: al no requerir Xcode, Swift ni Python, el modelo encaja en despliegues donde el usuario final solo instala la app y los helpers desde Ajustes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon (M1 o posterior) con macOS 15 o superior; no hay soporte para Intel ni para otras plataformas.
- VRAM: no disponible; al ejecutarse sobre Core ML y Accelerate, la memoria se asigna de forma unificada en el chip Apple, no como VRAM dedicada.
- GPU recomendadas: no aplica en el sentido convencional; el modelo esta disenado para la GPU y la Neural Engine integradas de los chips Apple Silicon.
- Cabe en equipos de consumo: si, en cualquier Mac con Apple Silicon y macOS 15 o superior; el repositorio completo ocupa 2,8 GB en disco, aunque los helpers se instalan por componente.
- Opciones de despliegue: la aplicacion Mila (Ajustes, seccion Helpers) instala los ficheros desde una revision fijada del repositorio; no se contemplan vLLM, llama.cpp, Ollama ni TGI, que no aplican a Core ML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mila helpers | Suite de helpers de audio y musica en Core ML | no disponible | no aplica | Mixta (MIT, Apache-2.0, GPL-3.0, CC BY-NC-SA 4.0, sin licencia) | Hugging Face, uso con la app Mila |
| Demucs (Meta) | Separacion de fuentes | no disponible | no aplica | MIT | Codigo abierto en GitHub |
| Transkun 2.0 (Yan) | Transcripcion de piano | no disponible | no aplica | MIT | Codigo abierto en GitHub |
| GAME 1.0 (OpenVPI) | Conversion de voz a canto | no disponible | no aplica | CC BY-NC-SA 4.0 | Release en GitHub |

La comparativa es limitada porque Mila helpers no es un modelo unico sino un agregador de conversiones; los modelos de referencia son precisamente sus fuentes. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en esos terminos es inadecuado.
- Dependencia estricta de Apple Silicon y macOS 15 o superior; no hay version para Linux, Windows ni Macs Intel.
- Licencia mixta: cada componente tiene su propia licencia y algunas son restrictivas. GAME 1.0 large es CC BY-NC-SA 4.0 (no comercial), anvuew FT1 es GPL-3.0 (copyleft) y varios modelos BS-RoFormer no declaran licencia, lo que impide redistribuirlos y obliga a la preparacion local de plantillas.
- Los pesos de modelos sin licencia permisiva no estan en el repositorio; el usuario debe descargarlos de su fuente original, lo que anade pasos y depende de la disponibilidad de esas fuentes.
- La integridad depende de `manifest.json` y de la verificacion SHA-256; si la fuente original cambia, la preparacion de plantillas puede fallar.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero las transcripciones (notas, trastes, letras) son estimaciones y pueden contener errores, especialmente en mezclas densas o con instrumentos poco representados.
- Sesgos: no se documentan sesgos; los modelos subyacentes estan entrenados con datos musicales no descritos en la model card, por lo que su cobertura por genero, instrumento y estilo es desconocida.
- Idiomas: no se declara que idiomas cubre la transcripcion de letras; el rendimiento fuera del ingles es incierto.
- Para produccion: conviene fijar la revision del repositorio, verificar los SHA-256 y asumir que el rendimiento depende del chip Apple concreto; no hay datos publicos de latencia ni throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mickael-palma/mila-helpers
- Licencia (referencia en el propio README): https://huggingface.co/mickael-palma/mila-helpers/blob/main/README.md
- Transkun (Yujia Yan): https://github.com/Yujia-Yan/Transkun
- Demucs (Meta): https://github.com/facebookresearch/demucs
- Guitar-Transcription (ErenReyhanlioglu): https://github.com/ErenReyhanlioglu/Guitar-Transcription
- GAME (OpenVPI): release v1.0.0 en GitHub `openvpi/GAME`
- Beat This `final0`: `safe-models/beat-this-final0`
- dettato y dettato-drums: `kobusic/dettato`, `kobusic/dettato-drums`
- w2v-bert 2.0 music lyrics CTC: `mrfakename/w2v-bert-2.0-music-lyrics-ctc`
- htdemucs en MLX: `iky1e/demucs-mlx`
- BS-RoFormer-SW: `lumabeat/bs-roformer-sw`
- BS-RoFormer Leap: `pcunwa/BS-Roformer-Leap`
- BS-RoFormer MVSep Mega-53: `noblebarkrr/BS-Roformer-MVSep-Mega-53-stems`
- BS-RoFormer anvuew: `anvuew/BS-RoFormer`
