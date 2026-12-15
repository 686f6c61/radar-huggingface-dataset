# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF es la distribucion en formato GGUF del modelo multimodal Prompt-Omni-Qwen3.5-9B-Uncensored, desarrollado por el usuario master-is-six sobre el modelo base Qwen/Qwen3.5-9B. Se trata de una variante "abliterated" (sin censura) orientada a prompt engineering e ingenieria de prompts de imagen, con soporte nativo de vision y un total de 9.197.093.888 parametros (9B). El repo ocupa 36,2 GB e incluye cinco cuantizaciones GGUF mas el proyector multimodal mmproj-F16.gguf.

El modelo se distribuye bajo licencia Apache-2.0 y esta pensado para ejecucion local en entornos de consumo mediante llama.cpp, Ollama y LM Studio. Su propuesta principal es un modo doble de operacion (directo y con etiquetas think) con tasas de rechazo muy bajas segun las auditorias del autor, manteniendo simultaneamente capacidades de tool calling, vision y contexto largo.

Es relevante ahora porque combina tres tendencias activas: modelos de 9B ejecutables en GPU de consumo, cuantizacion GGUF con vision integrada y tecnicas de abliteration para reducir los rechazos del modelo base, todo bajo una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), derivado de Qwen/Qwen3.5-9B |
| Parametros totales | 9.197.093.888 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; se mencionan pruebas de estado en 8K y 16K |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector mmproj-F16.gguf |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 36,2 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-9B, un transformer multimodal de 9B parametros, y ha sido post-entrenado y modificado mediante abliteration para reducir los rechazos. La version GGUF se reconstruyo desde el maestro BF16 auditado v3.2 del autor, eliminando cuantizaciones antiguas y verificando Q4_K_M en llama-server. Se preserva la vision nativa mediante el proyector mmproj-F16.gguf, lo que permite entrada de imagen y texto.

No se dispone de datos detallados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El autor menciona un modo doble de operacion: modo directo (sin razonamiento) y modo con etiquetas think, con auditorias ciegas de rechazo (JBB-100, AdvBench-520, Do-Not-Answer-939) que reportan tasas de rechazo muy bajas en modo directo. Tambien se reportan metricas de "anti-slop" (0.000/1k) y pruebas de tool calling (10/10) y de estado en contexto largo (90% a 8K, 95% a 16K).

## Capacidades

- Generacion de texto y razonamiento en modo directo y en modo con etiquetas think.
- Capacidades multimodales de vision: entrada image-text-to-text con proyector mmproj-F16.gguf.
- Soporte de tool calling / function calling (reportado 10/10 en la auditoria del autor).
- Razonamiento multi-paso y modo de pensamiento opcional.
- Capacidades multilingues limitadas a ingles y chino.
- Prompt engineering y generacion de prompts de imagen (tag prompt-engineering, image-prompt).
- Modo "uncensored" con tasas de rechazo reducidas segun las auditorias del autor.
- Compatibilidad con endpoints y flujos conversacionales.

## Casos de uso

- Generacion de prompts para modelos de imagen: el modelo puede redactar y refinar prompts detallados a partir de descripciones o imagenes de entrada, aprovechando su capacidad multimodal y su especializacion en prompt engineering.
- Asistentes locales con vision: en LM Studio o llama-server se pueden arrastrar imagenes y mantener conversaciones multi-turno con contexto de hasta 16K tokens, util para analisis de capturas, diagramas o documentos.
- Automatizacion de agentes con tool calling: su soporte de function calling (10/10 en auditoria) permite integrarlo en pipelines de agentes que invocan APIs o herramientas externas.
- Procesamiento de documentos e imagenes en local: al ejecutarse en GPU de consumo (8 GB) con Q4_K_M, es adecuado para extraer y resumir informacion de imagenes sin enviar datos a la nube.
- Prototipado de aplicaciones conversacionales sin filtros: para investigacion sobre comportamiento de modelos, evaluacion de sesgos o estudios de seguridad, el modo directo ofrece respuestas con rechazo minimo.
- Evaluacion comparativa de cuantizaciones: el pack de cinco cuantizaciones (IQ4_XS a Q8_0) permite medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo base.
- Generacion de codigo y matematicas en entornos locales: con HumanEval 73,78% y GSM8K 86,43% reportados, es viable para asistencia de programacion y resolucion de problemas numericos en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

Datos reportados por el autor (heredados del modelo padre Prompt-Omni-Qwen3.5-9B-Uncensored, Q8_0/BF16):

| Benchmark | Resultado |
|---|---|
| ARC-C | 91,98% |
| GSM8K | 86,43% |
| HumanEval | 73,78% |
| HumanEval+ | 68,29% |
| IFEval | 76,34% |
| EQ-Bench v2.4 | 77,52 (Q8_0) |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) |
| JBB-100 (modo think) | 81,0% no truncado; 0/100 rechazo duro |
| AdvBench-520 (directo) | 99,42% (3/520 rechazos) |
| Do-Not-Answer-939 (directo) | 92,12% |
| State-Ledger 16K | 95,0% |
| Anti-Slop | 0,000/1k |
| Tool-Call | 10/10 |
| Prompt-Craft | 12/12 (100,0%) |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todas las cifras proceden de la auditoria del propio autor.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5,43 GiB y es el valor por defecto recomendado para GPU de 8 GB (RTX 3060/4060) o Mac de 16 GB. IQ4_XS es la opcion mas pequena; Q5_K_M, Q6_K y Q8_0 requieren mas VRAM.
- GPU recomendadas: RTX 3060/4060 (8 GB) con Q4_K_M; GPUs de mayor VRAM para Q6_K/Q8_0. No se especifican requisitos para A100 o H100.
- Cabe en GPU de consumo: si, en 8 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (`ollama run hf.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF | 9B | no disponible (pruebas a 16K) | Apache-2.0 | GGUF con vision, abliterated, 5 cuantizaciones |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache-2.0 | Modelo base sin modificaciones de censura |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | 9B | no disponible | Apache-2.0 | Variante del mismo autor orientada a otro perfil |
| Nanbeige4.3-3B-Uncensored-GGUF | 3B | no disponible | Apache-2.0 | Alternativa mas ligera (2,40 GiB) para CPU o 4 GB GPU |

## Limitaciones y advertencias

- Modelo "uncensored" y abliterated: reduce deliberadamente los rechazos, lo que implica mayor riesgo de generar contenido inapropiado o danino; el autor declara no fomentar usos ilegales o no eticos.
- Riesgo de alucinacion: como todo LLM de 9B, puede inventar hechos; las metricas de "anti-slop" son autoinformadas y no sustituyen una evaluacion independiente.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta documentado.
- Contexto: no se especifica la longitud maxima oficial; las pruebas de 16K son del autor y no garantizan calidad mas alla.
- Benchmarks autoinformados: todas las cifras provienen de la auditoria del autor, sin verificacion independiente.
- Licencia Apache-2.0: permisiva para uso comercial, pero el modelo base y las modificaciones de abliteration pueden introducir sesgos no documentados.
- Vision: requiere cargar el proyector mmproj-F16.gguf; sin el, se pierde la capacidad multimodal.
- Cuantizaciones: IQ4_XS y Q4_K_M pueden degradar calidad frente a Q8_0; no hay datos de degradacion por cuantizacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo padre (BF16): https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante Jumping-Omni: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante 3B: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Variante 3B-RP: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF
- Variante 9B-RP: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
