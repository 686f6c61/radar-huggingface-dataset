# LuckyStep/Swift-Qwen4-35B-A3B-KF4-DenseINT8-QEngine

## Resumen

Swift-Qwen4-35B-A3B-KF4-DenseINT8-QEngine es un checkpoint cuantizado del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune token-eficiente de Qwen/Qwen4-35B-A3B. Lo publica el usuario LuckyStep y esta empaquetado en el formato propietario de QEngine, un motor de inferencia que no es compatible con llama.cpp, vLLM ni otros motores convencionales.

El modelo subyacente es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, orientado a tareas de razonamiento, codigo y matematicas. El fine-tune Swift reduce el numero de tokens generados (entre un 25% y un 48% segun el benchmark) manteniendo o mejorando las puntuaciones del modelo base. Esta version aplica la receta de cuantizacion A-KF (KF4-DenseINT8) heredada del checkpoint oficial bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine.

Su relevancia practica es que permite ejecutar un modelo MoE de 35B en una unica GPU de 24 GB (o dos), con un borrador especulativo DFlash2 opcional que acelera la decodificacion hasta un 28% en codigo y matematicas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con capas densas de atencion y proyecciones Gated DeltaNet, mas cabeza MTP) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KF4 (4 bits en rejilla simetrica no uniforme de 16 niveles) para expertos enrutados; INT8 para experto compartido, claves/valores de embedding y capas densas; MTP en rtn-int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de QEngine (no compatible con GGUF, safetensors estandar ni otros motores) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos. Incluye capas densas de atencion, proyecciones Gated DeltaNet, una cabeza MTP (multi-token prediction) y una torre de vision (activable con `--vision 1`), lo que explica el pipeline image-text-to-text. El checkpoint se genera a partir del fine-tune BF16 ukisai/Swift-Qwen4-35B-A3B mediante `qengine-convert r6.1` con objetivo `qwen4:a-kf` en modo `fast`, usando como plantilla de cuantizacion el checkpoint oficial bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine.

La cuantizacion A-KF aplica 4 bits por peso en una rejilla simetrica no uniforme de 16 niveles (un bit de signo mas 8 magnitudes disenadas para pesos con distribucion normal, sin nivel cero), con escala fp16 por grupo de 128 y redondeo GPTQ. Los expertos compartidos, las claves/valores de embedding y las capas densas se mantienen en INT8. La fidelidad medida por el autor de QEngine sobre el modelo base es de KL de siguiente token frente a BF16 de aproximadamente 0,072 y una tasa de acuerdo top-1 del 90%; la fidelidad de esta version Swift no se ha medido por separado, aunque con reutilizacion delta la mayoria de tensores conservan los bytes A-KF oficiales.

El fine-tune Swift se entreno para reducir el "overthinking": en 8 benchmarks mejora 7 y baja ligeramente en 1 (MMLU-Pro), con reducciones de tokens generados de entre el 25,5% y el 48,2%. Incluye un borrador especulativo DFlash2 en `dflash2/` que QEngine carga automaticamente y que propone hasta 7 tokens por paso de decodificacion (frente a 2 de la cabeza MTP), con hasta un +28% de velocidad en codigo, matematicas y texto con contexto repetido. El motor mide la velocidad por conversacion y vuelve a la cabeza MTP cuando es mas rapida (principalmente prosa no inglesa); la verificacion no cambia, por lo que el borrador solo afecta a la velocidad y no a la distribucion de salida.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Generacion y comprension de codigo (LiveCodeBench, Terminal-Bench, DeepSWE).
- Matematicas (AIME 2026).
- Capacidades de vision (pipeline image-text-to-text, torre de vision incluida y activable con `--vision 1`).
- Seguimiento de instrucciones (IFBench).
- Razonamiento cientifico (GPQA-Diamond).
- Decodificacion especulativa acelerada mediante cabeza MTP y borrador DFlash2 opcional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada, aunque los benchmarks de Terminal-Bench y DeepSWE sugieren capacidad para tareas de agente.
- Capacidades multilingues: el borrador DFlash2 rinde peor en prosa no inglesa, lo que sugiere que el modelo maneja varios idiomas, pero no se detallan cuales.

## Casos de uso

