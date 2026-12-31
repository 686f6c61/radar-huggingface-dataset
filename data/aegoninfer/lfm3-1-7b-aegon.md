# AegonInfer/LFM3-1.7B-aegon

## Resumen
LFM3-1.7B-aegon es un paquete de pesos cuantizados en formato `.aegon` v1 del modelo LiquidAI/LFM3-1.7B, distribuido por AegonInfer para su motor de inferencia Aegon, un runtime para Android sin SDK propietario orientado a Snapdragon (Vulkan sobre Adreno y NPU Hexagon v75). El modelo de partida es un transformer híbrido de 24 capas que combina convolución corta y atención GQA con ventanas deslizantes, con 1.700 millones de parámetros y vocabulario de 128.000 entradas, destinado a inferencia local en dispositivos móviles. El repositorio incluye además un borrador especulativo DSpark (LiquidAI/LFM3-1.7B-DSpark) para acelerar la decodificación.

La relevancia de la ficha es doble: por un lado, documenta una conversión cuantizada derivada de pesos BF16 oficiales con perfiles `q4` (4,5 bits por peso con escalas FP16 agrupadas de 32 en 32), y por otro, aporta mediciones sobre hardware real (Galaxy S24 Ultra) que comparan tres backends (Vulkan, Hexagon y un híbrido) y cuantifican la aceleración con decodificación especulativa, con incrementos de hasta 3,38× en tareas de copia de citas y hasta 67,9 tok/s en decodificación greedy.

