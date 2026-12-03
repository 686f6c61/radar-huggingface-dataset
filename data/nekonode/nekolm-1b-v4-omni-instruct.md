# nekonode/NekoLM-1B-V4-Omni-Instruct

## Resumen

NekoLM-1B-V4-Omni-Instruct es un modelo experimental bilingue (ruso e ingles) desarrollado por el usuario independiente nekonode. Se trata de un modelo de mezcla de expertos (MoE) disperso entrenado desde cero, con 2.131.699.136 parametros totales (segun los pesos en safetensors) y aproximadamente 304 millones de parametros activos por token, segun la model card. Integra directamente capacidades de vision y audio en un unico checkpoint cargable con `AutoModelForCausalLM`.

El proyecto se presenta explicitamente como una investigacion a pequena escala realizada con un presupuesto de unos 44 dolares de GPU en la nube, no como un modelo orientado a superar benchmarks. Toda la pila, desde el tokenizador BPE de 32k para ruso e ingles hasta la arquitectura MoE y los proyectores multimodales, fue construida y depurada manualmente.

Su relevancia es fundamentalmente metodologica: demuestra que es posible montar un modelo any-to-any (texto, imagen y audio) sobre una columna vertebral MoE pequena, con un tokenizador que ya reservaba huecos para tokens especiales, evitando redimensionar la tabla de embeddings al anadir vision y audio. La ventana de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (24 capas, hidden_size=1024, 16 expertos enrutados top-2 + 1 experto compartido, GQA 16/4, RoPE) |
| Parametros totales | 2.131.699.136 (pesos safetensors); la model card indica 1.03B totales |
| Parametros activos | ~304M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ruso e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La columna vertebral linguistica es un MoE disperso de 24 capas con `hidden_size=1024`, 16 expertos enrutados con seleccion top-2 mas un experto compartido, atencion GQA con 16 cabezas de consulta y 4 de clave/valor, y embeddings posicionales rotatorios (RoPE). La torre de vision emplea `google/siglip2-so400m-patch16-512` con entrada de 512x512 y letterbox que preserva la relacion de aspecto, fusion de caracteristicas multicapa en las capas -8 y -2, un PixelShuffle 2x2 que reduce de 1024 a 256 tokens y un MLP GELU de 2 capas. La torre de audio usa el codificador de `openai/whisper-large-v3-turbo` con 128 mel, un downsampler temporal Conv1d 4x que pasa de 50 Hz a 12.5 Hz recortado a la duracion exacta del clip, y un MLP GELU de 2 capas. El tokenizador BPE de 32k ya reservaba los IDs 4 a 9 para los tokens especiales de imagen y audio, por lo que no hubo que redimensionar la tabla de embeddings.

El entrenamiento se estructuro en cinco etapas. La etapa 1 y 1.5 de preentrenamiento uso 1.60B tokens con un upcycle MoE estilo BTX y los optimizadores NorMuon y Adafactor, que segun el autor superaron a AdamW fusionado en pruebas A/B locales reduciendo la VRAM del optimizador. La etapa 2 fue un SFT de modo dual (respuestas directas y trazas de razonamiento con etiquetas think) en ruso e ingles, con tasa de aprendizaje protegida en embeddings y expertos. La etapa 3 cubrio vision, con alineacion del proyector y SFT multimodal sobre LLaVA-ReCap-558K, the_cauldron, d0rj/LLaVA-OneVision-Data-ru y datos sinteticos de OCR, graficos, conteo y anti-alucinacion a 512 px. La etapa 3.5 anadio audio, con alineacion en ASR ruso/ingles (sberdevices_golos, librispeech_asr, AudioCaps) y QA hablado (Vikhrmodels/Speech-Instructions, VoiceAssistant-400K) con replay de vision y texto. La etapa 4 realizo un pulido final con datos de instruccion y razonamiento (t-tech/T-Wix, t-tech/T-math y trazas de razonamiento de modelos frontera) mas replay multimodal.

## Capacidades

- Generacion de texto bilingue ruso-ingles con respuestas directas por defecto.
- Modo de razonamiento opcional mediante un system prompt que activa trazas internas con etiquetas think.
- Comprension de imagenes: descripcion, OCR sintetico a 512 px, conteo simple de objetos y preguntas de si/no con control de alucinacion.
- Comprension de audio: reconocimiento de voz en ruso e ingles, ASR en habla ruidosa y QA hablado directo sin pipeline ASR separado.
- Conversacion multiturno con plantilla de chat propia.
- Capacidad any-to-any: acepta texto, imagen y audio como entrada en un unico modelo.
- No se documenta soporte explicito de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del modo think.

## Casos de uso

