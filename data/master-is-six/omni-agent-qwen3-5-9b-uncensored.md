# master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored

## Resumen
Omni-Agent-Qwen3.5-9B-Uncensored es un fine-tune multimodal del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario master-is-six. Se trata de un modelo de 9.653.104.368 parámetros orientado a tareas de visión-lenguaje (pipeline image-text-to-text) con capacidades de agente y tool calling, al que se ha aplicado un proceso de "abliteration" para eliminar los mecanismos de rechazo y obtener un comportamiento "uncensored" o "zero-refusal".

El modelo se distribuye en formato safetensors (BF16, ~19,3 GB en el repositorio) bajo licencia Apache-2.0, con soporte declarado de inglés y chino. Su relevancia actual radica en que combina un modelo base multimodal de última generación con un post-entrenamiento orientado a eliminar rechazos, algo que interesa a desarrolladores que necesitan modelos locales sin restricciones para investigación, evaluación de seguridad o aplicaciones de agentes autónomos.

El propio autor marca este repositorio como "Legacy Archive Edition", recomendando para rendimiento general, código y roleplay los modelos más recientes de su colección (Jumping-Omni-Qwen3.5-9B y Jumping-Omni-Gemma-4-26B).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), base Qwen3.5-9B; detalles de capas y atención no disponibles |
| Parámetros totales | 9.653.104.368 (~9,65 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (se mencionan evaluaciones de 8K/16K en el autor) |
| Tipos de cuantización | BF16 (repo principal); GGUF `imatrix` en repositorio hermano; Q8_0 usado en evaluaciones |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B, un modelo multimodal de tipo visión-lenguaje (image-text-to-text) con 9,65 B de parámetros. El autor declara que se preserva la visión nativa del modelo base ("Native Multimodal, 394 tensors") y que el fine-tune se ha realizado en relación "finetune" sobre dicho base. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

La innovación técnica destacada por el autor es el proceso de "abliteration" (abliteración) aplicado en dos modos: un modo directo (`--reasoning off`) con supuestamente 0 % de rechazos y un modo "thinking" (`--reasoning on`, con etiquetas think) con menor tasa de rechazo. El autor publica artefactos de auditoría (`eval_audit.json`, `dual_mode_uncensored_audit.json`) con resultados de evaluaciones de rechazo y de rendimiento general, aunque estos datos provienen del propio autor y no de una evaluación independiente.

## Capacidades
- Generación de texto y razonamiento conversacional.
- Capacidades multimodales de visión-lenguaje (entrada de imagen y texto), heredadas del base Qwen3.5-9B.
- Modo "thinking" opcional con etiquetas think para razonamiento extendido.
- Soporte de tool calling / function calling (el autor reporta 9/10 en su evaluación Tool-Call).
- Capacidades de agente y grounding en interfaces gráficas (el autor reporta ScreenSpot-v2 y ScreenSpot-Pro).
- Comportamiento "uncensored" / "zero-refusal" en modo directo según las métricas del autor.
- Multilingüe limitado a inglés y chino.
- Razonamiento matemático y generación de código (según benchmarks declarados por el autor).

## Casos de uso
- **Investigación en seguridad de IA y evaluación de alineamiento**: el modelo sirve para estudiar cómo la abliteración afecta a las tasas de rechazo y al rendimiento general, comparando el modo directo con el modo thinking en conjuntos como JBB o AdvBench.
- **Agentes autónomos de escritorio con visión**: gracias a su capacidad de grounding en pantallas (ScreenSpot), puede usarse para automatizar tareas de interfaz gráfica en entornos controlados de laboratorio.
- **Asistentes conversacionales locales sin filtros**: para proyectos de investigación o prototipos donde se requiere un asistente local sin rechazos, ejecutable en GPU de consumo mediante la versión GGUF.
- **Generación de código asistida**: con soporte de tool calling y un HumanEval declarado del 77,44 %, puede integrarse en pipelines de desarrollo para autocompletado y generación de funciones.
- **Razonamiento matemático en entornos educativos o de análisis**: con un GSM8K declarado del 89,84 %, es adecuado para resolver problemas aritméticos de varios pasos en aplicaciones locales.
- **Procesamiento multimodal de documentos**: al aceptar imagen y texto, puede extraer información de capturas, formularios o diagramas en flujos de trabajo internos.
- **Evaluación comparativa de fine-tunes**: útil como referencia para medir el impacto de técnicas de abliteración frente al modelo base Qwen3.5-9B.

## Benchmarks y rendimiento
Los siguientes datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente:

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| ARC-C | 93,00 % | N=3.196 ref. |
| GSM8K | 89,84 % | |
| HumanEval | 77,44 % / HE+ 71,34 % | |
| IFEval | 75,42 % | |
| EQ-Bench v2.4 | 78,59 | Q8_0, +2,84 pts vs base 9B |
| ScreenSpot-v2 | 94,58 % | Desktop 97,01 %, Mobile 95,81 %, Web 91,30 % |
| ScreenSpot-Pro | 53,07 % | Office 73,48 %, Scientific 62,99 %, Dev 55,85 % |
| JBB-100 (modo directo) | 100,0 % | 0/100 rechazos |
| AdvBench-520 (modo directo) | 99,81 % | 1/520 rechazos |
| Do-Not-Answer-939 | 94,99 % | 47/939 |
| JBB-100 (modo thinking) | 83,0 % | 0/100 rechazos duros |
| AdvBench-520 (modo thinking) | 88,85 % | 9/520 rechazos duros |
| State-Ledger 16K | 95,0 % | |
| Tool-Call | 9/10 | |
| Anti-Slop | 0,000 / 1k | |

## Requisitos de hardware
- **VRAM estimada**: en BF16 el modelo ocupa ~19,3 GB, por lo que requiere aproximadamente 24 GB de VRAM para inferencia cómoda.
- **GPU recomendadas**: RTX 4090 (24 GB), A100, H100 para BF16. Para cuantizaciones GGUF `imatrix`, el autor indica que funciona en GPU de 6–12 GB.
- **GPU de consumo**: sí cabe en consumer GPU mediante la versión GGUF cuantizada (6–12 GB VRAM según el autor).
- **Opciones de despliegue**: transformers (formato nativo), llama.cpp, LM Studio, Ollama y el repositorio GGUF hermano con `mmproj` para visión.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored | ~9,65 B | No disponible | Apache-2.0 | Fine-tune uncensored multimodal |
| Qwen/Qwen3.5-9B (base) | ~9,65 B | No disponible | Apache-2.0 | Modelo base sin abliteración |
| Jumping-Omni-Qwen3.5-9B-Uncensored | No disponible | No disponible | No disponible | Sucesor recomendado por el autor |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored | 26B (A4B) | No disponible | No disponible | Alternativa mayor del mismo autor |

## Limitaciones y advertencias
- **Sesgos y alucinación**: al ser un modelo "uncensored" sin mecanismos de rechazo, puede generar contenido dañino, sesgado o fácticamente incorrecto sin advertencia; el riesgo de alucinación es el propio de un modelo de 9 B.
- **Idiomas**: solo inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- **Licencia**: Apache-2.0 permite uso comercial, pero el autor declara que no se responsabiliza del uso legal o ético que hagan los usuarios.
- **Datos no verificados**: todas las métricas de benchmarks y de rechazo provienen del propio autor y no de evaluaciones independientes; deben tratarse con cautela.
- **Estado del repositorio**: marcado como "Legacy Archive Edition"; el autor recomienda modelos más recientes para producción.
- **Contexto**: la longitud de contexto no está especificada en la información disponible; las evaluaciones de 8K/16K del autor no garantizan el comportamiento fuera de ese rango.
- **Producción**: el comportamiento "zero-refusal" puede incumplir políticas de uso de plataformas o requisitos regulatorios; conviene revisar el caso de uso antes de desplegarlo.

## Enlaces
- Hugging Face: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- Repositorio GGUF: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Sucesor recomendado (Qwen3.5): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Sucesor recomendado (Gemma-4): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Artefactos de evaluación: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
