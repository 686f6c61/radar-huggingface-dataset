# faelfernandes/Qwen4-35B-A3B-NeonMetal-HINT4L

## Resumen

Qwen4-35B-A3B-NeonMetal-HINT4L es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B, publicada por el usuario faelfernandes el 14 de diciembre de 2026 bajo licencia Apache 2.0. El checkpoint está empaquetado en el formato propietario RFRT v1 (`qwen4-moe`) y diseñado específicamente para ejecutarse con el motor de inferencia NeonMetal (Zig + Metal 4), que el autor mantiene en un repositorio de GitHub independiente. El objetivo declarado es ejecutar un modelo MoE de 35B parámetros totales con torre de visión, tablas Engram y decodificación especulativa dentro de un presupuesto de 24 GiB de memoria unificada en Apple Silicon (verificado en un Apple M5 de 24 GB con 12,59 GiB de VRAM activa y 31-44 tokens/s de decodificación).

La arquitectura base combina 40 capas híbridas (30 Gated DeltaNet + 10 Qwen Sparse Attention), 256 expertos enrutados con top-8, una torre de visión de 27 capas, tablas Engram de n-gramas y un drafter DFlash-2 de difusión por bloques. La cuantización aplica HINT8-PC (8 bits por canal con FWHT con signo de 256 puntos) al tronco denso y a las capas compartidas, y HINT4L (NF4_I8 B256, 4,125 bits por peso) a los 256 expertos enrutados, reduciendo el peso de los expertos a la mitad sin degradar el tronco.

Es relevante porque demuestra que un MoE de 35B con contexto de hasta 256K y capacidades de visión puede caber en un portátil de 24 GB mediante una combinación agresiva de cuantización mixta, descarga de tablas Engram a memoria del host, carga de la torre de visión bajo demanda y volcado de la caché KV a SSD. Se trata, no obstante, de una versión beta/experimental con un runtime que aún no ha alcanzado la versión 1.0 y sin compatibilidad hacia atrás garantizada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), 256 expertos enrutados top-8, torre de visión de 27 capas, tablas Engram, drafter DFlash-2 |
| Parametros totales | 35B (nombre del modelo; desglose exacto no disponible) |
| Parametros activos | 3B (denominación A3B; desglose exacto no disponible) |
| Longitud de contexto | Hasta 1M tokens nativos según las posiciones; perfil objetivo de 256K (262.144 tokens) en M5 de 24 GB |
| Tipos de cuantizacion | HINT8-PC (int8 por canal + FWHT de 256 puntos) en tronco y capas compartidas; HINT4L (NF4_I8 B256, 4,125 bpw) en los 256 expertos; caché KV MFlash-Metal en INT8 |
| Idiomas soportados | Inglés, portugués, chino y multilingüe (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | RFRT v1 (`.rfrt`, `40,07 GiB` / `43.022.953.120` bytes); 2.099 tensores empaquetados con flags `0xe7` (`hint8_pc=true`, `ple=true`, `vision=true`, `dflash2=true`, `tied=false`) |

Otras especificaciones: `hidden_size = 2048`, `vocab_size = 248320`, `ff = 512` y `shared = 512` en los expertos; tamaño total del repositorio de 43 GB; tabla Engram de n-gramas de 20,27 GiB (21.760.419.696 bytes) mapeada en mmap en CPU sin ocupar VRAM; motor de inferencia NeonMetal (Zig + Metal 4).

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B. La arquitectura `qwen4-moe` tiene 40 capas, de las cuales 30 son Gated DeltaNet y 10 son Qwen Sparse Attention (atención completa dispersa), con un tamaño oculto de 2048 y un vocabulario de 248.320 tokens. El bloque MoE enruta entre 256 expertos con top-8 y una dimensión de feed-forward de 512, más un experto compartido de 512. Según la model card, la arquitectura admite hasta 1M de posiciones nativas, aunque el perfil configurado en un M5 de 24 GB se limita a 256K. Se añaden tablas Engram de n-gramas, una torre de visión de 27 capas y un drafter DFlash-2 de difusión por bloques.

La cuantización es el trabajo propio del autor. HINT8-PC aplica una transformada Walsh-Hadamard con signo de 256 puntos y cuantización int8 por canal a todo el tronco denso y a las capas compartidas, manteniendo una precisión W8A8 nativa en las unidades NAX de Metal 4 de los Apple M5. Los 256 expertos enrutados se cuantizan con HINT4L en formato NF4_I8 con bloque B256, lo que reduce el peso de los expertos a la mitad. Las tablas Engram (20,27 GiB) residen en memoria del host vía mmap y no ocupan VRAM. La torre de visión se carga bajo demanda (0 bytes de VRAM en reposo) y el drafter DFlash-2 se integra en cascada con SuffixDecoding para decodificación especulativa sin pérdida.

No consta información sobre los datos de entrenamiento (número de tokens, composición del dataset) ni sobre si el modelo base utilizó RLHF o DPO; no disponible en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, portugués y chino, con soporte multilingüe.
- Razonamiento de varios pasos y modo de longitud extendida gracias a un contexto configurable de hasta 256K tokens (1M nativos según la arquitectura).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): torre de visión de 27 capas embebida en el checkpoint.
- Decodificación especulativa integrada mediante DFlash-2 y cascada SuffixDecoding, que acelera la generación sin pérdida de calidad.
- Memoria de n-gramas Engram para recuperación de patrones léxicos y de secuencias largas.
- Persistencia de la caché KV en SSD entre sesiones (`--kv-cache-dir`), reutilizando prefijos de contexto.
- No se documenta explícitamente en la model card el soporte de tool calling, function calling, agentes autónomos, matemáticas o código; no disponible.

