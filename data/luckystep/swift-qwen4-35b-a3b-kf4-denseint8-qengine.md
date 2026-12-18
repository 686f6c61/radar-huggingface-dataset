# LuckyStep/Swift-Qwen4-35B-A3B-KF4-DenseINT8-QEngine

## Resumen

Swift-Qwen4-35B-A3B-KF4-DenseINT8-QEngine es un checkpoint cuantizado del fine-tune Swift-Qwen4-35B-A3B, derivado a su vez del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario LuckyStep en Hugging Face y combina dos linajes: los pesos BF16 del fine-tune de ukisai y la plantilla de cuantizacion A-KF (KF4-DenseINT8) de bpx03. El resultado es un modelo preparado para ejecutarse exclusivamente en el motor QEngine (version 1.7.3 o superior), con un formato de pesos propietario que no carga en llama.cpp, vLLM ni otros motores.

El modelo pertenece a la familia Qwen4 en configuracion MoE (35B parametros totales, 3B activos segun el nombre), con capacidad image-text-to-text, y la receta de cuantizacion reduce el peso a 4 bits en los expertos enrutados y a INT8 en capas densas, expertos compartidos y proyecciones de atencion y Gated DeltaNet. El fine-tune Swift se centra en eficiencia de tokens: reduce el "overthinking" manteniendo o mejorando los benchmarks del modelo base, con ahorros de tokens de entre el 25 % y el 48 % en ocho benchmarks reportados.

Su relevancia practica radica en que permite ejecutar un MoE de 35B en una unica GPU de 24 GB (o dos), con un drafter opcional DFlash2 que acelera la decodificacion hasta un 28 % en codigo y matematicas. La contrapartida es la dependencia estricta del motor QEngine y la ausencia de mediciones de fidelidad propias del checkpoint cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo transformer con proyecciones Gated DeltaNet (familia Qwen4); incluye torre de vision y cabecera MTP |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KF4 (4 bits, grid simetrico no uniforme de 16 niveles, escala fp16 por grupo de 128, redondeo GPTQ) en expertos enrutados; INT8 en expertos compartidos, claves/valores por capa y capas densas; MTP head sin cuantizar (rtn-int4 en la capa MTP re-cuantizada); torre de vision incluida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato propietario QEngine (no compatible con llama.cpp, vLLM ni otros motores) |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con 35B parametros totales y 3B activos, que incorpora proyecciones Gated DeltaNet dentro de las capas densas (atencion y proyecciones densas cuantizadas a INT8). Incluye una torre de vision que solo se activa con el flag `--vision 1`, y una cabecera MTP (multi-token prediction) que se mantiene tal como la distribuye el modelo original. El pipeline declarado es image-text-to-text, coherente con la presencia de la torre de vision.

El entrenamiento combina dos etapas: primero el fine-tune Swift de ukisai sobre Qwen4-35B-A3B en BF16, orientado a reducir tokens de razonamiento sin degradar resultados; despues una conversion con `qengine-convert r6.1` (target `qwen4:a-kf`, modo `fast`) usando como plantilla el checkpoint oficial A-KF de bpx03. La conversion emplea "delta reuse": los tensores no modificados por el fine-tune reutilizan los bytes cuantizados del A-KF oficial y solo los tensores alterados se re-cuantizan (la capa MTP mediante rtn-int4). La fidelidad de la receta A-KF medida por el autor de QEngine sobre el modelo base es KL de siguiente token ≈ 0,072 frente a BF16 y acuerdo top-1 ≈ 90 %; la fidelidad del checkpoint cuantizado de Swift no se ha medido por separado.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con el fine-tune Swift orientado a reducir tokens de pensamiento.
- Razonamiento matematico y de codigo (AIME 2026, LiveCodeBench, DeepSWE v1.1, Terminal-Bench 2.1 en los benchmarks reportados).
- Capacidad image-text-to-text mediante la torre de vision incluida, activable con `--vision 1`.
- Decodificacion especulativa con drafter DFlash2 opcional que propone hasta 7 tokens por paso (frente a 2 de la cabecera MTP), con hasta +28 % de velocidad en codigo, matematicas y texto con contexto repetido.
- Fallback automatico a la cabecera MTP cuando el drafter es mas lento (principalmente prosa no inglesa), medido por conversacion.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque los benchmarks de Terminal-Bench y DeepSWE sugieren capacidad para tareas agénticas de codigo.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en pipelines de revision y generacion de codigo gracias a sus resultados en LiveCodeBench (72,16 %) y DeepSWE v1.1 (53,39 %), con el drafter DFlash2 reduciendo la latencia en tareas de codigo.
- Agente de terminal automatizado: Terminal-Bench 2.1 (77,12 %) indica capacidad para resolver tareas de linea de comandos; el ahorro de tokens del 48,2 % reduce el coste por tarea en bucles agénticos largos.
- Razonamiento matematico asistido: AIME 2026 (95,33 %) y GPQA-Diamond (87,17 %) lo hacen adecuado para tutoria o resolucion de problemas cientificos con menos tokens de sobrepensamiento.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con el fine-tune Swift reduciendo la verbosidad; la longitud de contexto no esta disponible, por lo que el dimensionamiento debe validarse en QEngine.
- Analisis de imagenes con texto: la torre de vision incluida permite tareas image-text-to-text (descripcion, extraccion de informacion de capturas o documentos) activando `--vision 1`.
- Despliegue en estaciones de trabajo con GPU consumer: al caber en una tarjeta de 24 GB (RTX 3000/4000/5000), sirve para prototipado local y entornos sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir el impacto de la receta KF4-DenseINT8 frente a BF16 en un MoE de 35B.

