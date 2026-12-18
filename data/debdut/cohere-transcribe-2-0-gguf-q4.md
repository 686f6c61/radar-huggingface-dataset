# debdut/cohere-transcribe-2.0-gguf-q4

## Resumen

`cohere-transcribe-2.0-gguf-q4` es una conversion al formato GGUF, en cuantizacion Q4_K, del modelo de transcripcion de voz `CohereLabs/cohere-transcribe-2.0` de Cohere Labs. La ficha corresponde a la publicacion de `debdut` en Hugging Face, que empaqueta los pesos del modelo de reconocimiento automatico del habla (ASR) para su uso en runtimes basados en GGML, concretamente `transcribe.cpp`.

El modelo original esta disenado para transcripcion multilingue: soporta 14 idiomas mas deteccion automatica del idioma (`unklang`) e incluye un frontend de extraccion de caracteristicas integrado (log-mel a 16 kHz, 128 bins, `n_fft=512`, ventana de 400, hop de 160, preenfasis 0.97). El repositorio pesa 1,2 GB y contiene 1650 tensores (983 en F32 y 667 en Q4_K) con aproximadamente 2,13 mil millones de parametros en los metadatos del Hub.

Su relevancia radica en que permite ejecutar un modelo ASR de Cohere Labs en entornos locales con cuantizacion de 4 bits, sin depender de frameworks de Python pesados, lo que facilita el despliegue en CPU o GPU de consumo para transcripcion de audio en tiempo real o por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (transcripcion de voz / ASR); tipo de red no detallado en la informacion disponible |
| Parametros totales | 2.125.937.680 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (667 tensores) y F32 (983 tensores); el archivo se distribuye en cuantizacion q4 |
| Idiomas soportados | 14 mas deteccion automatica: `ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh` (`unklang`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (`cohere-transcribe-2.0-q4.gguf`, 1148,4 MB) |

## Arquitectura y entrenamiento

La arquitectura declarada en el archivo GGUF es `cohere_v2`, correspondiente al modelo de transcripcion de Cohere Labs. El modelo integra un frontend de audio que convierte la senal a caracteristicas log-mel de 16 kHz con 128 bins, `n_fft=512`, ventana de 400 muestras, hop de 160 y preenfasis de 0,97, de modo que el consumidor solo debe proporcionar el audio PCM a 16 kHz.

Incluye un tokenizador BPE embebido de 16.384 tokens con tokens especiales de control: `|verbatim` (transcripcion literal), `|clean` (texto limpio), `|pnc` (puntuacion y mayusculas) y `|unklang` (deteccion automatica de idioma). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion de voz multilingue en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Deteccion automatica del idioma mediante el token `unklang`.
- Control de estilo de transcripcion: modo literal (`verbatim`), modo limpio (`clean`) y modo con puntuacion y mayusculas (`pnc`).
- Extraccion de caracteristicas de audio integrada (log-mel a 16 kHz), lo que simplifica el pipeline de inferencia.
- Ejecucion local mediante runtimes compatibles con `cohere_v2` en el ecosistema GGML / `transcribe.cpp`.
- Inspeccion y manipulacion de tensores desde Python con la libreria `gguf`.
- No se documentan capacidades de generacion de texto general, vision, tool calling ni razonamiento multi-paso; es un modelo especializado en ASR.

## Casos de uso

- Transcripcion de reuniones y videollamadas: el modelo convierte audio a 16 kHz en texto con puntuacion (`pnc`) en 14 idiomas, y la cuantizacion Q4 permite ejecutarlo en un portatil con CPU moderna o GPU de consumo.
- Subtitulado automatico de video: se procesa el audio por segmentos y se generan subtitulos en el idioma original; la deteccion automatica de idioma (`unklang`) evita configurar manualmente el codigo de idioma.
- Actas y notas de voz en movil o escritorio: integracion en aplicaciones de productividad que necesitan transcripcion offline sin enviar audio a la nube, gracias al formato GGUF y al runtime local.
- Atencion al cliente con analitica de llamadas: transcripcion masiva por lotes de grabaciones para extraer texto y alimentar sistemas de busqueda o analisis de calidad.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo real en entornos educativos o sanitarios con hardware modesto.
- Investigacion en ASR y evaluacion de cuantizacion: el archivo permite comparar la calidad de Q4_K frente al modelo original en pesos completos, inspeccionando tensores con `gguf` y midiendo WER en distintos idiomas.
- Pipelines de datos para entrenamiento de modelos de lenguaje: transcripcion de corpus de audio multilingue para construir datasets de texto etiquetados por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 1148,4 MB (1,2 GB) en disco; en memoria se necesita aproximadamente esa cifra mas las activaciones y buffers de audio, por lo que un presupuesto de 2 a 3 GB de RAM/VRAM es razonable para la cuantizacion Q4_K.
- GPU recomendadas: no hay datos especificos del autor; por tamano, cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100) puede ejecutarlo, aunque el rendimiento real no esta documentado.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con al menos 4 GB de VRAM; tambien deberia funcionar en CPU mediante el runtime GGML.
- Opciones de despliegue: `transcribe.cpp` con runtime compatible con `cohere_v2` y GGML; inspeccion con la libreria `gguf` de Python. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-gguf-q4 | 2,13 mil millones | 14 + auto | GGUF (Q4_K) | no disponible | Conversion de CohereLabs/cohere-transcribe-2.0 para transcribe.cpp |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible en esta ficha | 14 + auto (segun la conversion) | safetensors (presumible) | no disponible | Modelo de referencia del que deriva esta conversion |
| Whisper (variantes de OpenAI) | 39 M a 1,55 mil millones | ~99 | GGUF, safetensors, etc. | MIT (variantes abiertas) | Referencia habitual en ASR multilingue; datos no verificados en esta ficha |

## Limitaciones y advertencias

- La licencia no esta declarada en la ficha del repositorio; antes de uso comercial debe verificarse la licencia del modelo original `CohereLabs/cohere-transcribe-2.0`.
- Es una conversion de terceros (`debdut`), no una publicacion oficial de Cohere Labs; la fidelidad de la cuantizacion Q4_K frente al modelo original no esta documentada con metricas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria.
- El modelo esta especializado exclusivamente en transcripcion de voz; no debe usarse para generacion de texto, razonamiento ni tareas de vision.
- Solo cubre 14 idiomas; el rendimiento en idiomas no incluidos o en audio con ruido, acentos marcados o solapamiento de hablantes no esta documentado.
- La longitud de contexto no esta especificada, lo que limita planificar transcripciones de audio muy largas sin segmentacion previa.
- Riesgo de alucinacion y errores de transcripcion en audio de baja calidad: no hay datos publicados de WER.
- Requiere un runtime compatible con la arquitectura `cohere_v2`; no funciona con runtimes GGUF genericos que no implementen dicha arquitectura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/cohere-transcribe-2.0-gguf-q4
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
