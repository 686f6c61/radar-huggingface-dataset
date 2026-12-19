# mickael-palma/mila-helpers

## Resumen

`mickael-palma/mila-helpers` no es un modelo de lenguaje generativo, sino un repositorio de modelos y utilidades de audio y música empaquetados para Mila, una aplicación de partituras para macOS. El repositorio agrupa redes de transcripción, separación de fuentes, detección de tempo y reconocimiento de voz convertidas a Core ML (y, en un caso, a MLX en 8 bits), junto con binarios auxiliares que las ejecutan usando únicamente los frameworks de Apple (Core ML y Accelerate), sin requerir Xcode, Swift ni Python. Está orientado a Apple Silicon con macOS 15 o superior.

Su relevancia radica en que demuestra un patrón de distribución de pesos con licencias heterogéneas: los modelos con licencia permisiva (MIT, Apache-2.0) se publican directamente en el repositorio, mientras que los modelos con licencias restrictivas o sin licencia declarada se distribuyen como plantillas vacías (red Core ML sin pesos más una receta de mapeo de tensores) que la aplicación completa en el Mac del usuario descargando el checkpoint original y verificando su SHA-256. El repositorio ocupa 5,3 GB e incluye un `manifest.json` con tamaños, hashes y rutas de instalación.

El conjunto cubre transcripción de piano (Transkun 2.0), detección de pulsos (Beat This `final0`), transcripción multipista (dettato y dettato-drums), transcripción de guitarra (CNN-MTL), letras sobre música (w2v-bert 2.0 CTC), separación de fuentes (HTDemucs y HTDemucs_ft bass), reconocimiento de voz (Qwen3-ASR 1.7B en 8 bits) y plantillas para BS-RoFormer y GAME 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: CNN-MTL, w2v-bert 2.0 (transformer), HTDemucs (Hybrid Transformer), Transkun 2.0 (semi-CRF sobre eventos), Beat This, dettato, Qwen3-ASR 1.7B |
| Parametros totales | No disponible (varía por submodelo; Qwen3-ASR 1.7B es el mayor con tamaño nominal declarado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelos de audio, no de texto generativo) |
| Tipos de cuantizacion | Core ML (precisión no especificada) y MLX 8-bit para Qwen3-ASR 1.7B |
| Idiomas soportados | No disponible (letras y voz dependen del submodelo; w2v-bert music-lyrics y Qwen3-ASR) |
| Licencia | Mixta (`mixed`): código propio de Mila con todos los derechos reservados; submodelos MIT, Apache-2.0, GPL-3.0, CC BY-NC-SA 4.0 y otros sin licencia declarada |
| Formato de pesos | Core ML, safetensors, MLX 8-bit y plantillas sin pesos (`templates/`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: reempaqueta pesos publicados por terceros, sin modificar su valor, mediante scripts `coreml.py` basados en el constructor MIL de `coremltools`. Cada submodelo conserva la arquitectura de su autor original: Transkun 2.0 usa transcripción de piano basada en eventos con semi-CRF neuronales; Beat This es un detector de pulsos; dettato y dettato-drums son modelos de transcripción multipista; Guitar-Transcription CNN-MTL extrae trastes por cuerda a partir de espectros constant-Q armónicos y Mel; w2v-bert 2.0 music lyrics CTC realiza reconocimiento de letras; HTDemucs es un Hybrid Transformer para separación de fuentes; y Qwen3-ASR 1.7B es un modelo de reconocimiento de voz convertido a MLX en 8 bits.

No se proporcionan datos sobre volúmenes de entrenamiento, composición de datasets ni procesos de alineación (RLHF/DPO), ya que el repositorio no entrena. La innovación técnica destacable es el mecanismo de plantillas: para modelos cuya licencia no permite redistribución, se publica la red Core ML con el archivo de pesos vacío y una receta que indica qué tensor del autor ocupa cada posición; el helper (`mila-stems --prepare`, `mila-voice --prepare`) descarga el checkpoint original desde su fuente fijada, verifica su SHA-256 y rellena la plantilla en el equipo del usuario. El autor afirma haber comprobado que las plantillas no contienen ningún número de los autores originales.

## Capacidades

- Transcripción de piano a eventos (notas, onset, offset) con Transkun 2.0.
- Detección de pulsos y tempo con Beat This `final0`.
- Transcripción multipista de banda (piano, bajo, batería, guitarra) con dettato y dettato-drums.
- Transcripción de guitarra por cuerda y traste con CNN-MTL.
- Reconocimiento de letras cantadas con w2v-bert 2.0 music lyrics CTC.
- Separación de fuentes (stems) con HTDemucs y HTDemucs_ft bass; plantillas para BS-RoFormer-SW, tres expertos BS-RoFormer y GAME 1.0 large.
- Reconocimiento de voz para extraer las palabras de una canción cuando no se aportan letras (Qwen3-ASR 1.7B, en fase de prueba, no integrado aún en ningún helper ni en `manifest.json`).
- Ejecución local en Apple Silicon sin dependencias de Python, Swift ni Xcode.
- Verificación de integridad mediante SHA-256 en `manifest.json`.
- No dispone de generación de texto, tool calling, agentes ni capacidades multimodales fuera del audio.

## Casos de uso

- Transcripción de piano para partituras: Transkun 2.0 convierte una grabación en eventos de nota que la app Mila puede renderizar como partitura, aprovechando su diseño específico para piano solista.
- Detección de tempo y cuadrícula rítmica: Beat This `final0` permite alinear la partitura con la grabación y sincronizar la reproducción en Mila.
- Separación de pistas para práctica instrumental: HTDemucs y HTDemucs_ft bass aíslan voces, batería, bajo y otros stems para estudiar o mezclar una canción en local.
- Transcripción de banda completa: dettato y dettato-drums generan pistas MIDI de piano, bajo, batería y guitarra a partir de una mezcla, útil para arreglos y análisis musical.
- Extracción de letras y alineación con notas: w2v-bert 2.0 music lyrics CTC obtiene el texto cantado y el helper lo alinea con las notas; el autor reporta en su prueba con Qwen3-ASR 71 % de palabras a menos de 0,15 s de su nota cuando se dispone de letras encontradas.
- Identificación de canción a partir de la letra: en la prueba del autor con Qwen3-ASR, 10 de 12 canciones fueron localizadas por sus palabras, lo que permite emparejar grabaciones con metadatos.
- Transcripción de guitarra para tablaturas: CNN-MTL infiere traste por cuerda a partir de espectros, adecuado para generar tablaturas de guitarra acústica o eléctrica.
- Flujo de trabajo sin Python en macOS: instalación desde Ajustes → Helpers de Mila en equipos Apple Silicon con macOS 15 o posterior, sin necesidad de entorno de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la información disponible. El autor incluye una única medición interna para Qwen3-ASR 1.7B en 8 bits sobre doce canciones: identificación de canción por sus palabras en 10/12 casos, 71 % de palabras a menos de 0,15 s de su nota con las letras encontradas, y 49 minutos de música procesados en 5 minutos.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon con macOS 15 o superior; los helpers usan únicamente Core ML y Accelerate.
- Tamaño del repositorio completo: 5,3 GB; el mayor submodelo es Qwen3-ASR 1.7B en MLX 8-bit con 2,5 GB.
- Submodelos por tamaño: w2v-bert music lyrics 1,17 GB; HTDemucs y HTDemucs_ft bass 204 MB cada uno; piano-listener 124 MB; beat-listener 81 MB; band-listener 36 MB; guitar-listener 17 MB; plantillas 20 MB.
- No se especifican modelos concretos de chip (M1, M2, M3, M4) ni VRAM/unified memory mínima en la información disponible.
- Opciones de despliegue: aplicación Mila (instalación desde Ajustes → Helpers) y binarios `bin/mila-*`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo la medición de Qwen3-ASR (49 min de música en 5 min).

## Comparativa con modelos similares

No disponible: el repositorio no es un modelo único y no se han proporcionado alternativas comparables en la información recibida.

## Limitaciones y advertencias

- Licencias heterogéneas: el código propio de Mila es "todos los derechos reservados, uso gratuito con Mila"; algunos submodelos son GPL-3.0 (anvuew FT1) o CC BY-NC-SA 4.0 (GAME 1.0 large, uso no comercial), y otros no declaran licencia (BS-RoFormer-SW, BS-RoFormer Leap Xe, MVSep Mega-53 drums), lo que impide redistribución.
- Los modelos sin licencia permisiva no se incluyen como pesos: requieren descarga externa y verificación SHA-256 en el equipo del usuario; sin conexión a la fuente original, esos helpers no funcionan.
- Dependencia exclusiva de macOS 15+ en Apple Silicon; no hay soporte para Linux, Windows ni GPUs NVIDIA.
- Qwen3-ASR 1.7B está en fase de prueba, no está referenciado en `manifest.json` y ningún helper lo usa todavía.
- El rendimiento en idiomas distintos del inglés no está documentado; los idiomas soportados figuran como no disponibles.
- No se detallan sesgos, tasas de alucinación ni límites de duración de audio por submodelo.
- El repositorio no ofrece pipeline declarado en Hugging Face ni demos interactivas; la integración está pensada para la aplicación Mila.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mickael-palma/mila-helpers
- Licencia y aviso: https://huggingface.co/mickael-palma/mila-helpers/blob/main/README.md
- Transkun: https://github.com/Yujia-Yan/Transkun
- Beat This (CPJKU): https://huggingface.co/safe-models/beat-this-final0
- dettato: https://huggingface.co/kobimusic/dettato
- dettato-drums: https://huggingface.co/kobimusic/dettato-drums
- Guitar-Transcription: https://github.com/ErenReyhanlioglu/Guitar-Transcription
- Guitar-Transcription CNN-MTL: https://huggingface.co/MehmetErenn0/guitar-transcription-cnn-mtl
- w2v-bert music lyrics CTC: https://huggingface.co/mrfakename/w2v-bert-2.0-music-lyrics-ctc
- HTDemucs: https://github.com/facebookresearch/demucs
- HTDemucs en MLX: https://huggingface.co/iky1e/demucs-mlx
- Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Qwen3-ASR 1.7B 8-bit MLX: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-8bit
- BS-RoFormer-SW: https://huggingface.co/lumabeat/bs-roformer-sw
- BS-RoFormer Leap Xe: https://huggingface.co/pcunwa/BS-Roformer-Leap
- BS-RoFormer MVSep Mega-53 stems: https://huggingface.co/noblebarkrr/BS-Roformer-MVSep-Mega-53-stems
- BS-RoFormer anvuew: https://huggingface.co/anvuew/BS-RoFormer
- GAME 1.0 (OpenVPI): https://github.com/openvpi/GAME
