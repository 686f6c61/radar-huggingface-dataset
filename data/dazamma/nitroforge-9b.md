# Dazamma/NitroForge-9B

## Resumen

NitroForge-9B es un modelo derivado de Ornith-1.5-9B (un transformer denso de 9B parámetros de la familia Qwen3.5) mediante QLoRA, especializado en la descompilación y recompilación de código para Nintendo DS usando el compilador Metrowerks CodeWarrior (mwccarm). Su tarea principal es reconstruir C/C++ compilable a partir de ensamblador ARM/Thumb, con el objetivo de que el resultado coincida con el binario de referencia. Lo desarrolla el usuario Dazamma y se publica bajo licencia MIT.

El modelo conserva las capacidades agénticas nativas de su base (tool calling y razonamiento) y añade conocimiento específico de CodeWarrior. Es relevante para la comunidad de reverse engineering y proyectos de decompilación de juegos de Nintendo DS, donde la generación de C semánticamente equivalente a partir de ensamblador es una tarea costosa y repetitiva. La arquitectura mantiene 32 capas (24 de linear attention y 8 de full attention) y se distribuye también en formato GGUF cuantizado Q4_K_M (5,07 BPW).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5), 32 capas (24 linear attention / 8 full attention) |
| Parametros totales | 9B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 65.536 tokens en despliegue recomendado (llama.cpp); entrenado principalmente para funciones de hasta 1024 tokens |
| Tipos de cuantizacion | Q4_K_M (5,07 BPW); QLoRA NF4 en entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Ornith-1.5-9B, un transformer denso de 9B parámetros con una arquitectura híbrida de atención: 32 capas en total, de las cuales 24 usan linear attention y 8 usan full attention. Sobre esta base se aplicó un ajuste QLoRA en precisión NF4 con BF16 para los cálculos, con rango r=16, alpha=32 y tasa de aprendizaje 5e-5.

Los datos de entrenamiento consisten en pares de ensamblador a C de CodeWarrior a nivel de función, extraídos de proyectos de decompilación y reconstruidos con herramientas como m2c, junto con trayectorias de uso de herramientas y correcciones tras fallos de recompilación. La composición aproximada es de un 91 % de descompilación ensamblador→C, un 8 % de llamadas a herramientas y un 0,4 % de correcciones. Se trata de pares "silver" (compilados con CodeWarrior pero no verificados byte a byte contra las ROM). La pérdida de entrenamiento convergió de 2,37 a 0,277, con un entrenamiento parcial equivalente al 90 % de una época.

## Capacidades

- Descompilación de ensamblador ARM/Thumb de Nintendo DS a C/C++ compatible con mwccarm 2.0/sp1p5 (arm946e, flags típicos como -O4,p).
- Tool calling nativo heredado de Ornith: `claim_function`, `inspect_function`, `read_file`, `search_code`, `edit_file`, `compile_and_diff`, `release_function`.
- Razonamiento previo a la respuesta mediante etiquetas think y campo `reasoning_content`, en el formato de Ornith.
- Generación de código C/C++ compilable orientada a recompilación.
- Capacidades agénticas multi-paso para flujos de decompilación iterativos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Proyectos de decompilación de juegos de Nintendo DS: el modelo convierte funciones individuales de ensamblador ARM/Thumb a C compilable con CodeWarrior, acelerando el trabajo manual de los equipos de decompilación.
- Automatización de pipelines de recompilación: gracias a las herramientas `compile_and_diff` y `edit_file`, el modelo puede iterar sobre el código generado hasta que compile y se aproxime al binario de referencia.
- Investigación en reverse engineering e interoperabilidad: útil para analizar binarios propios o con permiso y reconstruir su lógica en C legible.
- Asistencia en entornos agénticos: integrado en un agente que lee ficheros, busca código y edita funciones, el modelo puede operar sobre un repositorio de decompilación de forma autónoma.
- Generación de pseudocódigo documentado: a partir de funciones cortas o medianas (≤1024 tokens), produce C con nombres y estructura comprensible para revisión humana.
- Formación y prototipado en herramientas de decompilación: sirve como componente de referencia para evaluar enfoques de decompilación asistida por LLM en arquitecturas ARM946E.
- Despliegue local con API compatible con OpenAI: mediante llama-server se expone un endpoint en `http://127.0.0.1:8090/v1` para integrarlo en herramientas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la recompilación byte-exacta no está garantizada y que debe evaluarse sobre DecompDecomp, pero no incluye cifras de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB para el GGUF Q4_K_M (5,07 BPW sobre 9B parámetros), más overhead de contexto; en BF16 completo se requerirían aproximadamente 18-20 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16 y contextos largos; RTX 3090/4080 o superiores para cuantización Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando Q4_K_M; con 6 GB puede funcionar con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`, `--parallel 4`, `--ctx-size 65536`, `--n-gpu-layers 999`, `--cont-batching`), y transformers para los pesos safetensors. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitroForge-9B | 9B (denso) | 65.536 tokens en despliegue; entrenado para ≤1024 | Descompilación ARM/Thumb Nintendo DS con CodeWarrior | MIT | Hugging Face (GGUF y safetensors) |
| Ornith-1.5-9B | 9B (denso) | no disponible | Modelo base generalista con tool calling y razonamiento | MIT | Hugging Face |
| Modelos generalistas de 9B (p. ej. familia Qwen) | ~9B | variable | Propósito general, sin especialización en decompilación | variable | Hugging Face |

La comparativa se limita al modelo base y a modelos generalistas de tamaño similar; no se dispone de datos de otros modelos especializados en descompilación de Nintendo DS en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento parcial (90 % de una época): es una primera versión y puede presentar menor robustez que un ajuste completo.
- La recompilación byte-exacta no está garantizada: el modelo produce C semánticamente equivalente, no necesariamente idéntico octeto a octeto al binario original.
- Optimizado para funciones cortas o medianas (contexto ≤1024 tokens); el rendimiento en funciones largas puede degradarse.
- Los datos de entrenamiento son pares "silver" no verificados byte a byte contra las ROM, lo que introduce ruido en las etiquetas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; en tareas de descompilación puede generar código plausible pero incorrecto, por lo que requiere verificación con compilación y diff.
- Restricciones de licencia: el modelo es MIT, pero los juegos de Nintendo DS y su código pertenecen a sus titulares; el modelo no incluye ROM, assets ni código completo de juegos. El uso debe limitarse a investigación en reverse engineering e interoperabilidad.
- Idiomas soportados: no disponible; la model card está en francés y los ejemplos en inglés, pero no se documenta cobertura multilingüe.
- Caveat para producción: el modelo no está pensado como servicio generalista; su valor está en pipelines de decompilación con verificación humana y compilación automática.

## Enlaces

- Hugging Face: https://huggingface.co/Dazamma/NitroForge-9B
- Modelo base Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
