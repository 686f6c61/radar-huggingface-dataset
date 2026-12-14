# elvinmarkmv/minimal-ai-models

## Resumen

`minimal-ai-models` es un repositorio de modelos preconvertidos al formato `.miniai`, un contenedor binario de un solo archivo disenado para ejecutar inferencia sin dependencias de Python ni PyTorch en tiempo de ejecucion. El autor, elvinmarkmv, empaqueta en cada archivo las hiperparametros arquitectonicos, tokenizadores o fonemizadores, filtros Mel, la tabla de directorios de tensores y los pesos alineados a 64 bytes, de modo que el modelo se carga mediante `mmap` directo y se alimenta a kernels vectorizados (AVX2+FMA o ARM NEON). El repositorio no entrena modelos nuevos: convierte y cuantiza modelos existentes de terceros.

El catalogo cubre ocho modelos de proposito general y tamano reducido: SmolLM2-135M (base e instruct), GPT-2 base, Whisper tiny, DistilBERT fine-tuneado en SQuAD, all-MiniLM-L6-v2, YOLOS tiny y Kokoro-82M para sintesis de voz. Todos los pesos matriciales se comprimen con cuantizacion por bloques Q8_0 (bloques simetricos de 32 elementos con escala FP32, 9 bits por elemento), mientras que capas sensibles como LayerNorm/RMSNorm, sesgos 1D, embeddings, pesos recurrentes y vectores de estilo de voz se conservan en FP32.

La relevancia del proyecto es practica: ofrece un runtime C minimo, sin dependencias, con huella de disco reducida (~70 % menos que FP32) y fidelidad numerica declarada superior a R > 0.9999 frente a la referencia PyTorch FP32. El repositorio ocupa 2,5 GB en total y esta publicado bajo licencia MIT, con idioma declarado ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Contenedor multiarquitectura: LLaMA/SmolLM2, GPT-2, Whisper encoder-decoder, DistilBERT, MiniLM/BERT, YOLOS (ViT), Kokoro (StyleTTS 2 + ISTFTNet) |
| Parametros totales | Variable por archivo: 135M (SmolLM2), 124M (GPT-2), 82M (Kokoro), 39M (Whisper tiny), 66M (DistilBERT), 22M (MiniLM-L6), 6M (YOLOS tiny); no disponible el total agregado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (SmolLM2), 1024 (GPT-2), 512 (DistilBERT), variable en el resto |
| Tipos de cuantizacion | Q8_0 por bloques de 32 elementos (9 bits/elemento) con capas sensibles en FP32 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | `.miniai` (binario propio, mmap, alineado a 64 bytes); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena modelos; su aportacion es un formato de serializacion y un runtime de inferencia. Cada archivo `.miniai` es autocontenido e incluye hiperparametros, tokenizador (BPE, WordPiece o lexico G2P de 89k entradas para Kokoro), banco de filtros Mel de 80 canales para Whisper, tabla de directorios de tensores y pesos. La carga se realiza por `mmap` sin duplicacion en heap, y el computo se ejecuta con kernels vectorizados AVX2+FMA en x86 o ARM NEON.

La cuantizacion Q8_0 agrupa los pesos en bloques simetricos de 32 elementos con un factor de escala FP32, lo que reduce el ancho de banda de memoria y el espacio en disco en torno al 70 % respecto a FP32. Las capas que sufren deriva catastrofica con cuantizacion (normalizaciones, sesgos, embeddings, pesos recurrentes y vectores de estilo de voz) se mantienen en IEEE 754 float32. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni datos de entrenamiento adicionales, ya que los modelos base son de terceros.

## Capacidades

- Generacion de texto autoregresiva con SmolLM2-135M (base e instruct) y GPT-2 base.
- Conversacion multi-turno y formato de asistente con la variante instruct de SmolLM2.
- Generacion de voz a texto (ASR) con Whisper tiny, incluyendo cross-attention y filtro Mel integrado.
- Sintesis de texto a voz a 24 kHz en una sola pasada con Kokoro-82M, seis voces y lexico G2P embebido.
- Question answering extractivo sobre pasajes con DistilBERT fine-tuneado en SQuAD.
- Embeddings de frases y similitud semantica con MiniLM-L6-v2 (pooling de media, similitud coseno).
- Deteccion de objetos en imagen con YOLOS tiny, 100 queries y 91 clases COCO.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles declarado.

## Casos de uso

