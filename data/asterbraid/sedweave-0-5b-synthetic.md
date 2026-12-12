# asterbraid/sedweave-0.5b-synthetic

## Resumen

Sedweave 0.5B Synthetic es un modelo de lenguaje especializado en la traducción de peticiones en inglés de procesamiento de texto a comandos `sed`. Lo desarrolla Asterbraid como un fine-tune LoRA de Qwen2.5-Coder-0.5B-Instruct, con el adaptador fusionado en pesos estándar de Transformers para inferencia local y offline. No requiere clave de API ni servicios externos.

El modelo resuelve un problema muy acotado: dada una instrucción en inglés y una muestra representativa de la entrada, genera un único comando `sed` desnudo, sin nombre de fichero, sin tuberías, sin Markdown y sin explicaciones. Con 494.032.768 parámetros (aproximadamente 0,5B), es lo bastante pequeño para ejecutarse en CPU o en GPUs de consumo, y su contrato de salida estricto lo hace apto para integrarse en herramientas de línea de comandos.

Su relevancia actual radica en la verificación por ejecución: cada comando de referencia del dataset se ejecutó con GNU sed sobre dos entradas distintas, y el modelo reporta un 100% de validez y corrección exacta sobre un split sintético de 1700 filas. Es, por tanto, un ejemplo de modelo de nicho con evaluación centrada en la corrección funcional más que en benchmarks generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia en entrenamiento; no se documenta contexto nativo ampliado) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en GGUF; pesos completos en safetensors (BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con atención causal estándar. Sobre esa base se aplicó un fine-tune LoRA de rango 32, alpha 64 y dropout 0,05, dirigido a las proyecciones de atención y MLP, y el adaptador se fusionó después del entrenamiento para producir pesos ordinarios de Transformers. El entrenamiento usó una época con decaimiento coseno, learning rate 5e-05, batch efectivo de 64 y longitud máxima de secuencia de 1024, con optimización en FP32 para estabilidad numérica, exportación en BF16 y AdamW no fusionado con norma máxima de gradiente 0,5.

Los datos provienen del dataset asterbraid/sedweave-data, con 30.600 filas y 1.700 filas de validación. Cada comando de referencia se ejecutó sobre dos entradas con GNU sed, de modo que el entrenamiento está anclado a comportamiento verificable. La innovación técnica principal no es arquitectónica sino de contrato de salida: el modelo aprende a emitir exactamente un comando `sed` sin envoltorio, lo que el modelo base no hacía (tendía a usar bloques Markdown y tuberías de shell).

## Capacidades

- Generación de comandos `sed` a partir de una petición en inglés y una entrada representativa.
- Salida con contrato estricto: un único comando desnudo, sin nombre de fichero, tuberías, Markdown ni explicación.
- Procesamiento de texto: sustitución global y selectiva, borrado de líneas, impresión condicional y otras operaciones cubiertas por las 34 familias de tareas del dataset.
- Ejecución verificada: los comandos generados se validan ejecutándolos con GNU sed sobre dos entradas.
- Inferencia local y offline, sin dependencia de API.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Automatización de scripts de shell: el modelo traduce una petición en lenguaje natural a un comando `sed` que se inserta en un pipeline existente, útil para equipos que mantienen scripts de procesamiento de logs y quieren reducir errores de sintaxis.
- Asistente de línea de comandos: integrado en un CLI (el propio repositorio incluye `sedweave`), permite a un usuario escribir "reemplaza amber por delta en todo el texto" y obtener el comando listo para ejecutar con `--run`.
- Limpieza de datos en pipelines ETL: para transformaciones repetitivas sobre ficheros de texto (normalización de campos, eliminación de líneas que cumplen un patrón), el modelo genera comandos verificados que pueden revisarse antes de aplicarse.
- Educación y formación: sirve para que desarrolladores noveles aprendan la sintaxis de `sed` viendo la traducción directa de una instrucción a un comando correcto, con la ventaja de que la salida es ejecutable y comprobable.
- Herramientas de edición en IDE o editores de texto: un plugin puede ofrecer "genera un comando sed para esta transformación" y el usuario lo ejecuta sobre el buffer, con la garantía de que el modelo no añade Markdown ni explicaciones que rompan el flujo.
- Procesamiento de logs en servidores: dado que el modelo es pequeño y cabe en CPU, puede desplegarse en el propio servidor para generar comandos de filtrado sobre logs sin enviar datos a servicios externos, lo que ayuda con requisitos de privacidad.
- Generación de tests de transformación: los comandos generados y sus salidas esperadas pueden usarse como casos de prueba en suites de validación de scripts de procesamiento de texto.

## Benchmarks y rendimiento

Datos publicados en la model card, generación greedy, una predicción por fila. "Valid" significa que `sed` ejecuta el comando sobre la entrada primaria; "Correct" exige igualdad exacta de salida en la entrada primaria y la secundaria.

| Modelo | Test valid | Test correct |
|---|---:|---:|
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,0% (0/1700) | 0,0% (0/1700) |
| Sedweave 0.5B Synthetic | 100,0% (1700/1700) | 100,0% (1700/1700) |

El build Q4_K_M en GGUF también alcanzó 100,0% (1700/1700) válido y correcto sobre el mismo split sintético con llama.cpp (commit `0a59041a37667478c8dd35f5b37ed264455372ef`). El build Q8_0 no fue evaluado por separado. El propio autor advierte que el test es sintético y en distribución, por lo que no establece competencia general en el mundo real. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16, en torno a 1 GB; con Q8_0, aproximadamente 0,5-0,6 GB; con Q4_K_M, en torno a 0,3-0,4 GB. Cifras orientativas calculadas a partir del número de parámetros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; no requiere A100 ni H100. Una RTX 4090 o similar es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más; también funciona en CPU.
- Opciones de despliegue: Transformers (el repositorio incluye `sedweave.model.generate_command`), llama.cpp (`llama-server -m ...Q4_K_M.gguf`), Ollama (`ollama create ... -f Modelfile`), y text-generation-inference según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedweave 0.5B Synthetic | 494M | 1024 (entrenamiento) | Generación de comandos `sed` verificados | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-0.5B-Instruct (base) | ~0,5B | no disponible en la información | Generación de código general e instrucciones | Apache-2.0 | Hugging Face |
| Alternativas especializadas en generación de comandos shell | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en traducción de lenguaje natural a `sed` con los que comparar directamente. El modelo base Qwen2.5-Coder-0.5B-Instruct es la referencia natural, y la comparación publicada muestra una diferencia de 0% a 100% en corrección sobre el split sintético, aunque esa métrica mide el ajuste al contrato de salida más que capacidad general.

## Limitaciones y advertencias

- Solo inglés: las peticiones deben formularse en inglés.
- Solo `sed` de una entrada: no admite nombres de fichero, ediciones in-place, comandos de fichero, tuberías externas ni ejecución de shell.
- El test es sintético y en distribución: 1700 filas generadas por gramática de las mismas 34 familias de tareas que el entrenamiento, con textos de entrada disjuntos pero posibles pares petición/comando repetidos. No demuestra exactitud en el mundo real.
- Sensibilidad a la formulación: la model card advierte que las salidas pueden variar según cómo se redacte la petición; conviene usar operaciones y patrones explícitos.
- Riesgo de comando válido pero semánticamente incorrecto: un comando puede ejecutarse sin error y no implementar la petición del usuario. El autor recomienda revisar los comandos generados antes de usarlos.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo pequeño y especializado, fuera de su distribución puede producir comandos inválidos o incorrectos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia: Apache-2.0 para código y pesos fusionados, lo que permite uso comercial; los datos de entrenamiento son CC-BY-4.0 y requieren atribución a Asterbraid al redistribuirlos.
- El CLI y el Space ejecutan comandos con `sedweave.execution.run_sed`, que aplica límites de CPU, memoria, tamaño de fichero y tiempo, y rechaza operaciones peligrosas; no obstante, la ejecución automática sin revisión conlleva riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-0.5b-synthetic
- Dataset: https://huggingface.co/datasets/asterbraid/sedweave-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/sedweave-synthetic-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
