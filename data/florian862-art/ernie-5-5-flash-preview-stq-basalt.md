# florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-STQ-Basalt es un empaquetado experimental de cuantización del modelo base Baidu ERNIE-5.5-Flash-Preview (arquitectura Mixture-of-Experts con 512 expertos enrutados), publicado por el usuario `florian862-art` para el motor de inferencia Basalt. El pack aplica una cuantización propietaria denominada STQ `PAIR1` v8 a una tasa promedio de 2,500 bits por peso (bpw), partiendo directamente de los pesos BF16 oficiales, con el objetivo de reducir el peso total a 100,64 GiB (108,1 GB) para que el modelo completo quepa en memoria RAM de 128 GB en estaciones de trabajo con GPU consumer.

El interés de esta publicación no reside en el modelo subyacente —desarrollado por Baidu y disponible por separado— sino en la técnica de compresión y en el soporte de kernels de decodificación optimizados para AVX2 y CUDA dentro de Basalt. El autor reporta una retención de calidad del 94,7 % en una batería de 76 tareas de programación frente al 93,4 % de la cuantización MXFP4 oficial, y throughput de decodificación de hasta 149,8 tok/s en modo `struct` sobre dos RTX 5070 Ti de 16 GB.

Es una build estrictamente experimental: requiere compilar Basalt desde `main` con el PR #2335 (aún sin fusionar) para poder cargarla, y el propio autor desaconseja su uso en producción. Los idiomas declarados son inglés y chino, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 512 expertos enrutados (512/512) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark de prefill usa `pp16384`) |
| Tipos de cuantizacion | STQ `PAIR1` v8, 2,500 bpw promedio, asignacion mixta de bits por experto, calibracion Hessiana |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato nativo del motor Basalt) |

