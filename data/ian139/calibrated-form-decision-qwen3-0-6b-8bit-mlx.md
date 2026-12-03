# ian139/calibrated-form-decision-qwen3-0.6b-8bit-mlx

## Resumen

`calibrated-form-decision-qwen3-0.6b-8bit-mlx` es un modelo de lenguaje especializado en la toma de decisiones estructuradas para formularios automatizados, desarrollado por el usuario ian139 a partir del modelo base Qwen/Qwen3-0.6B. Se distribuye cuantizado a 8 bits en formato MLX, pensado para ejecutarse en Apple Silicon, con un peso de repositorio de 0,6 GB y 596.049.920 parámetros. Resuelve dos problemas concretos del rellenado automático de formularios: la rotura de esquemas JSON ante opciones ambiguas y la generación de respuestas sobreconfiadas cuando el modelo debería abstenerse.

El modelo ha sido afinado mediante SFT (supervised fine-tuning) sobre el Qwen3-0.6B original, con un enfoque explícito en calibración de la confianza y en la producción de salida estructurada válida. Según la model card, alcanza un 97,8 % de precisión sobre respuestas emitidas en una evaluación estratificada de 160 filas, un 100 % (20/20) en trampas de abstención y un 0,00 % de JSON inválido en 885 filas de test reservadas, con una latencia p50 de 69,2 ms en Apple Silicon.

Su relevancia actual reside en la relación entre tamaño y rendimiento: con 615 MB compite con un modelo de 27B (45 veces mayor) en precisión sobre respuestas emitidas y lo supera ampliamente en abstención segura, lo que lo convierte en una opción viable para despliegue local en portátiles Apple sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado a 8 bits para MLX |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se distribuye cuantizado a 8 bits en el formato nativo de MLX para Apple Silicon. El ajuste se realizó mediante SFT (supervised fine-tuning) sobre un conjunto orientado a decisiones de formulario, calibración de abstención y emisión de JSON conforme a esquema. La model card menciona también una etapa 2 con GRPO (optimización de política con recompensa grupal), cuyos resultados se reportan como ligeramente inferiores a la etapa 1 de SFT (96,50 % frente a 97,06 % de exactitud), por lo que la versión publicada corresponde a la etapa 1.

La innovación técnica destacable no está en la arquitectura, sino en el objetivo de entrenamiento: el modelo aprende a distinguir cuándo tiene evidencia suficiente para responder y cuándo debe abstenerse, además de mantener una tasa nula de JSON inválido bajo decodificación con `json_schema` estricto. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre el proceso de RLHF/DPO más allá de la mención a GRPO.

## Capacidades

- Generación de texto conversacional y de decisión estructurada orientada a formularios.
- Salida JSON conforme a esquema, con 0,00 % de JSON inválido reportado en 885 filas de test.
- Abstención calibrada: el modelo declina responder cuando la evidencia es insuficiente o ambigua (20/20 en trampas de abstención).
- Calibración de confianza medida con Brier score de 0,0292.
- Decodificación con `json_schema` estricto (latencia p50 de 104,5 ms frente a 69,2 ms sin restricción).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Rellenado automático de formularios administrativos: el modelo recibe las opciones disponibles y los datos del usuario, y emite una decisión en JSON conforme al esquema, con abstención cuando falta información. Su tasa de JSON inválido nula lo hace apto para pipelines que no toleran reintentos.
- Triaje de solicitudes con evidencia insuficiente: en flujos donde una decisión errónea es costosa, el modelo puede derivar el caso a revisión humana en lugar de arriesgar una respuesta, gracias a su rendimiento en trampas de abstención.
- Extracción de decisiones en asistentes de escritorio para macOS: al ejecutarse en MLX sobre Apple Silicon con 69,2 ms p50, encaja en aplicaciones locales que requieren respuesta inmediata sin conexión.
- Validación de formularios en tiempo real dentro de aplicaciones web o de escritorio: el modelo puede comprobar si los datos introducidos permiten una decisión válida y señalar campos ambiguos antes del envío.
- Clasificación estructurada de tickets o incidencias: con salida JSON estricta, puede asignar categoría y prioridad a partir de texto libre, integrándose en sistemas de gestión sin postprocesado frágil.
- Servicio local de decisión en entornos con requisitos de privacidad: al ejecutarse mediante `mlx_lm.server` en el propio dispositivo, los datos del formulario no salen del equipo, lo que resulta adecuado para datos personales o sanitarios.
- Componente de decisión en pipelines de agentes: puede actuar como submodelo barato que decide si continuar, pedir más datos o abstenerse antes de invocar un modelo mayor, reduciendo coste y latencia.

