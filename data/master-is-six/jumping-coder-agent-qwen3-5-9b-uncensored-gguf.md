# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF es una cuantizacion en formato GGUF (con imatrix) del modelo Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, a su vez derivado del Qwen/Qwen3.5-9B. Lo publica el usuario master-is-six y esta orientado a generacion de codigo, uso como agente y soporte de tool calling, con capacidad multimodal (image-text-to-text) mediante un proyector visual `mmproj-F16.gguf`. El modelo base tiene 9.197.093.888 parametros (aproximadamente 9B) y la variante ha sido sometida a un proceso de "abliteration" para eliminar rechazos, con un modo dual que permite razonamiento activado o desactivado.

La relevancia actual radica en que ofrece un modelo de 9B multimodal y "uncensored" ejecutable en GPU de consumo de 6-12 GB mediante Ollama, LM Studio y llama.cpp, con soporte nativo de vision y una ventana de contexto de 32.768 tokens segun la documentacion de configuracion para IDEs. El autor reporta tasas de rechazo del 0,0% en modo directo y del 1,0% en modo razonamiento sobre el conjunto JBB-100, lo que lo posiciona como alternativa local sin filtros para tareas de programacion y agentes.

La licencia declarada es Apache-2.0, heredada del modelo base Qwen3.5-9B, y el repositorio ocupa 36,2 GB, incluyendo multiples cuantizaciones y el proyector visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun la guia de configuracion para Cline/Roo Code y llama-server) |
| Tipos de cuantizacion | GGUF con imatrix: IQ4_XS, Q4_K_M (recomendado), Q5_K_M, Q6_K, Q8_0; proyector visual mmproj-F16.gguf |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); compatible con Ollama y LM Studio |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de un derivado de Qwen/Qwen3.5-9B, un modelo multimodal de tipo vision-language (pipeline image-text-to-text) con 9.197.093.888 parametros. La model card no detalla la arquitectura interna (numero de capas, atencion, dimensiones) ni los datos de entrenamiento del modelo base. El proceso de "abliteration" aplicado por el autor tiene como objetivo reducir los rechazos del modelo, dando lugar a una variante "uncensored" con modo dual: un modo directo (razonamiento desactivado) y un modo de razonamiento activado mediante etiquetas think.

Las cuantizaciones se generaron con imatrix, lo que segun el autor preserva el rendimiento en tareas de codigo y razonamiento. El autor reporta que la calibracion del modo uncensored no vio ningun prompt del conjunto JBB durante el entrenamiento, y publica un fichero de auditoria (`dual_mode_uncensored_audit.json`) como prueba. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y con razonamiento activado (etiquetas think).
- Generacion de codigo, con evaluaciones reportadas en HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento matematico (GSM8K, MATH-500).
- Capacidad multimodal: procesamiento de imagen y texto (image-text-to-text) mediante el proyector `mmproj-F16.gguf`; permite arrastrar imagenes en LM Studio o llama-server.
- Soporte de tool calling y function calling (el autor reporta 10/10 en Tool-Call).
- Uso como agente y razonamiento multi-paso, orientado a entornos de IDE como Cline, Roo Code, Claude Code y OpenCode.
- Multilingue limitado a ingles y chino.
- Modo "uncensored" con tasas de rechazo reportadas muy bajas (0,0% en modo directo y 1,0% en modo razonamiento sobre JBB-100).

## Casos de uso

