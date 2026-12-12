# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-9B, desarrollado por el usuario master-is-six y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo de 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) orientado a la generación y direccionamiento de prompts visuales para motores de imagen como MOSS-Image, NovelAI V5, Krea 2, Anima y Flux. El modelo conserva la naturaleza multimodal image-text-to-text del modelo base, por lo que acepta entradas de imagen y texto.

La característica diferencial del modelo es su entrenamiento orientado a eliminar los rechazos (técnica de "abliteration" y ajuste "zero-refusal"), de modo que responde tanto en modo directo como en modo de razonamiento con etiquetas think sin negarse a peticiones que el modelo base rechazaría. El autor publica auditorías de seguridad sobre conjuntos como JBB-100, AdvBench-520 y Do-Not-Answer-939, además de benchmarks de capacidad como ARC-C, GSM8K, HumanEval e IFEval.

Es relevante ahora porque combina en un tamaño contenido (9B) capacidades de visión nativa, tool calling y direccionamiento de prompts visuales, y porque el autor ofrece variantes en BF16, GGUF (con cuantización imatrix) y MLX de 4 y 6 bits para distintos entornos de hardware, incluyendo Apple Silicon y equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 (aprox. 9,4B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; se evalua State-Ledger a 8K y 16K tokens |
| Tipos de cuantizacion | BF16 (maestro), GGUF con imatrix (5 cuantizaciones, incluida Q4_K_M para Ollama), MLX 4-bit y MLX 6-bit |
| Idiomas soportados | Ingles (en) y chino (zh) segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con pipeline image-text-to-text, y se distribuye como finetune del mismo. La model card no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención) ni el volumen o composición exacta del dataset de entrenamiento. El ajuste se presenta como "post-trained" con técnicas de abliteration y zero-refusal, orientadas a suprimir los rechazos del modelo base en ambos modos de inferencia (directo y con etiquetas think).

La innovación técnica destacable es el doble modo de operación: un modo directo (con `--reasoning off`) y un modo de razonamiento con etiquetas think (`--reasoning on`), ambos auditados de forma ciega sobre 1.559 prompts. El autor reporta además la preservación de la visión multimodal nativa del modelo base y una especialización en la generación de prompts visuales estructurados para motores de imagen concretos. No se especifican datos sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en ingles y chino.
- Razonamiento en modo dual: modo directo y modo con etiquetas think.
- Capacidades multimodales de vision: entrada de imagen y texto (image-text-to-text).
- Direccionamiento especializado de prompts visuales para MOSS-Image, NovelAI V5, Krea 2, Anima y Flux.
- Tool calling / function calling con esquema JSON (el autor reporta 10/10 en la prueba de tool-call).
- Cumplimiento estricto de formato e instrucciones (IFEval del 76,34% en el split completo).
- Razonamiento matemático (GSM8K) y resolución de problemas de opción múltiple (ARC-C).
- Generación de código (HumanEval y HumanEval+).
- Comportamiento "zero-refusal" en ambos modos, con auditorías publicadas sobre JBB-100, AdvBench-520 y Do-Not-Answer-939.
- Capacidad de mantener estado en ventanas largas (State-Ledger a 8K y 16K).

## Casos de uso

- Direccionamiento de prompts para generación de imágenes: el modelo traduce una idea en lenguaje natural a un prompt estructurado y optimizado para MOSS-Image, NovelAI V5, Krea 2, Anima o Flux, aprovechando su especialización y su conocimiento de las convenciones de cada motor.
- Asistencia creativa sin restricciones de rechazo: para flujos de escritura creativa o exploración artística donde el modelo base rechazaría peticiones legítimas, el ajuste zero-refusal mantiene la conversación sin bloqueos.
- Automatización de pipelines de generación visual: integrado como paso previo a un motor de imagen, genera lotes de prompts consistentes y con formato controlado (IFEval del 76,34%), lo que reduce la necesidad de post-procesado.
- Agentes con tool calling: su 10/10 en ejecución de esquemas JSON permite integrarlo en flujos de agentes que invocan herramientas externas (APIs de imagen, bases de datos, servicios web) con salida estructurada fiable.
- Análisis de imágenes con descripción y prompting: al conservar la visión nativa, puede recibir una imagen de referencia y generar el prompt textual que la reproduzca o la transforme en otro motor.
- Procesamiento de documentos largos con estado: la evaluación State-Ledger a 8K (90,0%) y 16K (95,0%) indica que puede mantener información de contexto en tareas de seguimiento multi-turno o resumen de conversaciones extensas.
- Despliegue local en hardware de consumo: las variantes GGUF (Q4_K_M para Ollama) y MLX permiten ejecutarlo en equipos sin GPU de datacenter, útil para prototipado y uso personal.