- Asistentes conversacionales embebidos: SmolLM2-135M-Instruct con 8k de contexto permite mantener dialogos de varios turnos en dispositivos sin Python, ideal para CLI, plugins o firmware con enlace C.
- Autocompletado y generacion de texto en herramientas de escritorio: GPT-2 base con cache KV persistente y 1024 tokens de contexto sirve para sugerencias locales de baja latencia sin servicios externos.
- Transcripcion de audio en local: Whisper tiny (65 MB) procesa audio con su filtro Mel integrado, adecuado para notas de voz, subtitulado offline o dictado en aplicaciones de escritorio.
- Lectura en voz alta y accesibilidad: Kokoro-82M genera voz a 24 kHz con seis voces y fonemizacion embebida, util para sintetizar respuestas de un asistente o contenido en aplicaciones de accesibilidad.
- Busqueda semantica y deduplicacion de documentos: MiniLM-L6-v2 (25 MB) produce embeddings de 384 dimensiones para indexar y recuperar pasajes por similitud coseno en un motor de busqueda interno.
- Extraccion de respuestas sobre bases documentales: DistilBERT-SQuAD localiza el span de respuesta en pasajes de hasta 512 tokens, apropiado para FAQ automaticas o extraccion de campos en formularios.
- Vision por computador en el borde: YOLOS tiny (9,4 MB) detecta objetos COCO en imagenes con interpolacion bicubica dinamica, viable en dispositivos con recursos limitados.
- Pipelines de inferencia sin dependencias: el runtime C con `mmap` y kernels AVX2/NEON encaja en entornos donde instalar PyTorch no es viable (contenedores minimos, sistemas embebidos, CI restringido).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una fidelidad numerica de los pesos cuantizados frente a la referencia FP32 de PyTorch (R > 0.9999), sin metricas de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para cualquiera de los modelos del catalogo; los archivos van de 9,4 MB (YOLOS tiny) a 299 MB (Kokoro-82M), y SmolLM2-135M ocupa 176 MB en Q8_0.
- GPU recomendadas: cualquier GPU con soporte de memoria mapeada; el runtime esta optimizado para CPU con AVX2+FMA o ARM NEON, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque el diseno prioriza CPU.
- Opciones de despliegue: runtime propio `miniai` en C; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada; la carga por `mmap` es practicamente instantanea y sin duplicacion en heap, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct (`.miniai`) | 135M | 8192 | `.miniai`, runtime C sin dependencias | MIT | Hugging Face, 0 descargas |
| SmolLM2-135M-Instruct (original) | 135M | 8192 | safetensors, transformers / llama.cpp | Apache 2.0 | Hugging Face, ampliamente usado |
| GPT-2 base (`.miniai`) | 124M | 1024 | `.miniai`, runtime C | MIT (conversion) | Hugging Face |
| Whisper tiny (`.miniai`) | 39M | no aplica (audio) | `.miniai`, runtime C | MIT (conversion) | Hugging Face |
| Whisper tiny (original) | 39M | no aplica (audio) | safetensors, transformers | Apache 2.0 | Hugging Face |

La comparativa se limita al empaquetado y al runtime, ya que los pesos proceden de los modelos base citados y no se han publicado metricas de rendimiento propias que permitan comparar calidad.

## Limitaciones y advertencias

- El repositorio no aporta modelos nuevos ni fine-tuning propio; las capacidades y sesgos son los de los modelos base de terceros.
- Idioma limitado al ingles declarado; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinacion inherente a los modelos generativos pequenos (SmolLM2-135M, GPT-2), especialmente en tareas de conocimiento factual.
- SmolLM2-135M y GPT-2 tienen ventanas de contexto cortas (8k y 1k respectivamente) y capacidad de razonamiento limitada por su tamano.
- La cuantizacion Q8_0 preserva fidelidad numerica alta, pero no se han publicado evaluaciones de tareas que confirmen la ausencia de degradacion.
- El formato `.miniai` es propietario y solo lo consume el runtime `miniai`; no es interoperable con llama.cpp, vLLM, Ollama ni TGI.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- La licencia MIT aplica al empaquetado; conviene verificar las licencias de los modelos base (Apache 2.0 en SmolLM2, Whisper y GPT-2) antes de un uso comercial.
- No se documentan garantias de soporte, mantenimiento ni compatibilidad futura del formato.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/elvinmarkmv/minimal-ai-models
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
- Modelo base Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Modelo base all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo base DistilBERT SQuAD: https://huggingface.co/distilbert/distilbert-base-cased-distilled-squad
- Modelo base YOLOS tiny: https://huggingface.co/hustvl/yolos-tiny
