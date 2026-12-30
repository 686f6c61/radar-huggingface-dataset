# ciruai/M5-Ultra-256-CVQ-Ling-3.3-Flash

## Resumen

M5-Ultra-256-CVQ-Ling-3.3-Flash es una cuantización de circulación comunitaria (formato propietario CVQ v4.0, desarrollado por el usuario ciruai) del modelo inclusionAI/Ling-3.3-flash, un MoE multimodal nativo de texto, imagen y vídeo. El pack está diseñado específicamente para ejecutar el modelo completo en un único Apple M5 Ultra de 256 GB (o superior) mediante la aplicación Ciru RCS para macOS, algo inviable con los pesos originales en máquinas de ese segmento de memoria unificada.

La edición comprime las 68 capas MoE enrutadas a 2,58 bits por peso, manteniendo la atención y el tronco denso en FP8 nativo, la cabeza de salida en 8 bits con transformada de Hadamard y los codificadores de visión y vídeo completos. El modelo base tiene 560B parámetros totales con 25B activos por token y una ventana de contexto de hasta 1M tokens.

Su relevancia es de nicho: permite inferencia local de un modelo multimodal de frontera con hasta 128 slots concurrentes en hardware de Apple Silicon, aunque depende estrictamente de una aplicación propietaria (Ciru RCS) y de macOS 27.2 con Metal 4.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl) con 68 capas MoE enrutadas, tronco denso y codificadores de visión y vídeo |
| Parámetros totales | 560B (modelo base) |
| Parámetros activos | 25B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantización | CVQ v4.0 a 2,58 bit/peso (capas MoE enrutadas); atención y tronco denso en FP8 nativo; cabeza de salida 8-bit con Hadamard |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (con custom_code; carga mediante Ciru RCS, no se documenta formato GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con arquitectura `bailing_moe_v3_vl`, orientado a entrada image-text-to-text. El autor no detalla datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; toda esa información sería del modelo base inclusionAI/Ling-3.3-flash y aquí figura como no disponible.

La innovación de esta edición es exclusivamente de compresión: CVQ v4.0 reduce las capas MoE enrutadas a 2,58 bit/peso manteniendo FP8 nativo en el tronco denso y la atención, además de un 8-bit Hadamard output head. Se incluye un drafter opcional (Ling-3.3-flash DSpark CVQ, ~2,5 GiB, con unos 85 MiB de shortlist activa) para decodificación especulativa híbrida.

## Capacidades

- Generación de texto conversacional y razonamiento multilingüe limitado a inglés y chino.
- Comprensión de imagen y vídeo nativa (pipeline image-text-to-text con codificadores multimodales completos).
- Recuperación en contexto largo validada hasta 1,10M tokens activos (21/21 en pruebas de retrieval).
- Tool calling y function calling: el autor reporta 18/18 en un chequeo multicapacidad que incluye herramientas, matemáticas y lógica.
- Razonamiento de varios pasos y agentes, con soporte de concurencia de hasta 128 slots.
- Decodificación especulativa híbrida opcional mediante el drafter DSpark.
- Evaluación interna de coding sobre 164 tareas con un 99,4 % (`T=1.0`).

## Casos de uso

- Análisis de vídeo y documento largo en escritorio: el modelo ingestia vídeo o texto de hasta 1M tokens para resumen, búsqueda y QA con recuperación en contexto de 1,10M tokens validada, adecuado para flujos de investigación en local sin envío a la nube.
- Asistente multimodal on-device en Mac M5: atención al cliente o copiloto personal en inglés o chino, con 128 slots concurrentes y 204–241 GiB de memoria residente según configuración (8–128 slots con KV de 1M).
- Automatización de código en local: los 99,4 % en las 164 tareas de benchmark de coding y el soporte de tool calling permiten integrarlo en revisión de PRs o generación asistida dentro de herramientas de escritorio.
- Procesado de lotes de documentos con visión: OCR, extracción de tablas y clasificación de capturas o vídeos, aprovechando los codificadores de visión nativos y el formato CVQ para caber en 256 GB de memoria unificada.
- Evaluación comparativa de cuantizaciones: la divergencia KL media frente al original (0,0598 nats a 65K y 0,0185 a 128K) permite investigar el impacto de 2,58 bit/peso en tareas de razonamiento, útil para estudios de lossy compression en modelos de lenguaje.
- Prototipado de agentes con contexto muy largo: NIAH y retrieval verificados hasta 1,10M tokens con hasta 242 tokens/s en decodificación concurrente, aptos para prototipos de investigación sobre agentes de memoria extensa sin proveedor externo.

## Benchmarks y rendimiento

| Métrica | Resultado medido (Apple M5 Ultra 256 GB) |
|---|---|
| Tamaño de descarga | ~182 GiB |
| Memoria residente (8 slots / 128 slots + KV 1M) | 204,0 GiB / 241,8 GiB |
| Decodificación simple | 35,0 tokens/s |
| Decodificación especulativa híbrida (7K → 907K) | 54,2 → 60,5 tokens/s (T=0); 46,7–52,4 (T=1,0) |
| Procesamiento de prompt (2K / 16K / 472K) | 1.683 / 1.286 / 1.011 tokens/s |
| Decodificación concurrente (128 slots) | 242,1 tokens/s mixto (~422 en régimen estable) |
| Retrieval en contexto largo (hasta 1,10M) | 21/21 PASS |
| Chequeo multicapacidad (tools, math, logic, vision, NIAH) | 18/18 PASS |
| Coding (164 tareas, T=1,0) | 99,4 % (163/164 a 169,4 tokens/s) |
| KL divergencia media vs. original (65K / 128K) | 0,0598 / 0,0185 nats |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 256 GB de Apple M5 Ultra (o M5 superior); memoria residente medida entre 204,0 y 241,8 GiB según configuración de slots y KV cache.
- Espacio en disco: ~182 GiB para el pack principal más ~2,5 GiB para el drafter opcional DSpark (en disco).
- GPU recomendadas: Apple M5 Ultra (256 GB); cualquier Apple M5 superior. No hay soporte documentado para NVIDIA A100, H100, RTX 4090 ni GPUs CUDA consumer.
- Requisitos de software: Ciru RCS para Mac, Metal 4.1 y macOS 27.2 o posterior.
- Opciones de despliegue: exclusivamente Ciru RCS (aplicación propietaria). No se documenta vLLM, llama.cpp, Ollama ni TGI para este formato CVQ.
- Latencia y throughput: 35 tokens/s en decodificación simple, 54–60 tokens/s con especulación híbrida (T=0) y hasta 242–422 tokens/s en concurrencia de 128 slots según lo medido por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5-Ultra-256-CVQ-Ling-3.3-Flash (CVQ 2,58 bit) | 560B totales / 25B activos | 1M | 163/164 coding; 21/21 retrieval | MIT | HF, solo vía Ciru RCS |
| Ling-3.3-flash (base inclusionAI) | 560B / 25B | 1M | Referencia original (KL de la CVQ <0,06 nats) | No disponible en la ficha | HF |
| Ciru 512 GB CVQ (4,00 bpw) | 560B / 25B | 1M | Flipside: la nota indica que se saca un 512 GB, pero su tabla de metricas no esta en este pack | MIT (asumido por el proyecto) | HF |
| Alternativas de frontera abiertas tipo DeepSeek-R1 / Qwen2.5-72B (comparativa no disponible) | No disponible | No disponible | No disponible | No disponible | No disponible |

Además del pack principal, existe una edición compañera de 512 GB a 4,00 bpw en el mismo proyecto, más fiel al original y pensada para máquinas de memoria unificada superior.

## Limitaciones y advertencias

- Compresión con pérdida: 2,58 bit/peso induce una divergencia KL media frente al original de 0,0598 nats a 65K y 0,0185 a 128K; puede degradar tareas sensibles a precisión.
- Dependencia de plataforma y software propietario: requiere Ciru RCS, macOS 27.2+, Metal 4.1 y Apple M5; no hay ruta estándar (llama.cpp, vLLM, GGUF) documentada.
- Bilingüe restringido: inglés y chino únicamente; no se declara soporte de castellano.
- Riesgo de alucinación no cuantificado: no hay evidencia pública de evaluación fuera del conjunto de pruebas del autor.
- Benchmarks autoinformados: todos los resultados provienen del autor; no se reportan MMLU, HumanEval ni GSM8K estándar.
- Licencia MIT heredada del modelo base, pero la aplicación de ejecución es propietaria.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; sin revisión independiente ni historial de mantenimiento documentado.
- No se detallan condiciones de entrenamiento ni sesgos del modelo base; el tamaño del repositorio (195,1 GB) coincide con el pack, lo que puede limitar la descarga en entornos con cuota.

## Enlaces

- [Hugging Face: ciruai/M5-Ultra-256-CVQ-Ling-3.3-Flash](https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Ling-3.3-Flash)
- [Árbol de ficheros y checksums](https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Ling-3.3-Flash/tree/main)
- [Edición compañera 512 GB (4,00 bpw)](https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Ling-3.3-Flash)
- Modelo base: `inclusionAI/Ling-3.3-flash` (enlace directo no incluido en la información disponible)