## Casos de uso

- Asistente local en un portátil Apple con 24 GB: el modelo ocupa 12,59 GiB de VRAM activa y decodifica a 31-44 tokens/s en un M5, lo que permite un asistente privado sin conexión ni GPU dedicada.
- Análisis de documentos largos con imágenes: el contexto de 256K combinado con la torre de visión permite procesar informes extensos con figuras o capturas a lo largo de una conversación que supera los cientos de miles de tokens.
- Revisión de código y preguntas técnicas con soporte multilingüe: el vocabulario de 248.320 tokens y la calidad W8A8 del tronco mantienen la precisión en tareas de comprensión y generación de texto técnico en inglés, portugués y chino.
- Prototipado de asistentes multimodales en investigación: el checkpoint se carga con un único binario `.rfrt` y un motor de código abierto (NeonMetal), lo que reduce la fricción para comparar arquitecturas híbridas Gated DeltaNet + QSA frente a transformers estándar.
- Razonamiento de cadena larga con caché KV persistente: la combinación de contexto de 256K y volcado de KV a SSD permite reanudar conversaciones o reutilizar prefijos de sistema entre sesiones sin recalcular la atención.
- Servicio de inferencia experimental en Mac Studio (M5 Ultra): con 64-512 GB de memoria y ancho de banda de ~1,2 TB/s se estima un rendimiento de 180-280 tokens/s con todos los expertos en RAM, adecuado para pruebas de carga y evaluación de latencia.
- Evaluación de cuantizaciones de precisión mixta: la configuración HINT8-PC + HINT4L sirve como referencia para estudiar el impacto de cuantizar expertos separadamente del tronco denso en modelos MoE.

## Benchmarks y rendimiento

Rendimiento de inferencia medido y estimado (Apple Silicon):

| Metrica | Valor | Notas |
|---|---|---|
| Decodificacion M5 24 GB (medido) | 31-44 tok/s | HINT8-PC tronco + HINT4L MoE + DFlash-2 K=3 |
| VRAM activa M5 24 GB | 12,59 GiB | `--expert-slots 152`, sin swap |
| Arranque en frio | 2,3-4,3 s | M5 24 GB |
| KV cache a 256K | ~390 MiB en VRAM | MFlash-Metal, pool LRU + volcado SSD `F_NOCACHE` |
| Huella vision en reposo | 0 B | carga bajo demanda (`--vision-on-demand`) |
| M5 16 GB (estimado) | ~12-22 tok/s | Bajando `--expert-slots` a 64-80 |
| M5 Pro / M5 Max (estimado) | ~70-140 tok/s | 100% en RAM con `--expert-slots 256` |
| M5 Ultra (estimado) | ~180-280+ tok/s | 100% en RAM, ~1,2 TB/s |
| M1 / M2 / M3 / M4 | No soportado | Requiere Metal 4 NAX (macOS 26+, M5+) |

