# FlashUniQ/Nanbeige4.3-3B-FlashUniQ-GGUF

## Resumen

Nanbeige4.3-3B-FlashUniQ-GGUF es una cuantizacion GGUF del modelo Nanbeige4.3-3B (desarrollado por Nanbeige) publicada por FlashUniQ. Se trata de una version comprimida a 2,84 GB (4,25 bits por peso) a partir del checkpoint original en BF16 de 8,34 GB, lo que supone una reduccion del 66 % en tamano. La conversion se realiza en 7 segundos sin datos de calibracion, usando un unico codebook 2D universal de 1 KB (`VQ2D_K256 + H16`) y una cabeza LM MIPS de dos etapas invariante a escala.

El modelo base es un transformer denso con arquitectura de doble bucle (22 capas fisicas que se ejecutan como 44 capas efectivas) y un vocabulario no atado de 166 000 tokens. La relevancia de esta publicacion radica en que propone un formato de cuantizacion alternativo (FlashUniQ) que iguala en velocidad y precision al `Q4_K_M` oficial de llama.cpp en Apple Silicon, pero requiere un runtime Metal parcheado especifico, por lo que no es compatible con llama.cpp estandar.

La ficha se centra en el artefacto cuantizado; los datos del modelo base (entrenamiento, capacidades, benchmarks originales) no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con doble bucle (2x Looped Dense 3B, `nanbeige`), 22 capas fisicas -> 44 capas efectivas |
| Parametros totales | 4 169 800 704 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Verificado hasta 128k con `--kv-unified`; benchmarks a 2k-8k en flujo unico y 15k-30k en modo batched |
| Tipos de cuantizacion | FlashUniQ `VQ2D_K256 + H16` a 4,25 bpw (unica cuantizacion publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato propietario FlashUniQ, no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer denso con doble bucle: 22 capas fisicas que se aplican dos veces para dar 44 capas efectivas, con un vocabulario no atado de 166 000 tokens. El checkpoint original se distribuye en BF16 con un tamano de 8,34 GB.

La cuantizacion FlashUniQ no utiliza datos de calibracion ni imatrix: emplea un codebook 2D universal de 1 KB (`VQ2D_K256 + H16`) que codifica los pesos a 4,25 bits por peso, y una cabeza LM MIPS de dos etapas invariante a escala (`MIPS_LM_HEAD=1`) verificada como bit-exacta 6/6 frente a `MIPS=0`. La conversion completa tarda 7,0 s en CPU. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y matematicas: el modelo base obtiene 82,5 % en GSM8K y 72,5 % en MATH-500 en BF16 segun la suite de evaluacion del autor.
- Conocimiento general: 50,0 % en MMLU-Pro en BF16.
- Generacion y evaluacion de codigo: 57,5 % en CRUXEval-O en BF16.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidad especial: contexto largo verificado hasta 128k tokens con `--kv-unified`.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe en 2,84 GB y corre a ~24-25 tok/s en un M5 Pro, lo que permite desplegar un chatbot privado sin conexion con latencia interactiva.
- Evaluacion de tecnicas de cuantizacion: util como caso de estudio para comparar FlashUniQ frente a `Q4_K_M` en precision (MMLU-Pro, GSM8K, MATH-500, CRUXEval-O) y velocidad de decodificacion.
- Procesamiento de documentos largos: con contexto verificado hasta 128k tokens, puede resumir o extraer informacion de contratos, informes o transcripciones extensas en本地.
- Prototipado de pipelines de razonamiento matematico: el modelo base rinde 82,5 % en GSM8K, adecuado para validar flujos de resolucion de problemas paso a paso antes de escalar a modelos mayores.
- Generacion asistida de codigo en entornos de desarrollo local: CRUXEval-O al 57,5 % en BF16 lo hace viable para autocompletado y evaluacion de fragmentos en IDE, siempre que se acepte la perdida de precision de la cuantizacion.
- Investigacion en formatos de pesos: el codebook universal sin calibracion permite reproducir la conversion en 7 s, util para experimentar con nuevas arquitecturas de cuantizacion.
- Despliegue en entornos con memoria unificada limitada: al ocupar 2,84 GB, deja espacio para el KV-cache en configuraciones de 16-32 GB de RAM unificada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Apple M5 Pro, 64 GB de memoria unificada, Metal):

### Velocidad de decodificacion

