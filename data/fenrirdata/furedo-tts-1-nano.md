# FenrirData/Furedo-TTS-1-Nano

## Resumen
Furedo-TTS-1-Nano es un modelo text-to-speech ligero desarrollado por Fenrir Data Analytics Co., Ltd., un equipo con sede en Taiwan. Está diseñado para sintetizar voz en mandarín de Taiwan (zh-tw) y hokkien taiwanés (taigi/nan), y además soporta inglés, japonés y coreano. El modelo se distribuye en formato ONNX y puede ejecutarse tanto en navegador (mediante ONNX Runtime Web y WebAssembly) como en CPU, funcionando sin conexión una vez cargado.

El modelo resuelve un problema concreto: la mayoría de los sistemas TTS en chino adoptan acentos de China continental, mientras que Furedo-TTS-1-Nano prioriza el acento taiwanés, lee zhuyin (bopomofo) de forma nativa y es capaz de sintetizar taiwanés hokkien con romanización Tailo. Está orientado a creadores de vídeo, materiales educativos y aplicaciones locales en Taiwan que necesitan una voz reconocible y adaptada al contexto lingüístico local.

Con un tamaño de modelo de 25,1 MiB y una salida de audio de 24 kHz, su relevancia radica en la combinación de soporte multilingüe con control fino de pronunciación (zhuyin, pinyin, Tailo, kana) y control de entonación y pausas mediante etiquetas en el texto de entrada, todo ello en un formato portable de bajo coste computacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino (zh-tw, mandarín de Taiwan), hokkien taiwanés (nan), inglés (en), japonés (ja), coreano (ko) |
| Licencia | furedo-community-1.0 |
| Formato de pesos | ONNX (bundle de 25,1 MiB; ONNX Runtime Web añade ~11 MiB en navegador) |

## Arquitectura y entrenamiento
La información disponible no especifica la arquitectura interna del modelo, el número de parámetros ni los datos de entrenamiento (volumen de tokens, composición del dataset, uso de RLHF o DPO). El modelo se distribuye exclusivamente en formato ONNX, lo que indica que está optimizado para inferencia multiplataforma (Python y navegador mediante ONNX Runtime Web y WASM).

Las innovaciones técnicas documentadas por el autor se centran en el control de la síntesis: soporte de etiquetas inline para entonación final (`[rise]`/`[fall]`), pausas temporizadas (`[pause:500ms]`), corrección de pronunciación mediante zhuyin, pinyin, Tailo o kana, y exportación de marcas de tiempo por palabra en múltiples formatos (WAV a 24/48 kHz, SRT, WebVTT, ASS y JSON). También soporta streaming de tokens desde un LLM y la generación de formas de boca para avatares VRM y Live2D.

## Capacidades
- Síntesis de voz en mandarín de Taiwan (zh), hokkien taiwanés (nan), inglés (en), japonés (ja) y coreano (ko).
- Voces femenina y masculina en los cinco idiomas (parámetro `spk`: 0 = femenina, 1 = masculina).
- Mezcla de palabras en inglés dentro de frases en mandarín o taiwanés, manteniendo la misma voz.
- Corrección de pronunciación mediante zhuyin, pinyin, Tailo (numérico o diacrítico) y kana para japonés.
- Control de entonación al final de frase (`[rise]`/`[fall]`) y pausas con duración en milisegundos (`[pause:500ms]`).
- Ajuste automático de la locución a la temporización de un fichero de subtítulos SRT existente (`dub_srt`).
- Marcas de tiempo por palabra o por frase con exportación a WAV (24 kHz / 48 kHz), SRT, WebVTT, ASS y JSON.
- Streaming de tokens desde un LLM y generación de formas de boca para avatares VRM y Live2D.
- Control de velocidad de habla (rango 0,5 a 3,0).
- Ejecución en navegador (ONNX Runtime Web + WebAssembly) y en CPU, con funcionamiento offline tras la carga.

