# laion/Humaneness-Voice-Large-1.7

## Resumen

Humaneness Voice Large 1.7 es un modelo de síntesis de voz (text-to-speech) expresivo desarrollado por LAION, diseñado para generar habla con control fino sobre la interpretación actoral: emoción, ritmo, pausas y reacciones vocales no verbales. Se trata de un fine-tune del modelo base Humaneness-Voice-Large-1.3-Alpha y constituye la versión "Large" de la familia Humaneness Voice, orientada a producciones donde la expresividad importa más que la latencia mínima.

El modelo resuelve el problema de la dirección interpretativa en TTS: en lugar de limitarse a leer texto, permite separar el contenido hablado (`text`) de las instrucciones de interpretación (`prompt`), usando un formato estructurado con secciones `GENERAL:` y `SCRIPT:` donde se pueden insertar indicaciones entre paréntesis y marcas de duración entre corchetes. Soporta cinco idiomas (inglés, alemán, francés, español y neerlandés) y permite tanto clonar una identidad vocal a partir de una grabación de referencia limpia como generar una voz sin referencia.

Con 4.129.990.144 parámetros (aproximadamente 4,13 mil millones) y un repositorio de 28,8 GB, la versión 1.7 incorpora una ruta de servicio en BF16 optimizada para streaming y batch, con referencias cacheadas, grafos CUDA/Inductor y decodificación optimizada de tokens acústicos y codec. Está publicada bajo licencia CC-BY-4.0 y requiere `trust_remote_code=True` para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS con tokenizador acústico y codec; implementación custom vía `trust_remote_code`) |
| Parametros totales | 4.129.990.144 (~4,13 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos raíz en FP32; el loader de inferencia usa BF16 para pesos y cómputo. No se documentan otras cuantizaciones (GGUF, INT8, etc.) |
| Idiomas soportados | Inglés (en), alemán (de), francés (fr), español (es), neerlandés (nl) |
| Licencia | CC-BY-4.0 (el tokenizador MOSS Audio Tokenizer v2 conserva sus términos upstream) |
| Formato de pesos | Safetensors (repo de 28,8 GB); pesos completos fusionados, sin necesidad de adaptador |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de text-to-speech con pipeline `text-to-speech` y tag `moss_tts_local`, lo que sugiere una integración con el ecosistema MOSS Audio Tokenizer v2 de OpenMOSS para la tokenización acústica y el codec de audio. El modelo emplea una implementación custom que requiere `trust_remote_code=True`, con pesos raíz almacenados en FP32 y una ruta de inferencia en BF16. La generación combina un prompt estructurado de interpretación con el texto a pronunciar, y utiliza conditioning aprendido para la duración y las pausas solicitadas.

El modelo es un fine-tune del base Humaneness-Voice-Large-1.3-Alpha. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La versión 1.7 sí documenta trabajo de optimización de serving: referencias cacheadas, grafos CUDA/Inductor, decodificación optimizada de tokens acústicos y codec, y chunks de streaming crecientes. El `infer.py` portable constituye una ruta separada de utterance completa y no se ve modificado automáticamente por los flags de serving.

## Capacidades

- Generación de voz expresiva multilingüe en inglés, alemán, francés, español y neerlandés.
- Control interpretativo mediante prompt estructurado con secciones `GENERAL:` y `SCRIPT:`.
- Indicaciones locales de entrega entre paréntesis (por ejemplo, `(quietly angry)`).
- Reacciones vocales no verbales, como suspiros o jadeos, con duración especificada.
- Control de duración y pausas mediante corchetes (por ejemplo, `[3.2 seconds duration]`, `[0.4 seconds pause]`).
- Clonación de identidad vocal a partir de una grabación de referencia limpia de un solo hablante (`--reference-wav`).
- Generación de voz sin referencia.
- Catálogo de recetas buscables: 40 emociones, 15 estilos de habla y 18 clases de vocal bursts en cinco idiomas, con 455 combinaciones objetivo/idioma/condición.
- Serving en streaming y batch con ruta BF16 optimizada.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia vocal.

## Casos de uso

- Doblaje y localización de contenido audiovisual: el modelo permite dirigir la interpretación por segmentos con indicaciones de emoción y duración, y cubre cinco idiomas, lo que facilita producir versiones localizadas de un mismo guion manteniendo el estilo interpretativo.
- Audiolibros y ficción sonora: la separación entre `text` y `prompt` permite marcar pausas, cambios de tono y reacciones vocales en pasajes concretos, algo adecuado para narraciones con diálogo y carga emocional.
- Asistentes de voz con personalidad: la clonación por referencia y el control de estilo permiten definir una identidad vocal consistente y ajustar la entrega según el contexto conversacional.
- Preproducción de animación y videojuegos: el catálogo de 40 emociones y 15 estilos sirve para generar tomas de prueba (voice acting) antes de contratar actores, con recetas reproducibles y comparables.
- Generación de voces para prototipos de producto: la ruta de streaming con primer PCM en torno a 0,47 s en una RTX 3090 permite integrar el modelo en demos interactivas locales.
- Investigación en habla expresiva: las 455 combinaciones documentadas con recetas y ajustes de CFG ofrecen un banco de pruebas reproducible para estudiar control prosódico y emocional.
- Producción por lotes de locuciones: el serving batch (con tope desplegado de 8) y el rendimiento offline de hasta 15,45 segundos de audio por segundo de cómputo en una sonda corta de 16 candidatos a CFG 2 permiten generar grandes volúmenes de audio.

## Benchmarks y rendimiento

Los datos publicados se centran en rendimiento de serving, no en benchmarks académicos de calidad de voz. Resultados medidos en una única RTX 3090 (24 GiB), single-stream, CFG 2, temperatura 0,8, mismo prompt/referencia estructurados y tres repeticiones en caliente, con alineamiento final desactivado:

| Modelo | GPU | Primer PCM vía HTTP local | RTF en dispositivo | Segundos de audio / segundo de cómputo |
|---|---|---:|---:|---:|
| Small 1.1 Alpha RL r128 v1 | RTX 3090, 24 GiB | 0,394 s | 0,1669 | 5,99 |
| Large 1.7 | RTX 3090, 24 GiB | 0,470 s | 0,2873 | 3,48 |

En una sonda offline corta de 16 candidatos a CFG 2, Large 1.7 alcanza 15,45 segundos de audio por segundo de cómputo; el tope de batch desplegado es 8. No se han publicado resultados de benchmarks de calidad (MOS, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~4,13 mil millones de parámetros, los pesos en BF16 ocupan aproximadamente 8,3 GB, a lo que hay que sumar el codec y el tokenizador acústico, por lo que se recomienda holgura por encima de 12 GB.
- GPU validadas en la documentación: RTX 3090 (24 GiB) para las mediciones de serving.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 16-24 GB de VRAM; no se documentan pruebas en modelos concretos más allá de la RTX 3090.
- Despliegue: `infer.py` portable para utterance completa, más una ruta de serving BF16 con grafos CUDA/Inductor y streaming. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer PCM de 0,470 s vía HTTP local y RTF de 0,2873 en RTX 3090; 3,48 segundos de audio por segundo de cómputo en single-stream y 15,45 en sonda offline de 16 candidatos.
- El modelo requiere `trust_remote_code=True` y una build de PyTorch con CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Humaneness Voice Large 1.7 | ~4,13 mil M | en, de, fr, es, nl | No disponible | CC-BY-4.0 | Control interpretativo por prompt estructurado; serving BF16 optimizado |
| Humaneness Voice Small 1.1 Alpha RL r128 v1 | No disponible | No disponible | No disponible | No disponible | Versión Small de la misma familia; RTF 0,1669 y 5,99 s audio/s en RTX 3090 |
| Otras alternativas TTS | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la información disponible; al ser un modelo de voz, cabe esperar sesgos derivados de los datos de habla empleados en el entrenamiento (acentos, géneros, edades).
- Riesgo de alucinación en el sentido de prosodia o contenido no solicitado: el timing pedido es conditioning aprendido, no una frontera de edición garantizada, por lo que las duraciones y pausas solicitadas pueden no respetarse exactamente.
- Cobertura limitada a cinco idiomas; el resto de lenguas no está soportado según la model card.
- Las instrucciones de interpretación funcionan mejor en inglés, aunque el diálogo puede ir en cualquiera de los cinco idiomas.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el tokenizador MOSS Audio Tokenizer v2 conserva sus propios términos upstream, que deben revisarse por separado.
- Requiere `trust_remote_code=True`; es imprescindible revisar el código antes de cargar el modelo en producción.
- La ruta de serving optimizada y el `infer.py` portable son caminos separados: los flags de serving no modifican automáticamente la inferencia de utterance completa.
- El tope de batch desplegado es 8; el rendimiento de 15,45 s audio/s corresponde a una sonda offline corta, no a un escenario de producción sostenido.
- Solo 330 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-Large-1.7
- Modelo base: https://huggingface.co/laion/Humaneness-Voice-Large-1.3-Alpha
- Vídeo de presentación: https://youtu.be/rSRAkc1jAJQ
- Manual interactivo de prompting con audio: https://laion-humaneness-voice-large-1-7-prompting-manual.static.hf.space/
- Guía de prompting (PROMPTING.md): https://huggingface.co/laion/Humaneness-Voice-Large-1.7/blob/main/PROMPTING.md
- Recetas de optimización medidas (ROBBY_RTX3090.md): https://huggingface.co/laion/Humaneness-Voice-Large-1.7/blob/main/ROBBY_RTX3090.md
- Notas de inferencia y batching (INFERENCE_OPTIMIZATIONS.md): https://huggingface.co/laion/Humaneness-Voice-Large-1.7/blob/main/INFERENCE_OPTIMIZATIONS.md
- Guía para agentes (AGENT_GUIDE.md): https://huggingface.co/laion/Humaneness-Voice-Large-1.7/blob/main/manual/AGENT_GUIDE.md
- Recetas legibles por máquina (recipes.jsonl): https://huggingface.co/laion/Humaneness-Voice-Large-1.7/blob/main/manual/recipes.jsonl
- Cambio de modelos en Robby (LARGE17.md): https://github.com/christophschuhmann/cartoon-face-generator/blob/main/robby/voice-assistant/LARGE17.md
- MOSS Audio Tokenizer v2: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