| Modelo | Tamano | Flujo unico (agg) | Mediana | vs BF16 |
|---|---:|---:|---:|---:|
| BF16 (origen) | 8,34 GB | 9,86 tok/s | 9,84 tok/s | Base |
| Q4_K_M oficial | 2,79 GB | 24,28 tok/s | 24,21 tok/s | +146,2 % (2,46x) |
| FlashUniQ (MIPS=0) | 2,84 GB | 24,36 tok/s | 24,23 tok/s | +147,1 % (2,47x) |
| FlashUniQ (MIPS=1) | 2,84 GB | 25,06 tok/s | 25,39 tok/s | +154,2 % (2,54x) |

### Precision (suite Unsloth de 4 benchmarks, greedy, 160 preguntas)

| Modelo | MMLU-Pro | GSM8K | MATH-500 | CRUXEval-O | Global | Delta vs BF16 (IC 95 %) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 50,0 % | 82,5 % | 72,5 % | 57,5 % | 65,62 % | Base |
| Q4_K_M oficial | 50,0 % | 80,0 % | 65,0 % | 52,5 % | 61,88 % | -3,75 pp (-9,38 a +1,87) |
| FlashUniQ (MIPS=1) | 57,5 % | 75,0 % | 60,0 % | 55,0 % | 61,88 % | -3,75 pp (empate exacto con Q4_K_M) |

Notas del autor: en lotes concurrentes grandes (`-np 12`), `Q4_K_M` oficial es mas rapido (93,0 vs 85,1 tok/s) hasta que se anada un kernel `mul_mm` tileado. El contexto se verifico hasta 128k con `--kv-unified`; el porcentaje de ganancia relativa cambia con la longitud de contexto porque el ancho de banda de atencion del KV-cache crece.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~2,84 GB para los pesos en FlashUniQ (4,25 bpw); el KV-cache se anade segun la longitud de contexto y el numero de secuencias concurrentes.
- GPU recomendadas: Apple Silicon con backend Metal parcheado (benchmark realizado en M5 Pro con 64 GB de memoria unificada). No hay datos para NVIDIA/AMD.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 8-16 GB de memoria unificada para contextos cortos.
- Opciones de despliegue: exclusivamente el runtime FlashUniQ Metal (`./metal/build_metal.sh` sobre `~/.unsloth/llama.cpp` y `./scripts/run_mac.sh`). No funciona con llama.cpp estandar, Ollama, vLLM ni TGI, porque el formato `VQ2D_K256` no es compatible con el wire format de llama.cpp.
- Latencia y throughput estimados: 25,06 tok/s agregados en flujo unico (mediana 25,39 tok/s) en M5 Pro con `MIPS=1`; 85,1 tok/s en modo `-np 12` frente a 93,0 tok/s de `Q4_K_M`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision global (4-bench) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Nanbeige4.3-3B BF16 | ~4,17 B | 128k verificado | 65,62 % | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B Q4_K_M | ~4,17 B | 128k verificado | 61,88 % | Apache 2.0 | llama.cpp estandar |
| Nanbeige4.3-3B FlashUniQ (este) | ~4,17 B | 128k verificado | 61,88 % | Apache 2.0 | Solo runtime FlashUniQ Metal |

La comparativa directa con otros modelos de ~3-4 B (Llama 3.2 3B, Qwen2.5 3B, Phi-3.5 mini) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estandar: el formato `VQ2D_K256` requiere el fork FlashUniQ con backend Metal parcheado; no es desplegable en Ollama, vLLM, TGI ni llama.cpp sin parchear.
- Dependencia de Apple Silicon: el runtime solo esta implementado para Metal; no hay soporte documentado para CUDA, ROCm ni CPU.
- Perdida de precision: la cuantizacion reduce la precision global en 3,75 puntos porcentuales frente a BF16 (con IC 95 % que incluye cero), con caidas notables en GSM8K (82,5 % -> 75,0 %) y MATH-500 (72,5 % -> 60,0 %).
- Rendimiento inferior en lotes grandes: con `-np 12` es mas lento que `Q4_K_M` (85,1 vs 93,0 tok/s) hasta que se implemente el kernel `mul_mm` tileado.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; el modelo base de 3-4 B tiene capacidad limitada de razonamiento frente a modelos mayores.
- Idiomas soportados: no disponible; no se puede garantizar calidad fuera del ingles sin datos.
- Sesgos: no se han publicado analisis de sesgos del modelo base ni de la cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero el fork FlashUniQ debe revisarse por separado para confirmar compatibilidad de los parches del runtime.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuario minimo, sin validacion independiente de los resultados publicados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/FlashUniQ/Nanbeige4.3-3B-FlashUniQ-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio FlashUniQ: https://github.com/mohdyaser/FlashUniQ