## Casos de uso
- Doblaje de vídeos locales en Taiwan: el modelo permite generar locuciones en mandarín taiwanés y taiwanés hokkien con voces femenina y masculina, ajustando la duración de cada frase a los subtítulos SRT existentes mediante `dub_srt`, lo que facilita doblar contenido sin recortar ni alargar escenas.
- Aplicaciones educativas de aprendizaje de lenguas: el soporte de zhuyin, pinyin y Tailo permite generar audio correcto para materiales de enseñanza de mandarín de Taiwan y de hokkien taiwanés, incluyendo la corrección de palabras polifónicas (por ejemplo, 「重」 o 「行」) mediante anotaciones inline.
- Asistentes de voz en navegador: al ejecutarse en ONNX Runtime Web y WASM, puede integrarse en aplicaciones web para leer respuestas de un LLM con streaming de tokens, sin depender de servicios externos y funcionando offline tras la carga inicial.
- Avatares virtuales y VTubers: la generación de formas de boca para VRM y Live2D, junto con las marcas de tiempo de palabras, permite sincronizar labios y subtítulos en tiempo real para personajes animados que hablan en taiwanés o mandarín.
- Generación de contenido para creadores: la combinación de control de entonación (`[rise]`/`[fall]`) y pausas permite producir narraciones con curvas prosódicas ajustadas manualmente, útil para vídeos divulgativos, audiolibros o pódcast en taiwanés hokkien.
- Sistemas de accesibilidad y lectura de textos: al ser un bundle de 25,1 MiB ejecutable en CPU, puede integrarse en dispositivos con pocos recursos o en aplicaciones de escritorio para leer en voz alta textos en mandarín taiwanés con pronunciación corregida mediante un diccionario personalizado.
- Localización de contenido multilingüe: el modelo cubre los cinco idiomas (zh, nan, en, ja, ko) con voces femenina y masculina, lo que permite generar pistas de audio coherentes para aplicaciones destinadas a audiencias de Taiwán y Asia Oriental sin cambiar de motor TTS.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El bundle del modelo ocupa 25,1 MiB; en navegador, ONNX Runtime Web añade aproximadamente 11 MiB. No se dispone de datos específicos de VRAM porque el modelo está pensado para ejecutarse en CPU y en navegador.
- El modelo puede ejecutarse en CPU sin GPU dedicada, así que cabe en cualquier equipo de consumo; no se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.) porque no son necesarios según la documentación.
- Opciones de despliegue: Python mediante el paquete `furedo_tts` (`pip install "git+https://huggingface.co/FenrirData/Furedo-TTS-1-Nano"`) y navegador mediante ONNX Runtime Web y WebAssembly, sirviendo la carpeta del modelo desde un servidor web.
- No se dispone de datos de latencia ni de throughput.
- La salida de audio se genera a 24 kHz, con opción de exportar a 48 kHz (`target_sr=48000`).

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. Los datos disponibles no incluyen parámetros, contexto ni benchmarks de otros sistemas TTS, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias
- La licencia es `furedo-community-1.0` (etiquetada como `other` en los metadatos); no se especifican en la información disponible los términos exactos para uso comercial, por lo que debe revisarse el fichero LICENSE antes de desplegar en producción.
- No se documentan sesgos conocidos del modelo, pero al estar entrenado específicamente para el acento de Taiwan, podría no representar adecuadamente otras variantes del chino.
- No se dispone de información sobre la tasa de alucinación o errores de pronunciación fuera de los casos cubiertos por el diccionario personalizado.
- No se especifica la arquitectura ni el número de parámetros, lo que limita la evaluación técnica de su capacidad y robustez.
- El modelo no es un LLM: no realiza razonamiento, generación de texto ni tool calling; su función es exclusivamente text-to-speech, aunque puede recibir streaming de tokens desde un LLM externo.
- No se documentan limitaciones de longitud de contexto para el texto de entrada.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/FenrirData/Furedo-TTS-1-Nano
- Demo (Space): https://huggingface.co/spaces/FenrirData/Furedo-TTS-1-Nano
- Licencia: fichero LICENSE dentro del repositorio de Hugging Face
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
