# hindi-maithili/DS2ST_HIN_MAI

## Resumen

DS2ST_HIN_MAI es un paquete de checkpoints publicado por el usuario hindi-maithili que acompaña al trabajo "Breaking the Text Bottleneck: Direct Speech-to-Speech Translation for Low-Resource Hindi–Maithili" (en revision). No es un modelo unico, sino un conjunto de artefactos de investigacion para traduccion directa de voz a voz (speech-to-speech) entre hindi y maithili, una pareja de idiomas de bajos recursos. Incluye un sistema directo basado en Qwen2.5-3B con adaptador de voz y LoRA, un modulo acustico autoregresivo y otro no autoregresivo, y un codebook semantico compartido de 500 clusters sobre mHuBERT-147.

El paquete tambien incorpora lineas base en cascada (ASR con IndicWav2Vec afinado, traduccion de texto con IndicTrans2 indic-indic-1B y NLLB-200 distilled 600M) y sintesis de voz con Chatterbox afinado para hindi y maithili. Ademas se publican ablaciones de codebooks acusticos (cb1, cb2), pesos de tarea semantica y un extractor de caracteristicas HuBERT. El repositorio ocupa 51,3 GB y se distribuye bajo licencia CC-BY-4.0.

Su relevancia radica en que aborda la traduccion de voz a voz de bajos recursos evitando el cuello de botella textual: en lugar de transcribir y traducir texto, el sistema directo opera sobre unidades semanticas discretizadas y codigos acusticos EnCodec, lo que puede reducir la propagacion de errores de ASR y MT en idiomas con pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema hibrido: Qwen2.5-3B con SpeechAdapter y LoRA (semantico) + modulo acustico AR y NAR + codebook semantico mHuBERT-147; cascada con IndicWav2Vec, IndicTrans2/NLLB y Chatterbox T3 |
| Parametros totales | No disponible (el componente semantico parte de Qwen2.5-3B; el resto de modulos no reporta conteo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y joblib; el modulo NAR usa model.pt) |
| Idiomas soportados | Hindi (hin_Deva) y maithili (mai_Deva) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (AR y Qwen/LoRA), PyTorch .pt (NAR, Chatterbox, Fairseq), joblib (codebook) |

## Arquitectura y entrenamiento

El sistema directo se compone de tres modulos encadenados. Primero, un codificador de voz basado en `utter-project/mHuBERT-147` del que se extraen caracteristicas de la capa 9, normalizadas por enunciado y cuantizadas con un codebook compartido de 500 clusters; las unidades repetidas consecutivas se colapsan. Segundo, un modulo semantico que usa `Qwen/Qwen2.5-3B` con un SpeechAdapter y adaptadores LoRA (rank 16, alpha 32 en la configuracion principal), entrenado en dos etapas: alineacion (checkpoint-13476, tras 2 epocas y 13.476 pasos) y traduccion semantica (checkpoint-43000, con lambda = 3,0). Tercero, un modulo acustico que usa EnCodec a 24 kHz y 6 kbps para codigos acusticos y decodificacion de onda, con un modelo autoregresivo (fase 1 hasta el paso 222.000 y fase 2 hasta el paso 139.000) y un modelo no autoregresivo (paso 31.000) que predice los codebooks restantes.

