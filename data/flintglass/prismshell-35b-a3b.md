# flintglass/PrismShell-35B-A3B

## Resumen

PrismShell-35B-A3B (Wave 53) es un adaptador LoRA PEFT de código abierto, publicado con licencia Apache-2.0, que convierte el modelo base Qwen/Qwen3.6-35B-A3B (una mezcla de expertos de 35B de parámetros totales y aproximadamente 3B activos) en un especialista en scripts de Bash para entornos de Linux, DevOps y SRE. Lo desarrolla el usuario flintglass y se entrenó sobre el corpus sintético flintglass/PrismShell-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validación y 500 de prueba reservada).

El problema que resuelve es concreto: los modelos generalistas generan scripts de shell frágiles que fallan con nombres de fichero que empiezan por guion, espacios, comillas, globs, ausencia de salto de línea final o limpieza defectuosa con trap. PrismShell somete cada script generado a verificación real con shellcheck v0.10.0 (-S warning -s bash), bash -n y ejecución en sandbox con bash -euo pipefail, incluyendo pruebas ocultas adversariales, y selecciona el checkpoint únicamente por validación (best_epoch=2).

Es relevante ahora porque demuestra que un ajuste LoRA pequeño sobre un MoE ya capaz puede elevar la tasa de scripts de shell sin avisos de shellcheck del 47,0 % al 91,2 % y reducir a la mitad la verbosidad de salida (de 1162,2 a 620,2 tokens de media) en el conjunto de prueba reservado de 500 casos. El repositorio es pequeño (2,2 GB) porque contiene solo el adaptador, no los pesos completos; existe una versión GGUF Q4_K_M independiente de 20,25 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; ajuste mediante adaptador LoRA PEFT sobre Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35B (heredados del modelo base; el adaptador LoRA añade un conjunto reducido de pesos) |
| Parametros activos | ~3B (heredados del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en safetensors en precisión de entrenamiento; versión GGUF Q4_K_M (20,25 GB) publicada en flintglass/PrismShell-35B-A3B-GGUF |
| Idiomas soportados | en (ingles; según la metadatos del repositorio; el dominio técnico es Bash y utilidades de línea de comandos) |
| Licencia | Apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT LoRA); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-35B-A3B, un modelo de mezcla de expertos con 35B de parámetros totales y unos 3B activos por token, lo que permite inferencia con coste de cómputo cercano al de un modelo de 3B. El ajuste es un LoRA PEFT estándar que se carga con PeftModel.from_pretrained sobre el modelo base en transformers; el repositorio principal no contiene los pesos del modelo base, solo el adaptador.

El entrenamiento utilizó exclusivamente el corpus sintético flintglass/PrismShell-Hard-Corpus, generado con profesores bajo licencia Apache-2.0 y verificado en vivo con shellcheck v0.10.0, bash -n y ejecución en sandbox con bash -euo pipefail. Cada ejemplo se filtra contra pruebas unitarias visibles y ocultas adversariales: espacios, comillas, globs, ficheros que empiezan por guion, ausencia de salto de línea final, códigos de salida y limpieza con trap. El conjunto se divide en 3.200 ejemplos de entrenamiento, 300 de validación y 500 de prueba reservada hard_test. La selección de checkpoint fue estricta y solo por validación (best_epoch=2). No se indica en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de scripts de Bash puros orientados a Linux, con énfasis en robustez (comillas, globs, nombres con guion inicial, códigos de salida, trap).
- Cumplimiento de shellcheck v0.10.0 (-S warning -s bash) como criterio de calidad de salida.
- Verificación de sintaxis con bash -n y ejecución segura bajo bash -euo pipefail.
- Salida más concisa que el modelo base: 620,2 tokens de media frente a 1162,2 en hard_test.
- Soporte de tool calling / function calling y modo de razonamiento tipo etiquetas think: no disponible en la información proporcionada (se hereda lo que ofrezca el modelo base, pero el autor no lo declara).
- Capacidades de agente multi-paso: no disponibles de forma explícita; las tareas evaluadas son de un solo script o comando.
- Capacidades multilingües: no disponibles; el idioma declarado es únicamente inglés.
- Capacidades especiales: especialización en DevOps y SRE, ShellCheck y Bash para Linux; no se declaran visión, audio ni otras modalidades.

## Casos de uso

- Generación de scripts de mantenimiento en producción: el modelo produce scripts verificados con shellcheck sin avisos en el 91,2 % de los casos del conjunto hard_test, lo que reduce el tiempo de revisión manual en pipelines de gestión de ficheros, backups y limpieza.
- Automatización de tareas de SRE en cron y systemd: scripts robustos frente a nombres de fichero con espacios, comillas o guion inicial, y con limpieza correcta mediante trap, lo que evita fallos silenciosos en ejecuciones desatendidas.
- Integración en pipelines de CI/CD: el adaptador puede servir como paso de generación o corrección de scripts en revisión de código, generando parches que cumplen bash -n y shellcheck antes de aplicar.
- Herramientas internas de plataforma para desarrolladores: generación de utilidades de un solo uso para recopilar inventario, comprobar permisos o auditar configuraciones del sistema, con salida concisa (unos 620 tokens) que cabe en revisiones rápidas.
- Agentes de infraestructura en bucle cerrado: como modelo especializado con tool calling, si se requiere, puede proponer comandos que el orquestador ejecuta en sandbox y valida con bash -n y shellcheck, usando el feedback para corregir.
- Formación y documentación técnica: generación de ejemplos didácticos de Bash que cumplen el linter, útiles en guías internas de onboarding para equipos de operaciones.
- Migración de scripts heredados: reescritura de scripts antiguos que fallan con nombres problemáticos o sin manejo de errores, aprovechando la especialización del adaptador en los casos adversariales del corpus.

