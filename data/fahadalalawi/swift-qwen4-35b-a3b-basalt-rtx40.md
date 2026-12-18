# FahadAlAlawi/Swift-Qwen4-35B-A3B-Basalt-RTX40

## Resumen

Swift Qwen4-35B-A3B — Basalt-RTX40 es una distribucion cuantizada del modelo Swift Qwen4-35B-A3B de UkisAI, que a su vez es un derivado de razonamiento eficiente de Qwen4-35B-A3B. El modelo base emplea una arquitectura MoE con atencion hibrida y un total de 35.000 millones de parametros (con aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B), orientada a tareas de razonamiento, codigo y agentes autonomos en entornos de terminal. UkisAI lo entrena con destilacion on-policy contextual y "adaptive entropy-sparing" para reducir el numero de tokens de pensamiento sin perder precision.

Esta variante concreta, publicada por FahadAlAlawi, empaqueta los pesos en el formato propietario Basalt-RTX40, disenado para GPUs NVIDIA RTX 40-Series (sm_89). Incluye dos ficheros: uno en NVFP4 calibrado (34,4 GB) y otro en MXFP8 (61,9 GB), ambos con el tokenizador, el protocolo de chat, la torre de vision, el drafter MTP del modelo y el block drafter DFlash 2 de RadixArk. El interes practico es disponer de un MoE de 35B con capacidad multimodal y agentica en un unico fichero autocontenido que cabe en configuraciones de memoria de consumo alto, con licencia Apache 2.0.

La relevancia actual radica en la combinacion de tres factores: reduccion de tokens de razonamiento (un 54,2% menos en mediana en Terminal-Bench 2.1), mejora simultanea en benchmarks de codigo y agentes frente al modelo base, y un formato de cuantizacion calibrada con metricas de fidelidad publicadas (KLD media de 0,06564 y 93,71% de acuerdo top-1 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (hybrid-attention MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura 35B-A3B) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible (las mediciones de calidad se hicieron con max-context 5120) |
| Tipos de cuantizacion | NVFP4 calibrado (GPTQ error feedback), MXFP8, int8 en filas densas, IQ4_NL / Q8_0 en tabla n-gram (PLE), FP8 en hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), formato propietario de Basalt-RTX40; existen BF16 y GGUF del modelo base en repositorios de UkisAI |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion hibrida, disenado por Qwen y refinado por UkisAI. El entrenamiento de Swift combina destilacion on-policy contextual con adaptive entropy-sparing: se identifican los tokens de alta entropia asociados a sobrepensamiento patologico y se penalizan, sin recompensar directamente la brevedad del razonamiento. Ademas, se aplica destilacion on-policy con modulos desacoplados: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y se busca ganancia en matematicas y codigo, mientras que las capas de atencion se anclan con KL al modelo base para preservar la precision agentica de largo horizonte.

La cuantizacion NVFP4 de esta ficha se calibro sobre 2.600 conversaciones y 1,74 millones de tokens procedentes de `HuggingFaceTB/smoltalk`, `CohereForAI/aya_dataset` (no ingles) y `bigcode/self-oss-instruct-sc2-exec-filter-50k`, con escalas UE4M3 ponderadas y GPTQ error feedback. El paquete incluye tambien el drafter MTP del modelo y el block drafter DFlash 2 de RadixArk, lo que habilita decodificacion especulativa. La torre de vision se mantiene en BF16.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), con reduccion del 54,2% en mediana de tokens de pensamiento en Terminal-Bench 2.1 y del 48,2% en media.
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench, DeepSWE v1.1).
- Razonamiento matematico (AIME 2026).
- Capacidades multimodales de entrada: el pipeline declarado es `image-text-to-text`, con torre de vision en BF16.
- Soporte agentico y de terminal: evaluado en Terminal-Bench 2.1, con ganancia de ~+7,0 puntos porcentuales frente al modelo base.
- Seguimiento de instrucciones y conversacion multiturno.
- Decodificacion especulativa mediante drafter MTP y block drafter DFlash 2.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Agentes autonomos de terminal: el modelo esta entrenado y evaluado especificamente en Terminal-Bench 2.1, por lo que encaja en pipelines que ejecutan comandos, interpretan salida de shell y corrigen errores de forma iterativa con menos tokens de razonamiento.
- Asistencia a la programacion en produccion: con ganancias de +7,1 puntos en LiveCodeBench y +1,2 en DeepSWE v1.1 frente al base, es adecuado para generacion y revision de codigo en tareas de CI/CD donde el coste por token importa.
- Razonamiento matematico de competicion: la mejora de +1,3 puntos en AIME 2026 lo hace util en plataformas de resolucion de problemas con verificacion automatica.
- Analisis de imagenes y documentos tecnicos: al declarar pipeline `image-text-to-text` con torre de vision, puede procesar capturas de pantalla, diagramas o documentacion escaneada en flujos de soporte tecnico.
- Despliegue en estaciones de trabajo con RTX 40-Series: el pack NVFP4 de 34,4 GB permite servir el modelo en una unica GPU consumer de gama alta (por ejemplo RTX 4090 de 24 GB no cabe completo; se requiere memoria superior, como RTX 6000 Ada o configuraciones multi-GPU), reduciendo la huella frente al BF16.
- Evaluacion de fidelidad de cuantizacion: el pack publica metricas KLD y acuerdo top-1 frente a BF16, lo que permite integrarlo en procesos de validacion de cuantizaciones antes de pasar a produccion.
- Investigacion sobre razonamiento eficiente: util para reproducir y comparar tecnicas de penalizacion de tokens de alta entropia y destilacion on-policy desacoplada por modulos.