La linea base en cascada combina IndicWav2Vec afinado en FLEURS para ASR en hindi, IndicTrans2 indic-indic-1B o NLLB-200 distilled 600M para traduccion de texto y Chatterbox T3 afinado para sintesis en hindi y maithili. Se publican ablaciones de codebooks acusticos cb1 y cb2 (con pares AR/NAR propios), pesos de tarea semantica lambda = 1,5 y lambda = 5,0 (LoRA rank 32, alpha 64) y un extractor HuBERT entrenado en Fairseq. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Traduccion directa de voz a voz hindi-maithili mediante unidades semanticas discretas y codigos acusticos EnCodec.
- Traduccion de voz a voz en cascada (ASR + MT + TTS) como alternativa evaluable.
- Reconocimiento automatico de voz en hindi con IndicWav2Vec afinado y variante zero-shot con `ai4bharat/indicwav2vec-hindi`.
- Traduccion de texto hindi-maithili con IndicTrans2 indic-indic-1B y NLLB-200 distilled 600M.
- Sintesis de voz en hindi y maithili con Chatterbox T3 afinado (epoca 5), con `map.json` para normalizacion de texto.
- Generacion acustica autoregresiva y no autoregresiva a partir de codebooks EnCodec.
- Ablaciones controladas de codebook acustico y peso de tarea semantica para analisis experimental.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada generico ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en traduccion de voz a voz de bajos recursos: el paquete permite reproducir el sistema directo y las lineas base en cascada para comparar enfoques sobre hindi-maithili con los checkpoints y scripts de inferencia por lotes.
- Evaluacion de cuellos de botella textuales: al disponer de sistema directo y cascada con los mismos datos, se puede medir cuanto error se propaga por ASR y MT frente a la traduccion directa sobre unidades semanticas.
- Generacion de datos sinteticos en maithili: el Chatterbox T3 afinado en maithili (epoca 5) permite sintetizar voz para aumentar corpus de entrenamiento o evaluacion en un idioma con pocos hablantes digitalizados.
- Atencion ciudadana o servicios publicos bilingues hindi-maithili: el sistema en cascada o directo puede integrarse en un pipeline de traduccion de voz para consultas administrativas, siempre que se valide la calidad en dominio real.
- Estudio de codebooks y representaciones discretas: las ablaciones cb1, cb2 y el extractor HuBERT en Fairseq permiten analizar el impacto del numero y seleccion de codebooks acusticos en la calidad de la sintesis.
- Benchmarking de ASR en hindi: el IndicWav2Vec afinado en FLEURS sirve como referencia para medir el rendimiento de reconocimiento de voz en hindi dentro de pipelines de traduccion.
- Analisis de pesos de tarea semantica: los checkpoints con lambda = 1,5, 3,0 y 5,0 permiten estudiar el compromiso entre fidelidad semantica y naturalidad acustica en la traduccion directa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El componente semantico parte de Qwen2.5-3B, lo que en precision bf16 requeriria del orden de 6-8 GB solo para ese modulo; el resto de modulos (mHuBERT-147, EnCodec, AR/NAR, Chatterbox) anaden requisitos no cuantificados en la informacion.
- GPU recomendadas: no disponibles. Por tamano de los componentes, una GPU con 16-24 GB podria ser suficiente para el sistema directo en bf16, pero no hay datos confirmados.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) o similar para el sistema directo, sin confirmacion del autor.
- Opciones de despliegue: scripts de inferencia por lotes del proyecto (`inference/batch_infer_nar.py`), con rutas locales configuradas; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 51,3 GB, por lo que se recomienda descargar solo los checkpoints necesarios.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DS2ST_HIN_MAI | S2ST directo + cascada hindi-maithili | Qwen2.5-3B + modulos acusticos | No disponible | CC-BY-4.0 | Hugging Face (hindi-maithili) |
| SeamlessM4T v2 | S2ST multilingue | No disponible en la informacion | No disponible | No disponible en la informacion | Meta / Hugging Face |
| IndicTrans2 indic-indic-1B | MT texto indico | 1B | No disponible | No disponible en la informacion | ai4bharat |
| NLLB-200 distilled 600M | MT multilingue | 600M | No disponible | No disponible en la informacion | facebook |

La comparativa se limita a categorias generales; no se dispone de datos de rendimiento de DS2ST_HIN_MAI frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un paquete de investigacion asociado a un articulo en revision, no un modelo listo para produccion; requiere configurar rutas locales, imports y scripts del proyecto (revision de codigo `e675a9a29486ac5a3655b4e2b48f7c8a3f49968f`).
- Cobertura limitada a hindi y maithili; no se documenta soporte para otros idiomas.
- No se han publicado benchmarks ni metricas de calidad en la informacion disponible, por lo que el rendimiento real es desconocido.
- Riesgo de alucinacion y errores de traduccion no cuantificado; en sistemas S2ST directos sin texto intermedio la verificacion es mas dificil.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero los componentes de terceros (Qwen2.5-3B, mHuBERT-147, EnCodec, Chatterbox, IndicWav2Vec, IndicTrans2, NLLB) tienen sus propias licencias que deben revisarse.
- El repositorio de 51,3 GB incluye multiples checkpoints y ablaciones; descargar todo puede ser costoso en almacenamiento y ancho de banda.
- La seleccion de checkpoints (pasos concretos, lambdas, ranks LoRA) es especifica de los experimentos del articulo y puede no generalizar a otros dominios.
- No se documentan medidas de seguridad, filtrado de contenido ni mitigaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/hindi-maithili/DS2ST_HIN_MAI
- Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- mHuBERT-147: https://huggingface.co/utter-project/mHuBERT-147
- IndicWav2Vec hindi: https://huggingface.co/ai4bharat/indicwav2vec-hindi
- IndicTrans2 indic-indic-1B: https://huggingface.co/ai4bharat/indictrans2-indic-indic-1B
- NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- Chatterbox multilingue: https://huggingface.co/ResembleAI/chatterbox
