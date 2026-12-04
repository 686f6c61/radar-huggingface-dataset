# lrq3000/parakeet-redux-GGUF

## Resumen

Parakeet Redux 0.6B en formato Q2_0 GGUF es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) `moondream/parakeet-redux`, publicado por el usuario lrq3000 como espejo del repositorio canónico `cstr/parakeet-redux-GGUF`. El modelo original deriva del trabajo Parakeet TDT 0.6B de NVIDIA y ha sido adaptado por Moondream bajo licencia CC-BY-4.0. Está pensado para su uso con CrispASR, un runtime basado en ggml que permite ejecutar el modelo en CPU y GPU sin necesidad de frameworks de deep learning pesados.

La relevancia de esta ficha radica en que se trata de una conversión lossless a cuantización ternaria Q2_0: las 264 proyecciones ternarias del encoder se almacenan como bloques Q2_0 estándar (64 pesos en 18 bytes con una escala FP16 por bloque), preservando bit a bit cada código ternario y cada escala. El resultado es un archivo de 217 MB que cabe holgadamente en cualquier equipo y permite transcripción multilingüe en 25 idiomas europeos.

Con 627 millones de parámetros totales y una arquitectura TDT (Token-and-Duration Transducer), el modelo está orientado a transcripción de voz con marcas temporales por segmento. No es un modelo de propósito general: es un ASR especializado, y esta ficha lo trata como tal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder con proyecciones ternarias |
| Parámetros totales | 627.115.158 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_0 (ternaria) para 264 tensores del encoder; F16 y F32 para el resto |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt (25 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (725 tensores: 264 Q2_0, 38 F16, 423 F32) |

## Arquitectura y entrenamiento

El modelo base es un TDT (Token-and-Duration Transducer), una variante de arquitectura transducer que predice conjuntamente tokens y duraciones, lo que permite emitir marcas temporales por segmento de forma nativa. El encoder contiene 264 proyecciones ternarias, lo que sugiere un proceso de entrenamiento con pesos ternarios (probablemente quantization-aware training o entrenamiento nativo ternario) en el checkpoint original de Moondream. El modelo deriva del trabajo Parakeet TDT 0.6B de NVIDIA.

La conversión a GGUF Q2_0 es lossless: cada código ternario y cada escala FP16 se preserva bit a bit. Un grupo fuente de 128 pesos se convierte en dos bloques de 64 pesos que comparten la misma escala. Los tensores no ternarios conservan los tipos F16/F32 habituales del conversor. No se requiere un tipo ggml personalizado ni un runtime parcheado: cualquier build de CrispASR cuyo ggml incluya Q2_0 (ID 42) puede cargar el archivo. Los detalles de entrenamiento del checkpoint original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, incluyendo español, inglés, alemán, francés, italiano, portugués, ruso, ucraniano y la mayoría de lenguas eslavas, bálticas, nórdicas y del sur de Europa.
- Transcripción con marcas temporales por segmento (inicio y fin de cada segmento), gracias a la arquitectura TDT.
- Ejecución en CPU y GPU mediante CrispASR, con API CLI y API Python (sesiones con `transcribe`).
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo thinking: es exclusivamente un modelo ASR.
- Capacidad multilingüe limitada a los 25 idiomas listados; no cubre lenguas no europeas ni variantes dialectales específicas más allá de lo que el checkpoint original haya aprendido.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa audio y devuelve segmentos con marcas temporales, lo que permite generar actas con timestamps y atribución temporal en entornos de CPU sin GPU.
- Subtitulado automático de vídeo: la salida por segmentos con inicio y fin facilita la generación de archivos SRT/VTT en 25 idiomas europeos, adecuado para plataformas de contenido multilingüe.
- Atención al cliente basada en voz: transcripción de llamadas en tiempo casi real en servidores sin GPU dedicada, gracias al tamaño reducido (217 MB) y a la ejecución vía CrispASR en CPU.
- Investigación lingüística comparada: análisis de corpus orales en lenguas eslavas, bálticas y nórdicas con un único modelo, simplificando pipelines que antes requerían varios modelos por familia lingüística.
- Despliegue en dispositivos de borde: el archivo de 217 MB y la ausencia de dependencias pesadas permiten ejecutarlo en portátiles, mini-PC y entornos embebidos con ggml, útil para dictado offline y aplicaciones de accesibilidad.
- Preprocesado de datos para entrenamiento de otros modelos: transcripción masiva de audio a texto con timestamps para construir datasets de ASR o de modelos de lenguaje, con la ventaja de que la cuantización ternaria reduce el coste computacional.
- Archivado y búsqueda de audio: transcripción de grabaciones históricas o de archivo para indexación y búsqueda por texto, con marcas temporales que permiten saltar al punto exacto del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta verificaciones de conversión: en Windows x64 (i7-12700H, cuatro hilos) y en una RTX 3060 Laptop, la CLI y la sesión C devolvieron transcripciones idénticas en inglés y alemán a las del GGUF de control, y la comparación de encoder con mel idéntico dio coseno 0.999950 y L2 relativa 0.009998. No hay datos de WER, MMLU, HumanEval ni GSM8K, que por otra parte no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 217.248.256 bytes (unos 207 MiB); en GPU la huella es mínima y cabe en cualquier GPU con más de 1 GB de VRAM libre, incluyendo iGPU y GPUs integradas.
- GPU recomendadas: cualquier GPU compatible con CUDA o con backend ggml; el autor verificó funcionamiento en una RTX 3060 Laptop GPU. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en GPUs integradas, dado el tamaño reducido del archivo.
- Opciones de despliegue: CrispASR (CLI `crispasr -m ... -f ...` y API Python `crispasr.Session`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato Q2_0 requiere un build de CrispASR con ggml que incluya el tipo Q2_0 (ID 42).
- Latencia y throughput estimados: no disponibles. El autor reporta ejecución con cuatro hilos en CPU (i7-12700H) sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet Redux 0.6B Q2_0 (este) | 627 M | no disponible | 25 europeos | CC-BY-4.0 | GGUF Q2_0 |
| Whisper large-v3 | 1.550 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, etc. |
| Whisper small | 244 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, etc. |
| NVIDIA Parakeet TDT 0.6B v2 | 600 M | no disponible | en (principalmente) | CC-BY-4.0 | NeMo |

La comparativa es aproximada: no se dispone de cifras de WER para este modelo que permitan una comparación cuantitativa con Whisper o con el Parakeet original de NVIDIA. La ventaja diferencial de esta conversión es el tamaño (217 MB) y la ejecución sin frameworks pesados, no una mejora de precisión.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no razona, no escribe código ni soporta tool calling. No debe evaluarse con benchmarks de LLM.
- Cobertura lingüística limitada a 25 idiomas europeos; no cubre inglés americano específico, lenguas asiáticas, africanas ni americanas.
- Riesgo de alucinación en transcripción: como todo modelo ASR, puede inventar palabras en audio con ruido, música o habla solapada; no se han publicado tasas de error.
- La cuantización Q2_0 es ternaria: aunque la conversión es lossless respecto al checkpoint original, el checkpoint original ya es ternario, por lo que la precisión depende del entrenamiento ternario de Moondream, no de esta conversión.
- Requiere un runtime específico (CrispASR con ggml que incluya Q2_0, ID 42); el paquete PyPI `gguf` 0.19.0 no soporta Q2_0, lo que complica la conversión y el despliegue fuera de CrispASR.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a `moondream/parakeet-redux` y al trabajo original Parakeet TDT 0.6B de NVIDIA.
- Repositorio espejo con 0 descargas y 0 likes en el momento de la ficha; el repositorio canónico es `cstr/parakeet-redux-GGUF`, revisión `da543757`.
- No se dispone de información sobre sesgos demográficos, acentos o calidad en audio de baja calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lrq3000/parakeet-redux-GGUF
- Repositorio canónico: https://huggingface.co/cstr/parakeet-redux-GGUF
- Modelo base: https://huggingface.co/moondream/parakeet-redux
- CrispASR: https://github.com/CrispStrobe/CrispASR
- CrispASR PR #624 (conversor): https://github.com/CrispStrobe/CrispASR/pull/624
- gguf-py con Q2_0 (llama.cpp): https://github.com/ggml-org/llama.cpp/archive/9b4a75c47316f83f3d14ab8ac1189d9f459b7c26.tar.gz#subdirectory=gguf-py
