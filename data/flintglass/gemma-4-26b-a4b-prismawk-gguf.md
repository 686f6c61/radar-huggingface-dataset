# flintglass/Gemma-4-26B-A4B-PrismAwk-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismAwk-GGUF` es un ajuste fino (destilado y verificado en ejecución) del modelo MoE `google/gemma-4-26b-a4b-it`, especializado en procesamiento de flujos y logs de Unix mediante scripts de `awk` y `sed` no interactivos dentro de entornos Bash. Lo publica el usuario `flintglass` en formato GGUF cuantizado `Q4_K_M` (15,64 GB), con licencia Apache-2.0, y está orientado a tareas de DevOps y automatización de línea de comandos.

El modelo se entrenó sobre el corpus sintético `flintglass/PrismAwk-Hard-Corpus`, generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y validado ejecutando cada script contra ficheros visibles y ocultos adversarios en directorios temporales aislados. Sobre el modelo base, el ajuste mejora la tasa de acierto en el banco `hard_test` (n=500) del 72,20% al 80,00% en Pass@1 y reduce la longitud media de salida un 51,7% (de 832,6 a 402,4 tokens).

Su interés actual radica en que demuestra un flujo de trabajo reproducible de ajuste fino verificado por ejecución sobre un MoE de 26B con 4B de parámetros activos, empaquetado para `llama.cpp` y Ollama, lo que facilita desplegarlo en infraestructura local para tareas de parseo y transformación de texto estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de `google/gemma-4-26b-a4b-it`; detalles internos de capas no disponibles |
| Parametros totales | 25.233.142.046 (~25,2B; metadatos del Hub) |
| Parametros activos | 4B (indicado en el sufijo A4B del nombre base) |
| Longitud de contexto | no disponible (el ejemplo de `llama-server` usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (única fichera publicada: `Gemma-4-26B-A4B-PrismAwk-Q4_K_M.gguf`, 15,64 GB) |
| Idiomas soportados | no disponibles (los tags apuntan a contenido técnico en inglés/CLI) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Gemma 4 con 26B parámetros totales y 4B activos por token. Sobre él se aplicó un ajuste fino LoRA (adaptador PEFT publicado como `flintglass/Gemma-4-26B-A4B-PrismAwk`) y después se convirtió a GGUF con cuantización `Q4_K_M`. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá del corpus citado.

La innovación clave del proceso es la verificación por ejecución: cada script de Bash + `awk`/`sed` no interactivo se ejecuta en un directorio temporal aislado contra ficheros de entrada visibles y ocultos adversarios, cubriendo agregación de logs, uniones multi-fichero, extracción de rangos con estado, normalización CSV/TSV, transformaciones con expresiones regulares, uso del hold-space y bifurcaciones de `sed`, reordenación de columnas, deduplicación y estadísticas en streaming. La selección del checkpoint se hizo estrictamente sobre validación (`best_epoch=2`). El corpus se sintetizó con profesores Apache-2.0 (Gemma-4-26B-A4B-IT y GPT-OSS-120B) y se validó con GNU `awk` y `sed`.

## Capacidades

- Generación de scripts de `awk`, `sed` y Bash para procesamiento de texto, logs, CSV/TSV y streaming de datos.
- Ejecución verificada: los scripts generados han sido probados en entornos con ficheros visibles y ocultos, lo que reduce errores de sintaxis y semántica en pipelines reales.
- Modo conversacional (tag `conversational`), adecuado para interacción multi-turno sobre tareas de CLI.
- Salidas más concisas que el modelo base: reducción del 51,7% en tokens medios de salida.
- Soporte de despliegue mediante llama.cpp y Ollama, además de endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades de visión, audio o razonamiento extendido (modo think): no disponibles (heredadas del base, pero sin datos específicos del ajuste).

## Casos de uso

- Agregación de logs en producción: generar scripts de `awk` que sumen, agrupen y filtren métricas de ficheros de log rotados; la verificación por ejecución reduce el riesgo de scripts que fallen en campos separados por delimitadores irregulares.
- Normalización de CSV/TSV en pipelines de ingesta: producir comandos de `awk`/`sed` para reordenar columnas, deduplicar filas y convertir separadores, tarea típica en ETL ligero sin dependencias externas.
- Extracción con estado sobre streams de texto: construir scripts con rangos `awk` y hold-space de `sed` para capturar bloques entre marcadores (por ejemplo, errores multi-línea), un patrón difícil para modelos generalistas.
- Automatización de operaciones de sistema en CI/CD: generar snippets de Bash + `sed` para reescribir ficheros de configuración y filtrar salidas de herramientas, con scripts más cortos (402 tokens medios frente a 832 del base).
- Asistente de administración de sistemas en local: desplegado con Ollama en una estación de trabajo para resolver consultas interactivas sobre procesamiento de texto en máquinas sin acceso a internet.
- Limpieza y auditoría de registros de seguridad: scripts de filtrado y correlación por expresiones regulares sobre múltiples ficheros, ejecutados en directorios temporales antes de aplicar en producción.

## Benchmarks y rendimiento

Datos del banco `hard_test` (n=500, condición idéntica para base y modelo ajustado). Los resultados son los reportados por el autor en la model card; el corpus es sintético y las pruebas se aislaron de red y terminal interactiva.

| Modelo | All-Awk Pass@1 | Hygiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismAwk (26B-A4B MoE) | 80,00% | 94,4% | 81,0% | 80,0% | 402,4 |
| Qwen3.8-27B | 79,40% | 92,2% | 80,8% | 79,4% | 396,9 |
| Gemma-4-31B-IT | 76,80% | 95,4% | 78,2% | 76,8% | 374,2 |
| Qwen3.6-35B-A3B | 72,80% | 89,4% | 74,2% | 72,8% | 446,9 |
| Gemma-4-26B-A4B-IT (base idéntico) | 72,20% | 88,6% | 73,2% | 72,2% | 832,6 |
| DeepSeek-V3.2 | 71,20% | 96,2% | 73,6% | 71,2% | 360,0 |
| GPT-OSS-120B | 61,80% | 91,4% | 63,6% | 61,8% | 557,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM aproximada: con `Q4_K_M` el peso ocupa 15,64 GB; para inferencia con contexto 8192 conviene disponer de 18-20 GB de VRAM libres, o de RAM en modo offload parcial con llama.cpp.
- GPU recomendadas: A100 40GB, H100, RTX A6000 (48GB) o RTX 4090 (24GB) para mantener todo en VRAM con contexto 8K; una RTX 3090/4080/4090 con cuantización Q4_K_M ajusta pero el margen es escaso.
- Cabe en GPU de consumo como la RTX 4090, 3090 o 4080 (24GB/16GB respectivamente con offload) gracias a que solo 4B de parámetros están activos por token, lo que reduce el coste de cómputo.
- Opciones de despliegue: `llama-server` (ejemplo en la card: `llama-server -hf flintglass/Gemma-4-26B-A4B-PrismAwk-GGUF:Q4_K_M --port 8080 -c 8192`), Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismAwk-GGUF:Q4_K_M`), y compatibilidad con endpoints OpenAI-like según el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 en hard_test | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismAwk (este) | 25,2B totales / 4B activos | no disponible | 80,00% | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Gemma-4-26B-A4B-IT (base) | 25,2B totales / 4B activos | no disponible | 72,20% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 76,80% | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 79,40% | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | 72,80% | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 61,80% | no disponible | Hugging Face |

La ventaja frente al base es de +7,8 puntos en Pass@1 y una reducción del 51,7% en tokens de salida, lo que lo coloca ligeramente por encima de Qwen3.8-27B y por delante de Gemma-4-31B-IT en esta tarea concreta.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se centra en `awk`, `sed` y Bash sobre texto local; su rendimiento en tareas generales (código no-shell, matemáticas, razonamiento abierto) no está documentado y probablemente sea igual o inferior al del base.
- Los benchmarks son sintéticos y autocontenidos: procesan ficheros en directorios temporales aislados, sin red ni terminal interactiva; el rendimiento en entornos reales con dependencias externas puede diferir.
- Corpus generado con profesores Apache-2.0 y validado con GNU `awk` y `sed`; variaciones de implementación (mawk, busybox, BSD) no están cubiertas.
- Riesgo de alucinación inherente a modelos de lenguaje: scripts puede que aparezcan sintácticamente correctos pero con lógica incorrecta en casos límite; se recomienda ejecutarlos en sandbox antes de aplicarlos.
- Idiomas: no hay datos sobre soporte multilingüe específico del ajuste; el corpus es exclusivamente técnico y probablemente en inglés.
- Licencia Apache-2.0 sin restricciones conocidas de uso comercial, pero el autor no detalla potenciales implicaciones de los profesores usados en la síntesis.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: modelo recién publicado sin validación comunitaria independiente.
- Contexto máximo no documentado; el ejemplo de despliegue usa 8192 tokens.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAwk-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAwk
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset: https://huggingface.co/datasets/flintglass/PrismAwk-Hard-Corpus
