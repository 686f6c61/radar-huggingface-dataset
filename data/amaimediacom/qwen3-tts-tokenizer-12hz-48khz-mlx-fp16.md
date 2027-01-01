# AMAImediacom/Qwen3-TTS-Tokenizer-12Hz-48kHz-MLX-fp16

## Resumen

Qwen3-TTS-Tokenizer-12Hz-48kHz-MLX-fp16 es un checkpoint derivado de Qwen/Qwen3-TTS-1.7B, publicado por la organizacion AMAImediacom como parte de su plataforma NOESIS de doblaje multilingue automatizado. Se trata de un modelo de sintesis de voz (text-to-speech) que integra un tokenizador de habla de 48 kHz en la propia arquitectura, de modo que genera audio a 48 kHz nativos sin necesidad de re-muestreo posterior con SoX o librosa. El modelo base emplea la arquitectura `Qwen3TTSForConditionalGeneration` con un backbone tipo talker de 28 capas, hidden de 2048, GQA (16/8 cabezas) y MRoPE, acompanado de un code predictor de 5 capas y un speaker encoder de dimension 2048 con entrada a 24 kHz.

El checkpoint se presenta como una variante MLX en fp16 de un modelo previo fusionado por media ponderada de tres variantes de Qwen3-TTS-1.7B (Base, CustomVoice y Darwin-Cross) y cuantizado originalmente en NF4 con bitsandbytes. Los metadatos del Hub indican 170.631.841 parametros totales y un tamano de repositorio de 0,4 GB. Su relevancia actual radica en que combina clonacion de voz zero-shot, salida nativa a 48 kHz y un formato de pesos orientado a ejecucion local en hardware Apple Silicon mediante MLX, con licencia Apache 2.0 que permite uso comercial.

