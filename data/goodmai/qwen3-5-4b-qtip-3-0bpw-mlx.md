# goodmai/Qwen3.5-4B-QTIP-3.0bpw-MLX

## Resumen

Repositorio de cuantizacion MLX del modelo Qwen3.5-4B en formato QTIP (Bitshift Trellis Quantization) a 3,0 bits por peso, publicado por el usuario goodmai. Deriva del checkpoint mlx-community/Qwen3.5-4B-4bit, que actua como modelo base, y reduce el artefacto a 2,39 GB en un unico safetensors con 1.221 tensores. La herramienta de conversion y verificacion es basalt, un runtime propio para Apple Silicon con soporte de kernels Metal nativos.

El objetivo es ofrecer una variante de muy baja huella de memoria para portatiles y equipos Mac con memoria unificada, manteniendo la calidad de la cuantizacion previa de 4 bits. La arquitectura subyacente es Qwen3.5, que combina atencion con capas recurrentes: la verificacion del autor registra 24 capas recurrentes sin estados no finitos ni saturados. El checkpoint no aporta datos propios de arquitectura, parametros totales ni contexto del modelo original, solo su identificador y el tamaño del repo.

Su relevancia practica es limitada pero concreta: es un artefacto experimental publicado el 29 de diciembre de 2026, con 0 descargas y 0 likes, orientado a validar el pipeline de cuantizacion QTIP 3,0 bpw sobre Apple Silicon. Incluye telemetria medida de rendimiento y memoria que permite juzgar el equilibrio entre compresion y velocidad antes de probarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 con 24 capas recurrentes (segun telemetria de basalt); detalle de atencion y anchura no disponible |
| Parametros totales | no disponible (el ID indica 4B; el conteo de parametros no ha sido verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP 3,0 bpw: trellis bitshift, L=16, V=2, HYB Q=9, BlockLDLQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, MLX (un unico shard de 2,39 GB) |

## Arquitectura y entrenamiento

No se proporcionan detalles de entrenamiento. La model card solo documenta el proceso de cuantizacion: requantizacion del checkpoint mlx-community/Qwen3.5-4B-4bit mediante `basalt models convert --to qtip:3.0`, ejecutada con el binario Release de basalt (commit 692556b8124c). El formato QTIP codifica los pesos en un trellis de 3,0 bits por peso con parametros L=16, V=2, HYB Q=9 y BlockLDLQ, y empaqueta los tensores con `QTIPMetal.encodeTiles` en Metal. El resultado es un unico archivo safetensors con 1.221 tensores.

La verificacion Gate C, ejecutada en un Apple M4 Pro con 24 GB, produce una perplejidad de 2,27 (ModelProbe), entropia media de 1,29 nats y respuestas conocidas comprobadas. Las 24 capas recurrentes de Qwen3.5 se comprobaron con 0 estados no finitos y 0 saturados. Los kernels Metal cargados son los de stock de MLX, sin fallbacks a CPU ni fallbacks silenciosos (hits=0, fallbacks=0).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation) y respuesta a preguntas factuales; el smoke test devuelve exactamente "The capital of France is Paris.".
- Capacidad de razonamiento con etiquetas think: en el smoke de primalidad consumio 39 tokens de pensamiento antes de cerrar.
- Generacion de codigo: parcialmente comprobada; el prompt `is_prime` agoto el limite de 160 tokens sin cerrar el bloque de codigo, por lo que no hay completado completo ni validacion AST.
- Modelo Qwen3.5 con capas recurrentes intercaladas; el autor no detalla capabilities adicionales de la familia (tool calling, agentes, vision).
- Multilingue: no disponible; el campo de idiomas del repo no esta cumplimentado.
- Soporte de function calling / agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizaciones extremas en Apple Silicon: comprobar que QTIP 3,0 bpw conserva coherencia (PPL 2,27) frente al checkpoint 4-bit de origen antes de adoptarlo.
- Inferencia local en Mac con menos de 4 GB de GPU disponibles: el pico medido de 3,43 GB ya es inferior a una cuota de memoria unificada moderada, lo que permite dejar el resto del equipo libre.
- Clasificacion y resumen de texto corto en herramientas de desarrollador: con 20,86 tok/s de decodificacion offline y 0,416 s de TTFT p50, es suficiente para operaciones por lotes no interactivas.
- Prototipado de asistentes conversacionales personales en Mac: el checkpoint responde a preguntas factuales simples y mantiene un estilo conversacional del base Qwen3.5, aunque el contexto efectivo no esta documentado y obliga a prompts breves.
- Validacion de la cadena de herramientas basalt: el comando `basalt serve --rest --model ...` permite probar el servidor REST y comparar su telemetria con la del Gate C publicado.
- Investigacion sobre compresion trellis (QTIP / BlockLDLQ): el artefacto sirve como caso reproducible para medir el impacto de HYB Q=9 y L=16 en perplejidad y velocidad.
- Integracion en aplicaciones MLX sin dependencias externas: los kernels Metal son los de stock de MLX, sin fallbacks custom, lo que simplifica el despliegue en recomputar MLX y cargar el safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se aportan metricas de inferencia y calidad del autor:

| Metrica | Valor medido |
|---|---|
| Formato | qtip:3.0 |
| Tamaño del artefacto | 2,39 GB (SHA-256 safetensors: 5593f2d86a3609d6...) |
| Throughput de decodificacion | 20,86 tok/s |
| Throughput de prefill | 76,53 tok/s |
| TTFT (p50) | 0,416 s |
| Ancho de banda de memoria alcanzado | 33,53 GB/s (12,3 % de 273 GB/s pico) |
| Pico de memoria GPU | 3,43 GB |
| Perplejidad (ModelProbe) | 2,27 |
| Entropia media | 1,29 nats |
| Capas recurrentes | 24 (0 no finitas, 0 saturadas) |
| Tasa de truncado por presupuesto | 1,0 en el smoke de `is_prime` (160 tokens, 39 de pensamiento) |

No se ha podido comparar contra cuantizaciones 4-bit de Qwen3.5-4B en el mismo hardware porque la informacion disponible no incluye resultados del modelo base.

## Requisitos de hardware

- Pico de GPU medido: 3,43 GB en Apple M4 Pro con 24 GB de memoria unificada; el artefacto pesa 2,39 GB.
- Equipo de referencia: Apple M4 Pro (24 GB), Apple Silicon exclusivamente por el uso de kernels Metal de MLX.
- No cabe en GPUs NVIDIA o AMD con CUDA/ROCm: el formato MLX y los kernels Metal no son portables sin recompilar.
- Despliegue recomendado: `basalt serve --rest --model goodmai/Qwen3.5-4B-QTIP-3.0bpw-MLX`; no se documentan exportaciones a llama.cpp, vLLM, TGI ni Ollama.
- Rendimiento esperado: 20,86 tok/s de decodificacion y 76,53 tok/s de prefill, con el cuello de botella en computo y no en memoria (solo 12,3 % del ancho de banda pico).
- Time-to-first-token medio de 0,416 s; encaja en usos interactivos lentos pero no en streaming con SLA estricto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.5-4B-QTIP-3.0bpw-MLX | 4B (no verificado) | no disponible | PPL 2,27; 20,86 tok/s en M4 Pro | Apache-2.0 | MLX safetensors, 2,39 GB, 0 descargas |
| mlx-community/Qwen3.5-4B-4bit | 4B (no verificado) | no disponible | no disponible | Apache-2.0 | MLX 4-bit, modelo base; tamano y metricas no disponibles |
| Cuantizaciones GGUF equivalentes de Qwen3.5-4B | 4B (no verificado) | no disponible | no disponible | Apache-2.0 | GGUF para llama.cpp; no aparecen en la informacion proporcionada |

No se dispone de datos comparativos de contexto, rendimiento ni latencia de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio experimental: 0 descargas y 0 likes en el momento de la consulta; no consta validacion mas alla del propio Gate C del autor.
- La cuantizacion a 3,0 bpw degrada la precision numerica; solo se reporta PPL 2,27 sin comparativa frente al modelo base ni evaluaciones por tarea.
- La generacion de codigo no se ha verificado: en el smoke de `is_prime` se agoto el presupuesto de 160 tokens consumiendo 39 en pensamiento, con tasa de truncado de 1,0.
- El conteo de parametros no esta verificado; el tamaño del repo no debe tomarse como estimacion de VRAM ni de parametros reales.
- No hay informacion sobre contexto, idiomas, sesgos ni alucinacion; el modelo es de text-generation conversacional y se desconoce el soporte multilingue.
- Licencia Apache-2.0, compatible con uso comercial, pero sujeta a los terminos del modelo base y a la cadena de proveniencia desde mlx-community/Qwen3.5-4B-4bit.
- Dependencia de basalt: cualquier uso en produccion exige mantener el binario (commit 692556b8124c) y los kernels Metal; otros runtimes de MLX podrian no cargar el formato QTIP.
- Solo funciona en Apple Silicon; el artefacto no es portable a CUDA/ROCm.
- La telemetria proviene de un unico equipo (M4 Pro 24 GB) y de un build Release concreto; no se documentan pruebas en otros chips ni en estado servidor bajo carga concurrente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.5-4B-QTIP-3.0bpw-MLX
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Repositorio basalt: https://github.com/goodmai/basalt
- Paper o blog adicionales: no disponible