Datos adicionales del pack: tamano del repositorio 108,1 GB; fichero principal `ERNIE-5.5-Flash-Preview-STQ-2.500bpw-FullLDLQ.basalt` de 100,64 GiB; expertos enrutados comprimidos a 79,24 GiB; modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16`.

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 512 expertos enrutados, desarrollado por Baidu. La información disponible no detalla el número de capas, la dimensión oculta, el número de cabezas de atención ni el total de parámetros; tampoco se documentan los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) ni innovaciones de arquitectura del modelo original.

La contribución técnica de este repositorio es el pipeline de cuantización STQ `PAIR1` v8: codificación trellis estructurada sobre bloques de pesos rotados con transformada de Hadamard, asignación de tasa de bits mixta por experto y compensación de error sensible a activaciones, aplicada en un solo paso desde los pesos BF16 sin recuantización intermedia. El autor afirma una reducción de 54,6 GiB frente a MXFP4. El pack se acompaña de kernels de decodificación optimizados manualmente para CUDA y AVX2, con enrutamiento por niveles de VRAM y soporte multi-GPU en modo `peer`, integrados en el PR #2335 de Basalt (16/16 checks de CI en verde, sin fusionar en el momento de la publicación).

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y conversación multi-turno (los benchmarks reportados cubren modos `conv`, `struct` y `prose`).
- Generación de código: la evaluación A/B del pack se basa en una batería de 76 tareas de programación ejecutable.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.
- Ejecución 100 % residente en RAM de 128 GB (0 % de spill a SSD, ~23 s de carga, 31–34 GiB de margen libre).

## Casos de uso

- Evaluación de técnicas de cuantización extrema: el pack sirve como banco de pruebas para medir la pérdida de calidad de STQ `PAIR1` a 2,500 bpw frente a MXFP4 en tareas de código, con métricas de KLD de chat (0,045) y código (0,049).
- Desarrollo de kernels de inferencia para MoE en hardware consumer: los kernels AVX2 y CUDA del PR #2335 permiten experimentar con decodificación de pesos al vuelo sobre dos RTX 5070 Ti de 16 GB.
- Inferencia local de un MoE de gran tamaño en estaciones de trabajo: con 100,64 GiB de pesos y 128 GB de RAM, el modelo completo se mantiene en memoria sin paginación a disco, lo que evita la penalización de latencia típica de los modelos de este tamaño.
- Servicio de generación de código en entornos aislados: la batería de 76 tareas de programación ejecutable indica que el modelo mantiene capacidad de síntesis de código tras la cuantización, apto para prototipos internos sin conexión.
- Procesamiento de prompts largos: el prefill medido con `pp16384` (1.342 tok/s en modo `split` y 1.425 tok/s en `peer`) permite trabajar con contextos de al menos 16.000 tokens en tareas de análisis de documentos.
- Investigación sobre compresión cercana al límite de Shannon: el uso de codificación trellis sobre bloques rotados con Hadamard y asignación mixta de bits por experto es un caso de estudio reproducible para quienes investigan cuantización de MoE.
- Chat bilingüe inglés-chino en local: el modelo declara soporte para ambos idiomas y el modo `conv` rinde 61,0 tok/s en `split`, suficiente para uso interactivo.

## Benchmarks y rendimiento

Datos reportados por el autor (2× RTX 5070 Ti 16 GB, Linux, Basalt PR #2335, DSpark activado):

| Metrica | Valor |
|---|---|
| Bateria A/B de codigo (76 tareas) | 72/76 (94,7 %), 0 bucles |
| Referencia MXFP4 oficial | 71/76 (93,4 %) |
| Chat KLD | 0,045 |
| Code KLD | 0,049 |
| Prefill `pp16384` (modo `split`) | 1.342 tok/s |
| Prefill `pp16384` (modo `peer`) | 1.425 tok/s |
| Decode `struct` | 149,8 tok/s |
| Decode `conv` / `prose` | 61,0 / 70,8 tok/s |
| Carga del modelo | ~23 s |
| Spill a SSD | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: 128 GB recomendados para mantener el pack completo residente (100,64 GiB de pesos, 79,24 GiB en expertos enrutados, 31–34 GiB de margen libre).
- VRAM: el autor reporta 4.916 slots de VRAM ocupados en una configuración de 2× RTX 5070 Ti de 16 GB en modo `split`; no se especifica la VRAM mínima para otros modos.
- GPU recomendadas: el benchmark se realizó sobre dos RTX 5070 Ti de 16 GB; no hay datos para A100, H100 u otras GPU de datacenter.
- Cabe en GPU consumer: sí, en configuraciones multi-GPU de 16 GB con el reparto de slots descrito, siempre que la RAM del sistema sea de 128 GB.
- Opciones de despliegue: exclusivamente el motor Basalt compilado desde `main` con el PR #2335. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el modo `peer` (multi-GPU) mejora el prefill frente a `split`, mientras que el decode se midió en `split`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-STQ-Basalt (este pack) | MoE 512 expertos, total no disponible | no disponible | 72/76 en suite de codigo; 149,8 tok/s decode `struct` (2× 5070 Ti) | Apache 2.0 | Experimental, requiere PR #2335 |
| ERNIE-5.5-Flash-Preview-BF16 | MoE 512 expertos, total no disponible | no disponible | Referencia sin cuantizar | Apache 2.0 | Oficial en Hugging Face |
| ERNIE-5.5-Flash-Preview-Basalt (pack upstream-ready) | MoE 512 expertos | no disponible | No disponible | Apache 2.0 | Disponible, soporte upstream |
| ERNIE-5.5-Flash-Preview MXFP4 oficial | MoE 512 expertos | no disponible | 71/76 en suite de codigo | Apache 2.0 | Oficial en Hugging Face |

## Limitaciones y advertencias

- Build experimental sin soporte upstream: el motor Basalt de `jesdga95` no incluye aún los kernels `ernie55` STQ `PAIR1` v8; es obligatorio compilar desde `main` con el PR #2335.
- El autor indica explícitamente que no debe usarse en producción y que un pack `v2` con evaluación completa está previsto como reemplazo.
- La evaluación de calidad se limita a 76 tareas de código y a métricas KLD; no hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K) ni evaluación de razonamiento general.
- Cobertura lingüística restringida a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos: no hay información específica del modelo base ni del efecto de la cuantización a 2,500 bpw sobre estos aspectos.
- La cuantización a 2,500 bpw es agresiva; aunque el autor reporta retención del 94,7 % en su suite, no hay validación independiente.
- Requiere 128 GB de RAM para el funcionamiento previsto; en sistemas con menos memoria el rendimiento se degradaría por paginación.
- Dependencia de un formato propietario (`.basalt`) y de un PR no fusionado: riesgo de incompatibilidad si el PR cambia o se rechaza.
- Licencia Apache 2.0 en el pack; las condiciones del modelo base Baidu deben verificarse por separado antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt
- Modelo base BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Pack Basalt upstream-ready: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- PR #2335 (kernels `ernie55` STQ, sin fusionar): https://github.com/jesdga95/basalt/pull/2335
- PR #1793 (integracion STQ `PAIR1`): https://github.com/jesdga95/basalt/pull/1793
- PR #1887 (integracion STQ `PAIR1`): https://github.com/jesdga95/basalt/pull/1887
- PR #2215 (multi-GPU `--gpu-mode peer`): https://github.com/jesdga95/basalt/pull/2215
- PR #2422 (kernels AVX2 wide-decode y enrutamiento VRAM): https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Issues de Basalt: https://github.com/jesdga95/basalt/issues
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
