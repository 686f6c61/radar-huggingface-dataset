# linus234/polyglot-lion-1.7b-v1.7-q8_0-gguf

## Resumen

Polyglot-Lion 1.7B v1.7 es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por Knovel Engineering (Quy-Anh Dang y Chris Ngo) mediante ajuste fino equilibrado del modelo Qwen3-ASR de 1.7B. Está orientado a las cuatro lenguas oficiales de Singapur (inglés, mandarín, tamil y malayo) y, en su versión v1.7, incorpora entrenamiento adicional para cubrir acentos de hokkien y cantonés presentes en Singapur. El repositorio documentado aquí es la cuantización Q8_0 en formato GGUF preparada por el usuario linus234 para el runtime CrispASR.

El modelo resuelve el problema de la transcripción multilingüe y de cambio de código (code-switching), frecuente en contextos como el manglish (mezcla de malayo e inglés). Su relevancia radica en que permite ejecutar ASR multilingüe con un único modelo de 1,7B de parámetros, con pesos en GGUF y un runtime C++ compatible con backends Vulkan, lo que facilita el despliegue en hardware de consumo.

A diferencia de una cuantización GGUF estándar para llama.cpp, este archivo incluye el codificador de audio Qwen3-ASR de 24 capas, el proyector MLP y los filtros mel de Whisper y la ventana de Hann incrustados en el propio GGUF, por lo que solo es utilizable con CrispASR (backend qwen3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio Qwen3-ASR (24 capas) + proyector MLP + decoder tipo LLM (familia Qwen3-ASR) |
| Parametros totales | 2.349.243.536 (2,35B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (345 de 710 tensores); pesos de conv 3D en F16; normas, sesgos y filtros mel en F32 |
| Idiomas soportados | Inglés (en), mandarín (zh), malayo (ms), tamil (ta); acentos hokkien y cantonés en Singapur |
| Licencia | MIT |
| Formato de pesos | GGUF (CrispASR-compatible, backend qwen3) |

Datos adicionales del archivo: tamaño del repositorio 2,5 GB; tamaño del vocabulario 151.936; 707 tensores convertidos sin descartes; GGUF intermedio en F16 de 4,70 GB.

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen/Qwen3-ASR-1.7B con una torre de audio de 24 capas, un proyector MLP y un decoder con vocabulario de 151.936 tokens. El ajuste fino de Knovel Engineering se realizó con un esquema de entrenamiento equilibrado por idioma sobre 12 conjuntos de datos: cuatro de mandarín (cv-mandarin, aishell1, aishell3, fleurs-mandarin), cuatro de tamil (fleurs-tamil, slr127, slr65, cv-tamil), dos de malayo (mesolitica-malay, fleurs-malay), uno de inglés (librispeech-english) y uno de singlish (nsc-singlish). La versión v1.7 añadió datos para cubrir acentos hokkien y cantonés en Singapur.

Una decisión de diseño destacable es que el modelo omite deliberadamente el condicionamiento por etiqueta de idioma durante el entrenamiento: infiere el idioma implícitamente a partir del audio. En CrispASR esto se traduce en que la opción `-l auto` es la recomendada y en que el registro `detected 'none'` es el comportamiento esperado. No se ha publicado información sobre el número total de tokens de entrenamiento, la composición exacta de cada conjunto ni el uso de RLHF o DPO.

La cuantización Q8_0 fue generada con `crispasr-quantize` (crispasr 0.8.61, git 1c8cfaab) a partir de una conversión F16 realizada con `models/convert-qwen3-asr-to-gguf.py`. Los filtros mel de Whisper (`audio.mel_filters`), la ventana de Hann (`audio.mel_window`), las normas y los sesgos se mantienen en F32, y las tres capas convolucionales del codificador de audio en F16, para preservar la precisión del procesamiento acústico.

## Capacidades

- Reconocimiento automático del habla multilingüe en inglés, mandarín, malayo y tamil.
- Manejo de cambio de código (code-switching), en particular manglish (malayo-inglés) y singlish.
- Identificación implícita del idioma sin etiquetado explícito (`-l auto`).
- Transcripción de audio a 16 kHz mono 16 bits PCM, previa conversión con ffmpeg desde formatos comprimidos.
- Cobertura de variedades lingüísticas adicionales de Singapur: acentos de hokkien y cantonés (v1.7).
- Ejecución local con el runtime CrispASR, incluido backend Vulkan.
- No dispone de reconocimiento de hablante, capacidad de traducción ni generación de texto fuera de la tarea de ASR.

## Casos de uso

- Transcripción de reuniones multilingües en Singapur: el modelo gestiona intervenciones en inglés, mandarín, malayo y tamil dentro de la misma grabación e infiere el idioma por segmento sin configuración manual, lo que simplifica el procesamiento por lotes de archivos WAV de 16 kHz.
- Subtitulado de contenido audiovisual con manglish: al estar entrenado con nsc-singlish y nsc-malay, transcribe de forma coherente el cambio entre malayo e inglés propio de la conversación cotidiana, un caso que los modelos monolingües suelen fallar.
- Atención al cliente telefónica: permite transcribir grabaciones de llamadas para generar actas y buscar palabras clave; la ausencia de etiqueta de idioma obligatoria reduce la lógica de enrutamiento previo.
- Despliegue en portátiles y equipos sin GPU dedicada: la cuantización Q8_0 de 2,5 GB puede ejecutarse con el backend Vulkan de CrispASR en GPUs integradas, como demuestra la prueba en una AMD Radeon 880M (1,8 veces en tiempo real con clips de 6,2 s).
- Archivado y cumplimiento documental en administraciones públicas de Singapur: el modelo cubre las cuatro lenguas oficiales con un único fichero de pesos bajo licencia MIT, lo que reduce la superficie de integración frente a mantener modelos separados por idioma.
- Investigación en ASR con cambio de código: el modelo sirve de referencia ejecutable en local para experimentos sobre manglish y singlish, y su conversión desde Qwen3-ASR permite comparar el ajuste fino equilibrado frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única medición publicada es la prueba de humo del cuantizado: transcripción de un clip manglish de 6,2 s (16 kHz mono) en 3,41 s, es decir, 1,8 veces en tiempo real, sobre el backend Vulkan de CrispASR 0.8.61 con una GPU integrada AMD Radeon 880M.

## Requisitos de hardware

- VRAM estimada: en torno a 2,5-3 GB para el fichero Q8_0 cargado (2,5 GB de pesos más buffers de activación del codificador de audio y del decoder); el GGUF F16 intermedio ocupa 4,70 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para procesamiento por lotes de audio; GPUs integradas con soporte Vulkan (probado en AMD Radeon 880M) son suficientes para uso interactivo.
- Cabe en GPU de consumo: sí, holgadamente en tarjetas con 4 GB o más de VRAM; la prueba publicada se ejecutó en una GPU integrada, lo que indica que también es viable en CPU con el tiempo adecuado.
- Opciones de despliegue: runtime CrispASR (`--backend qwen3`); no es compatible con llama.cpp estándar por incluir el codificador de audio y los filtros mel dentro del GGUF. No se ha documentado soporte en vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 1,8 veces en tiempo real sobre AMD Radeon 880M con Vulkan; no se dispone de cifras para GPUs dedicadas ni para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| linus234/polyglot-lion-1.7b-v1.7-q8_0-gguf | 2,35B | en, zh, ms, ta (más acentos hokkien y cantonés) | GGUF Q8_0 para CrispASR | MIT | Incluye codificador de audio y filtros mel en el GGUF |
| knoveleng/polyglot-lion-1.7b-v1.7 | 1,7B (según nombre y base) | en, zh, ms, ta | Pesos del checkpoint original (requiere conversión) | MIT | Modelo base del que deriva esta cuantización |
| Qwen/Qwen3-ASR-1.7B | 1,7B | no disponible | no disponible | no disponible | Modelo base original; su ajuste fino equilibrado por idioma es el objetivo de Polyglot-Lion |

No se han proporcionado datos de rendimiento comparativos entre estas opciones en la información disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: el GGUF no funciona con llama.cpp de texto estándar; requiere CrispASR con `--backend qwen3` porque contiene el encoder de audio, el proyector y los filtros mel incrustados.
- Uso obligatorio de detección automática de idioma: forzar `-l en`, `-l ms` o similares puede degradar el resultado, ya que el entrenamiento omitió el condicionamiento por etiqueta de idioma.
- Cobertura lingüística limitada: únicamente inglés, mandarín, malayo y tamil; el resto de idiomas no está soportado y no se garantiza el comportamiento fuera de ellos.
- Preprocesado de audio obligatorio: el audio debe convertirse a 16 kHz mono 16 bits PCM WAV con ffmpeg antes de la inferencia.
- Riesgo de alucinación en ASR: como todo modelo de reconocimiento del habla, puede generar texto plausible en segmentos de silencio, ruido o audio de baja calidad; los resultados no deben considerarse verificados sin revisión en contextos críticos.
- Sesgos: el ajuste fino está dominado por variedades de Singapur y por los conjuntos públicos empleados (AISHELL, FLEURS, CommonVoice, LibriSpeech); el rendimiento fuera de esos registros y acentos no está documentado.
- Precisión cuantizada: 345 de 710 tensores están en Q8_0, lo que puede introducir pequeñas pérdidas frente al checkpoint original; las capas de audio más sensibles quedan en F16 y F32 para mitigarlo.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los modelos y conjuntos de datos de origen citados en la model card.
- Estado del repositorio: 0 descargas y 0 me gusta en el momento de la consulta, y fecha de creación muy reciente; no hay evidencia comunitaria de validación.
- No se documenta longitud de contexto, número de tokens de entrenamiento ni benchmarks reconocidos, lo que impide garantizar prestaciones más allá de la prueba de humo publicada.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/linus234/polyglot-lion-1.7b-v1.7-q8_0-gguf
- Modelo base: https://huggingface.co/knoveleng/polyglot-lion-1.7b-v1.7
- Artículo (paper): https://arxiv.org/abs/2603.16184
- Runtime y cadena de herramientas CrispASR: https://github.com/CrispStrobe/CrispASR
- Organización Knovel Engineering: https://github.com/knoveleng
- Datasets citados: knoveleng/cv-mandarin, knoveleng/aishell1-mandarin, knoveleng/aishell3-mandarin, knoveleng/fleurs-mandarin, knoveleng/fleurs-tamil, knoveleng/slr127-tamil, knoveleng/slr65-tamil, knoveleng/cv-tamil, knoveleng/mesolitica-malay, knoveleng/fleurs-malay, knoveleng/nsc-singlish, knoveleng/librispeech-english (todos en https://huggingface.co/datasets/)