- Investigacion sobre arquitecturas MoE pequenas: sirve como banco de pruebas reproducible para estudiar enrutamiento de expertos, balanceo de carga (aux ~ 1.01) y estrategias de upcycle MoE a bajo coste.
- Prototipado de asistentes de voz en ruso: la torre de audio permite transcribir y responder oralmente en un solo modelo, util para validar ideas de asistentes conversacionales sin montar un pipeline ASR-LLM-TTS completo.
- Experimentos de vision-lenguaje de bajo presupuesto: con 4.1 GB en bfloat16 cabe en una GPU de portatil, lo que permite iterar en local sobre tareas de captioning, OCR sintetico y conteo de objetos.
- Educacion e investigacion academica: al estar entrenado desde cero y con licencia Apache 2.0, es adecuado para cursos y trabajos que analicen el ciclo completo de entrenamiento multimodal.
- Pruebas de concepto de modelos any-to-any en entornos con recursos limitados: permite demostrar interacciones texto-imagen-audio en hardware consumer (por ejemplo, una RTX 4070 de 8 GB a 28-30 tok/s).
- Evaluacion de tecnicas de anti-alucinacion y formato: su separacion limpia entre respuestas directas y modo think (95-100% de cumplimiento de formato) lo hace util para estudiar control de formato en modelos pequenos.
- Base para fine-tuning especifico de dominio en ruso o ingles: su licencia permisiva y su tamano permiten adaptarlo a tareas concretas con recursos modestos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas internas del autor, no comparables directamente con benchmarks estandar:

| Metrica | Resultado |
|---|---|
| WER en LibriSpeech (held-out) | 12.66% |
| Cumplimiento de formato Direct/think | 95-100% |
| Anti-alucinacion sintetica tipo POPE (si/no) | 7/7 |
| Conteo simple de objetos | 5/5 |
| OCR sintetico a 512 px | ~42% |
| Balanceo de carga MoE (aux loss) | ~1.01 |
| Throughput en RTX 4070 8 GB Laptop | ~28-30 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.1 GB en bfloat16 para el checkpoint completo.
- Cabe en GPU consumer: si, segun el autor funciona en una RTX 4070 de 8 GB para portatil a 28-30 tok/s.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM; para mayor margen, GPUs de 12-16 GB. No se documentan requisitos para A100 o H100.
- Opciones de despliegue: la model card solo documenta inferencia con `transformers` y `AutoModelForCausalLM` con `trust_remote_code=True`. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y al requerir codigo personalizado la compatibilidad con esos motores es incierta.
- Latencia y throughput: ~28-30 tok/s en RTX 4070 8 GB Laptop GPU (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NekoLM-1B-V4-Omni-Instruct | 2.13B totales / ~304M activos | no disponible | Texto, vision, audio | Apache 2.0 | Hugging Face |
| NekoLM-300M-V3 (familia previa del mismo autor) | ~300M densos | no disponible | Texto; variante Vision | no disponible en la informacion | Hugging Face |
| SmolVLM (referencia citada por el autor) | no disponible en la informacion | no disponible | Texto, vision | no disponible en la informacion | Hugging Face |
| LLaVA (referencia citada por el autor) | no disponible en la informacion | no disponible | Texto, vision | no disponible en la informacion | Hugging Face |

La comparacion con SmolVLM y LLaVA solo se menciona de forma cualitativa en la model card (volumen de imagenes de alineacion), sin datos cuantitativos de rendimiento. No se dispone de comparativas numericas fiables en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento factual limitado: solo 1.60B tokens de preentrenamiento, por lo que la fisica, la trivia especializada y la programacion no trivial desde cero tienden a alucinar.
- Vision poco robusta: la alineacion solo vio entre 22k y 56k imagenes (frente a 558k o mas en LLaVA o SmolVLM), por lo que las fotos complejas del mundo real fallan con frecuencia y producen leyendas genericas alucinadas.
- Repeticion en generacion libre: el autor recomienda usar `repetition_penalty` de ~1.15 o `no_repeat_ngram_size=5` en generaciones largas.
- Cobertura limitada de idiomas: solo ruso e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Naturaleza experimental: proyecto indie de un solo autor, con posible falta de mantenimiento y de validacion externa.
- Requiere `trust_remote_code=True` por el codigo personalizado, lo que implica ejecutar codigo del autor y revisarlo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantias ni soporte; conviene auditar sesgos y calidad antes de desplegarlo.
- No se documentan evaluaciones de sesgo, seguridad ni robustez adversarial.
- La discrepancia entre los 1.03B totales de la model card y los 2.13B de los pesos safetensors debe tenerse en cuenta al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nekonode/NekoLM-1B-V4-Omni-Instruct
- Checkpoint previo base: https://huggingface.co/nekonode/NekoLM-300M-V3-Base
- Checkpoint previo instruct: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct
- Checkpoint previo thinking: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking
- Checkpoint previo looped: https://huggingface.co/nekonode/NekoLM-300M-V3-Looped
- Checkpoint previo vision: https://huggingface.co/nekonode/NekoLM-300M-V3-Vision
- Torre de vision: https://huggingface.co/google/siglip2-so400m-patch16-512
- Codificador de audio: https://huggingface.co/openai/whisper-large-v3-turbo
