# dgaglioni/Hy4-Flash-FullW8A16-EngramINT8

## Resumen

Hy4-Flash-FullW8A16-EngramINT8 es una cuantización comunitaria de Tencent Hy4-flash, un modelo multimodal de tipo mezcla de expertos (MoE) con 220.252.651.774 parámetros totales y aproximadamente 11.3B activos en texto más 0.43B en visión, según la model card. El checkpoint lo publica el usuario dgaglioni y aplica cuantización W8A16 al tronco completo y INT8 a las tablas Engram, reduciendo el peso en disco de 294,32 GB (BF16 con Engram) a 226,60 GB. Está pensado para ejecutarse en configuraciones de consumo de 2 a 6 GPU de 24 GB (48-144 GB de VRAM) mediante el motor QEngine.

La relevancia de esta variante es práctica: permite servir un modelo de 220B con contexto nativo de 1M tokens en hardware de gama alta de consumo, a costa de una ligera pérdida de calidad en modo sin razonamiento (thinking OFF) y de depender de un motor no estándar. Incluye además un draftor especulativo DFly2 de 5 capas integrado y un prior de enrutamiento equilibrado por dominio (`expert_prior.bin`).

La model card advierte que vLLM, SGLang y Transformers no cargan este formato de forma nativa: las tablas Engram se almacenan como int8 por fila con escala BF16 y el tronco y el draftor usan `compressed-tensors` en formato pack-quantized W8A16. Solo el port de QEngine en la rama `hy4-flash` detecta y sirve el checkpoint sin flags adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención DSA (12 capas) y SWA (30 capas), tablas Engram multi-cabeza y draftor especulativo DFly2 de 5 capas |
| Parametros totales | 220.252.651.774 |
| Parametros activos | 11.3B en texto + 0.43B en visión (según model card) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | W8A16 (group-128 simétrico) para tronco y draftor; INT8 por fila simétrico para tablas Engram; tensores sensibles en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors con `compressed-tensors` pack-quantized (I32 + BF16 scale + I64 shape) y tensores I8 + BF16 scale para Engram |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 41 capas de expertos enrutados, cada una con 512 expertos, y proyecciones `gate`, `up` y `down`. Combina 12 capas de atención DSA con 30 capas de atención SWA, e incorpora tablas Engram multi-cabeza en las capas 1, 11, 21 y 31 (63.5B parámetros en total) que actúan como embeddings de gran capacidad. Incluye un draftor especulativo DFly2 de 5 capas y 0,85B parámetros con corrección de estado oculto, que permite decodificación especulativa integrada.

Esta variante concreta no reentrena el modelo: es una cuantización del checkpoint `tencent/Hy4-flash`. El autor cuantiza 434 matrices lineales no enrutadas del tronco (proyecciones de atención, MLP denso de la capa 0, expertos compartidos, proyecciones latentes del MoE, proyecciones lineales de Engram y el draftor DFly2) de 11,53 GB en BF16 a 5,86 GB en W8A16, con un error relativo L2 medio de reconstrucción del 0,661%. Las tablas Engram pasan de 126,72 GB en BF16 a 64,68 GB en INT8. Los detalles de datos de entrenamiento, número de tokens, composición del dataset y alineamiento (RLHF/DPO) del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (thinking) activable y desactivable.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con 0,43B parámetros de visión y codificador SigLIP2-So400m según la model card.
- Generación de código: la model card reporta benchmarks específicos de código y depuración.
- Razonamiento matemático: incluido en el paquete de evaluación (`reasonmath-15`).
- Tool calling y function calling: evaluado con `toolcall-15`.
- Salida estructurada: evaluada con `structoutput-15`.
- Extracción de datos: evaluada con `dataextract-15`.
- Comportamiento agéntico y uso de CLI: evaluado con `hermesagent-20` y `cli-40`.
- Decodificación especulativa integrada mediante el draftor DFly2 de 5 capas.
- Contexto largo nativo de hasta 1M tokens.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia agéntica en local: el modelo puede ejecutar tareas multi-paso con tool calling y salida estructurada en una máquina con 4 GPU de 24 GB, gracias a los 273 de 512 expertos residentes por capa y al prior de enrutamiento que reduce la RAM de expertos en host a 112,94 GiB.
- Procesamiento de documentos largos: con 1M tokens de contexto nativo se pueden ingerir informes completos, expedientes o bases de código extensas sin trocear, algo viable en 96-144 GB de VRAM con cuantización W8A16.
- Análisis de imágenes con texto asociado: el pipeline image-text-to-text permite describir capturas, extraer datos de gráficos o responder preguntas sobre diagramas técnicos.
- Generación y revisión de código en pipelines de CI/CD: los benchmarks de código (91,6 tok/s en 4× RTX 3090) y las pruebas de bugfind lo hacen adecuado para revisión automatizada de parches y generación de tests.
- Atención al cliente con contexto largo: conversaciones multi-turno con historial extenso y recuperación de conocimiento embebido en el prompt, con modo thinking desactivado para priorizar latencia.
- Extracción de datos estructurados de facturas, contratos o formularios: la evaluación `dataextract-15` y el soporte de salida estructurada permiten integrarlo en procesos ETL.
- Razonamiento matemático asistido: resolución de problemas con trazas de razonamiento activadas en entornos sin conexión a APIs externas.

