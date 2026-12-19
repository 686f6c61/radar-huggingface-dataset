# feverdoingwork/Qwen4-35B-A3B-W4A8-IQ4NL-DFlash2-Starlight

## Resumen

Qwen4-35B-A3B-W4A8-IQ4NL-DFlash2-Starlight es una cuantización W4A8 de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) de Qwen, el Qwen4 35B-A3B, publicada por el usuario feverdoingwork a partir del checkpoint RadixArk/Qwen4-35B-A3B-Dflash2. El modelo combina 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, e incluye un drafter de bloques DFlash2 de 5 capas empaquetado en el mismo archivo para decodificación especulativa.

La particularidad de esta ficha es que el artefacto no es un checkpoint estándar de Transformers ni un GGUF convencional para llama.cpp: se trata de un contenedor GGUF con extensiones propietarias (`.starlight.gguf`) que solo carga el motor de inferencia Starlight, en formato `FNQPACK1` con verificación de hash SHA-256 al abrir. El archivo principal ocupa 30,39 GiB y va acompañado de un proyector de visión BF16 de 0,84 GiB. La licencia es Qwen Community License 1.0.

El interés actual de esta publicación reside en su estrategia de despliegue: el modelo está optimizado para ejecutarse en una única GPU de consumo AMD RX 9070 XT de 16 GB, con los expertos enrutados en la tarjeta y el expert per-layer (PLE) leído bajo demanda desde 26 GiB de RAM del sistema, alcanzando 261-270 tok/s de decodificación ponderada en BetterBench. Es un ejemplo de cuantización agresiva combinada con offloading selectivo y decodificación especulativa para hacer viable un MoE de 35B en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con drafter de bloques DFlash2 de 5 capas |
| Parametros totales | 35B (según el nombre del modelo; no se detalla el desglose exacto en la información disponible) |
| Parametros activos | ~3B (A3B, según el nombre del modelo) |
| Longitud de contexto | 262.144 tokens nativos; con `--lanes 2 --kv-ssd` se ejecuta a 229.376 tokens de contexto físico en tarjeta |
| Tipos de cuantizacion | W4A8: expertos enrutados en int4e64 (peso 4 bits, activación 8 bits), trunk en filas e4m3, cabeza de salida int8_g128, tensores keep en BF16, PLE en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | GGUF con extensiones Starlight (`.starlight.gguf`), bundle `FNQPACK1` de 52 entradas alineadas a página; no compatible con Transformers, Safetensors ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 35B parámetros totales con aproximadamente 3B activos por token, según la nomenclatura A3B. La cuantización W4A8 mantiene los 40 capas de expertos enrutados en int4e64 (4 bits de peso, 8 bits de activación) residentes en la GPU, mientras que el per-layer expert (PLE) se almacena en IQ4_NL (10,72 GiB, 160.003.584 filas de 72 bytes) y se lee bajo demanda desde RAM del sistema. El trunk, la cabeza de salida (int8_g128) y los tensores keep (atención y router en BF16) completan el archivo de 32.624.975.872 bytes.

La innovación técnica destacable es el empaquetado conjunto del drafter DFlash2 de 5 capas en el mismo archivo, que permite decodificación especulativa sin un archivo separado (`--drafter dflash --spec 7`, con corte por confianza y drafting exacto `--spec-keep-p 0`). El loader `qwen4_fnq::fnq_verify_pack()` verifica el SHA-256 de cada entrada al abrir, de modo que una descarga corrupta falla en la carga en lugar de producir respuestas erróneas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto con modo thinking activable.
- Razonamiento multi-paso mediante el modo thinking y decodificación especulativa con DFlash2.
- Capacidades de visión a través del proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (334 tensores, `projection_dim=2048`, 27 bloques), ejecutado en CPU con `--vision-helper flash_vision_cpu` y hasta 1024 tokens de visión.
- Contexto largo de hasta 262.144 tokens, con opción de spill de K/V a SSD (`--kv-ssd`) manteniendo 920,1 MiB de K/V en tarjeta y 1.920 MiB en RAM.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Cache-aware routing configurable (0.4) para mejorar el rendimiento de decodificación.
- Restauración byte-idéntica de texto tras procesar una imagen, verificado en CI (`cpu_pictures` y `cpu_pictures_lanes`).

## Casos de uso

- Asistente local con contexto muy largo: el modelo sostiene ventanas de hasta 262.144 tokens, lo que permite cargar repositorios completos, libros técnicos o historiales extensos de conversación sin truncar, con el K/V spill a SSD cuando el contexto físico en tarjeta (229.376 tokens) se agota.
- Análisis de documentos e imágenes en estación de trabajo: el proyector de visión BF16 en CPU permite procesar capturas, diagramas o páginas escaneadas junto con texto, manteniendo cada chat con su propia imagen gracias a `--lanes 2`.
- Inferencia en GPU de consumo AMD: con 16 GB de VRAM (RX 9070 XT) y 26 GiB de RAM del sistema, el modelo cabe en un equipo de escritorio, lo que lo hace adecuado para prototipado y uso personal de un MoE de 35B sin GPU de datacenter.
- Generación de código asistida en local: el modo thinking y el contexto largo permiten trabajar sobre archivos y proyectos completos, aunque no hay datos publicados sobre rendimiento en benchmarks de código.
- Evaluación y benchmarking reproducible: el contenedor incluye hash SHA-256 y MD5 por archivo, y el loader rechaza bytes que no coincidan, lo que facilita pipelines de verificación de integridad en entornos de investigación.
- Decodificación especulativa de alto throughput: el drafter DFlash2 integrado y la configuración `--spec 7` con drafting exacto permiten alcanzar 261-270 tok/s ponderados en BetterBench, útil para aplicaciones interactivas que requieren baja latencia percibida.
- Servicio multi-lane con K/V en SSD: `--lanes 2 --kv-ssd --max-ctx 262144` permite atender conversaciones concurrentes con ventanas enormes sacrificando algo de contexto físico en tarjeta a cambio de capacidad.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son mediciones de velocidad del motor Starlight sobre RX 9070 XT (`gfx1201`), no benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K, etc.):

