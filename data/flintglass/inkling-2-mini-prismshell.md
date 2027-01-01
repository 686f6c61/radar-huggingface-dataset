# flintglass/Inkling-2-Mini-PrismShell

## Resumen

Inkling-2-Mini-PrismShell (Wave 53) es un adaptador PEFT LoRA presentado por el usuario flintglass, derivado del modelo base thinkingmachines/Inkling-2-Mini. Está especializado en generación de scripts Bash robustos para tareas de SRE, DevOps y administración de Linux, con énfasis en pasar verificaciones estáticas de shellcheck y pruebas funcionales adversariales.

El adaptador se entrenó sobre el corpus sintético flintglass/PrismShell-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test retenido), con verificación en vivo mediante shellcheck v0.10.0, bash -n y ejecución aislada con bash -euo pipefail. Según la model card, eleva la tasa de scripts que pasan todo el conjunto de comprobaciones (shellcheck sin avisos, pruebas visibles y pruebas ocultas) del 0,40% del base al 57,20%, y reduce la longitud media de salida un 47,8%.

El modelo base se describe en la model card como una arquitectura MoE de 26B-A3B, aunque el recuento de parámetros no está verificado. El adaptador se distribuye bajo licencia Apache-2.0, está orientado exclusivamente al inglés y se publica como adapter_model.safetensors para uso con la librería PEFT; existe también una versión GGUF Q4_K_M independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE 26B-A3B (según model card del autor; recuento de parámetros sin verificar) |
| Parámetros totales | No disponible (el adaptador es LoRA; el tamaño del repo es de 1,5 GB y no refleja el tamaño del modelo base) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponibles para el adaptador; existe versión GGUF Q4_K_M publicada por separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + configuración PEFT |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA PEFT que se carga sobre thinkingmachines/Inkling-2-Mini mediante PeftModel.from_pretrained. El modelo base se identifica como MoE 26B-A3B en la tabla comparativa de la model card, pero el recuento de parámetros figura sin verificar y no se proporcionan detalles sobre la arquitectura interna del adaptador (rango de LoRA, módulos objetivo, hiperparámetros).

El entrenamiento se realizó exclusivamente con el corpus sintético flintglass/PrismShell-Hard-Corpus: 3.200 muestras de entrenamiento, 300 de validación y 500 de hard_test retenido. Cada script se verificó con shellcheck v0.10.0 (-S warning -s bash), bash -n y ejecución en sandbox con bash -euo pipefail, cubriendo casos adversarios como espacios, comillas, globs, nombres de fichero que empiezan por guion, ausencia de salto de línea final, códigos de salida y limpieza con trap. La selección de checkpoint se hizo únicamente sobre validación (best_epoch=1). No se menciona RLHF, DPO ni otro ajuste por preferencias.

## Capacidades

- Generación de scripts Bash conformes con shellcheck (tasa de cero avisos del 87,6% en hard_test).
- Manejo robusto de casos límite en shell: espacios, comillas, globs, nombres de fichero con guion inicial, códigos de salida y limpieza con trap.
- Tareas automatizables de SRE y DevOps en entornos Linux con utilidades coreutils.
- Ejecución en sandbox con modos estrictos (set -euo pipefail).
- Salidas más concisas que el modelo base (730,7 tokens de media frente a 1.399,8).
- Idiomas: inglés.
- No hay información sobre tool calling, function calling, modo agente, visión, audio, modo de razonamiento ni etiquetas think.

## Casos de uso

- Generación de scripts de respaldo y rotación en servidores Linux: el modelo produce scripts que pasan shellcheck sin avisos y manejan correctamente nombres con espacios o caracteres especiales, lo que reduce el riesgo de fallos en producción.
- Automatización de tareas de mantenimiento programadas (cron): útil para escribir scripts con manejo correcto de códigos de salida y limpieza con trap, requisito habitual en tareas que se ejecutan desatendidas.
- Revisión y corrección de scripts existentes: dado que el modelo está alineado con reglas de shellcheck, puede emplearse como asistente para señalar buenas prácticas y patrones problemáticos en scripts Bash.
- Pipelines de CI/CD de validación de scripts: puede integrarse en flujos que generen o corrijan scripts y luego los validen con shellcheck y pruebas en sandbox, aprovechando la tasa de cero avisos.
- Asistencia a equipos de SRE en tareas repetitivas de administración (gestión de ficheros, análisis de directorios, scripting de operaciones locales): el entrenamiento en tareas de shell coreutils encaja con este perfil.
- Herramienta interna para desarrolladores que necesitan generar scripts Bash rápidos y seguros como borradores antes de revisión humana: la longitud media de salida reducida (730,7 tokens) acelera la revisión.

