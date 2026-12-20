# kkcc-x/Alice-Live

## Resumen

Alice-Live es un paquete de modelos de voz desarrollado por kkcc-x dentro del proyecto Project Alicization (ALICE), orientado a construir un companero conversacional full-duplex con memoria a largo plazo y habla expresiva. El repositorio agrupa dos componentes: adaptadores TTS trilingues (japones, chino e ingles) derivados de `fishaudio/s2-pro` y un clasificador multimodal de emocion y paralinguistica (`style-tagger/`) afinado sobre `FacebookAI/xlm-roberta-base`.

El modelo resuelve la generacion de voz expresiva con control de emocion en mitad de frase, clonacion de voz zero-shot y etiquetado automatico de estilo emocional, todo con streaming a 44,1 kHz. Es relevante porque combina en un unico repositorio abierto la sintesis y el analisis paralinguistico necesarios para agentes de voz conversacionales, con una latencia reportada de 84 ms para el primer chunk de audio en pruebas BF16 con referencia caliente (RTF 0,28).

La licencia es mixta: los adaptadores TTS quedan bajo Fish Audio Research License (solo investigacion, no comercial) mientras que el style-tagger se publica bajo Apache-2.0. El tamano total del repositorio es de 2,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS: adaptadores LoRA + rsLoRA sobre `fishaudio/s2-pro`; style-tagger: XLM-RoBERTa base (278M parametros, mean-pooling) con tres cabezas conjuntas |
| Parametros totales | No disponible (adaptadores LoRA ~336 MB cada uno; style-tagger ~1,13 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; pruebas reportadas en BF16) |
| Idiomas soportados | Japones, chino, ingles y multilingue |
| Licencia | Mixta: Fish Audio Research License (TTS, no comercial) + Apache-2.0 (style-tagger) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los tres adaptadores TTS (`tts-ja/`, `tts-zh/`, `tts-en/`) son derivados de `fishaudio/s2-pro` mediante LoRA y rsLoRA, con un fichero `intensity.safetensors` para direccionamiento continuo de intensidad emocional. El control de emocion (`[happy]`, `[sad]`, `[surprised]`, `[angry]` y `[neutral]` en V1.1 ZH/EN) se entrena con texto neutro contrafactual para que la expresividad provenga de la prosodia y no del contenido lexico. La version V1.1 de chino e ingles anade un `speed_vector.safetensors` de capa [22, 20] como direccion opcional de velocidad de habla, mejora la consistencia de timbre entre emociones y suaviza la ira excesiva. El japones (V1) permanece estable.

