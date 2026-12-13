# drcain/Swift-Qwen4-35B-A3B-NInfer-V100

## Resumen

Swift-Qwen4-35B-A3B-NInfer-V100 es un artefacto de inferencia de un solo fichero en formato NInfer v3, derivado de Swift Qwen4-35B-A3B de UkisAI, que a su vez es una variante de razonamiento eficiente del modelo Qwen4-35B-A3B. Lo desarrolla el usuario drcain y su proposito es permitir ejecutar un modelo MoE multimodal de 35B parametros totales (3B activos) en GPUs NVIDIA Tesla V100 de 32 GB con arquitectura Volta (sm_70), hardware que no dispone de soporte nativo para los formatos de cuantizacion de ultima generacion.

El modelo base incorpora capacidades de razonamiento, codigo, matematicas y vision, y ha sido entrenado mediante destilacion on-policy contextual con modulos desacoplados y ahorro adaptativo de entropia, lo que reduce el numero de tokens de pensamiento en un 54,2% en Terminal-Bench 2.1 respecto al modelo base Qwen4-35B-A3B. Este artefacto empaqueta pesos cuantizados en NVFP4 para los expertos MoE enrutados y FP8 con escalado por filas para el resto de proyecciones, junto con una tabla PLE de n-gramas de 10 millones de filas en NF4 paginada en RAM de host.