## Benchmarks y rendimiento

Resultados en hard_test (n=500) reportados en la model card del autor:

| Modelo | All-Shell Pass@1 | ShellCheck sin avisos | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Inkling-2-Mini-PrismShell (26B-A3B MoE) | 57,20% | 87,6% | 68,2% | 57,2% | 730,7 |
| Qwen3.6-35B-A3B | 35,20% | 68,0% | 42,2% | 35,2% | 1.405,5 |
| Gemma-4-31B-IT | 34,40% | 84,2% | 42,4% | 34,4% | 945,6 |
| GPT-OSS-120B | 33,00% | 80,0% | 39,0% | 33,0% | 2.115,3 |
| Qwen3.8-27B | 29,60% | 65,4% | 34,6% | 29,6% | 1.404,5 |
| DeepSeek-V3.2 | 21,40% | 64,6% | 27,4% | 21,4% | 1.362,9 |
| Inkling-2-Mini (base idéntico) | 0,40% | 3,0% | 0,6% | 0,4% | 1.399,8 |

Nota: los benchmarks son de dominio específico (tareas Bash puras y coreutils) y autoreportados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para la versión GGUF Q4_K_M el autor indica un tamaño de 16,28 GB.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible. El tamaño de la versión Q4_K_M (16,28 GB) está en el rango de GPUs con 24 GB de VRAM (como RTX 4090) para el modelo cuantizado completo, pero el autor no aporta mediciones.
- Opciones de despliegue: PEFT con transformers para el adaptador LoRA; llama.cpp y Ollama para la versión GGUF (flintglass/Inkling-2-Mini-PrismShell-GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | All-Shell Pass@1 | ShellCheck sin avisos | Tokens medios | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Inkling-2-Mini-PrismShell | 57,20% | 87,6% | 730,7 | Apache-2.0 | Adapter PEFT + GGUF |
| Qwen3.6-35B-A3B | 35,20% | 68,0% | 1.405,5 | No disponible en la ficha | No disponible en la ficha |
| Gemma-4-31B-IT | 34,40% | 84,2% | 945,6 | No disponible en la ficha | No disponible en la ficha |
| GPT-OSS-120B | 33,00% | 80,0% | 2.115,3 | No disponible en la ficha | No disponible en la ficha |
| DeepSeek-V3.2 | 21,40% | 64,6% | 1.362,9 | No disponible en la ficha | No disponible en la ficha |

La comparativa se basa exclusivamente en los resultados publicados en la model card del autor; no se dispone de información independiente sobre los modelos de referencia.

## Limitaciones y advertencias

- Distribución sintética y acotada: los benchmarks cubren solo tareas Bash puras con coreutils; la orquestación SSH multi-host y las herramientas interactivas TTY quedan fuera de la distribución evaluada.
- Riesgo de alucinación en scripts fuera de ese dominio: podría generar código plausibles pero incorrectos en contextos no representados en el corpus.
- Sesgos: no se documentan sesgos específicos, pero el corpus sintético puede inducir patrones particulares que no se generalicen.
- Idioma: solo inglés según la etiqueta de idioma; no se garantiza calidad en otros idiomas.
- Licencia: Apache-2.0 para el adaptador; no se especifica en la ficha la licencia del modelo base, que debe verificarse antes de su uso comercial.
- Parámetros: el tamaño de 26B-A3B aparece en la model card sin verificar; el tamaño del repo (1,5 GB) corresponde únicamente al adaptador y no debe usarse para estimar requisitos de inferencia.
- Valoración de calidad: los benchmarks son autonombreportados por el autor; no hay evaluación externa.
- No hay información sobre contexto máximo, cuantizaciones admitidas por el adaptador ni requisitos concretos de despliegue.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Inkling-2-Mini-PrismShell
- Versión GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismShell-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conjunto de datos: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