No es un modelo nuevo entrenado desde cero: las mejoras y el valor de esta variante están en el empaquetado (tensores alineados a 128 bytes, tokenizer y configuración embebidos, arranque `mmap` de copia cero), en el perfil de cuantización y en el borrador especulativo asociado, no en cambios en los pesos de base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: convolución corta (`conv_L_cache=7`) + atención GQA (16 Q / 4 KV, ventana deslizante y atención completa), 24 capas, `hidden_size` 2048, vocabulario 128.000 |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada de forma explícita en la información disponible; los benchmarks se han medido con `--max-ctx 2048` |
| Tipos de cuantizacion | `q4` simétrico, grupo de 32, formato SoA `Q4_G32` (4 bits empaquetados + escalas FP16 cada 32 elementos, 4,5 bits/peso); RMSNorm en FP32 |
| Idiomas soportados | No disponibles en la metadata del repositorio; se incluye una prueba de generación en español en los benchmarks |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`, etiqueta `other`) |
| Formato de pesos | `.aegon` v1 (archivo `LFM3-1.7B-S.aegon`, 979.953.792 bytes) + `drafter/model.safetensors` (655.422.810 bytes); base original en safetensors BF16 |

## Arquitectura y entrenamiento
El modelo de partida es un transformer híbrido de 24 capas que alterna capas de convolución corta (caché de convolución de longitud 7) con capas de atención agrupada (GQA) de 16 cabezas de consulta y 4 de clave/valor, con combinación de atención deslizante y completa; la dimensión oculta es 2048 y el vocabulario de 128.000 tokens. Esta combinación reduce el coste de atención en ventanas largas frente a un transformer denso puro. La inferencia se despliega con un `drafter` especulativo, `lfm3_dspark`, procedente de LiquidAI/LFM3-1.7B-DSpark, que propone hasta 7 tokens por ronda y se aplica sobre el backend Vulkan; en Hexagon y Hybrid se usa en su lugar un borrador n-gram incorporado.

Sobre el entrenamiento original del modelo base no se aporta información en la model card de esta variante: no se detallan número de tokens, composición del dataset, ni si hubo etapas de RLHF, DPO o similares. Lo que sí se documenta es el proceso de conversión: los pesos `.aegon` se empaquetaron a partir de los safetensors BF16 oficiales de LiquidAI/LFM3-1.7B (revisión `f72dfe953f534820b0cbbbff63b003fd2d43ced5`), aplicando una cuantización simétrica de grupo 32 con escalas FP16 alineadas a 128 bytes para permitir cargas directas HVX/NEON/Vulkan, y una alineación general de todos los tensores a 128 bytes con configuración y tokenizer embebidos para `mmap` de copia cero.

## Capacidades
- Generación de texto en decodificación greedy y con muestreo (`--temp`), con pruebas de prosa, extracción de citas, matemáticas y código (Python y Rust) en los benchmarks publicados.
- Razonamiento y matemáticas básicas: los benchmarks incluyen problemas de trenes, integrales polinómicas y cuadrados, con aceleraciones notables con el borrador DSpark.
- Generación de código: casos de fusión de listas en Python y de estructuras LRU y AVL en Rust.
- Extracción y parafraseo de citas: informes de incidentes y especificaciones de API, tarea donde la decodificación especulativa rinde más (hasta 3,38×).
- Copia fiel en contexto largo: pruebas de tipo needle in a haystack (`Needle`, `Needle_long`) con contexto de hasta 2048 tokens.
- Multilingüe parcial: la model card incluye una prueba en español (fotosíntesis), pero no se publica la lista de idiomas soportados.
- Decodificación especulativa: soporta un borrador DSpark de hasta 7 tokens por ronda en Vulkan y borrador n-gram en Hexagon y Hybrid.
- Backends múltiples: Vulkan (GPU Adreno), Hexagon v75 (NPU) y modo híbrido (prefill en Vulkan, decodificación en Hexagon).
- No dispone de visión: es un modelo solo de texto, sin codificador multimodal.
- No se documenta soporte de tool calling ni de agentes en la información disponible.

## Casos de uso
- Asistentes de texto en dispositivo sin conexión: el modelo cabe en un archivo de 934,56 MiB en perfil `q4` y alcanza entre 41 y 47,5 tok/s en decodificación en un Snapdragon 8 Gen 3, lo que permite escritura asistida y reescritura de párrafos sin enviar datos a la nube.
- Redacción y resumen de informes de incidentes en el móvil: los benchmarks de extracción de citas alcanzan 100,6 tok/s con DSpark frente a 29,8 tok/s sin él, lo que lo hace adecuado para copiar y citar fragmentos de documentos largos dentro de una app tipo notas.
- Generación de código en un editor móvil: se han medido tareas de código en Python y Rust (33-50 tok/s con DSpark), suficiente para autocompletado y explicación de fragmentos cortos, no para refactorizaciones extensas.
- Asistencia matemática paso a paso: los casos de trenes e integrales polinómicas muestran entre 1,57× y 1,98× de mejora con el borrador, útil en apps educativas con consultas de contexto corto.
- Procesamiento de formularios y especificaciones de API: la tarea de parafraseo de una especificación de API sube de 33,8 a 74,5 tok/s con DSpark, escenario típico de una app que extrae campos y los reformula.
- Prototipado e investigación de inferencia en móvil: el paquete expone tres backends y perfiles comparables, lo que sirve para medir el equilibrio entre latencia, consumo de memoria (1,00-1,24 GB de RSS en inferencia y 1,53 GB con DSpark) y precisión de borrador en SoC Snapdragon.
- Evaluación de cuantización y decodificación especulativa: los resultados muestran que las salidas son idénticas byte a byte entre decodificación normal y DSpark en 37 pares, lo que lo convierte en una referencia para validar pipelines de cuantización en igualdad de condiciones.

## Benchmarks y rendimiento

Mediciones en Samsung Galaxy S24 Ultra (Snapdragon 8 Gen 3, Adreno 750 Vulkan 1.3 + Hexagon v75), `--temp 0`, 160 tokens nuevos, `--max-ctx 2048`, formato `plain / spec` en tok/s:

| Backend | Prose | Needle | Needle_long | Prefill Needle (tok/s) | RSS pico |
|---|---|---|---|---|---|
| Vulkan | 42,2 / 47,5 | 43,6 / 68,0 | 42,8 / 46,2 | 373 | 1,19 GB |
| Hexagon | 41,0 / 43,4 | 39,5 / 55,5 | no disponible | 109 | 1,00 GB |
| Hybrid | 41,1 / 43,9 | 39,7 / 56,2 | 38,2 / 42,0 | 372 | 1,24 GB |

Borrador DSpark sobre Vulkan (greedy, 256 tokens nuevos, mediana de 3 pares, medido en S24 Ultra caliente/cargando, con uno de los pares a 1.000 MHz):

| Prompt | Plain (tok/s) | DSpark (tok/s) | Ratio |
|---|---|---|---|
| Código: fusionar dos listas (Python) | 35,9 | 50,5 | 1,41× |
| Código: caché LRU (Rust) | 32,3 | 37,3 | 1,15× |
| Código: árbol AVL (Rust) | 33,2 | 41,3 | 1,24× |
| Matemáticas: trenes y cuadrados | 35,9 | 56,5 | 1,57× |
| Matemáticas: integral polinómica | 33,1 | 65,6 | 1,98× |
| Cita: informe de incidentes | 29,8 | 100,6 | 3,38× |
| Cita: especificación de API | 33,8 | 74,5 | 2,21× |
| Prosa: navegación a vela | 30,9 | 34,0 | 1,10× |
| Prosa: reloj | 32,8 | 40,0 | 1,22× |
| Prosa: relojero | 33,7 | 34,6 | 1,03× |
| Español: fotosíntesis | 31,6 | 36,4 | 1,15× |

El coste de memoria de activar DSpark es de +344 MiB de RSS pico (de 1.187 MiB a 1.531 MiB). En la comparación de pares, 37 pares produjeron salidas idénticas byte a byte entre decodificación normal y DSpark. Dos pares (caché LRU y prosa de navegación) se vieron degradados por una caída del límite de GPU a 366 MHz frente a 500-1.000 MHz del par sin borrador; se mantienen en las medianas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el archivo `q4` ocupa 934,56 MiB y las mediciones de RSS pico en dispositivo son de 1,00 GB (Hexagon), 1,19 GB (Vulkan) y 1,24 GB (Hybrid), o 1,53 GB con DSpark activado en Vulkan.
- GPU/NPU recomendadas: Snapdragon 8 Gen 3 con Adreno 750 (Vulkan 1.3) y Hexagon v75; el código de referencia está validado en Galaxy S24 Ultra (SM-S928U1).
- GPU de consumo (PC): no disponible; el runtime Aegon y el formato `.aegon` v1 están orientados a Android, sin datos de ejecución en GPU de escritorio.
- Opciones de despliegue: motor Aegon (`aegon-cli` con `--backend vulkan --draft-model ./drafter`, o backend hexagon/hybrid), app Aegon Bench para Android y descarga del catálogo con verificación SHA-256. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35,9-43,6 tok/s en decodificación sin borrador y hasta 100,6 tok/s en tareas de copia con DSpark; el prefill alcanza 372-373 tok/s en Vulkan y Hybrid, pero solo 109 tok/s en Hexagon.
- Almacenamiento: 934,56 MiB para el modelo y 625,06 MiB para los pesos del borrador, más una configuración de 830 bytes; el repositorio completo ocupa 2,3 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perfil de ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-aegon (esta variante) | 1,7 B (q4, 4,5 bits/peso) | Contexto máximo no especificado; mediciones a 2048 | On-device Android, Vulkan/Hexagon | LFM Open License v1.0 | Formato `.aegon` v1 para Aegon |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | No disponible en la información | SAFETENSORS BF16, servidor o conversión | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-DSpark | Borrador especulativo (pesos de 655.422.810 bytes) | No disponible | Acompaña al modelo base con decodificación especulativa | LFM Open License v1.0 | Hugging Face |

No se identifican en la información disponible otros modelos comparables del mismo tamaño empaquetados para Android con esta combinación de backends.

## Limitaciones y advertencias
- Licencia restrictiva: LFM Open License v1.0 permite uso comercial solo a entidades por debajo de 10 millones de dólares de ingresos anuales; revisar el archivo `LICENSE` incluido antes de desplegar en producto.
- No es un modelo multimodal: no hay codificador de visión ni de audio, solo texto.
- Los benchmarks publicados se limitan a pruebas internas de generación (prosa, needles, código, matemáticas, citas) en un único dispositivo (S24 Ultra); no hay MMLU, HumanEval, GSM8K ni comparativas con otras familias, por lo que el rendimiento fuera de ese escenario es incierto.
- Los ratios de DSpark tienen alta varianza y caídas puntuales: algunos pares rindieron por debajo de 1× (0,53 y 0,76) por limitación térmica o de frecuencia de la GPU; las medianas no deben interpretarse como garantías por token.
- El prefill en Hexagon es entre 3,4 y 3,9 veces más lento que en Vulkan (109 frente a 373 tok/s), lo que penaliza prompts largos si se usa la NPU.
- Activación de DSpark añade 344 MiB de RSS pico; en dispositivos con poca memoria disponible conviene desactivarlo en Hexagon y Hybrid, como hace la configuración por defecto del autor.
- El formato `.aegon` v1 y la librería `aegon` limitan la portabilidad: no hay conversión documentada a GGUF ni soporte en runtimes estándar de servidor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación externa de las mediciones y del empaquetado.
- No se publica la lista de idiomas soportados; la única evidencia multilingüe es una prueba aislada en español de un prompt sobre fotosíntesis.
- Riesgo de alucinación y sesgos: no hay evaluación de sesgos ni de robustez en la documentación disponible; los problemas propios de un modelo de 1,7 B en tareas abiertas deben asumirse.

## Enlaces
- Hugging Face: https://huggingface.co/AegonInfer/LFM3-1.7B-aegon
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Relación de cuantización del base: https://huggingface.co/LiquidAI/LFM3-1.7B (revisión `f72dfe953f534820b0cbbbff63b003fd2d43ced5`)
- Borrador DSpark: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Licencia del base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Motor y app: https://aegoninfer.dev
- Archivos del repositorio: `LFM3-1.7B-S.aegon`, `drafter/config.json`, `drafter/model.safetensors`, `manifest.json`, `LICENSE`
- Documentación de mediciones: `BENCHMARKS.md` (§O1, §T1, §T3, §T4) citado en la model card
