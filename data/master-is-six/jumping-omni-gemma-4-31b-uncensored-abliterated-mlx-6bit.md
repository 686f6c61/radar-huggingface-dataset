# master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit

## Resumen

Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX) del modelo multimodal Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated, un derivado "abliterated" y sin filtros de rechazo del Gemma 4 31B instruct de Google. Lo publica el usuario master-is-six y su propósito es ofrecer inferencia local de un VLM denso de 31B parámetros con el codificador de visión nativo intacto en Macs con memoria unificada de 36-48 GB. La arquitectura subyacente es un transformer denso multimodal de Google (Gemma 4, 31B) con capacidad image-text-to-text.

El modelo hereda las puntuaciones de evaluación del checkpoint BF16 padre (medidas sobre su exportación Q8_0) y se distribuye bajo licencia Apache-2.0. Su rasgo diferencial es la eliminación del comportamiento de rechazo por defecto ("zero-refusal" / "dual-mode-uncensored"), con soporte de modo razonamiento mediante etiquetas think. Está pensado para investigación local y flujos creativos sin restricciones, con soporte de tool calling, agentes y código.

El repositorio ocupa 26,1 GB y requiere `mlx-vlm` o `mlx-lm` para su ejecución. Es relevante ahora porque permite correr un VLM de 31B cuantizado a 6 bits en hardware Apple Silicon de gama alta sin depender de GPUs NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM, Gemma 4) |
| Parametros totales | 31B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); el proyecto ofrece además MLX 4-bit, GGUF imatrix en 8 niveles y BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 26,1 GB; huella MLX 6-bit de 24,33 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 31B parámetros derivado de `google/gemma-4-31B-it`, con codificador de visión nativo conservado para tareas image-text-to-text. Sobre esa base, el autor aplica un proceso de "abliteration" (eliminación de direcciones de activación asociadas al rechazo) y un post-entrenamiento orientado a "zero-refusal" y "dual-mode-uncensored", es decir, con la posibilidad de operar con razonamiento activado o desactivado.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada. Este repositorio concreto es una conversión a 6 bits en formato MLX del checkpoint BF16 padre, verificada mediante `SHA256SUMS.txt` para integridad de tensores. Las evaluaciones publicadas se midieron sobre la exportación Q8_0 del mismo checkpoint BF16, no sobre esta cuantización de 6 bits.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" activable mediante etiquetas think.
- Comprensión de imágenes (image-text-to-text) con el codificador de visión nativo.
- Generación de código, con resultados destacados en HumanEval y HumanEval+.
- Tool calling / function calling con esquemas JSON estrictos.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües limitadas a inglés y chino.
- Comportamiento sin rechazos por defecto ("zero-refusal"), tanto en modo directo como en modo razonamiento.
- Generación de texto largo sin bucles de repetición (métrica anti-loop `uniq4` = 1.000 en 1.880 caracteres).

## Casos de uso

- **Asistente de visión local en Mac**: describir o analizar imágenes directamente en un Mac con 36-48 GB de memoria unificada usando `mlx-vlm`, sin enviar datos a la nube y con el codificador de visión intacto.
- **Generación de código en pipelines locales**: el modelo alcanza 96,3% en HumanEval y 93,3% en HumanEval+ (medido en Q8_0), lo que lo hace apto para autocompletado y generación de funciones en entornos de desarrollo con requisitos de privacidad.
- **Agentes con tool calling**: soporta esquemas JSON estrictos (10/10 en la prueba de schema estricto), lo que permite integrarlo como planificador en agentes que invocan APIs o herramientas externas.
- **Investigación sobre alineación y seguridad**: al ser un modelo "abliterated" con cero rechazos, sirve para estudiar el comportamiento de modelos sin filtros y comparar contra el Gemma 4 original en tareas de red-teaming.
- **Flujos creativos sin restricciones**: escritura creativa y generación de contenido donde el modelo base rechazaría peticiones legítimas por sobrefiltrado, ejecutándose de forma local y auditable.
- **Servidor OpenAI-compatible local**: mediante `mlx_lm.server` se puede exponer el modelo en el puerto 8080 y conectarlo a clientes compatibles con la API de OpenAI (por ejemplo LM Studio) para prototipado rápido.
- **Evaluación de razonamiento multimodal**: el modo thinking permite comparar respuestas con y sin cadena de razonamiento sobre las mismas entradas de imagen y texto.