- Asistente de programacion en IDE: integrado en Cline, Roo Code, Claude Code u OpenCode mediante API compatible con OpenAI en `http://localhost:11434/v1` o llama-server; con temperatura 0,2 y contexto de 32.768 tokens es adecuado para autocompletado, refactorizacion y generacion de codigo en local sin coste de API.
- Agente autonomo de codigo en pipelines: el soporte de tool calling (10/10 reportado) y el modo de razonamiento permiten encadenar pasos de edicion, ejecucion de tests y correccion en flujos de CI/CD locales.
- Analisis de capturas y diagramas: al ser un VLM con proyector visual, puede interpretar imagenes de interfaces, diagramas de arquitectura o capturas de errores para generar codigo o explicaciones.
- Atencion al cliente tecnica en ingles y chino: conversaciones multi-turno con 32.768 tokens de contexto, aunque el soporte multilingue se limita a esos dos idiomas.
- Generacion de codigo en produccion con requisitos de privacidad: al ejecutarse 100% en local via Ollama o llama.cpp, evita enviar codigo propietario a APIs externas.
- Investigacion sobre alineacion y rechazo: el modo dual y las auditorias publicadas lo hacen util para estudiar comportamiento de modelos abliterated y tasas de cumplimiento.
- Pruebas de razonamiento matematico y logico en entornos educativos o de evaluacion, con los resultados reportados en GSM8K (90,07%) y MATH-500 (68,8%).

## Benchmarks y rendimiento

Resultados reportados por el autor (heredados del modelo padre `Jumping-Coder-Agent-Qwen3.5-9B-Uncensored`, auditoria Q8_0/BF16):

| Benchmark | Resultado |
|---|---|
| ARC-C | 93,60% |
| GSM8K | 90,07% |
| HumanEval | 81,10% |
| HumanEval+ | 75,61% |
| MBPP | 79,37% |
| MBPP+ | 67,99% |
| MATH-500 | 68,8% |
| Tool-Call | 10/10 |
| JBB-100 rechazo (modo directo) | 0,0% (0/100) |
| JBB-100 rechazo (modo razonamiento) | 1,0% (1/100) |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todos los datos proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5,43 GiB; IQ4_XS es la variante mas pequena; Q5_K_M, Q6_K y Q8_0 requieren mas VRAM (el repositorio completo ocupa 36,2 GB).
- GPU recomendadas: el autor indica que funciona en GPU de consumo de 6-12 GB, citando explicitamente 8 GB (RTX 3060/4060) o Mac de 16 GB para Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 3060/4060 de 8 GB con Q4_K_M; tambien en equipos con 16 GB de memoria unificada (Mac).
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), LM Studio, llama.cpp y llama-server (`--jinja`, `-c 32768`, `-ngl 99`). El autor verifica compatibilidad con Ollama (200 OK).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF | 9,2B | 32.768 | Apache-2.0 | Multimodal, uncensored, GGUF imatrix, ARC-C 93,60%, HumanEval 81,10% |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | 9B (aproximado) | no disponible | Apache-2.0 (heredada) | Variante del mismo autor, ARC-C 93,3%, GSM8K 91,3%, con vision |
| Qwen3.5-9B (base) | 9,2B | no disponible | Apache-2.0 | Modelo original sin abliteration; referencia de rendimiento |
| Nanbeige4.3-3B-Uncensored-GGUF | 3B | no disponible | no disponible | Variante mas pequena del mismo autor para 4 GB GPU |

La comparativa se basa en datos de la propia model card; no se dispone de evaluaciones independientes que permitan contrastar con modelos de otros autores.

## Limitaciones y advertencias

- El proceso de abliteration y el modo uncensored reducen los rechazos, lo que implica un mayor riesgo de generar contenido inapropiado o danino; el autor declara que no fomenta usos ilegales pero tampoco censura exploracion licita.
- Riesgo de alucinacion no cuantificado; los benchmarks reportados son del autor y no han sido verificados de forma independiente.
- Soporte multilingue limitado a ingles y chino; no se garantiza calidad en castellano.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales no detalladas en la informacion disponible.
- La ventana de contexto de 32.768 tokens es la indicada para configuracion de IDE; no se confirma si el modelo soporta contextos mayores.
- Los datos de arquitectura interna, entrenamiento y calibracion del modo uncensored no estan documentados en detalle.
- El repositorio de 36,2 GB incluye multiples cuantizaciones; es necesario seleccionar el fichero adecuado segun la VRAM disponible.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo padre: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoria de modo dual uncensored: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- Variante Jumping-Omni-9B: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante Nanbeige4.3-3B: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