La relevancia actual del artefacto reside en que demuestra una via practica para desplegar modelos MoE multimodales de gran tamano en infraestructura Volta legacy, con soporte de decodificacion especulativa (DFlash2 y MTP), atencion con estado lineal y ventana de contexto de hasta 262.144 tokens, todo ello en un unico fichero autocontenido de 31,86 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion GDN/QSA/HC, capas MTP y vision encoder de 27 capas; derivado de Qwen4-35B-A3B |
| Parametros totales | 35B (segun nombre del modelo; no se detalla desglose exacto) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | Hasta 262.144 tokens (`--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados, W4A16 en V100), FP8 e4m3fn con escalado por filas (proyecciones, embeddings, cabeza de salida), NF4 g16 paginado (tabla PLE), q8_g32_fp16 y q4/q5/q6_g64_fp16 (vision encoder y cabeza propuesta) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero unico autocontenido de 31,86 GiB, 1.361 objetos) |

## Arquitectura y entrenamiento

El modelo base Swift Qwen4-35B-A3B es una variante de Qwen4-35B-A3B entrenada por UkisAI mediante destilacion on-policy contextual con modulos desacoplados y ahorro adaptativo de entropia. Esta tecnica reduce el numero de tokens de pensamiento (un 54,2% menos en mediana en Terminal-Bench 2.1) manteniendo o mejorando la precision en benchmarks de codigo, matematicas y tareas agenticas respecto al modelo base. La arquitectura subyacente es un transformer MoE con 40 bancos de expertos enrutados principales mas un banco MTP, proyecciones GDN/QSA/HC, expertos compartidos y una tabla PLE de n-gramas de 10 millones de filas.

El artefacto NInfer ha sido construido con la receta `qwen4_35b_a3b_a16` a partir de los pesos BF16 de `ukisai/Swift-Qwen4-35B-A3B` (revision `b4be5d497ee6c2ac6312aa32f88fdfead364422e`) y de `RadixArk/Qwen4-35B-A3B-Dflash2`, incorporando los componentes de texto, vision, MTP y DFlash2. Los expertos MoE enrutados se almacenan en NVFP4 con escalado de bloque por lotes (`batched_block_scale_k16_m128x4_v1`) y se ejecutan en V100 mediante HMMA.884 en modo W4A16, sin perdida por calibracion de activaciones. Las proyecciones restantes usan FP8 e4m3fn con escalado por filas y se ejecutan en FP16/BF16 (W8A16) en Volta. La tabla PLE de aproximadamente 10,73 GiB se almacena en NF4 paginado y reside en RAM de host. Se incluye un encoder de vision de 27 capas (aproximadamente 0,26 GiB) y una cabeza de propuesta de vocabulario completo en Q4 (aproximadamente 0,25 GiB), aunque en V100 se recomienda usar `--proposal-head full`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento eficiente (etiquetas think) y preservacion opcional del mismo (`--preserve-thinking`).
- Generacion y comprension de codigo, incluyendo ejemplos como C++20.
- Razonamiento matematico.
- Capacidades agenticas y de razonamiento multi-paso.
- Procesamiento de imagen y texto (`image-text-to-text`), con encoder de vision de 27 capas.
- Soporte multilingue (ingles, chino y otros idiomas).
- Decodificacion especulativa mediante dos backends alternativos: DFlash2 (5 capas, ventana deslizante causal, `--draft-tokens 7`) y MTP nativo (1 capa, `--draft-tokens 3`).
- Servidor compatible con las APIs de OpenAI y Anthropic (`ninfer-serve`).
- Soporte de prefix reuse y CUDA graphs.
- Contexto largo de hasta 262.144 tokens con KV cache en FP8 y estado lineal en FP32.

## Casos de uso

- Razonamiento agentico en produccion sobre infraestructura V100 existente: el modelo puede ejecutar tareas multi-paso con contexto largo (hasta 262.144 tokens) y decodificacion especulativa, lo que permite reutilizar parques de Tesla V100 sin migrar a hardware Blackwell.
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling y contexto amplio, puede integrarse en servidores compatibles con OpenAI/Anthropic para revision de codigo, generacion de tests o refactorizacion automatizada.
- Asistente conversacional multilingue: atiende conversaciones multi-turno en ingles, chino y otros idiomas, con preservacion del razonamiento para auditoria.
- Analisis de documentos e imagenes: el encoder de vision integrado permite tareas image-text-to-text como descripcion de capturas, extraccion de datos de graficos o respuesta a preguntas sobre imagenes.
- Razonamiento matematico y resolucion de problemas tecnicos: el modo de pensamiento eficiente reduce el coste por consulta manteniendo precision en benchmarks de matematicas y codigo.
- Despliegue en servidor local con concurrencia moderada: `ninfer-serve` con `--max-concurrency 4` y `--prefill-chunk 4096` permite atender varias peticiones simultaneas en una unica V100 de 32 GB.
- Evaluacion e investigacion de tecnicas de cuantizacion: el artefacto sirve como referencia reproducible de la receta `qwen4_35b_a3b_a16` y de los backends especulativos DFlash2 y MTP en Volta.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los del benchmark interno de generacion greedy de 256 tokens con codigo C++20 en V100:

| Backend especulativo | Throughput | Tokens por ronda | Pesos en GPU |
|---|---|---|---|
| DFlash2 (`-k 7`) | 186,0 tok/s | 2,93 tok/ronda | 20,2 GiB |
| MTP nativo (`-k 3`) | 182,3 tok/s | 2,71 tok/ronda | 20,3 GiB |

Respecto a benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), la model card solo indica que el modelo base mejora la precision en codigo, matematicas y tareas agenticas respecto a Qwen4-35B-A3B, con una reduccion del 54,2% en tokens de pensamiento medianos en Terminal-Bench 2.1, pero no se proporcionan cifras numericas concretas.

## Requisitos de hardware

- GPU objetivo: NVIDIA Tesla V100 de 32 GB (arquitectura Volta, `sm_70`). Es el unico hardware para el que se ha construido y validado el artefacto.
- VRAM estimada para inferencia: aproximadamente 20,2-20,3 GiB de pesos en GPU, mas KV cache en FP8 y estado lineal en FP32; se recomienda `--memory-headroom 512MiB`.
- RAM de host: la tabla PLE en NF4 ocupa aproximadamente 10,73 GiB y se coloca en RAM de host con `--ple-placement auto` (sin offload de expertos MoE).
- GPUs no soportadas de forma nativa: el formato `.ninfer` v3 puede cargarse en objetivos Blackwell (RTX 5090, DGX Spark) mediante fallback W4A16, pero para maximo rendimiento W4A4 se recomienda un artefacto calibrado offline con la receta `qwen4_35b_a3b`.
- Cabe en GPU consumer: no se indica soporte para GPUs consumer; el artefacto esta disenado para V100 de 32 GB. No hay datos sobre RTX 4090 u otras.
- Opciones de despliegue: `ninfer-serve` (servidor compatible OpenAI/Anthropic) y CLI `ninfer`, ambos del port `drcain1/ninfer-volta` compilado para `sm_70` con soporte de PLE en RAM de host y CUDA graphs.
- Throughput estimado: 186,0 tok/s con DFlash2 y 182,3 tok/s con MTP en el benchmark greedy de 256 tokens.
- Concurrencia: `--max-concurrency 4` como valor de ejemplo en la configuracion del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NInfer-V100 (este) | 35B totales / 3B activos | 262.144 tokens | Apache 2.0 | Tesla V100 32 GB (sm_70) | Cuantizado NVFP4/FP8/NF4, DFlash2 y MTP |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en la informacion | no disponible en la informacion | BF16 generico | Modelo base sin cuantizar; mismo entrenamiento de razonamiento eficiente |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en la informacion | no disponible en la informacion | BF16 generico | Modelo original; el derivado Swift reduce tokens de pensamiento un 54,2% en Terminal-Bench 2.1 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible | Fuente del componente DFlash2 usado en este artefacto |

## Limitaciones y advertencias

- El artefacto esta construido especificamente para Tesla V100 (sm_70); en otras GPUs solo funciona mediante fallback W4A16 y no se garantiza el rendimiento optimo.
- `--proposal-head optimized` (cabeza Q4 de vocabulario completo) presenta 0% de aceptacion en Volta y no debe seleccionarse; es obligatorio usar `--proposal-head full`.
- Requiere el port `drcain1/ninfer-volta` compilado para `sm_70`; no es compatible con el runtime NInfer upstream sin ese port.
- La tabla PLE de aproximadamente 10,73 GiB debe residir en RAM de host, lo que impone un requisito adicional de memoria del sistema no cuantificado en la informacion disponible.
- No se han publicado cifras de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las afirmaciones de mejora del modelo base no van acompanadas de numeros concretos.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; son de esperar los sesgos inherentes al modelo base Qwen4 y a sus datos de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026; se trata de un artefacto reciente y sin validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros (RadixArk DFlash2) deben verificarse de forma independiente.
- El contexto maximo de 262.144 tokens puede no ser alcanzable en la practica con 32 GB de VRAM dependiendo de la longitud de la KV cache y del uso de vision; no se especifica el consumo exacto por token.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/drcain/Swift-Qwen4-35B-A3B-NInfer-V100
- Modelo base en Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Sitio del autor del modelo base: https://ukisai.com
- Componente DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Port de NInfer para Volta: https://github.com/drcain1/ninfer-volta