## Benchmarks y rendimiento

Datos reportados por el autor con `club-3090` v0.12.0 y `benchlocal-cli` v0.11.0 sobre 4× RTX 3090 (96 GB VRAM, 290 W):

| Metrica | Variante BF16 tronco | Esta variante (FullW8A16) |
|---|---|---|
| Throughput narrativo | 63,1 tok/s | 67,0 tok/s |
| Throughput código | 86,8 tok/s | 91,6 tok/s |
| Decodificación 10K | 31,5 tok/s | 47,8 tok/s |
| Prefill 90K | 759 tok/s | 988 tok/s |
| Calidad thinking ON, p@1 | 129/150 (86%) | 129/150 (86%) |
| Calidad thinking ON, p@3 | 134/150 (89%) | 134/150 (89%) |
| Calidad thinking OFF, p@1 | 124/150 (83%) | 116/150 (77%) |
| Calidad thinking OFF, p@3 | 132/150 (88%) | 125/150 (83%) |
| Tiempo de arranque | ~144 s | ~103-112 s |
| Expertos residentes en VRAM | 239/512 | 273/512 |
| RAM de expertos en host | 140,54 GiB | 112,94 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 48 y 144 GB según la model card, orientado a configuraciones de 2 a 6 GPU de 24 GB. En 4× RTX 3090 se alcanzan 273 de 512 expertos residentes por capa.
- GPU recomendadas: RTX 3090 (validada por el autor), así como A100, H100 o RTX 4090 por capacidad; la model card solo documenta pruebas en 4× RTX 3090.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU de 24 GB (2 a 6 unidades). Una sola GPU de 24 GB no es suficiente.
- Despliegue: exclusivamente mediante QEngine en la rama `hy4-flash` del port de dgaglioni o con la pila de PRs upstream (#65, #66, #67). vLLM, SGLang y Transformers no cargan este checkpoint de forma nativa.
- Almacenamiento: 226,60 GB en disco (148 shards).
- RAM de host: 112,94 GiB para expertos no residentes en el caso de 4× RTX 3090.
- Latencia y throughput: prefill de 988 tok/s a 90K y decodificación de 47,8 tok/s a 10K en 4× RTX 3090 a 290 W. Tiempo de arranque de 103-112 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Hy4-Flash-FullW8A16-EngramINT8 (esta ficha) | 220B totales / 11,3B activos | 1M | W8A16 + INT8 Engram | tencent-hy-license | QEngine (rama hy4-flash) |
| Hy4-Flash-W8A16-EngramINT8 (mismo autor) | 220B totales / 11,3B activos | 1M | Tronco BF16 + INT8 Engram | tencent-hy-license | QEngine (rama hy4-flash) |
| tencent/Hy4-flash (base) | 220B totales / 11,3B activos | 1M | BF16 | tencent-hy-license | Ecosistema estándar |

La variante BF16 del tronco ofrece mejor fidelidad en modo sin razonamiento (83% p@1 frente a 77%) y requiere al menos 96 GB de VRAM, mientras que esta variante gana en velocidad y reduce el peso en disco y la RAM de host. El modelo base sin cuantizar requiere hardware muy superior. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo QEngine en la rama `hy4-flash` carga el checkpoint; vLLM, SGLang y Transformers fallan con los tensores I8 de Engram y las capas W8A16 mixtas.
- Pérdida de calidad en modo thinking OFF: 77% p@1 frente al 83% de la variante con tronco BF16. El autor sugiere `-e HY4_QABS_W8=0` para mejorar la fidelidad sin razonamiento.
- Licencia `tencent-hy-license`: es necesario revisar sus términos para uso comercial, ya que no es una licencia open source estándar.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingüe sin evaluación propia.
- Riesgo de alucinación inherente a modelos de 220B en tareas abiertas; no hay datos de mitigación específicos en la información disponible.
- Dependencia de un motor comunitario con PRs upstream pendientes de fusión, lo que implica riesgo de mantenimiento y estabilidad.
- El prior de enrutamiento (`expert_prior.bin`) está equilibrado por dominio y puede introducir sesgos en la distribución de expertos para dominios no representados.
- El checkpoint se publicó el 2026-12-07 con 0 descargas y 0 likes: no hay validación independiente de la comunidad.
- Requiere 112,94 GiB de RAM de host en el caso de 4× RTX 3090, lo que exige servidores con memoria abundante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgaglioni/Hy4-Flash-FullW8A16-EngramINT8
- Variante con tronco BF16: https://huggingface.co/dgaglioni/Hy4-Flash-W8A16-EngramINT8
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Port de QEngine (rama hy4-flash): https://github.com/dgaglioni/QEngine/tree/hy4-flash
- QEngine upstream: https://github.com/bpx03/QEngine
- PR upstream 65: https://github.com/bpx03/QEngine/pull/65
- PR upstream 66: https://github.com/bpx03/QEngine/pull/66
- PR upstream 67: https://github.com/bpx03/QEngine/pull/67
- Suite de benchmarks club-3090: https://github.com/noonghunna/club-3090