| Configuración | BetterBench weighted decode | Guard greedy (10k, mediana de 3) | Guard owner sampling (10k, mediana de 3) |
|---|---:|---:|---:|
| Cache-aware routing off | 261,07 tok/s | 238,61 tok/s | 235,61 tok/s |
| Cache-aware routing 0.4 | 270,36 tok/s | 235,26 tok/s | 230,42 tok/s |

Medido el 16 de diciembre de 2026 con motor `177c7f78babf4be4`, DFlash2 (`--drafter dflash --spec 7`, corte por confianza, drafting exacto `--spec-keep-p 0`), `--ram-gib 26`, BetterBench a `T=1.0 / top_p=0.95 / top_k=20` con thinking activado. El 18 de diciembre de 2026, con motor `bdf8afa15ace120f` y `--lanes 2 --kv-ssd --max-ctx 262144`, el modelo respondió correctamente a 229.376 tokens de contexto físico.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB en una única tarjeta AMD RX 9070 XT (`gfx1201`), medido. El archivo principal ocupa 30,39 GiB, de los cuales los expertos enrutados y el trunk residen en la tarjeta y el PLE (10,72 GiB) se lee desde RAM.
- RAM del sistema: 26 GiB bloqueados por el Launcher (`--ram-gib 26`).
- GPU recomendadas: RX 9070 XT (16 GB) es la configuración medida y soportada; no se documentan otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en AMD RX 9070 XT de 16 GB; no hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: exclusivamente el motor Starlight (librería `starlight`); no es compatible con llama.cpp, vLLM, TGI, Ollama ni Transformers según la model card.
- Almacenamiento: se menciona un tier SSD de 2 lanes (`--lanes 2 --kv-ssd`) para el spill de K/V.
- Latencia y throughput: 261-270 tok/s de decodificación ponderada en BetterBench; 230-238 tok/s en guard greedy/owner sampling con ventana de 10k, según la tabla anterior.
- Proyector de visión: `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,84 GiB, 334 tensores) ejecutado en CPU con `--vision-helper flash_vision_cpu --vision-threads 6 --vision-max-tokens 1024`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de comparativas publicadas en la información proporcionada. La comparación se limita a características estructurales frente a alternativas de la misma categoría (MoE de ~35B con ~3B activos):

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A8-IQ4NL-DFlash2-Starlight | 35B / ~3B | 262.144 tokens | Qwen Community License 1.0 | GGUF Starlight (`FNQPACK1`), solo motor Starlight | Hugging Face, 0 descargas, 0 likes en el momento de la ficha |
| Qwen4-35B-A3B-Dflash2 (base) | 35B / ~3B | no disponible | no disponible | checkpoint base | Hugging Face (RadixArk) |
| Alternativas MoE de ~30-40B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar rendimiento (MMLU, HumanEval, GSM8K) con modelos similares.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo carga en el motor Starlight; no funciona en llama.cpp, Transformers, vLLM, TGI ni Ollama. Esto limita drásticamente la portabilidad y el ecosistema de herramientas disponibles.
- Verificación estricta de integridad: el loader rechaza cualquier entrada cuyo SHA-256 no coincida con el registrado, por lo que una descarga corrupta o modificada falla al abrir.
- Proyector de visión específico: solo se acepta `mmproj-Qwen4-35B-A3B-BF16.gguf`; un proyector de ancho incorrecto (por ejemplo, el de Qwen 3.8 con `dim=2560`) provoca error 400 en peticiones de imagen aunque el texto responda 200.
- Dependencia de RAM del sistema: el PLE (10,72 GiB) se lee bajo demanda desde 26 GiB de RAM, por lo que un equipo con menos RAM no podrá ejecutar el modelo.
- Hardware medido limitado a AMD RX 9070 XT (`gfx1201`); no hay datos de rendimiento en GPU NVIDIA ni en otras arquitecturas.
- Contexto efectivo reducido con spill a SSD: con `--lanes 2 --kv-ssd` el contexto físico en tarjeta baja a 229.376 tokens frente a los 262.144 nativos.
- Idiomas soportados no disponibles: no se puede confirmar el soporte multilingüe ni el rendimiento en castellano.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada; al ser un modelo cuantizado agresivamente (W4A8), es esperable cierta degradación de calidad frente al checkpoint base, aunque no se cuantifica.
- Licencia Qwen Community License 1.0: es una licencia "other" con términos comunitarios; conviene revisar las restricciones de uso comercial antes de desplegar en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de comunidad ni de validación independiente del artefacto.
- Tool calling, function calling y soporte de agentes no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/feverdoingwork/Qwen4-35B-A3B-W4A8-IQ4NL-DFlash2-Starlight
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia (referenciada en la model card): LICENSE dentro del repositorio de Hugging Face
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