## Benchmarks y rendimiento

Comparativa estratificada de 160 filas publicada en la model card:

| Modelo | Tamano | Precision en respuestas emitidas | Trampas de abstencion (20) | Invalidos / rechazados |
|---|---:|---:|---:|---:|
| Qwen3-0.6B SFT (este modelo) | 615 MB | 97,8 % (133/136) | 20/20 | 1/160 |
| Baseline 27B (45× mayor) | ~18 GB | 97,2 % (137/141) | 17/20 | no disponible |
| Decider Flash @ 0.8 | 5,8 GB | 88,7 % (126/142) | 9/20 | no disponible |
| Baseline MoE 26B | ~15 GB | 72,5 % exacto (116/160) | no disponible | 44/160 |

Test reservado de 885 filas y servicio local:

| Evaluacion | Exactitud | Precision en respuestas emitidas | JSON invalido | Brier | Latencia (Apple Silicon) |
|---|---:|---:|---:|---:|---:|
| Stage 1 SFT (este modelo) | 97,06 % (859/885) | 96,97 % (768/792) | 0,00 % | 0,0292 | 69,2 ms p50 / 105,8 ms p95 |
| Stage 2 GRPO | 96,50 % (854/885) | 96,34 % (763/792) | 0,00 % | 0,0363 | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: aproximadamente 0,6 GB para los pesos en 8 bits MLX; el repo ocupa 0,6 GB.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA ni CUDA.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Despliegue: `mlx-lm` mediante `mlx_lm.server` (puerto configurable, por ejemplo 8155). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia reportada: 69,2 ms p50 y 105,8 ms p95 sin restricción de esquema; 104,5 ms con decodificación `json_schema` estricta.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en respuestas emitidas | Abstencion | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Este modelo (Qwen3-0.6B SFT 8-bit MLX) | 0,6B | no disponible | 97,8 % | 20/20 | Apache 2.0 | Hugging Face, MLX |
| Baseline 27B (referencia de la model card) | 27B | no disponible | 97,2 % | 17/20 | no disponible | no disponible |
| Decider Flash @ 0.8 | no disponible (5,8 GB) | no disponible | 88,7 % | 9/20 | no disponible | no disponible |
| Baseline MoE 26B | 26B (MoE) | no disponible | 72,5 % exacto | no disponible | no disponible | no disponible |

La comparación se limita a los datos publicados por el autor; no se dispone de información independiente sobre los modelos de referencia ni sobre alternativas de la misma categoría (modelos pequeños de decisión estructurada) para contrastar.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está afinado para decisiones de formulario y salida JSON; su rendimiento en tareas generales de lenguaje no está documentado y probablemente sea limitado por su tamaño (0,6B).
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3-0.6B hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: mitigado en el dominio de entrenamiento mediante abstención calibrada, pero no evaluado fuera de él.
- Idiomas: no se especifican los idiomas soportados; no se recomienda asumir cobertura multilingüe sin validación previa.
- Contexto: la longitud de contexto no está documentada; conviene verificarla antes de usarlo con formularios extensos.
- Dependencia de plataforma: el formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA.
- Validación limitada: las métricas proceden de evaluaciones del propio autor sobre conjuntos de 160 y 885 filas; no se han publicado evaluaciones independientes.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B.
- Etapa GRPO descartada: la model card reporta peor exactitud y peor calibración en la etapa 2, por lo que la versión publicada es la de SFT.

## Enlaces

- Hugging Face: https://huggingface.co/ian139/calibrated-form-decision-qwen3-0.6b-8bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Resultado de búsqueda web sin relación con el modelo (esquema Buy with Confidence del BCP): https://www.bcpcouncil.gov.uk/business/business-policies-and-trading-standards-information/trading-standards-advice/buy-with-confidence-scheme