## Benchmarks y rendimiento

Los benchmarks reportados corresponden al fine-tune Swift frente al modelo base Qwen4-35B-A3B (no al checkpoint cuantizado, cuya fidelidad no se ha medido por separado):

| Benchmark | Base | Swift | Tokens medios |
|---|---|---|---|
| Terminal-Bench 2.1 | 70,11 % | 77,12 % | -48,2 % |
| DeepSWE v1.1 | 52,21 % | 53,39 % | -25,5 % |
| GPQA-Diamond | 87,07 % | 87,17 % | -26,0 % |
| MMLU-Pro | 84,91 % | 84,48 % | -32,9 % |
| C-Eval | 91,77 % | 92,20 % | -27,9 % |
| IFBench | 43,80 % | 44,60 % | -38,5 % |
| AIME 2026 | 94,00 % | 95,33 % | -30,6 % |
| LiveCodeBench | 65,03 % | 72,16 % | -40,5 % |

Fidelidad de la receta A-KF sobre el modelo base, medida por el autor de QEngine: KL de siguiente token ≈ 0,072 frente a BF16 y acuerdo top-1 ≈ 90 %.

## Requisitos de hardware

- VRAM estimada: cabe en una GPU de 24 GB o en dos, segun la documentacion del checkpoint; el tamano del repo es de 47,4 GB, por lo que el despliegue en una sola tarjeta depende de la gestion de memoria de QEngine.
- GPU recomendadas: GeForce RTX 3000, RTX 4000 y RTX 5000 series, en Linux y Windows.
- Cabe en GPU consumer: si, en tarjetas de 24 GB de las series indicadas.
- Opciones de despliegue: exclusivamente QEngine 1.7.3 o superior (`server/run.sh 8080 --model <dir>`); no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el drafter DFlash2 aporta hasta +28 % en codigo, matematicas y texto con contexto repetido, con fallback automatico a la cabecera MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / 3B activos (no verificado) | no disponible | QEngine propietario | Apache 2.0 | Fine-tune Swift + cuantizacion KF4-DenseINT8; solo QEngine |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | BF16 | Apache 2.0 (heredada) | Modelo fuente sin cuantizar; mayor huella de memoria |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / 3B activos (no verificado) | no disponible | QEngine propietario | Apache 2.0 (heredada) | Plantilla de cuantizacion A-KF sobre el base; sin fine-tune Swift |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | safetensors BF16 | Apache 2.0 | Modelo base original |

## Limitaciones y advertencias

- Dependencia estricta de QEngine 1.7.3 o superior: el formato de pesos es propietario y no carga en llama.cpp, vLLM ni otros motores, lo que limita la portabilidad y el despliegue en infraestructura estandar.
- La fidelidad del checkpoint cuantizado de Swift no se ha medido por separado; solo se conoce la del A-KF sobre el modelo base (KL ≈ 0,072, top-1 ≈ 90 %).
- El recuento de parametros (35B totales / 3B activos) procede del nombre del modelo y no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- La longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- El drafter DFlash2 puede ser mas lento que la cabecera MTP en prosa no inglesa; el motor hace fallback automatico, pero conviene medir por caso de uso.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 heredada del modelo fuente: permite uso comercial, pero conviene revisar las condiciones de los modelos base y de la plantilla de cuantizacion.
- El checkpoint tiene 426 descargas y 0 likes en el momento de la consulta, con una unica actualizacion registrada; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/LuckyStep/Swift-Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Modelo fuente (fine-tune Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Plantilla de cuantizacion A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor QEngine: https://github.com/bpx03/QEngine
- Documentacion de Windows para QEngine: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
