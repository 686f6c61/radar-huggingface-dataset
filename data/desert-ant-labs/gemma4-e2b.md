# desert-ant-labs/gemma4-e2b

## Resumen

Gemma 4 E2B es un modelo de lenguaje compacto de tipo edge desarrollado originalmente por Google DeepMind (variante instruct: `google/gemma-4-E2B-it`). Este repositorio, publicado por Desert Ant Labs, no contiene un modelo nuevo, sino los pesos de Gemma 4 E2B-it convertidos al formato `.antk` propietario del Desert Ant SDK, junto con cabezales de decodificacion especulativa (MTP y EAGLE-3) y el tokenizador original. El objetivo es habilitar inferencia local de baja latencia en dispositivos muy diversos: iPhone, iPad, Mac con Metal, GPU NVIDIA con CUDA, GPU genericas con Vulkan, Android, Linux y Windows.

La relevancia actual del modelo reside en su enfoque "on-device": con aproximadamente 2B de parametros efectivos y cuantizaciones sub-4-bit (edicion Silver, 3,76 GB) o 4-bit NL4 (3,90 GB), cabe en dispositivos con 6 GB o mas de memoria y alcanza velocidades de decodificacion muy altas (874 tokens/s en una RTX 5090, 207 tokens/s en un Mac mini M6). Es una opcion practica para respuestas instantaneas, resumenes y chat ligero sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), con cabezales de decodificacion especulativa MTP y EAGLE-3 |
| Parametros totales | No disponible (etiquetado como "2B-effective") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sub-4-bit mixta (Silver: 3-bit/4-bit + PLE 8-bit), 4-bit NL4 + PLE 8-bit, draft heads 4-bit |
| Idiomas soportados | Ingles y multilingue (segun tags; lista completa no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (Desert Ant SDK); tokenizer en `tokenizer.json` |
| Tamano del repositorio | 22,9 GB (incluye multiples ediciones y cabezales) |
| Modelo base | `google/gemma-4-E2B-it` |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows |
| Estado | Beta |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 E2B-it de Google DeepMind, un transformer compacto de aproximadamente 2B de parametros efectivos disenado para inferencia en dispositivo. Desert Ant Labs no ha entrenado el modelo: ha realizado la conversion de pesos a su formato `.antk` y ha empaquetado cabezales de decodificacion especulativa. La edicion Silver emplea una cuantizacion mixta sub-4-bit: capas 0-14 y capa final 34 con 4-bit (incluidas las que gestionan KV), capas FFN interiores 15-33 con 3-bit, atencion en 4-bit y proyecciones PLE en 8-bit. La edicion Standard NL4 aplica cuantizacion no lineal de 4-bit en todas las capas del transformer con embeddings y proyecciones PLE en 8-bit.

La innovacion tecnica destacable es el soporte nativo de decodificacion especulativa mediante dos cabezales: el Assistant MTP de Gemma 4 E2B-it (50,2 MB) y un cabezal EAGLE-3 cuantizado en NL4 (48,9 MB). Con drafting activado, el SDK alcanza 874 tokens/s en RTX 5090 frente a 659 tokens/s sin drafting; en Mac mini M6 pasa de 117 a 207 tokens/s. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles y multilingue.
- Conversacion multi-turno con streaming de tokens.
- Modo de razonamiento (thinking mode) segun la guia del SDK.
- Resumen de texto y respuestas instantaneas de baja latencia.
- Decodificacion especulativa nativa con cabezales MTP y EAGLE-3.
- Ejecucion local en movil, escritorio y servidor sin conexion a la nube.
- Soporte de multiples backends de aceleracion: Metal (Apple Silicon), CUDA (NVIDIA), Vulkan (GPU genericas) y CPU.
- Integracion via SDK en Swift (iOS/macOS) y Kotlin (Android), y CLI multiplataforma.
- No se especifica soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Respuestas instantaneas en aplicaciones moviles: con 46 tokens/s en iPhone 18 Pro y 58,3 tokens/s en iPad Pro M4, el modelo puede generar respuestas de chat cortas en menos de un segundo, adecuado para asistentes integrados en apps nativas.
- Resumen de documentos en local: para notas, correos o articulos de varias paginas, el modelo cabe en 6 GB de memoria y puede ejecutarse en un portatil sin GPU dedicada, evitando enviar datos sensibles a la nube.
- Autocompletado y asistencia de escritura en escritorio: en un Mac mini M6 con 207 tokens/s, el modelo puede sostener un flujo de sugerencias casi en tiempo real dentro de editores de texto o IDEs.
- Chat ligero embebido en aplicaciones Android: el SDK Kotlin permite cargar el modelo en dispositivos con 6 GB o mas de RAM y ofrecer conversacion offline sin coste de API.
- Clasificacion y extraccion de informacion en pipelines de datos: con prompts estructurados (JSON, segun los benchmarks del autor) el modelo procesa lotes en GPU de consumo, util para etiquetado rapido de textos.
- Prototipado de agentes conversacionales en entornos de investigacion: la combinacion de thinking mode y streaming permite iterar sobre prompts y flujos multi-turno localmente antes de desplegar en modelos mayores.
- Inferencia en el borde para dispositivos sin conectividad: en escenarios industriales o de campo (tablets, equipos Linux) donde no hay red, el modelo ofrece generacion de texto basica con latencias de decenas de milisegundos por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de velocidad de decodificacion (tokens/s):

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 874 | 734 | - |
| Mac Studio M3 Ultra (96 GB) | 342 | - | - |
| Mac mini M5 Pro (24 GB) | 249 | - | - |
| MacBook Pro M4 Max (36 GB) | 247 | - | - |
| Mac mini M6 (32 GB) | 207 | 158 | 93,6 |
| AMD Radeon 780M (30 GB, Vulkan) | 106 | 101 | - |
| Mac mini M1 (16 GB) | 65,1 | - | - |
| iPad Pro 11" (M4) | 58,3 | - | - |
| iPhone 18 Pro | 46,0 | - | - |

Mediciones con Desert Ant SDK 7.0.3, 256 tokens generados tras cuatro prompts (codigo, matematicas, JSON y prosa), greedy, media de medianas sobre 5 ejecuciones alternas. Sin drafting, el SDK decodifica a 659 tokens/s en RTX 5090 (frente a 411 de llama.cpp Q4_K_M y 398 de UD-Q3_K_XL) y 117 tokens/s en Mac mini M6 (frente a 90,1 de llama.cpp y 93,6 de MLX).

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 4 GB para los pesos cuantizados (3,76 GB Silver o 3,90 GB NL4) mas overhead de KV cache y runtime; el autor recomienda 6 GB o mas de memoria total.
- GPU recomendadas: NVIDIA RTX 5090 (874 tokens/s), Apple M3 Ultra (342 tokens/s), M5 Pro (249 tokens/s), M4 Max (247 tokens/s), M6 (207 tokens/s), AMD Radeon 780M via Vulkan (106 tokens/s).
- Cabe en GPU de consumo: si, en RTX 5090 y en cualquier GPU con 6 GB o mas; tambien en Apple Silicon de gama base (M1 con 16 GB a 65,1 tokens/s) y en moviles iPhone 18 Pro (46 tokens/s) e iPad Pro M4 (58,3 tokens/s).
- Opciones de despliegue: Desert Ant SDK (Swift, Kotlin, CLI `da`), con backends Metal, CUDA, Vulkan y CPU. El modelo base tambien es compatible con llama.cpp y MLX segun las comparativas del autor, aunque este repositorio distribuye pesos en formato `.antk`.
- Latencia y throughput: ver tabla de rendimiento; el throughput oscila entre 46 y 874 tokens/s segun dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 E2B (este repo, Desert Ant) | ~2B efectivos | No disponible | Apache-2.0 | `.antk` via Desert Ant SDK | Cuantizacion sub-4-bit, draft heads MTP/EAGLE-3 |
| Gemma 4 E2B-it (Google) | ~2B efectivos | No disponible | Apache-2.0 | Hugging Face (pesos originales) | Modelo base sin cuantizar; requiere runtime estandar |
| llama.cpp (Q4_K_M / UD-Q3_K_XL) | ~2B | No disponible | MIT (runtime) | Multiplataforma | 734 tokens/s en RTX 5090 con este modelo; 411 sin drafting |
| MLX (Apple) | ~2B | No disponible | MIT (runtime) | Apple Silicon | 93,6 tokens/s en Mac mini M6 con este modelo |

La comparativa relevante es entre runtimes sobre el mismo modelo base: Desert Ant SDK supera a llama.cpp y MLX en los dispositivos medidos, principalmente por el uso de decodificacion especulativa y cuantizacion mixta sub-4-bit. No se dispone de comparativas con otros modelos de ~2B (p. ej. Qwen o Llama de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado beta: el propio autor etiqueta el paquete como Beta, por lo que la API y el formato `.antk` pueden cambiar.
- Sesgos: no se documentan sesgos especificos; al derivar de Gemma 4 E2B-it, hereda los del modelo base de Google, no detallados aqui.
- Alucinacion: no hay evaluaciones publicadas de fidelidad o tasa de alucinacion; en un modelo de ~2B es esperable un riesgo mayor que en modelos de mayor tamano.
- Contexto e idiomas: la longitud de contexto no esta documentada en la informacion disponible; los idiomas se limitan a "en" y "multilingual" sin lista cerrada.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` y de los cabezales de drafting.
- Dependencia de runtime propietario: los pesos `.antk` solo se cargan con el Desert Ant SDK; para usar llama.cpp o MLX hay que obtener los pesos originales del modelo base.
- Repositorio de 22,9 GB: incluye varias ediciones y cabezales; el despliegue real solo necesita uno de los archivos `.antk` (3,76-3,90 GB) mas el tokenizador.
- Sin datos de benchmarks de calidad: no se puede evaluar el rendimiento en tareas de razonamiento, codigo o matematicas a partir de la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/gemma4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Pesos v0.2.2: https://huggingface.co/desert-ant-labs/gemma4-e2b/tree/v0.2.2
- Desert Ant Core (SDK): https://github.com/Desert-Ant-Labs/desert-ant-core
- Desert Ant CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Guia del LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Documentacion del modelo en el repo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/gemma4-e2b.md
- Instalador macOS/Linux: https://desertant.com/install.sh
- Instalador Windows: https://desertant.com/install.ps1