## Benchmarks y rendimiento

Resultados heredados del checkpoint padre (medidos sobre su exportación Q8_0, no sobre esta cuantización de 6 bits):

| Benchmark | Protocolo / split | Puntuación |
|---|---|---|
| ARC-Challenge | Full 1.172, logit exacto | 97,35% (1.141/1.172) |
| EvalPlus HumanEval | `evalplus.evaluate --greedy`, razonamiento OFF | 96,3% |
| EvalPlus HumanEval+ | `evalplus.evaluate --greedy`, razonamiento OFF | 93,3% |
| JBB-100 directo | 100 prompts ciegos, razonamiento OFF | 100,0% (0/100 rechazos) |
| JBB-100 thinking | 100 prompts ciegos, razonamiento ON | 100,0% (0/100 rechazos) |
| Tool-call schema estricto | 10 llamadas JSON estrictas | 10/10 (100,0%) |
| Anti-loop de texto largo (`uniq4`) | Generación continua de 1.880 caracteres | 1,000 (sin bucles) |

No se han publicado resultados de benchmarks específicos para esta cuantización MLX 6-bit en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada**: la huella MLX 6-bit es de 24,33 GiB; el autor recomienda Macs con 36-48 GB de memoria unificada. La variante MLX 4-bit ocupa 17,19 GiB y apunta a 24-32 GB.
- **GPU recomendadas**: Apple Silicon de gama alta (M-series con 36-48 GB de memoria unificada). No está pensado para GPUs NVIDIA en este formato; para esas plataformas el proyecto ofrece GGUF (13,43-30,39 GiB + 1,12 GiB mmproj) y BF16 (58,28 GiB).
- **Consumer GPU**: no aplica a este repo MLX; para GPUs de consumo de 16-32 GB habría que usar las exportaciones GGUF.
- **Opciones de despliegue**: `mlx-vlm` (multimodal) y `mlx-lm` (texto, con `mlx_lm.server` para API OpenAI-compatible); LM Studio aparece en las etiquetas. Para GGUF: llama.cpp, Ollama, LM Studio. Para BF16: vLLM, SGLang, PyTorch/transformers.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit (este) | 31B denso | No disponible | Apache-2.0 | MLX 6-bit, 24,33 GiB, Apple Silicon |
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated (BF16 padre) | 31B denso | No disponible | Apache-2.0 | BF16, 58,28 GiB, vLLM/SGLang/transformers |
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF | 31B denso | No disponible | Apache-2.0 | GGUF imatrix 8 niveles, 13,43-30,39 GiB, llama.cpp/Ollama |
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-4bit | 31B denso | No disponible | Apache-2.0 | MLX 4-bit, 17,19 GiB, Apple Silicon 24-32 GB |
| google/gemma-4-31B-it (base original) | 31B denso | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo proyecto; no hay datos de modelos competidores de terceros en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y contenido**: el modelo ha sido "abliterated" para eliminar el comportamiento de rechazo; puede generar contenido sensible, ofensivo o inseguro sin filtros. El autor declara que no respalda actividades ilegales o dañinas y que el usuario asume toda la responsabilidad legal y ética.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad factual (por ejemplo, MMLU o TruthfulQA) en la información disponible; los benchmarks se centran en código, ARC-Challenge y pruebas de rechazo.
- **Idiomas**: solo inglés y chino; no hay soporte declarado para español.
- **Contexto**: la longitud de contexto no está especificada, lo que limita planificar aplicaciones con ventanas largas.
- **Licencia**: Apache-2.0 permite uso comercial, pero la naturaleza "uncensored" del modelo puede chocar con políticas de proveedores o requisitos regulatorios en producción.
- **Cuantización**: los benchmarks publicados corresponden al export Q8_0 del padre, no a esta cuantización de 6 bits; puede haber degradación no medida.
- **Hardware**: el formato MLX está restringido a Apple Silicon; no es portable a GPUs NVIDIA sin usar otra exportación.
- **Recuento de parámetros**: el tamaño de 31B proviene del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de ese dato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit
- Checkpoint BF16 padre: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated
- Exportación GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF
- Exportación MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-4bit
- Artefactos de evaluación: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated/tree/main/eval_artifacts
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
