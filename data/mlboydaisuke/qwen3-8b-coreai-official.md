# mlboydaisuke/qwen3-8b-CoreAI-official

## Resumen

Qwen3-8B-CoreAI-official es un export preconvertido del modelo Qwen3-8B de Alibaba (8.000 millones de parametros, arquitectura transformer densa) al formato nativo `.aimodel` de Core AI, el runtime de inferencia on-device de Apple que sustituye a Core ML en iOS 27 y macOS 27. El repositorio, publicado por el usuario mlboydaisuke, empaqueta el resultado exacto de la receta oficial de exportacion de Apple (`apple/coreai-models`), con el entorno de compilacion, los hashes SHA-256 y las mediciones de rendimiento documentados.

El interes de esta ficha esta en que permite ejecutar Qwen3-8B cuantizado a int4 en GPU o Neural Engine de Apple Silicon sin tener que realizar la conversion por cuenta propia, un proceso que exige un Mac con gran cantidad de RAM y que produce artefactos dependientes de la version del sistema operativo. Segun las mediciones publicadas, el bundle alcanza 94,1 tokens/s en decodificacion sobre una GPU M4 Max con un pico de RSS de 9,3 GB.

El modelo se distribuye bajo licencia Apache 2.0, ocupa 9,2 GB en el repositorio y acumula 132 descargas. La model card no documenta la longitud de contexto, los idiomas soportados ni datos de benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-8B), exportado a formato `.aimodel` de Core AI |
| Parametros totales | 8.000 millones (aproximado; derivado del nombre del modelo base, no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (bundle macOS) |
| Idiomas soportados | No disponibles en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (bundle de Core AI, con `main.mlirb` como fichero principal) |
| Tamano del repositorio | 9,2 GB |
| Descarga en primer uso | ~4.624 MB (Mac) |
| Runtime | Core AI (iOS 27 / macOS 27); libreria `coreai` |
| Modelo base | Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de cero, sino una conversion del Qwen3-8B original: un transformer denso de 8.000 millones de parametros desarrollado por Alibaba. La conversion se realiza con Apple `coreai-torch` (el comando `coreai.llm.export qwen3-8b`, version 0.4.0) y `coreai-opt` 0.2.0 sobre PyTorch 2.9.0, generando un programa `.mlirb` que Core AI ejecuta en la GPU o en el Neural Engine de los chips Apple Silicon. La cuantizacion aplicada en el bundle `macos/` es int4.

El entorno de exportacion documentado es macOS 27.0 beta (build 26A5353q) y Xcode 27.0 (build 27A5194q), con `coreai-core` 1.0.0b1 en el momento del build (el `metadata.json` del bundle indica ya 1.0.0b2) y `apple/coreai-models` en el commit `b1cb71b`, codigo de exportacion identico al upstream `0c1055f`. El autor advierte de que un `.aimodel` no es una funcion pura de la receta: el mismo comando probado con Qwen3-0.6B genero un programa distinto en macOS 26 que en la beta de macOS 27, por lo que los bundles alojados con su hash constituyen la referencia reproducible. No se documentan en la model card datos de entrenamiento, composicion del dataset, ni uso de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multirropo: la API `ChatSession` mantiene el historial entre turnos y `streamResponse(to:)` emite tokens a medida que se decodifican.
- Inferencia completamente on-device: no requiere red una vez descargado el bundle (~4.624 MB en Mac), lo que la hace apta para escenarios sin conectividad.
- Ejecucion en GPU o Neural Engine de Apple Silicon a traves del runtime Core AI.
- Operaciones de alto nivel empaquetadas en Core AI Kit: por ejemplo `CoreAI.summarize(text, options: .model("qwen3-8b"))` para resumen de texto sin gestion de sesiones.
- Modo headless y uso en agentes mediante el CLI `chat-cli` (`swift run -c release chat-cli --model qwen3-8b --prompt "..."`).
- Razonamiento y generacion de codigo: capacidades heredadas de Qwen3-8B, aunque la model card de este repositorio no las verifica ni las cuantifica.
- Soporte de tool calling, function calling, capacidades multilingues y modo thinking: no disponible en la informacion proporcionada para este export.

## Casos de uso

- Asistente conversacional offline en aplicaciones macOS e iOS: el modelo se integra con `ChatSession` y mantiene el historial multirropo, de modo que una app de escritorio o movil puede ofrecer un chat sin enviar datos a servidores externos.
- Resumen de documentos en local: la operacion `CoreAI.summarize` envuelve el modelo y permite resumir texto directamente desde Swift, adecuado para flujos que procesan documentos sensibles que no deben salir del dispositivo.
- Demo y prototipado rapido en Apple Silicon: el ejemplo ChatDemo de Core AI Kit 0.8.0 incluye GUI y CLI con selector de modelo, lo que permite evaluar Qwen3-8B en un M4 Max a ~94 tokens/s sin escribir plomeria de exportacion.
- Pipelines headless y agentes de linea de comandos: el binario `chat-cli` permite lanzar prompts en procesos automatizados de macOS con el modelo cargado desde cache local.
- Aplicaciones de productividad sin conectividad: con un pico de RSS de 9,3 GB y ~4.624 MB de descarga unica, encaja en portatiles Apple Silicon para tareas de redaccion, extraccion y clasificacion de texto en campo.
- Evaluacion de inferencia en hardware Apple: el bundle sirve como referencia reproducible con hash SHA-256 verificado (`48116eb6d229efde8f82df56026f5d02c678d2f56fd1af0153d819f969d4640c`) para comparar Core AI frente a MLX (90 tokens/s bajo el mismo protocolo) en benchmarks propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los unicos datos de rendimiento publicados son de inferencia, medidos con `llm-benchmark` oficial de Apple en modo greedy:

| Bundle | Protocolo | Decodificacion (tok/s) | Prefill (tok/s) | Carga en caliente | Pico RSS |
|---|---|---:|---:|---:|---:|
| macos | M4 Max, 512p/1024g | 94,1 | 912 | 0,64 s | 9,3 GB |

Comparacion de referencia citada en la model card: MLX alcanza 90 tokens/s bajo el mismo protocolo (macOS 27 beta 26A5353q, 2026-06-11, medicion de `apple-silicon-llm-bench`).

## Requisitos de hardware

- VRAM/RAM: el bundle int4 requiere al menos memoria suficiente para mapear el artefacto; pico de RSS medido de 9,3 GB en decodificacion sobre M4 Max.
- Descarga: ~4.624 MB en Mac para el primer uso, almacenado en Application Support.
- GPU recomendadas: Apple Silicon con GPU o Neural Engine; la medicion oficial es en M4 Max. No hay datos para otros chips.
- Cabe en consumer GPU de Apple (M4 Max confirmado); no aplica a GPU NVIDIA o AMD porque Core AI es un runtime exclusivo de Apple.
- Opciones de despliegue: Core AI (iOS 27 / macOS 27), Core AI Kit 0.8.0 via Swift Package Manager (`https://github.com/john-rocky/coreai-kit`, producto CoreAIKit), ejemplo ChatDemo y `llm-runner`/`llm-benchmark` de `apple/coreai-models`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 94,1 tokens/s de decodificacion y 912 tokens/s de prefill en M4 Max, carga en caliente de 0,64 s.
- Herramientas: Xcode 27 (build 27A266a en el pin de la release), macOS 27 beta. En Debug el trabajo por token en host es ~3x mas lento.
- Nota de build: la conversion requirio un Mac con gran cantidad de RAM (el export del 20B se hizo en 128 GB); ejecutar solo necesita RAM para mmap del artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / runtime | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B-CoreAI-official (este) | 8.000 M | `.aimodel` int4 / Core AI | No disponible | 94,1 tok/s decod., 912 tok/s prefill (M4 Max) | Apache 2.0 | Hugging Face, 132 descargas |
| Qwen3-8B en MLX | 8.000 M | Cuantizado MLX | No disponible | 90 tok/s (mismo protocolo) | Apache 2.0 | Referencia citada en la model card |
| Qwen3-0.6B en Core AI | 0,6 M (aprox.) | `.aimodel` / Core AI | No disponible | No disponible en esta informacion | Apache 2.0 | Ejemplo starter de Core AI Kit 0.8.0 |

No hay en la informacion proporcionada datos de calidad ni de contexto para modelos comparables de la misma categoria (8B en Apple Silicon), por lo que la comparativa se limita a formato, runtime y throughput.

## Limitaciones y advertencias

- La model card no documenta longitud de contexto, idiomas soportados ni datos de entrenamiento; no se pueden asumir prestaciones de Qwen3-8B sin verificarlas contra el modelo base.
- Riesgo de alucinacion inherente a los modelos de 8.000 millones de parametros; no hay evaluaciones publicadas de fidelidad en este export.
- Dependencia estricta de plataforma: requiere iOS 27 o macOS 27 y Apple Silicon; no es ejecutable en Linux, Windows, GPU NVIDIA ni entornos de servidor convencionales.
- El artefacto `.aimodel` no es reproducible de forma garantizada entre versiones del sistema: el mismo comando genero programas distintos en macOS 26 y macOS 27, por lo que hay que fijar el bundle y su hash SHA-256 en produccion.
- Las cifras de velocidad son de junio de 2026 y se midieron sobre ficheros ligeramente anteriores; los hashes publicados corresponden a los ficheros actuales.
- No hay soporte publicado de tool calling, function calling ni modo thinking para este export concreto.
- El repositorio tiene 0 likes y 132 descargas, y el autor no es Apple; la calidad del empaquetado depende de que se corresponda con la receta oficial (el autor afirma que el codigo de exportacion es identico a upstream `0c1055f`).
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion correspondiente.
- En compilaciones Debug el rendimiento cae aproximadamente 3x por el trabajo por token en host; medir siempre en Release.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/qwen3-8b-CoreAI-official
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Recetas oficiales de exportacion de Apple: https://github.com/apple/coreai-models
- Core AI Kit 0.8.0: https://github.com/john-rocky/coreai-kit#readme
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Benchmark de Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench
- Forense del lowering de Core AI: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- DeviceMark (leaderboard on-device): https://devicemark.github.io/
