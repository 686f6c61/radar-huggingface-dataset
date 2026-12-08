# Jimesarrice/Qwen4-35B-A3B-Uncensored-AD-Strata-IQ4_XS-HF

## Resumen

Qwen4-35B-A3B Uncensored AD Strata IQ4_XS es un paquete de artefactos de ejecución derivado de un modelo Qwen4 de tipo MoE (mezcla de expertos) con capacidad de visión, publicado por el usuario Jimesarrice. No se trata de un checkpoint estándar de Transformers ni de un modelo listo para llama.cpp: es un empaquetado específico para el motor propietario Strata (versión 0.2.26, motor Qwen4 `strata-q4-lite` 0.1.74), que incluye el tronco del modelo, la tabla PLE, un pack de expertos Q4 Lite, el proyector de visión en BF16 y utilidades de verificación.

El modelo del que deriva es una "abliteración" sin censura del Qwen4-35B-A3B original, es decir, una versión en la que se han eliminado o atenuado los mecanismos de rechazo del modelo base. La nomenclatura indica una arquitectura MoE con 35B de parámetros totales y 3B activos, aunque los safetensors declarados en el repositorio suman 20.480.458.752 parámetros, un dato que no coincide con la etiqueta del nombre y que conviene tratar con cautela.

Su relevancia práctica es doble: por un lado, demuestra la viabilidad de ejecutar un MoE de este tamaño con visión y contexto muy largo en una sola GPU de consumo (RTX 3090 de 24 GB) mediante cuantización agresiva y decodificación especulativa; por otro, documenta de forma inusualmente detallada mediciones de prefill y decodificación a 32K, 262K y 512K tokens. La licencia declarada es Apache 2.0, aunque al ser un derivado de un modelo sin censura conviene revisar las condiciones del modelo base original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención y capas MTP; soporte de visión mediante proyector multimodal |
| Parámetros totales | 20.480.458.752 (según safetensors); la etiqueta del nombre indica 35B, dato no verificado |
| Parámetros activos | 3B (según la etiqueta A3B del nombre) |
| Longitud de contexto | 1.048.576 tokens en la cabecera del GGUF original; contexto entrenado de referencia 262.144; probado hasta 524.152 tokens con Yarn ×2 |
| Tipos de cuantización | IQ4_XS (tronco), Q5_1 (tabla PLE), Q4 Lite (pack de expertos), BF16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF derivado con layout propietario Strata (no es un GGUF estándar de llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 40 capas de tronco, 256 expertos por capa y una capa MTP (multi-token prediction) adicional identificada como `blk.40`. El paquete separa el tronco (`trunk40`), la tabla PLE repackada de Q4_1 a Q5_1, el pack de expertos Q4 Lite con redondeo de compatibilidad BF16 y el perfil de caché uniforme de 40 capas × 256 expertos. El componente de visión es un proyector BF16 byte a byte idéntico al `mmproj` del modelo base.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF o DPO. La model card solo documenta el proceso de derivación y empaquetado, no el entrenamiento del modelo original. La innovación técnica destacable no está en el entrenamiento sino en la ejecución: decodificación especulativa MTP con `--spec 3`, escalado Yarn RoPE ×2, caché KV en int8 con 65.536 celdas por capa QSA y un esquema de caché de prompt que permite reutilizar conversaciones de 512K tokens con lecturas de solo 22-27 tokens por turno nuevo.

## Capacidades

- Generación de texto y razonamiento general en un modelo de tipo MoE con 3B de parámetros activos.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante proyector de visión BF16.
- Comprensión de contexto muy largo: se han medido peticiones de hasta 524.152 tokens de prompt.
- Recuperación de información en profundidad: recuperación de tres códigos al inicio, medio y final del prompt en todas las ejecuciones, incluido 512K con imagen.
- Decodificación especulativa MTP para acelerar la generación.
- Modo sin censura (abliterado): el modelo no aplica los filtros de rechazo del Qwen4 original.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card está en inglés y chino pero no documenta idiomas del modelo.

## Casos de uso

- Análisis de documentos extensos: con hasta 524K tokens de contexto probado, el modelo puede ingerir manuales técnicos, expedientes o bases de conocimiento completas en una sola petición y responder con recuperación verificada en profundidad.
- Procesamiento de imágenes con contexto largo: el proyector BF16 permite combinar una imagen con un prompt de cientos de miles de tokens, útil para inspección de planos, capturas o documentación visual junto a texto de referencia.
- Atención al cliente con historial persistente: la caché de prompt permite reanudar conversaciones de 512K tokens con lecturas de 22-27 tokens por turno nuevo, lo que abarata el coste de mantener hilos largos.
- Investigación sobre alineación y censura: al ser una abliteración, sirve para estudiar qué comportamientos se eliminan y cómo afecta al rendimiento en tareas sensibles.
- Despliegue en hardware de consumo: con una RTX 3090 de 24 GB se ejecutan prompts de 512K tokens con pico de GPU de unos 24.100 MiB, lo que permite prototipar cargas de trabajo de contexto largo sin clúster.
- Generación de código y texto técnico: el modelo base Qwen4 tiene capacidad de código; en esta variante se puede usar para tareas de programación donde se requiera contexto de repositorio completo.
- Evaluación de motores de inferencia: el paquete incluye un cliente de benchmark sin credenciales (`tests/bench_512k.py`) y registros de resultados, útil para comparar motores alternativos.

## Benchmarks y rendimiento

Mediciones del autor sobre el servicio Strata en RTX 3090 de 24 GB, CUDA 13, Yarn RoPE ×2, KV int8 y MTP `--spec 3`:

| Prompt (tokens) | Prefill (tok/s) | TTFT | Decode 128 tok (tok/s) | Pico GPU (MiB) | Recuperación |
|---:|---:|---:|---:|---:|---|
| 32.768 | 3.953,7 | 8,4 s | 222,3 | 24.065 | 3/3 |
| 262.144 | 3.171,0 | 83,0 s | 170,0 | 24.037 | 3/3 |
| 523.264 | 2.559,8 | 205,0 s | 158,6 | 24.139 | 3/3 |
| 524.152 (máx.) | 2.561,8 | 205,1 s | 164,9 | 24.063 | 3/3 |

Datos adicionales: una respuesta sostenida de 512 tokens alcanza 167,3 tok/s; reenviar el mismo prompt de 512K se resuelve en 0,25 s desde caché; la ventana admite 524.280 tokens totales (524.152 de prompt + 128 de respuesta) y las peticiones por encima del límite devuelven HTTP 400 sin truncar. Con MTP desactivado a 32K, un prompt de 31.466 tokens alcanza 4.034,8 tok/s de prefill y 167,9 tok/s de decodificación. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa unos 39,7 GB en disco; en ejecución con contexto de 512K el pico medido es de aproximadamente 24.100 MiB en una RTX 3090 de 24 GB.
- GPU recomendadas: RTX 3090 de 24 GB es la configuración probada; para contextos menores o cuantizaciones más agresivas podría caber en GPUs de 16-24 GB, aunque no está verificado. Para 512K sostenido con holgura, una A100 o H100 de 40-80 GB ofrece margen.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB según las mediciones del autor.
- Opciones de despliegue: exclusivamente el motor Strata v0.2.26 con el motor Qwen4 `strata-q4-lite` 0.1.74. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: prefill de 2.560-3.954 tok/s según profundidad; decodificación de 149-222 tok/s; TTFT de 8,4 s a 32K y 205 s a 512K en frío; 0,25 s con caché de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored AD Strata IQ4_XS (este) | 20,5B (safetensors) / 3B activos | 1.048.576 en cabecera; probado 524K | Sí | Apache 2.0 | GGUF derivado, solo Strata |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | 35B / 3B activos | 1.048.576 | Sí | Apache 2.0 | GGUF estándar |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B activos | 1.048.576 | Sí | Apache 2.0 | Safetensors, Transformers |

La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada. La diferencia clave frente al GGUF base es que este paquete no es un drop-in de llama.cpp: requiere el motor Strata y no redistribuye el GGUF original.

## Limitaciones y advertencias

- El paquete es específico de Strata: no funciona con `from_pretrained()` de Transformers ni con llama.cpp. Sin el motor Strata v0.2.26 y su componente CUDA no se puede ejecutar.
- No se redistribuye el GGUF original: hay que descargarlo del repositorio upstream (35.430.220.064 bytes, SHA-256 `b67d10ea...`) para regenerar los artefactos derivados.
- El modelo es una abliteración sin censura: puede generar contenido que el Qwen4 original rechazaría. Requiere filtrado y moderación externos en producción.
- Discrepancia de parámetros: la etiqueta indica 35B pero los safetensors declaran 20,48B; conviene verificar antes de dimensionar infraestructura.
- El contexto de 1.048.576 tokens es el de la cabecera del GGUF; el contexto entrenado de referencia es 262.144 y por encima se recomienda Yarn ×2. Las pruebas a 512K miden esta configuración, no amplían el contexto entrenado.
- Riesgo de alucinación no cuantificado: no hay benchmarks académicos publicados.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Las credenciales, claves de API y certificados TLS no están incluidos; el servicio probado requería autenticación.
- La licencia Apache 2.0 se declara sobre el paquete derivado, pero conviene verificar la licencia del modelo base y del Qwen4 original para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jimesarrice/Qwen4-35B-A3B-Uncensored-AD-Strata-IQ4_XS-HF
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- GGUF original: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/Qwen4-35B-A3B-Uncensored-AD-IQ4_XS.gguf
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Benchmarks del autor: BENCHMARKS.md y BENCHMARKS.json en el repositorio
- Metodología de contexto largo: docs/LONG_CONTEXT_512K.md
- Resultados de ejecuciones: tests/results-512k-long-context.json
- Cliente de benchmark: tests/bench_512k.py