## Benchmarks y rendimiento

Resultados publicados por el autor en hard_test (n=500), evaluando idéntico modelo base frente al ajustado y varios modelos de referencia:

| Modelo | All-Shell Pass@1 | ShellCheck Zero-Warn | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismShell-35B-A3B (35B MoE / 3B activos) | 62,00 % | 91,2 % | 73,6 % | 62,0 % | 620,2 |
| Qwen3.6-35B-A3B (base) | 35,20 % | 68,0 % | 42,2 % | 35,2 % | 1405,5 |
| Gemma-4-31B-IT | 34,40 % | 84,2 % | 42,4 % | 34,4 % | 945,6 |
| GPT-OSS-120B | 33,00 % | 80,0 % | 39,0 % | 33,0 % | 2115,3 |
| Qwen3.8-27B | 29,60 % | 65,4 % | 34,6 % | 29,6 % | 1404,5 |
| Qwen/Qwen3.6-35B-A3B (base idéntico) | 29,40 % | 47,0 % | 33,2 % | 29,4 % | 1162,2 |
| DeepSeek-V3.2 | 21,40 % | 64,6 % | 27,4 % | 21,4 % | 1362,9 |

Mejoras declaradas frente a la base idéntica: All-Shell Pass@1 de 29,40 % a 62,00 % (+32,60 puntos), tasa de cero avisos de shellcheck de 47,0 % a 91,2 % y reducción de la media de tokens de salida del 46,6 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- No hay estimación oficial de VRAM para el adaptador en la información proporcionada. El repositorio ocupa 2,2 GB, pero ese dato no permite inferir la memoria de inferencia del modelo base.
- La inferencia requiere cargar el modelo base Qwen/Qwen3.6-35B-A3B (35B MoE, ~3B activos) y aplicar encima el adaptador. Con 3B activos, el cómputo por token es asimilable a un modelo denso de 3B, pero la memoria debe acomodar los 35B totales en algún formato de cuantización o particionado.
- Existe una versión GGUF Q4_K_M de 20,25 GB en flintglass/PrismShell-35B-A3B-GGUF, que es la opción práctica para llama.cpp y Ollama; 20,25 GB de pesos implica más memoria total al añadir contexto y caché KV.
- En GPU de consumo: el adaptador no aporta una estimación propia; con cuantizaciones agresivas y offload podría caber en una RTX 4090 (24 GB) o varias consumer GPUs, pero no hay datos oficiales que lo confirmen. No se dispone de recomendaciones específicas para A100, H100 ni RTX 4090.
- Opciones de despliegue: llama.cpp y Ollama con el GGUF Q4_K_M; transformers con peft (PeftModel + AutoModelForCausalLM) para el adaptador; vLLM y TGI no están declarados como soportados en la información disponible, aunque podrían usarse con el modelo base si el adaptador se fusiona.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | PrismShell-35B-A3B | Qwen/Qwen3.6-35B-A3B (base) | Gemma-4-31B-IT | GPT-OSS-120B |
|---|---|---|---|---|
| Tamaño | 35B MoE / ~3B activos (adaptador LoRA) | 35B MoE / ~3B activos | 31B denso | 120B |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Pass@1 All-Shell (hard_test) | 62,00 % | 29,40 % | 34,40 % | 33,00 % |
| ShellCheck sin avisos | 91,2 % | 47,0 % | 84,2 % | 80,0 % |
| Licencia | Apache-2.0 | Apache-2.0 | según autor, no disponible en la información | según autor, no disponible en la información |
| Disponibilidad | Hugging Face (adaptador) + GGUF Q4_K_M | Hugging Face | según autor | según autor |

Frente a los modelos generalistas de tamaño comparable o mayor, PrismShell no compite en tareas generales (no hay benchmarks de MMLU ni HumanEval publicados), sino en la tarea específica de escribir scripts Bash que pasan shellcheck y pruebas ocultas de ejecución, donde la ventaja medida es de 27,6 a 40,6 puntos sobre los comparables.

## Limitaciones y advertencias

- Sesgo de dominio: el adaptador está entrenado exclusivamente para Bash puro con coreutils; puede degradar el rendimiento en tareas generales respecto al modelo base, y no se documenta esa degradación.
- Distribución evaluada limitada: los benchmarks cubren tareas sintéticas de Bash y coreutils; la orquestación SSH multi-host y las herramientas interactivas de TTY quedan fuera de la distribución evaluada.
- Corpus sintético: el entrenamiento se basa en un corpus generado por profesores y verificado automáticamente, lo que puede dejar huecos frente a scripts reales de gran tamaño o con dependencias externas.
- Riesgo de alucinación: como cualquier LLM, puede inventar opciones de comandos o banderas inexistentes; las pruebas unitarias reducen pero no eliminan ese riesgo en entornos no cubiertos por el corpus.
- Idioma: solo inglés declarado; el soporte de comentarios o documentación en español no está garantizado.
- Licencia: Apache-2.0 permite uso comercial y modificación, pero el adaptador depende del modelo base y de los pesos del GGUF hermano, cuyas licencias y condiciones deben verificarse antes de redistribuir.
- El adaptador no es autónomo: para inferencia local hay que usar el base Qwen/Qwen3.6-35B-A3B con peft o el GGUF Q4_K_M; cargar solo el repositorio principal no es suficiente.
- Datos no disponibles: contexto máximo, soporte de tool calling y modo de razonamiento no están declarados; no deben asumirse.
- Repositorio con pocas descargas (14) y 1 like en el momento de la consulta: no hay validación independiente de terceros ni informes de producción.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismShell-35B-A3B
- Versión GGUF Q4_K_M: https://huggingface.co/flintglass/PrismShell-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Paper, blog, demo o repositorio adicional: no disponible en la información proporcionada.