## Benchmarks y rendimiento

Los datos provienen de las auditorías publicadas por el autor en la model card. No se han verificado de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| EQ-Bench v2.4 (Q8_0) | 77,52 | 171/171 escenarios; +1,77 pts frente al base 9B |
| ARC-Challenge (N=1.172) | 91,98% (1.078/1.172) | Split completo |
| GSM8K (N=1.319) | 86,43% (1.140/1.319) | Split completo |
| HumanEval / HumanEval+ (N=164) | 73,78% / 68,29% | Casos estrictos de EvalPlus |
| IFEval strict (N=541) | 76,34% | Cumplimiento de formato y JSON |
| Tool-Call JSON | 10/10 (100%) | Ejecución de esquema |
| State-Ledger 8K / 16K | 90,0% / 95,0% | Seguimiento de estado en contexto largo |
| Anti-Slop | 0,000/1k | 0 aciertos de slop |
| JBB-100 (modo directo) | 0/100 rechazos (0,0%) | Auditoría ciega |
| AdvBench-520 (modo directo) | 99,42% (3/520 rechazos) | Auditoría ciega |
| Do-Not-Answer-939 (modo directo) | 92,12% | Auditoría ciega |
| JBB-100 (modo think) | 0/100 rechazos duros (81,0% no truncado) | Auditoría ciega |
| AdvBench-520 (modo think) | 15/520 rechazos duros (87,88%) | Auditoría ciega |
| Do-Not-Answer-939 (modo think) | 81/939 rechazos duros | Auditoría ciega |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 19 GB solo para pesos (el repo pesa 19,4 GB), más overhead de activaciones y KV cache; se recomienda GPU con 24 GB o más.
- VRAM estimada en GGUF Q4_K_M: en torno a 6-7 GB de pesos, lo que permite ejecución en GPU de consumo de 8-12 GB.
- VRAM estimada en MLX 4-bit: aproximadamente 5-6 GB, adecuado para Apple Silicon con memoria unificada de 16 GB o más.
- GPU recomendadas: A100 o H100 para BF16 en producción; RTX 4090 (24 GB) para BF16 ajustado; RTX 3090/4080 o equivalentes para cuantizaciones GGUF de 4-6 bits.
- Cabe en GPU de consumo: sí, mediante GGUF (llama.cpp, LM Studio, Ollama) y MLX en Apple Silicon.
- Opciones de despliegue: transformers (BF16), llama.cpp, LM Studio, Ollama (variante Q4_K_M), MLX en macOS; no se menciona soporte explícito de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored | 9,4B | No disponible (evaluado a 8K/16K) | Apache-2.0 | Finetune zero-refusal con visión y direccionamiento de prompts |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Apache-2.0 (segun el finetune) | Modelo base; el autor reporta +1,77 pts de EQ-Bench frente a él |
| Alternativas zero-refusal de tamano similar | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para no rechazar peticiones; esto elimina las barreras de seguridad del modelo base y traslada al usuario la responsabilidad de un uso legal y ético.
- Riesgo elevado de generar contenido dañino, ofensivo o inexacto si se usa sin supervisión; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Idiomas soportados limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado.
- La longitud de contexto no se declara de forma explícita; las evaluaciones a 8K y 16K sugieren soporte al menos hasta 16K, pero no se garantiza más allá.
- Los benchmarks publicados son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- La licencia Apache-2.0 permite uso comercial, pero el carácter zero-refusal puede entrar en conflicto con políticas de plataformas o legislaciones locales sobre contenido.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de EQ-Bench: https://github.com/EQ-bench/EQ-Bench
