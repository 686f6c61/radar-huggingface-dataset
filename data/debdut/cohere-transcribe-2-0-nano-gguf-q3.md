# debdut/cohere-transcribe-2.0-nano-gguf-q3

## Resumen

`debdut/cohere-transcribe-2.0-nano-gguf-q3` es una conversión a formato GGUF del modelo de reconocimiento automático de voz (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario debdut. El modelo original pertenece a la familia Cohere Transcribe 2.0 de Cohere Labs y está orientado a transcripción de audio multilingüe. Esta variante concreta emplea cuantización `q3` (mezcla de tensores `Q3_K` y `F32`) para reducir el peso del fichero a 184,5 MB, lo que facilita su despliegue en entornos con recursos limitados mediante runtimes basados en GGML/GGUF como `transcribe.cpp`.

El modelo integra su propio frontend de extracción de características (log-mel de 128 bins a 16 kHz) y un vocabulario BPE de 16.384 tokens con tokens especiales para control de estilo de transcripción (`verbatim`, `clean`, `pnc`) y detección automática de idioma (`unklang`). Con 442.533.392 parámetros totales según los metadatos del Hub, se posiciona como un modelo de tamaño medio-pequeño dentro de la categoría ASR, pensado para transcripción precisa en 14 idiomas más detección automática.

Su relevancia radica en que permite ejecutar un modelo ASR multilingüe de Cohere Labs en hardware modesto gracias al formato GGUF cuantizado, aunque la información pública disponible sobre esta conversión es muy limitada (0 descargas, sin licencia declarada en el repo derivado y sin benchmarks publicados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (según metadatos GGUF); arquitectura interna del modelo original no disponible |
| Parametros totales | 442.533.392 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q3` (tensores `Q3_K` y `F32`; 335 tensores `Q3_K` y 499 `F32`) |
| Idiomas soportados | 14 + autodetección: `ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh`, más `unklang` |
| Licencia | no disponible en el repo derivado; consultar la licencia del modelo original `CohereLabs/cohere-transcribe-2.0-nano` |
| Formato de pesos | GGUF (`cohere-transcribe-2.0-nano-q3.gguf`, 184,5 MB, 834 tensores) |

## Arquitectura y entrenamiento

La model card de esta conversión indica únicamente que se trata de un fichero GGUF con arquitectura identificada como `cohere_v2`, generado a partir de `CohereLabs/cohere-transcribe-2.0-nano`. El fichero contiene 834 tensores: 499 en `F32` y 335 en `Q3_K`, lo que confirma una cuantización mixta donde las capas sensibles (probablemente embeddings, normalizaciones y cabezas) se mantienen en precisión completa mientras que las matrices de pesos principales se cuantizan a 3 bits.

El modelo incorpora de serie un frontend de audio log-mel de 128 bins a 16 kHz con `n_fft=512`, ventana de 400 muestras, salto de 160 y preénfasis de 0,97, además de un tokenizador BPE embebido de 16.384 tokens con tokens especiales `<|verbatim|>`, `<|clean|>`, `<|pnc|>` y `<|unklang|>`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del modelo original en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token especial `<|unklang|>`.
- Control del estilo de transcripción mediante tokens especiales: `<|verbatim|>` (transcripción literal), `<|clean|>` (transcripción limpia) y `<|pnc|>` (puntuación y mayúsculas).
- Extracción de características de audio integrada (log-mel 128 bins a 16 kHz), lo que simplifica la integración en el runtime.
- Ejecución en runtimes GGML/GGUF compatibles con la arquitectura `cohere_v2` (por ejemplo, `transcribe.cpp`).
- No se indica soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo convierte audio de 16 kHz en texto con puntuación opcional (`<|pnc|>`), adecuado para generar actas automáticas en entornos corporativos multilingües.
- Subtitulado de vídeo en múltiples idiomas: al soportar 14 idiomas con detección automática, puede alimentar pipelines de generación de subtítulos para plataformas de contenido en español, inglés, francés, alemán, japonés, etc.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones de call center para extraer texto indexable y alimentar sistemas de análisis de calidad o búsqueda semántica.
- Dictado y notas de voz en aplicaciones móviles o de escritorio: el tamaño reducido del fichero GGUF (184,5 MB) permite desplegarlo en dispositivos con recursos limitados mediante `transcribe.cpp`.
- Generación de transcripciones limpias para accesibilidad: el token `<|clean|>` permite obtener texto sin muletillas ni repeticiones, útil para documentación accesible o lectura fácil.
- Investigación en ASR de bajo coste: al ser un GGUF cuantizado a q3, sirve como base para experimentos de evaluación de cuantización y comparación de calidad frente al modelo original en FP16/BF16.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la naturaleza CPU-friendly de GGUF/GGML permite transcripción offline de grandes volúmenes de audio en infraestructura convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF pesa 184,5 MB en disco (q3); en memoria, sumando overhead del runtime, cabría esperar un consumo del orden de 0,5-1 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería sobrada, pero no hay datos oficiales.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del fichero; también es viable en CPU.
- Opciones de despliegue: runtimes GGML/GGUF compatibles con la arquitectura `cohere_v2`, específicamente `transcribe.cpp` (según la model card). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. A continuación se indica únicamente lo que se puede afirmar con los datos disponibles:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `debdut/cohere-transcribe-2.0-nano-gguf-q3` | 442.533.392 | no disponible | 14 + auto | no disponible (repo derivado) | GGUF q3 |
| `CohereLabs/cohere-transcribe-2.0-nano` (original) | no disponible en la información | no disponible | 14 + auto (según la conversión) | consultar repo original | no disponible |

No se han identificado en la información proporcionada otros modelos comparables (por ejemplo, Whisper de OpenAI u otros ASR multilingües) con datos suficientes para una comparativa rigurosa.

## Limitaciones y advertencias

- La licencia del repositorio derivado no está declarada; para uso comercial es imprescindible verificar la licencia del modelo original `CohereLabs/cohere-transcribe-2.0-nano`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y sin validación comunitaria.
- La cuantización q3 (3 bits) puede degradar la precisión de la transcripción frente al modelo original en FP16/BF16; no se han publicado métricas de calidad (WER/CER) para esta variante.
- No se especifica la longitud máxima de audio procesable ni la ventana de contexto, lo que limita el diseño de pipelines para audios largos.
- El soporte de runtime se limita, según la model card, a `transcribe.cpp` o runtimes GGML compatibles con `cohere_v2`; no hay confirmación de compatibilidad con llama.cpp, Ollama, vLLM u otras herramientas populares.
- Riesgo de alucinación en segmentos de audio con ruido, música o silencios, comportamiento habitual en modelos ASR; no se han documentado mitigaciones específicas.
- No se han publicado sesgos conocidos ni evaluaciones por idioma; la cobertura de los 14 idiomas puede variar en calidad y no hay datos para confirmarlo.
- La información sobre arquitectura interna, entrenamiento y benchmarks es muy escasa; cualquier decisión de producción debería basarse en una evaluación propia con datos representativos.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/debdut/cohere-transcribe-2.0-nano-gguf-q3
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
