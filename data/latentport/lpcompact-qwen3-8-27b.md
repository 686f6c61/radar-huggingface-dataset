# latentport/LPCompact-Qwen3.8-27B

## Resumen

LPCompact-Qwen3.8-27B es un selector de compactación de memoria de atención aprendido, desarrollado por Simon P. Villani (latentport), que se acopla al modelo base Qwen/Qwen3.8-27B. No es un modelo de lenguaje autónomo: es un artefacto de 393.473 parámetros FP32 que puntúa los valores de atención en las capas 3, 15 y 31 para decidir qué claves y valores retener, preservando el estado recurrente, el historial de convolución y el reloj de continuación lógica. Se expone a través de la llamada `state.compact()` de la librería LatentPort.

El problema que resuelve es el coste de almacenamiento de la caché KV en contextos largos. Según la model card, a 128K de contexto una selección de ratio 8 reduce el almacenamiento de tensores de atención en BF16 de 8 GiB a 1 GiB, sin resumir texto ni reproducir tokens históricos. La compactación se activa de forma normal a partir de 65.536 posiciones físicas, con un ratio por defecto de 8 y la opción de usar `ratio=4` para retener más memoria.

Es relevante porque aborda una de las limitaciones prácticas más acuciantes del despliegue de modelos de contexto largo: el crecimiento lineal de la memoria de atención. Sin embargo, conviene subrayar que la cualificación publicada es estructural (continuación de generación, guardado/carga, bifurcaciones y compactación repetida), no una evaluación amplia de calidad de respuesta. La licencia es Apache-2.0 para el selector y el código de LatentPort, mientras que los pesos del modelo base Qwen conservan su licencia upstream.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de atención (MLP: 3.072 entradas, capa oculta de 128 unidades con GELU, una salida de score); se acopla a Qwen/Qwen3.8-27B |
| Parametros totales | 393.473 (selector, FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Compatible con 64K y 128K según validación; activación normal a partir de 65.536 posiciones físicas |
| Tipos de cuantizacion | BF16, NF4 y GGUF soportados (Q4_K_M y Q8_0 validados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); pesos base Qwen bajo licencia upstream |
| Formato de pesos | safetensors (`model.safetensors`); también soporta GGUF del checkpoint base compatible |

## Arquitectura y entrenamiento

El artefacto es un selector aprendido de memoria de atención, no un transformer de lenguaje. Su arquitectura es una red MLP compacta: 3.072 características de entrada, una capa oculta de 128 unidades con activación GELU y una única salida de puntuación. Puntúa los valores de atención en las capas 3, 15 y 31 del modelo base Qwen3.8-27B para decidir qué claves y valores conservar. La política de retención preserva las primeras y últimas 512 posiciones, con un suelo de 1.024 posiciones, y mantiene el estado recurrente, el historial de convolución y el reloj de continuación lógica.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El tag `v0.1` identifica el checkpoint original. El resultado de la compactación soporta operaciones de append (añadir), guardado/carga y bifurcación (fork) a nivel de sesión. La integración requiere LatentPort 0.4.2 o superior, Python 3.11+, PyTorch con CUDA y las dependencias del backend elegido; para GGUF es necesario proporcionar `model_path` y una librería nativa compatible.

## Capacidades

- Compactación de memoria de atención en contextos largos mediante `state.compact()`, reduciendo el almacenamiento de tensores KV sin resumir texto ni reproducir tokens.
- Puntuación selectiva de valores de atención en capas concretas (3, 15 y 31) del modelo base.
- Preservación del estado recurrente, el historial de convolución y el reloj de continuación lógica tras la compactación.
- Control de ratio de selección (por defecto 8; `ratio=4` para retener más memoria).
- Soporte de múltiples backends de pesos: BF16, NF4 y GGUF (Q4_K_M y Q8_0 validados).
- Operaciones de sesión: append, guardado/carga y bifurcación (fork) sobre estados compactados.
- Capacidades del modelo base (generación de texto, razonamiento, código, tool calling, multilingüismo): no disponibles en la información proporcionada para Qwen3.8-27B.
- No soporta pasar una fuente compactada a un bridge (limitación declarada).

## Casos de uso

- Despliegue de contexto largo en producción: con historiales que superan las 65.536 posiciones, la compactación reduce la memoria de atención de 8 GiB a 1 GiB en BF16 a 128K con ratio 8, permitiendo servir conversaciones o documentos extensos en GPUs con VRAM limitada.
- Atención al cliente multi-turno: sesiones largas con historial acumulado pueden compactarse periódicamente conservando las primeras y últimas 512 posiciones, manteniendo coherencia sin reenviar todo el contexto.
- Procesamiento de documentos extensos: análisis de contratos, informes o código fuente de gran longitud donde el coste de la caché KV es el cuello de botella, usando `ratio=4` cuando se requiere mayor retención.
- Agentes de múltiples pasos: la preservación del reloj de continuación lógica y del estado recurrente permite continuar razonamientos encadenados tras la compactación, con soporte de bifurcación para explorar ramas alternativas.
- Pipelines con guardado y reanudación: el soporte de save/load permite persistir estados compactados y reanudar sesiones entre procesos o réplicas, útil en arquitecturas sin estado.
- Experimentación con backends cuantizados: validación con Q4_K_M y Q8_0 permite integrar la compactación en despliegues GGUF de bajo coste, siempre que se aporte la librería nativa compatible.
- Evaluación de políticas de retención: el control de ratio y de capacidad a nivel de sesión permite comparar compromisos entre memoria y calidad en paneles de tareas propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de respuesta en la información disponible. La model card indica explícitamente que las comprobaciones estructurales y de continuación "no son un benchmark amplio de calidad de respuesta". Los únicos datos cuantitativos publicados son de cualificación de runtime:

| Prueba | Resultado |
|---|---|
| Cualificación de runtime a 64K | Superada con BF16, Q4_K_M y Q8_0 |
| Cualificación de runtime a 128K | Superada con BF16, Q4_K_M y Q8_0 |
| Reducción de almacenamiento de atención a 128K (BF16, ratio 8) | De 8 GiB a 1 GiB |
| Operaciones verificadas | Generación continuada, save/load, forks y compactación repetida |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.8-27B y del backend; la compactación reduce el almacenamiento de atención (de 8 GiB a 1 GiB a 128K en BF16 con ratio 8), pero no los pesos del modelo base ni toda la memoria de trabajo pico.
- GPU recomendadas: no disponibles de forma específica; la validación se realizó con PyTorch CUDA. Para el modelo base de 27B en BF16 se requiere hardware de数据中心 (A100, H100); en NF4 o GGUF Q4_K_M podría caber en GPUs consumer de gama alta con VRAM suficiente, aunque este dato no se confirma en la información.
- ¿Cabe en GPU consumer? No confirmado. El selector en sí es trivial (393.473 parámetros FP32), pero el modelo base de 27B condiciona el requisito.
- Opciones de despliegue: LatentPort 0.4.2+ (Python 3.11+, PyTorch CUDA); backends BF16, NF4 y GGUF con librería nativa compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (selectores de compactación de caché KV o mecanismos de compresión de atención), ni datos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- La compactación es con pérdida (lossy) y dependiente de la tarea; la calidad puede degradarse según el caso de uso.
- Reduce el almacenamiento KV de atención, no los pesos del modelo base ni toda la memoria de trabajo pico.
- Una fuente compactada no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro; se requiere evaluación separada de operaciones repetidas y cargas de trabajo más amplias.
- Las comprobaciones publicadas son estructurales y de continuación, no un benchmark amplio de calidad de respuesta.
- Requiere LatentPort 0.4.2 o superior y dependencias específicas; para GGUF es imprescindible una librería nativa compatible.
- Licencia Apache-2.0 para el selector y el código, pero los pesos del modelo base Qwen y las dependencias del runtime conservan sus licencias upstream, que deben verificarse para uso comercial.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3.8-27B
- GitHub de LatentPort: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentación de API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Registro de validación de compactación: https://github.com/LatentPort/latentport/blob/main/docs/compaction-validation.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://au.linkedin.com/in/simon-villani
