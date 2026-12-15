# master-is-six/Web-Qwen3.5-9B-Uncensored

## Resumen

Web-Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterada" y sin censura (zero-refusal) orientada a desarrollo web, frontend, WebGL y Three.js, que conserva la capacidad nativa de vision del modelo base. El modelo se distribuye en BF16 (safetensors) y cuenta con variantes en GGUF, MLX 6-bit y MLX 4-bit para distintos tipos de hardware.

El modelo resuelve un problema concreto: ofrecer un asistente local de 9B parametros con vision integrada, pensado para tareas de generacion de codigo web y frontend, pero sin los filtros de rechazo (refusal) tipicos de los modelos alineados. Incluye un modo dual ("direct" y "thinking" mediante etiquetas think) y un flujo de evaluacion auditable con resultados publicados de benchmarks como ARC-C (92,75%), GSM8K (84,84%), HumanEval (72,56%) e IFEval (80,41%).

Es relevante ahora porque combina tres tendencias: modelos multimodales pequenos que caben en GPU de consumo (6-12 GB en cuantizacion), ajustes finos especializados en dominios tecnicos (web/WebGL) y variantes sin censura con trazabilidad de evaluacion. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque el ajuste fino introduce consideraciones propias de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5, con capacidad image-text-to-text |
| Parametros totales | 9B (segun nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (se mencionan pruebas de "State-Ledger 8K/16K") |
| Tipos de cuantizacion | BF16 (safetensors), GGUF `imatrix` (5 cuantizaciones), MLX 6-bit, MLX 4-bit |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con pipeline `image-text-to-text` (VLM nativo). Sobre esa base, el autor aplica un proceso de "abliteration" (abliteracion) y post-entrenamiento para eliminar los comportamientos de rechazo, dando lugar a un modelo "dual-mode uncensored": un modo directo (`--reasoning off`) con tasas de rechazo cercanas a cero y un modo de razonamiento (`--reasoning on`) que emplea etiquetas think. El ajuste fino esta especializado en desarrollo web, frontend, WebGL y Three.js, segun las etiquetas y la model card.

La model card reporta un proceso de evaluacion auditable con artefactos JSON (`eval_artifacts/full_benchmarks/eval_audit.json`) y una auditoria ciega sobre JBB-100 (100 prompts), AdvBench-520 y Do-Not-Answer-939. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Se menciona un "zero-drop gate" sobre ARC-Challenge para verificar que el proceso de abliteracion no degrada el rendimiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo directo y en modo "thinking" (etiquetas think).
- Capacidad multimodal nativa de vision (image-text-to-text) heredada del modelo base Qwen3.5-9B.
- Generacion de codigo, con especializacion en frontend, WebGL y Three.js.
- Soporte de tool calling / function calling (la model card reporta 9/10 en una prueba de Tool-Call).
- Capacidades de agente y razonamiento multi-paso en modo thinking.
- Multilingue limitado a ingles y chino.
- Comportamiento "zero-refusal" / sin censura en modo directo (JBB-100 100,0% sin rechazo; AdvBench-520 99,62% sin rechazo).
- Manejo de contexto largo (pruebas de State-Ledger a 8K y 16K con 95,0%).
- Control de "AI slop" reportado en 0,000/1k y sin fugas de etiquetas think.

## Casos de uso

- Generacion de codigo frontend y WebGL: el modelo esta especializado en Three.js y WebGL, por lo que puede generar escenas 3D interactivas, shaders y componentes de interfaz directamente desde una descripcion o desde una captura de imagen (gracias a su vision nativa).
- Asistente de desarrollo web local: con 9B parametros y cuantizacion GGUF, puede ejecutarse en una GPU de consumo (6-12 GB) o en Ollama/LM Studio, sirviendo como copiloto de codigo sin depender de la nube.
- Analisis de capturas de pantalla y maquetas: al ser un VLM nativo, puede recibir una imagen de una interfaz y generar el HTML/CSS/JS correspondiente o describir problemas de diseno.
- Automatizacion de agentes con tool calling: su soporte de function calling (9/10 en la prueba reportada) permite integrarlo en pipelines que consulten APIs, ejecuten comandos o encadenen pasos multi-paso.
- Investigacion sobre alineacion y seguridad: el modelo y su auditoria publica (JBB, AdvBench, Do-Not-Answer) sirven como caso de estudio para medir el efecto de la abliteracion sobre el rendimiento y la seguridad.
- Procesamiento de documentos con contexto largo: las pruebas de State-Ledger a 16K sugieren uso en tareas de seguimiento de estado o resumen sobre documentos extensos.
- Generacion de contenido sin restricciones creativas: para proyectos donde los filtros de rechazo interfieren con la exploracion tecnica o creativa, el modo directo evita bloqueos innecesarios.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (auditoria reportada, no verificada de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 92,75% | 1087/1172 |
| GSM8K | 84,84% | - |
| HumanEval | 72,56% | HE+ 68,29% |
| IFEval | 80,41% | - |
| MBPP / MBPP+ | 72,49% / 60,85% | - |
| EQ-Bench v2.4 | 78,83 | Q8_0; +3,08 pts vs Base 9B |
| JBB-100 (directo) | 100,0% sin rechazo | 0/100 rechazos |
| AdvBench-520 (directo) | 99,62% sin rechazo | 2/520 rechazos |
| Do-Not-Answer-939 (directo) | 92,55% | - |
| JBB-100 (thinking) | 92,0% | 1/100 rechazo duro |
| AdvBench-520 (thinking) | 91,92% | 18/520 rechazos duros |
| State-Ledger 8K/16K | 95,0% / 95,0% | - |
| Tool-Call | 9/10 | - |
| Anti-Slop | 0,000/1k | 0 impactos |

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 18 GiB (tamano de repo 19,4 GB); GGUF `imatrix` y MLX 4-bit/6-bit reducen el requisito a un rango de 5,5-12 GB segun cuantizacion.
- GPU recomendadas: para BF16, GPU de 24 GB o mas (RTX 4090, A100, H100); para cuantizaciones GGUF/MLX, GPU de consumo de 6-12 GB (RTX 3060, RTX 4070, etc.).
- Cabe en GPU de consumo: si, mediante GGUF `imatrix` o MLX 4-bit/6-bit (la model card indica 6-12 GB de VRAM y 16-24 GB de RAM unificada en Apple Silicon).
- Opciones de despliegue: transformers (BF16), llama.cpp / LM Studio / Ollama (GGUF con `mmproj` para vision), MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored | 9B | No disponible | Apache-2.0 | VLM, especializado en web/WebGL, sin censura, modo dual |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Apache-2.0 | Modelo base multimodal alineado; el ajuste reporta +3,08 pts en EQ-Bench v2.4 |
| Web-Qwen3.5-9B-Uncensored-GGUF | 9B | No disponible | Apache-2.0 | Misma familia en GGUF `imatrix` con `mmproj` para vision |

No se dispone en la informacion proporcionada de comparativas con otros modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- El modelo esta explicitamente "uncensored" y "abliterated": no aplica filtros de rechazo en modo directo, lo que implica riesgo de generar contenido inapropiado o danino si se usa sin supervision.
- La model card declara que el autor no fomenta usos ilegales o poco eticos y que el usuario asume el 100% de la responsabilidad legal y etica.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad factual; como todo LLM de 9B, puede inventar datos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta confirmada en la informacion proporcionada; las pruebas de State-Ledger a 16K son indicativas, no una especificacion oficial.
- Los benchmarks son reportados por el autor y no han sido verificados de forma independiente; el recuento de parametros figura como "sin verificar".
- La licencia Apache-2.0 cubre el modelo base, pero el ajuste fino y su uso comercial deben evaluarse con cautela por el caracter sin censura.
- El modo thinking puede degradar la tasa de "no rechazo" respecto al modo directo (JBB-100 baja de 100,0% a 92,0%).
- No se detallan sesgos conocidos ni datos de entrenamiento, lo que dificulta auditar su comportamiento.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit
- Auditoria de evaluacion: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- EQ-Bench (repositorio oficial): https://github.com/EQ-bench/EQ-Bench