- Ejecucion local en GPU de consumo: el checkpoint cabe en una tarjeta de 24 GB (o dos) en las series GeForce RTX 3000, 4000 y 5000, lo que permite desplegar un MoE de 35B en estaciones de trabajo sin infraestructura de datacenter.
- Generacion de codigo en produccion: el modelo obtiene 72,16% en LiveCodeBench y 77,12% en Terminal-Bench 2.1, y el borrador DFlash2 acelera la decodificacion hasta un 28% en codigo, por lo que es adecuado para asistentes de programacion interactivos con baja latencia.
- Razonamiento matematico asistido: con 95,33% en AIME 2026 y una reduccion del 30,6% en tokens generados, encaja en pipelines que resuelven problemas matematicos con restricciones de coste por consulta.
- Analisis de documentos con imagenes: al incluir torre de vision y pipeline image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto.
- Agentes de terminal y automatizacion de tareas de desarrollo: los resultados en Terminal-Bench 2.1 y DeepSWE v1.1 indican capacidad para resolver tareas de shell y de ingenieria de software multi-paso.
- Razonamiento cientifico y QA de dominio: con 87,17% en GPQA-Diamond y 92,20% en C-Eval, es util para preguntas tecnicas de nivel avanzado en contextos de investigacion.
- Servicio de chat con contexto repetido: el borrador DFlash2 rinde especialmente bien en texto con contexto repetido, lo que favorece escenarios de conversacion con prompts largos recurrentes.

## Benchmarks y rendimiento

Resultados del fine-tune Swift (no del checkpoint cuantizado) frente al modelo base Qwen4-35B-A3B, segun la model card:

| Benchmark | Base | Swift | Reduccion de tokens |
|---|---|---|---|
| Terminal-Bench 2.1 | 70,11% | 77,12% | 48,2% |
| DeepSWE v1.1 | 52,21% | 53,39% | 25,5% |
| GPQA-Diamond | 87,07% | 87,17% | 26,0% |
| MMLU-Pro | 84,91% | 84,48% | 32,9% |
| C-Eval | 91,77% | 92,20% | 27,9% |
| IFBench | 43,80% | 44,60% | 38,5% |
| AIME 2026 | 94,00% | 95,33% | 30,6% |
| LiveCodeBench | 65,03% | 72,16% | 40,5% |

Fidelidad de la cuantizacion A-KF (medida sobre el modelo base, no sobre Swift): KL de siguiente token frente a BF16 de aproximadamente 0,072 y tasa de acuerdo top-1 del 90%.

## Requisitos de hardware

- VRAM estimada: una GPU de 24 GB o dos, segun la model card.
- GPU recomendadas: GeForce RTX 3000, 4000 y 5000 series; no se mencionan A100 ni H100.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (o dos).
- Sistemas operativos: Linux y Windows.
- Motor de despliegue: exclusivamente QEngine 1.7.3 o superior; no carga en llama.cpp, vLLM ni otros motores.
- Lanzamiento: `server/run.sh 8080 --model models/swift-qwen4-qe-kf`.
- Latencia y throughput: no disponibles como cifras absolutas; el borrador DFlash2 aporta hasta un +28% en codigo, matematicas y texto con contexto repetido, y puede desactivarse con `FLASH_DFLASH=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / 3B activos | no disponible | Apache 2.0 | QEngine propietario | Fine-tune token-eficiente cuantizado A-KF |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 | Modelo fuente sin cuantizar; mayor huella de memoria |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / 3B activos | no disponible | Apache 2.0 | QEngine propietario | Checkpoint oficial base cuantizado A-KF; plantilla de cuantizacion |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 | Modelo base original sin fine-tune Swift |

## Limitaciones y advertencias

- El checkpoint solo funciona en QEngine 1.7.3 o superior; no es portable a llama.cpp, vLLM ni otros motores.
- La fidelidad de la cuantizacion de esta version Swift no se ha medido por separado; solo se conoce la del modelo base (KL ~0,072, top-1 ~90%).
- MMLU-Pro empeora ligeramente respecto al base (84,48% frente a 84,91%).
- El borrador DFlash2 es menos eficaz en prosa no inglesa, donde el motor vuelve a la cabeza MTP.
- La torre de vision solo se usa si se activa con `--vision 1`.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el formato propietario de pesos limita la portabilidad y la inspeccion independiente.
- El checkpoint tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LuckyStep/Swift-Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Modelo fuente: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint oficial A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor QEngine: https://github.com/bpx03/QEngine
- Documentacion de Windows de QEngine: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- README en chino: README_zh.md (en el repositorio de Hugging Face)