## Benchmarks y rendimiento

Resultados comparativos entre Qwen4-35B-A3B base y Swift Qwen4-35B-A3B (medias de cinco semillas, protocolos de evaluacion guardados en el repositorio de UkisAI):

| Benchmark | Diferencia de Swift frente al base |
|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |
| Tokens de pensamiento (Terminal-Bench 2.1) | -54,2% mediana, -48,2% media |

Metricas de fidelidad de la cuantizacion NVFP4 frente a Swift BF16 (Basalt quality suite, RTX PRO 6000 Blackwell, `--kv int8 --spec 0 --ple-io ram --max-context 5120`, 2.000 remuestreos bootstrap sobre 410 conversaciones de `jesdga/basalt-quality-v2`, 201.448 tokens de asistente):

| Metrica | Valor |
|---|---|
| KLD media | 0,06564 ± 0,00346 |
| KLD mediana / p99 | 0,000526 / 1,067 |
| Acuerdo top-1 | 93,71 ± 0,26% |
| Ratio de perplejidad | 1,0457 ± 0,0025 |

No se han publicado resultados absolutos por benchmark en la informacion disponible, solo las diferencias frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: 34,4 GB para el pack NVFP4 y 61,9 GB para el pack MXFP8, mas memoria adicional para KV cache, tabla n-gram (PLE) y drafter.
- GPUs recomendadas: el formato Basalt-RTX40 esta disenado para RTX 40-Series (sm_89). Por memoria, el pack NVFP4 requiere GPUs con mas de 34 GB (RTX 6000 Ada de 48 GB, o configuraciones multi-GPU); el pack MXFP8 requiere mas de 62 GB (A100 80 GB, H100 80 GB, RTX PRO 6000 Blackwell).
- No cabe en GPUs consumer de 24 GB (RTX 4090, RTX 4080) en configuracion completa; el modelo base dispone de versiones GGUF para escenarios con menos memoria.
- Opciones de despliegue: `bin/basalt serve` del proyecto Basalt-RTX40; el modelo base ofrece BF16 y GGUF, por lo que tambien puede servirse con llama.cpp u Ollama en su variante GGUF.
- Latencia y throughput: no disponibles. Las mediciones de calidad se realizaron en hardware Blackwell (RTX PRO 6000), y el autor advierte que no constituyen garantias de rendimiento ni de ajuste de memoria en RTX 40-Series.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B (BF16) | 35B MoE (~3B activos) | no disponible | Apache 2.0 | safetensors | Referencia de calidad; sin cuantizar |
| Swift Qwen4-35B-A3B-GGUF | 35B MoE (~3B activos) | no disponible | Apache 2.0 | GGUF | Para despliegue con llama.cpp/Ollama |
| Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | no disponible | no disponible | no disponible | Modelo original de Qwen; Swift mejora codigo, matematicas y agentes |
| Esta ficha (Basalt-RTX40 NVFP4/MXFP8) | 35B MoE (~3B activos) | no disponible | Apache 2.0 | Basalt | Cuantizacion calibrada para RTX 40-Series, con drafters incluidos |

## Limitaciones y advertencias

- Las mediciones de rendimiento y memoria del pack se obtuvieron en hardware Blackwell; no hay garantia de ajuste ni de rendimiento en RTX 40-Series pese al nombre del formato.
- El formato `.basalt` es propietario y requiere el runtime Basalt-RTX40; no es compatible directamente con vLLM, TGI ni llama.cpp.
- La cuantizacion NVFP4 introduce una perdida medible de fidelidad (KLD media 0,06564, ratio de perplejidad 1,0457); en tareas sensibles a precision puede ser preferible el pack MXFP8 o el BF16.
- No se especifican los idiomas soportados; la calibracion incluyo datos no ingleses de `aya_dataset`, pero no hay evaluacion multilingue publicada.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion muy reciente sin validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los drafters de terceros (RadixArk) deben verificarse por separado.
- El contexto maximo no esta documentado; las pruebas de calidad se limitaron a 5.120 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FahadAlAlawi/Swift-Qwen4-35B-A3B-Basalt-RTX40
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Version GGUF del base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Proyecto Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Releases de Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40/releases
- Configuraciones de evaluacion de UkisAI: https://github.com/UkisAI/Benchmark_configs
- Web de UkisAI: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
- Paper de destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Dataset de calidad: https://huggingface.co/datasets/jesdga/basalt-quality-v2