El `style-tagger/` se construye sobre `FacebookAI/xlm-roberta-base` con mean-pooling y tres cabezas guardadas en un unico `model.safetensors`: `emotion` (softmax de 5 clases: neutral, joy, anger, sadness, surprise), `intensity` (softmax de 4 clases: none, low, medium, high) y `events` (sigmoid multi-etiqueta de 3 clases: laugh, sigh, cry). No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Sintesis de voz expresiva trilingue (japones, chino, ingles) con cuatro emociones controlables y etiqueta `[neutral]` de reinicio en V1.1 ZH/EN.
- Transiciones de emocion a mitad de frase dentro de una misma generacion, sin empalmes de audio.
- Paralinguistica independiente: `[laugh]`, `[sigh]`, `[cry]` y `[whisper]` (con CFG 1,5), mas direccionamiento continuo de intensidad.
- Clonacion de voz zero-shot a partir de un par `ref.wav` + `ref.txt` con voz de referencia consentida.
- Control de pronunciacion en japones mediante anotaciones ruby inline para leer kanji en kana.
- Streaming a 44,1 kHz con primer chunk en 84 ms (RTF 0,28) en pruebas BF16 con referencia caliente.
- Servido multi-LoRA unificado: cambio entre `ja`, `zh`, `en` y `base` sobre un unico modelo base Fish S2-Pro sin recarga.
- Clasificacion multilingue de emocion, intensidad y eventos paralinguisticos con el style-tagger.
- No se menciona soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Companero conversacional full-duplex: el bundle esta disenado para el proyecto ALICE, donde el TTS trilingue y el style-tagger alimentan un agente con memoria a largo plazo que responde con voz expresiva y detecta la emocion del usuario en tiempo real.
- Atencion al cliente con voz emocional: el modelo puede modular la prosodia segun la emocion detectada por el style-tagger y cambiar de tono a mitad de frase sin cortes, adecuado para conversaciones multi-turno donde la empatia importa.
- Clonacion de voz para accesibilidad: con un par `ref.wav` + `ref.txt` de una voz consentida se genera habla personalizada a 44,1 kHz, util para interfaces de lectura o asistencia personal.
- Doblaje y localizacion trilingue: el cambio entre japones, chino e ingles sobre un mismo modelo base sin recarga permite generar pistas de voz para contenido en los tres idiomas con una sola infraestructura.
- Produccion de audio con paralinguistica: las etiquetas `[laugh]`, `[sigh]`, `[cry]` y `[whisper]` permiten generar locuciones con eventos no verbales sin edicion manual, util en videojuegos y audiolibros.
- Analisis de emocion en pipelines de voz: el style-tagger clasifica emocion, intensidad y eventos sobre texto multilingue, integrable como modulo de moderacion o analitica de conversaciones.
- Investigacion en sintesis expresiva: la licencia de investigacion y los adaptadores LoRA publicados permiten reproducir y extender los experimentos del informe tecnico arXiv:2612.28911.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento reportados son de inferencia: primer chunk de audio en 84 ms y RTF de 0,28 en pruebas BF16 con referencia caliente en un solo idioma.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 2,6 GB y los adaptadores LoRA pesan ~336 MB cada uno, por lo que la huella depende del modelo base `fishaudio/s2-pro` cargado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; las pruebas reportadas son en BF16, lo que sugiere GPU con soporte BF16.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el repositorio se integra con el proyecto `kkcc-1/Alicization` y soporta servido multi-LoRA unificado sobre el modelo base.
- Latencia y throughput: primer chunk 84 ms, RTF 0,28 (BF16, referencia caliente, un solo idioma).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alice-Live (TTS) | Adaptadores LoRA ~336 MB sobre `fishaudio/s2-pro` | No disponible | Fish Audio Research License (no comercial) | Publico, sin gate |
| Alice-Live (style-tagger) | 278M (XLM-RoBERTa base) | No disponible | Apache-2.0 | Publico, sin gate |
| `fishaudio/s2-pro` | No disponible | No disponible | Fish Audio | Modelo base upstream |
| `FacebookAI/xlm-roberta-base` | 278M | No disponible | MIT | Publico |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia restrictiva en TTS: `tts-ja/`, `tts-zh/` y `tts-en/` son obras derivadas de Fish Audio S2-Pro bajo Fish Audio Research License, estrictamente no comercial y solo para investigacion personal. El uso comercial exige sustituir el backend TTS u obtener licencia comercial de Fish Audio.
- El style-tagger si es comercializable bajo Apache-2.0, manteniendo el aviso MIT de XLM-RoBERTa.
- Chino e ingles (V1.1) siguen en iteracion activa; solo el japones (V1) se declara estable.
- La clonacion de voz requiere voz de referencia consentida; no se detallan mecanismos de verificacion de consentimiento.
- No se han publicado benchmarks objetivos de calidad de voz ni de clasificacion, por lo que el rendimiento comparativo no esta validado.
- No se especifican sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto en la informacion disponible.
- El campo `inference: false` en la model card indica que la inferencia no esta habilitada directamente en Hugging Face; requiere el stack del proyecto Alicization.

## Enlaces

- Hugging Face: https://huggingface.co/kkcc-x/Alice-Live
- Paper (arXiv): https://arxiv.org/abs/2612.28911
- Repositorio GitHub: https://github.com/kkcc-1/Alicization
- Modelo base TTS: https://huggingface.co/fishaudio/s2-pro
- Modelo base style-tagger: https://huggingface.co/FacebookAI/xlm-roberta-base
- Fish Audio (licencia comercial): https://fish.audio
