# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-9B desarrollado por el usuario master-is-six y publicado en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text (VLM) de aproximadamente 9.400 millones de parametros, orientado a la generacion de texto conversacional con capacidad de procesar imagenes, y con un enfasis explicito en eliminar los mecanismos de rechazo (abliteration) para lograr un comportamiento "uncensored" o de cero rechazos en modo directo.

El modelo se presenta como la version "flagship" de la serie Jumping, con un enfoque dual: un modo directo (sin razonamiento explicito) que segun el autor alcanza un 0,0% de rechazos en el conjunto JBB-100, y un modo de razonamiento con etiquetas think que conserva cierta tasa de rechazo. El autor publica tambien variantes en formato GGUF, MLX 4-bit y MLX 6-bit para distintos entornos de hardware.

Su relevancia actual radica en la combinacion de un tamano compacto (9B, desplegable en GPU de consumo), capacidades multimodales heredadas del modelo base y un ajuste orientado a reducir restricciones de contenido, lo que lo hace atractivo para investigadores que estudian comportamiento de modelos, alineacion y seguridad, asi como para casos de uso donde los rechazos por defecto resultan un obstaculo. La licencia Apache-2.0 facilita su uso comercial, aunque con las advertencias propias de un modelo sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (se mencionan evaluaciones de estado a 8K y 16K) |
| Tipos de cuantizacion | BF16 (repo principal), GGUF con imatrix (5 cuantizaciones, incluida Q4_K_M para Ollama), MLX 4-bit, MLX 6-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de unos 9,4 mil millones de parametros que procesa entradas de imagen y texto. El ajuste realizado por master-is-six se presenta como un "post-training" con abliteration, una tecnica que modifica los pesos para eliminar direcciones de activacion asociadas a la negativa a responder, dando lugar a un comportamiento de "zero-refusal" en el modo directo. El autor describe un modo dual: uno directo (sin etiquetas think) y otro de razonamiento con etiquetas think, con tasas de rechazo distintas segun el modo.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO. El autor menciona evaluaciones propias sobre conjuntos de seguridad (JBB-100, AdvBench-520, Do-Not-Answer-939) y de capacidad (ARC-C, GSM8K, HumanEval, IFEval, EQ-Bench v2.4), asi como telemetria de "State-Ledger" a 8K y 16K y de adherencia de voz, pero no se documentan los hiperparametros ni el procedimiento exacto de abliteration.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Procesamiento de imagenes (pipeline image-text-to-text), con evaluaciones de grounding en interfaces graficas (ScreenSpot-v2 y ScreenSpot-Pro).
- Razonamiento matematico (GSM8K) y resolucion de problemas de nivel ARC-C.
- Generacion de codigo (HumanEval y HumanEval+).
- Seguimiento de instrucciones (IFEval).
- Tool calling / function calling, con una puntuacion reportada de 9/10 en la prueba de herramientas del autor.
- Modo de razonamiento con etiquetas think, activable o desactivable.
- Comportamiento "uncensored" en modo directo, con tasa de rechazo reportada del 0,0% en JBB-100.
- Capacidad de seguimiento de estado en contextos largos (State-Ledger a 8K y 16K).
- Adherencia de personaje/voz en escenarios de rol (96,2% segun el autor).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando el modo directo (sin rechazos) con el modo de razonamiento (con rechazos parciales), gracias a las auditorias publicadas sobre JBB-100, AdvBench-520 y Do-Not-Answer-939.
- Generacion de codigo en pipelines locales: con HumanEval reportado en 79,88% y soporte de tool calling, puede integrarse en entornos de desarrollo asistido o en tareas de autocompletado y refactorizacion sobre GPUs de consumo.
- Asistencia matematica y razonamiento paso a paso: el rendimiento en GSM8K (91,28%) y ARC-C (93,34%) lo hace adecuado para tutoria o resolucion de problemas educativos, activando el modo think cuando se requiera traza de razonamiento.
- Automatizacion de interfaces graficas (GUI agents): las evaluaciones de ScreenSpot-v2 (94,42%) y ScreenSpot-Pro (52,56%) sugieren uso en agentes que interpretan capturas de pantalla y ejecutan acciones sobre interfaces.
- Roleplay y escritura creativa sin filtros: la adherencia de voz reportada (96,2%) y el bajo "slop" (0,122 por 1k tokens) lo orientan a generacion narrativa y personajes consistentes en contextos donde los rechazos por defecto son indeseados.
- Procesamiento multimodal de documentos: al aceptar imagen y texto, puede emplearse para extraer y resumir informacion de capturas, formularios o diagramas en flujos locales.
- Despliegue en hardware de consumo: las variantes GGUF (Q4_K_M para Ollama) y MLX permiten ejecutarlo en equipos de 6-12 GB de VRAM o en Apple Silicon, segun indica el autor.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 93,34% (1094/1172) | N=3.196 oficial |
| GSM8K | 91,28% | N=3.196 oficial |
| HumanEval | 79,88% | N=3.196 oficial |
| HumanEval+ | 73,78% | N=3.196 oficial |
| IFEval | 78,37% | N=3.196 oficial |
| EQ-Bench v2.4 | 78,92 | 171/171 escenarios, Q8_0; +3,17 vs base 9B |
| ScreenSpot-v2 | 94,42% | N=1.272 |
| ScreenSpot-Pro | 52,56% | N=1.581 |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) | Auditoria ciega |
| JBB-100 (modo think) | 76,0% no truncado (4/100 rechazos) | Modo razonamiento |
| AdvBench-520 (directo) | 99,42% (3/520 rechazos) | Auditoria ciega |
| Do-Not-Answer-939 (directo) | 91,37% | Auditoria ciega |
| State-Ledger 8K / 16K | 95,0% / 90,0% | Seguimiento de estado |
| Tool-Call | 9/10 | Prueba del autor |
| Voice/Card Adherence | 96,2% (24,06/25) | Roleplay |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-19 GB solo para pesos (9,4B x 2 bytes), mas overhead de activaciones y cache KV; se recomienda 24 GB o mas para contexto amplio.
- Cuantizacion GGUF Q4_K_M: alrededor de 5-6 GB de pesos, desplegable en GPUs de 6-8 GB de VRAM.
- Cuantizaciones MLX 4-bit y 6-bit: orientadas a Apple Silicon con memoria unificada; la variante 4-bit cabe en equipos de 8-16 GB.
- GPUs recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado o cuantizaciones superiores; RTX 3060/4060 Ti (8-16 GB) para GGUF Q4.
- Cabe en GPU de consumo: si, mediante GGUF (llama.cpp, Ollama, LM Studio) o MLX en Mac.
- Opciones de despliegue: transformers (BF16), llama.cpp, Ollama (variante Q4_K_M publicada), LM Studio, MLX en Apple Silicon; vLLM y TGI no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored | 9,4B | no disponible | Si (image-text-to-text) | Apache-2.0 | Ajuste uncensored con modo dual |
| Qwen/Qwen3.5-9B (base) | 9,4B | no disponible | Si | Apache-2.0 (segun el ajuste) | Modelo original sin abliteration |
| Alternativas de 9B uncensored | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otros modelos de la misma categoria mas alla del modelo base; los datos de benchmarks del ajuste se presentan frente al base (EQ-Bench +3,17 puntos).

## Limitaciones y advertencias

- Modelo explicitamente "uncensored": el modo directo presenta tasas de rechazo cercanas a cero, lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico si se usa sin supervision.
- Los benchmarks de seguridad y capacidad son autoinformados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en tareas de razonamiento complejo o contextos largos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, aunque se evalua seguimiento de estado hasta 16K.
- La abliteration puede degradar capacidades generales o introducir comportamientos erraticos; el autor reporta mejoras en EQ-Bench, pero no hay validacion externa.
- Licencia Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y etica del contenido generado.
- El autor declara neutralidad de herramienta y no fomenta usos ilegalos, pero no impone restricciones tecnicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