Conviene senalar una inconsistencia documental relevante: la model card conserva literalmente el texto de otra release (la variante NF4, con 1,58 GB de safetensors y ~1,8 GB de VRAM), por lo que las cifras de cuantizacion y memoria de esa descripcion no corresponden necesariamente a este repositorio MLX fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3TTSForConditionalGeneration` (qwen3_tts), con talker backbone de 28 capas, hidden=2048, GQA 16/8 cabezas, MRoPE y code predictor de 5 capas con 16 code groups |
| Parametros totales | 170.631.841 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 en formato MLX; el texto de la model card hace referencia tambien a NF4 con bitsandbytes (double-quant) para otra release |
| Idiomas soportados | multilingue (10 idiomas con codec IDs explicitos, mas clonacion zero-shot) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (etiqueta `mlx` en el nombre del modelo); tag del Hub tambien indica safetensors y nf4 |

Datos adicionales de arquitectura recogidos en la model card: vocabulario de texto de 151.936 tokens (compatible con Qwen3), vocabulario de codec de 3072, speaker encoder `enc_dim=2048` con entrada a 24 kHz y speech tokenizer `Qwen3TTSTokenizerV2Model` con decodificador de 48 kHz y cadena de upsampling [8,5,4,3,2].

## Arquitectura y entrenamiento

El modelo no parte de un entrenamiento desde cero, sino de una fusion por media ponderada de pesos de tres checkpoints derivados de Qwen3-TTS-1.7B: `Qwen3-TTS-12Hz-1.7B-Base` con peso 0,35 (calidad TTS base), `Qwen3-TTS-12Hz-1.7B-CustomVoice` con peso 0,45 (especializacion en clonacion de voz) y `Darwin-Qwen3-TTS-1.7B-Cross` con peso 0,20 (variante cross-entrenada de NOESIS). Como bloque adicional se integra el tokenizador `Qwen3-TTS-Tokenizer-12Hz-48kHz`, que extiende la cadena estandar de upsampling a 24 kHz [8,5,4,3] con una etapa adicional [8,5,4,3,2] para producir 48 kHz nativos.

La componente de tokenizacion de habla corre en `Qwen3TTSTokenizerV2Model` y, segun la model card, se mantiene en BF16 sin cuantizar (578 MB), mientras que el cuerpo principal se distribuye en safetensors. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra tecnica de alineamiento sobre estos checkpoints. Tampoco se documentan innovaciones como decodificacion especulativa. El marco que contextualiza la release es DHCF-FNO (Deterministic Hybrid Control Framework for Frozen Neural Operators), presentado por el autor como el framework de su plataforma NOESIS.

## Capacidades

- Sintesis de voz (text-to-speech) a 48 kHz nativos sin post-procesado de re-muestreo.
- Clonacion de voz zero-shot a partir de un audio de referencia y su transcripcion, mediante `generate_voice_clone`.
- Generacion condicionada por voz personalizada (herencia de la variante CustomVoice).
- Soporte multilingue con 10 idiomas identificados por codec IDs explicitos, mas cobertura zero-shot para otros.
- Integracion del tokenizador de habla a 12 Hz en la propia arquitectura del modelo.
- Formato de pesos MLX, pensado para ejecucion en Apple Silicon.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, vision ni audio de entrada mas alla de la senal de referencia para la clonacion.

## Casos de uso

- **Doblaje multilingue automatizado:** es el escenario para el que se ha disenado la release dentro de la plataforma NOESIS. El modelo permite clonar la voz del actor original con `generate_voice_clone` y generar la pista en el idioma destino a 48 kHz nativos, evitando un paso de re-muestreo que degrada la calidad.
- **Produccion audiovisual con requisitos de 48 kHz:** la cadena de upsample [8,5,4,3,2] del tokenizer produce audio ya a la frecuencia estandar de video profesional, lo que simplifica el montaje en NLE sin reconversion previa.
- **Generacion de voz para videojuegos y contenido interactivo:** la clonacion zero-shot permite crear voces de personaje a partir de unas pocas muestras de referencia, sin reentrenamiento.
- **Locucion de audiolibros y podcasts:** con 10 idiomas con codec IDs explicitos y salida de alta frecuencia, el modelo encaja en la generacion de largas pistas de locucion con una voz consistente.
- **Prototipado y evaluacion local en Apple Silicon:** al distribuirse en formato MLX fp16, permite probar la pipeline de TTS y clonacion en equipos con chip de Apple sin depender de GPU NVIDIA ni de servicios en la nube.
- **Investigacion en clonacion de voz y fusion de modelos:** el checkpoint documenta de forma explicita los pesos de la fusion (0,35 / 0,45 / 0,20), lo que lo convierte en una referencia reproducible para estudiar el efecto de la media ponderada sobre la calidad de la clonacion y del TTS base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card cifra en aproximadamente 1,8 GB la VRAM de carga del cuerpo principal en la variante NF4, mas la cache KV y activaciones. Para esta variante MLX fp16 no se indica cifra especifica; el repositorio ocupa 0,4 GB, frente a los 4,44 GB totales de la version BF16 descrita (3,86 GB de modelo principal + 578 MB de tokenizador).
- GPU recomendadas: no disponibles en la informacion proporcionada. El formato MLX esta orientado a Apple Silicon; el autor indica que su hardware local es un portatil con RTX 3060 de 6 GB GDDR6, 64 GB DDR5 e i7-12700H, y que los trabajos de 9B+ y las busquedas requieren alquiler de H200/Blackwell.
- Cabida en GPU de consumo: el modelo principal (170,6 millones de parametros en fp16, ~0,34 GB en pesos) cabe con holgura en cualquier GPU de consumo con 4 GB o mas, y el conjunto completo (~0,4 GB de repositorio) es apto para portatiles modestos.
- Opciones de despliegue: MLX (formato del checkpoint), `qwen_tts` con `Qwen3TTSModel.from_pretrained`; en la variante NF4 el autor advierte de usar `device_map={"": 0}` en lugar de `"auto"`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia de salida | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMAImedia Qwen3-TTS-Tokenizer-12Hz-48kHz-MLX-fp16 (este) | 170,6 M (metadatos Hub) | 48 kHz nativos | fp16 MLX | Apache 2.0 | Hugging Face, 49 descargas, 1 like |
| NOESIS-Qwen3-TTS-1.7B-Darwin-Base-Cross-CustomVoice-Clone-Tokenizer-48kHz-NF4 | no disponible (modelo base de 1,7B) | 48 kHz nativos | NF4 (bitsandbytes, double-quant) | Apache 2.0 | Referenciado en la model card del autor |
| Qwen/Qwen3-TTS-1.7B | 1,7 B | no disponible | BF16 (verificable en el repo base) | Apache 2.0 | Modelo base oficial en Hugging Face |

La comparativa con terceros (por ejemplo, otros sistemas TTS de la misma categoria) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Inconsistencia documental:** la model card describe la release NF4 (1,58 GB de safetensors, ~1,8 GB de VRAM) y reconoce explicitamente que ese texto se conserva "verbatim for provenance". Las cifras de cuantizacion y memoria deben tratarse con cautela para este repositorio MLX fp16; el identificador del ejemplo de codigo tambien apunta al checkpoint NF4, no a este.
- **Riesgo de alucinacion en audio:** no se documentan evaluaciones de fidelidad fonetica, inteligibilidad ni similitud de voz; no hay benchmarks que respalden la calidad declarada ("~99,5% calidad" frente a BF16 figura sin metodologia).
- **Idiomas:** se indican 10 idiomas con codec IDs explicitos, pero no se lista cuales son. El comportamiento fuera de ese conjunto depende de clonacion zero-shot y no esta cuantificado.
- **Licencia:** Apache 2.0 permite uso comercial, pero se trata de una obra derivada de Qwen/Qwen3-TTS-1.7B (Alibaba Cloud); conviene revisar tambien los terminos del modelo base.
- **Uso malintencionado de clonacion de voz:** la capacidad de clonacion zero-shot implica riesgo de suplantacion de identidad; la model card no describe filtros, marcas de agua ni controles de consentimiento.
- **Soporte de despliegue limitado:** solo se documenta MLX y la libreria `qwen_tts`; no hay integraciones verificadas con vLLM, llama.cpp, Ollama o TGI.
- **Longitud de contexto no especificada:** no se indica la longitud maxima de texto por inferencia, dato relevante para locuciones largas.
- **Mantenimiento:** el modelo tiene 49 descargas y 1 like, y lo publica un autor individual cuyos modelos dependen de donaciones para financiar cuantizaciones futuras; no hay garantia de soporte o actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImediacom/Qwen3-TTS-Tokenizer-12Hz-48kHz-MLX-fp16
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-1.7B
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom (tambien aparece https://t.me/djbionicl en la model card)
- Donaciones: https://boosty.to/amaimediacom, https://www.donationalerts.com/r/djbionicl
- Repositorio de referencia citado en el ejemplo de uso: AMAImedia/NOESIS-Qwen3-TTS-1.7B-Darwin-Base-Cross-CustomVoice-Clone-Tokenizer-48kHz-NF4 (en Hugging Face)
