# flintglass/PrismCEL-9B

## Resumen

PrismCEL-9B es un adaptador LoRA de tipo PEFT publicado por flintglass sobre el modelo base Qwen/Qwen3.5-9B. Está especializado en la síntesis de políticas en Google Common Expression Language (CEL) para casos de seguridad, admission control, IAM, Envoy y policy-as-code. El adaptador se entrenó mediante LoRA SFT sobre el corpus flintglass/PrismCEL-Hard-Corpus, con verificación en vivo de cada expresión generada usando celpy sobre 12 payloads JSON adversarios por tarea.

El modelo resuelve un problema muy concreto: generar expresiones CEL válidas y correctas semánticamente en entornos donde un error en una política de admisión o autorización tiene consecuencias de seguridad. La propuesta es relevante porque demuestra que un adaptador LoRA de bajo coste (repo de 0,5 GB) sobre un modelo de 9B puede superar en una tarea vertical a modelos frontera de 27B a 120B evaluados zero-shot, con una mejora de +30,80 puntos en All-12 Pass@1 respecto al modelo base.

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-9B (transformer denso), y el adaptador se distribuye en formato safetensors compatible con la librería PEFT. También existe una versión cuantizada en GGUF para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (el adaptador ocupa 0,5 GB; los parametros del modelo base Qwen3.5-9B no se detallan en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismCEL-9B-GGUF; el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT sobre el modelo base Qwen/Qwen3.5-9B. No se introducen cambios arquitectónicos propios: la capacidad específica de generación de CEL proviene del ajuste fino del adaptador sobre el corpus PrismCEL-Hard-Corpus. El corpus consta de 3.200 ejemplos de entrenamiento, 300 de validación y 500 de test no visto (hard_test), lo que suma 48.000 ejecuciones CEL en vivo durante la construcción del dataset.

La innovación técnica principal es el pipeline de verificación: cada tarea se valida con el oráculo celpy sobre 12 payloads JSON adversarios (6 visibles y 6 ocultos), de modo que el modelo aprende a producir expresiones que no solo compilan, sino que evalúan correctamente frente a entradas adversariales. El checkpoint se seleccionó estrictamente por rendimiento en validación (mejor época 1, All-12 Pass@1 del 78,33 % en validación). El autor declara que tanto el split de entrenamiento como el hard_test se sintetizaron con el mismo pipeline oráculo dual-model Apache-2.0 sobre dominios de seguridad y política estrictamente disjuntos.

## Capacidades

- Generación de expresiones Google CEL para políticas de seguridad, admission control, IAM, Envoy y policy-as-code.
- Verificación implícita de validez sintáctica y semántica: el entrenamiento con oráculo celpy favorece expresiones que evalúan correctamente frente a payloads JSON adversarios.
- Generación de texto conversacional en inglés (pipeline text-generation, tag conversational).
- Razonamiento multi-paso orientado a tareas de política: el modelo produce la expresión CEL completa a partir de una descripción de política.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Admission control en Kubernetes: el modelo genera expresiones CEL para ValidatingAdmissionPolicy a partir de requisitos como "rechazar pods sin etiqueta de equipo". Su entrenamiento con payloads adversarios reduce el riesgo de políticas que pasan la compilación pero fallan ante entradas maliciosas.
- Autorización IAM basada en atributos: síntesis de condiciones CEL para políticas de acceso (por ejemplo, restringir por rol, namespace o etiquetas de recurso) en sistemas que evalúan CEL en tiempo de petición.
- Filtrado y enrutado en Envoy: generación de expresiones CEL para reglas de acceso y transformación en proxies Envoy, donde la expresión debe evaluar correctamente sobre metadatos de request.
- Policy-as-code en pipelines de CI/CD: el modelo puede convertir descripciones en lenguaje natural de controles de seguridad en expresiones CEL versionables, integrables en revisiones de código y validación automática.
- Asistentes de desarrollo para equipos de plataforma: integración en un chat interno que traduzca solicitudes de políticas a CEL, con la ventaja de que el adaptador está ajustado específicamente a este dominio y no requiere prompts largos de few-shot.
- Auditoría y revisión de políticas existentes: el modelo puede reescribir o corregir expresiones CEL mal formadas o semánticamente incorrectas, aprovechando su entrenamiento con oráculo de ejecución.
- Generación de tests de política: a partir de una expresión CEL, producir payloads JSON de prueba que cubran casos visibles y adversariales, reutilizando el patrón de 12 payloads del corpus de entrenamiento.

## Benchmarks y rendimiento

Resultados en hard_test (n = 500 tareas, 6.000 evaluaciones CEL en vivo, decodificación greedy con temperatura 0,0):

| Modelo | All-12 Pass@1 | CEL válido | Visible 6/6 | Oculto 6/6 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismCEL-9B (entrenado) | 86,80 % | 97,60 % | 94,00 % | 87,00 % | 128,3 |
| Qwen/Qwen3.5-9B (base) | 56,00 % | 95,40 % | 61,20 % | 59,40 % | 163,1 |
| Qwen3.8-27B | 90,00 % | 97,60 % | 93,60 % | 90,00 % | 161,3 |
| Gemma-4-31B-IT | 88,80 % | 95,80 % | 91,60 % | 89,00 % | 198,3 |
| DeepSeek-V3.2 | 88,80 % | 99,20 % | 92,60 % | 88,80 % | 173,0 |
| GPT-OSS-120B | 75,60 % | 82,80 % | 79,40 % | 75,60 % | 373,4 |
| Qwen3.6-35B-A3B | 71,80 % | 95,00 % | 78,00 % | 72,40 % | 161,0 |

El adaptador mejora al modelo base en +30,80 puntos de All-12 Pass@1 y reduce los tokens medios generados un 21,3 %. Los modelos frontera de la comparativa se evaluaron zero-shot sin ajuste sobre este corpus. El autor advierte que entrenamiento y hard_test provienen del mismo pipeline de síntesis, aunque sobre dominios de seguridad disjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo denso de 9B en FP16 requiere del orden de 18-20 GB de VRAM; en cuantización de 4 bits, del orden de 6-8 GB. Estas cifras son estimaciones generales para modelos de 9B, no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del modelo base, cabría esperar ejecución cómoda en A100, H100, L40S y GPUs consumer de gama alta como RTX 4090; el autor no publica requisitos concretos.
- Compatibilidad con GPU consumer: previsiblemente sí en cuantización GGUF de 4 bits (repositorio flintglass/PrismCEL-9B-GGUF), aunque el autor no detalla cifras de VRAM.
- Opciones de despliegue: llama.cpp y Ollama mediante la versión GGUF; PEFT/safetensors para inferencia con la librería PEFT sobre el modelo base. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El único dato relacionado es la longitud media de salida (128,3 tokens frente a 163,1 del base), que sugiere una generación más corta y, por tanto, menor coste por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismCEL-9B | Adaptador LoRA sobre Qwen3.5-9B | No disponible | 86,80 % | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B (aprox.) | No disponible | 56,00 % | No disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B (aprox.) | No disponible | 90,00 % | No disponible en la informacion | OpenRouter (evaluado zero-shot) |
| Gemma-4-31B-IT | 31B (aprox.) | No disponible | 88,80 % | No disponible en la informacion | OpenRouter (evaluado zero-shot) |
| DeepSeek-V3.2 | No disponible | No disponible | 88,80 % | No disponible en la informacion | OpenRouter (evaluado zero-shot) |
| GPT-OSS-120B | 120B (aprox.) | No disponible | 75,60 % | No disponible en la informacion | OpenRouter (evaluado zero-shot) |

La comparativa debe interpretarse con cautela: los modelos frontera se evaluaron zero-shot sin ajuste en el corpus, mientras que PrismCEL-9B está específicamente entrenado para la tarea. En términos absolutos, Qwen3.8-27B obtiene un Pass@1 ligeramente superior (90,00 % frente a 86,80 %), pero con un modelo de aproximadamente tres veces más parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: el modelo puede generar expresiones CEL sintácticamente válidas pero semánticamente incorrectas; el 97,60 % de CEL válido frente al 86,80 % de All-12 Pass@1 indica que aproximadamente un 11 % de las expresiones válidas no superan todas las pruebas adversarias.
- Limitación de idioma: solo inglés; las solicitudes en castellano u otros idiomas no están cubiertas por el entrenamiento.
- Limitación de dominio: el adaptador está especializado exclusivamente en CEL y contextos de seguridad, IAM, Kubernetes, Envoy y policy-as-code; su rendimiento fuera de este dominio no está evaluado.
- Caveat de distribución sintética: entrenamiento y hard_test se generaron con el mismo pipeline de síntesis sobre dominios disjuntos; el rendimiento en políticas CEL del mundo real puede diferir del reportado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-9B, que no se detalla en la información proporcionada.
- Repositorio recién creado: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente por terceros.
- Longitud de contexto no documentada: no se especifica la ventana de contexto efectiva del adaptador ni del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCEL-9B
- Versión GGUF: https://huggingface.co/flintglass/PrismCEL-9B-GGUF
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