Mejoras del motor declaradas frente al upstream `refract`: +15,47 ms de reducción en el kernel `down_inject_dedup` (29 % mejor) en M5 de 10 núcleos, y mitigación de una fuga de memoria en sesiones largas que iba de 12,94 GiB a 37 GiB (25,84 GiB de swap) mediante `@autoreleasepool`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Requisito principal: Apple Silicon M5 o superior con Metal 4 NAX y macOS 26+. Los chips M1, M2, M3 y M4 con Metal 3 no son compatibles con el motor NeonMetal; el autor recomienda `llama.cpp` u `oMLX` en esas máquinas.
- VRAM estimada: 12,59 GiB de VRAM activa en un M5 de 24 GB con `--expert-slots 152` y perfil de contexto de 256K. El checkpoint ocupa 40,07 GiB en disco y el repo 43 GB.
- Configuración objetivo: Apple M5 con 24 GB de memoria unificada (macOS UMA).
- Escalado por tamaño de memoria: M5 16 GB viable bajando `--expert-slots` a 64-80 (más streaming de expertos desde SSD); M5 Pro/Max con 32-128 GB y 300-600 GB/s permite 100 % en RAM con `--expert-slots 256`; M5 Ultra con 64-512 GB y ~1,2 TB/s también con todos los expertos en RAM.
- Despliegue: el runtime principal es NeonMetal (Zig + Metal 4). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint RFRT v1; su cuantización propietaria no es directamente convertible a GGUF.
- Latencia y throughput: 31-44 tokens/s de decodificación en M5 24 GB con DFlash-2 K=3; estimaciones de 70-140 tokens/s en M5 Pro/Max y 180-280+ en M5 Ultra.
- El motor no hace uso de swap en la configuración verificada (0 swap en M5 de 24 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NeonMetal-HINT4L | 35B totales / 3B activos | 256K perfilado (1M nativos) | 31-44 tok/s en M5 24 GB (medido) | Apache 2.0 | HF + NeonMetal (experimental) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M nativos | No disponible | Apache 2.0 (heredada) | Qwen/Qwen4-35B-A3B |
| ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | HF (MLX) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible (drafter) | No disponible | No disponible | No disponible | HF (solo drafter) |

No se dispone de datos de benchmarks de calidad ni de modelos directamente comparables del mismo tamaño fuera de la familia Qwen4; no disponible.

## Limitaciones y advertencias

- Versión beta/experimental: el autor advierte que pueden aparecer errores y que la bandera de CLI, el diseño del checkpoint y las características de rendimiento pueden cambiar sin compatibilidad hacia atrás antes de la versión 1.0.
- Hardware muy restringido: solo Apple Silkón M5 o superior con Metal 4 NAX y macOS 26+; en M1-M4 hay que usar otros motores y este formato RFRT no está soportado.
- Formato propietario: el peso `.rfrt` no es estándar (no es safetensors ni GGUF), lo que limita la portabilidad fuera de NeonMetal y complica auditorías o conversiones.
- Cuantización de 4 y 8 bits: aunque el tronco es int8 y los expertos NF4, existe riesgo de degradación de calidad frente al modelo base; el autor no publica evaluación de calidad para cuantificar dicha pérdida.
- Huella en disco elevada: 43 GB de repositorio y 40,07 GiB de checkpoint, más 20,27 GiB de tablas Engram que requieren mmap desde SSD, lo que condiciona la latencia de carga y la memoria del host.
- Torre de visión bajo demanda: el primer uso de cada imagen puede registrar latencia adicional por carga y descarga del modelo.
- Riesgo de alucinación: inherente a modelos de lenguaje generativos; no se han publicado evaluaciones de veracidad ni tasas de error.
- Sesgos y cobertura lingüística: la model card declara inglés, portugués y chino; el rendimiento en español no está verificado ni documentado.
- Soporte de tool calling, agentes y código no documentado: no se puede asumir su funcionamiento en producción sin validación.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribución y comprobar que el modelo base Qwen4-35B-A3B comparte las mismas condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faelfernandes/Qwen4-35B-A3B-NeonMetal-HINT4L
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos MLX base utilizados por el autor: https://huggingface.co/ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit
- Drafter especulativo DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor de inferencia NeonMetal: https://github.com/faelsete/neonmetal
- llama.cpp (alternativa para M1-M4): https://github.com/ggml-org/llama.cpp
