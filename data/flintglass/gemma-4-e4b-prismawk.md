# flintglass/Gemma-4-E4B-PrismAwk

## Resumen

Gemma-4-E4B-PrismAwk es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base google/gemma-4-e4b-it. Está especializado en procesamiento de flujos Unix, konkretamente en la generación de scripts de awk y sed para entornos Linux, DevOps y CLI. El adaptador se entrenó sobre el corpus sintético flintglass/PrismAwk-Hard-Corpus, donde cada script no interactivo de Bash con awk y sed se ejecuta en vivo dentro de directorios temporales aislados contra ficheros de entrada tanto visibles como ocultos adversariales.

El modelo resuelve un problema muy concreto: la generación fiable de comandos awk y sed para tareas de agregación de logs, unión de múltiples ficheros, extracción de rangos con estado, normalización CSV/TSV, transformaciones con expresiones regulares, uso delta hold-space y branching de sed, reordenación de columnas, deduplicación y estadísticas en streaming. Es relevante porque demuestra que un adaptador LoRA de bajo coste sobre un modelo edge de 4B parámetros puede alcanzar un 74,20% de Pass@1 en una tarea de ejecución verificada, superando al modelo base (39,60%) y acercándose a modelos de 27B-31B parámetros.

El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache-2.0, con una versión GGUF Q4_K_M independiente de 4,94 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre google/gemma-4-e4b-it |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es un E4B, 4B efectivos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repositorio separado (4,94 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en flintglass/Gemma-4-E4B-PrismAwk-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (biblioteca PEFT) sobre el checkpoint google/gemma-4-e4b-it. El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismAwk-Hard-Corpus, generado mediante profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en vivo con GNU awk y sed sobre fixtures de ficheros visibles y ocultos. La selección de checkpoint fue estricta, solo sobre validación, con best_epoch=2. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el pipeline de verificación por ejecución real: cada script no interactivo se ejecuta en directorios temporales aislados contra entradas ocultas adversariales, lo que produce un ajuste orientado a la corrección funcional y no solo a la coincidencia superficial.

## Capacidades

- Generación de scripts awk y sed no interactivos para procesamiento de flujos Unix.
- Agregación de logs, unión de múltiples ficheros, extracción de rangos con estado.
- Normalización de ficheros CSV y TSV, reordenación de columnas y deduplicación.
- Transformaciones con expresiones regulares, uso de hold-space y branching en sed.
- Estadísticas en streaming sobre entradas de texto.
- Ejecución verificada: el entrenamiento está alineado con la corrección funcional frente a ficheros visibles y ocultos.
- Reducción de verbosidad: el modelo genera una media de 395,6 tokens de salida frente a los 719,2 del modelo base (reducción del 45,0%).
- No se ha documentado en la información disponible soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modo de visión o audio.

## Casos de uso

- Higiene y parseo de logs en producción: el modelo genera pipelines awk y sed para filtrar, agregar y normalizar logs de servidor en directorios temporales aislados, aprovechando la verificación por ejecución del entrenamiento para reducir scripts que fallan en entradas inesperadas.
- Procesamiento ETL ligero en pipelines CI/CD: scripts de normalización CSV/TSV, reordenación de columnas y deduplicación ejecutables sin dependencias externas más allá de GNU awk y sed.
- Automatización DevOps en shells no interactivos: generación de comandos de extracción de rangos con estado y agregación multi-fichero para tareas de mantenimiento programado.
- Análisis de logs en entornos edge y contenedores: al ser un adaptador sobre un modelo E4B con versión GGUF Q4_K_M de 4,94 GB, puede desplegarse en máquinas con recursos limitados donde modelos de 27B-31B no caben.
- Validación de expresiones regulares y transformaciones sed: el modelo produce transformaciones con hold-space y branching verificadas contra entradas ocultas adversariales, útil para migrar scripts heredados.
- Estadísticas en streaming sobre ficheros grandes: generación de one-liners de awk para calcular métricas sin cargar el fichero completo en memoria.
- Asistente de CLI para desarrolladores: integración en herramientas de terminal que sugieren comandos awk y sed verificables, con salida más corta que el modelo base (395,6 frente a 719,2 tokens de media).

## Benchmarks y rendimiento

| Modelo | All-Awk Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B (qwen/qwen3.8-27b) | 79,40% | 92,2% | 80,8% | 79,4% | 396,9 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 76,80% | 95,4% | 78,2% | 76,8% | 374,2 |
| flintglass/Gemma-4-E4B-PrismAwk (E4B Edge) | 74,20% | 93,4% | 76,2% | 74,2% | 395,6 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 72,80% | 89,4% | 74,2% | 72,8% | 446,9 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 71,20% | 96,2% | 73,6% | 71,2% | 360,0 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 61,80% | 91,4% | 63,6% | 61,8% | 557,9 |
| Identical Base (google/gemma-4-e4b-it) | 39,60% | 76,4% | 39,8% | 39,6% | 719,2 |

Datos de hard_test con n=500 comparando base idéntico y modelo entrenado. Mejora de +34,60 puntos en All-Awk Pass@1 y reducción del 45,0% en tokens de salida medios. Los benchmarks son autocontenidos sobre fixtures locales de texto y logs en directorios temporales aislados, sin E/S de red externa ni dependencias de terminal interactiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio del adaptador LoRA ocupa 0,3 GB. La versión GGUF Q4_K_M independiente ocupa 4,94 GB.
- GPU recomendadas: no disponible; por el tamaño del modelo base (E4B) y la cuantización Q4_K_M, es desplegable en GPUs consumer con al menos 6-8 GB de VRAM, aunque el dato no está confirmado en la información proporcionada.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más usando la versión GGUF Q4_K_M, si bien no se especifica la lista concreta de modelos.
- Opciones de despliegue: llama.cpp y Ollama mediante la versión GGUF Q4_K_M (flintglass/Gemma-4-E4B-PrismAwk-GGUF); PEFT para cargar el adaptador LoRA sobre google/gemma-4-e4b-it. No se documentan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Awk Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismAwk | E4B (adaptador LoRA sobre 4B efectivos) | No disponible | 74,20% | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Gemma-4-31B-IT | 31B | No disponible | 76,80% | No disponible en la información | No disponible en la información |
| Qwen3.8-27B | 27B | No disponible | 79,40% | No disponible en la información | No disponible en la información |
| Qwen3.6-35B-A3B | 35B (A3B) | No disponible | 72,80% | No disponible en la información | No disponible en la información |
| DeepSeek-V3.2 | No disponible | No disponible | 71,20% | No disponible en la información | No disponible en la información |
| GPT-OSS-120B | 120B | No disponible | 61,80% | No disponible en la información | No disponible en la información |
| google/gemma-4-e4b-it (base) | E4B | No disponible | 39,60% | No disponible en la información | Hugging Face |

La comparativa de parámetros, contexto, rendimiento y licencia solo está completa para los datos aportados en la model card; el resto de celdas se marca como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un adaptador entrenado sobre un corpus sintético de awk/sed, su dominio está fuertemente sesgado hacia tareas de procesamiento Unix.
- Riesgo de alucinación: el modelo base Gemma-4-E4B mantiene su riesgo de alucinación fuera del dominio de awk y sed; el ajuste LoRA no lo elimina en tareas generales.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; no obstante, los profesores usados en la síntesis del corpus (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) declaran licencia Apache-2.0 según la model card.
- Caveat para producción: los benchmarks son autocontenidos sobre fixtures locales sin E/S de red externa ni terminal interactiva; el rendimiento real en entornos con dependencias externas, entradas malformadas o herramientas distintas de GNU awk/sed no está validado.
- El aviso de la model card indica que los scripts se ejecutan en directorios temporales aislados; en producción conviene mantener aislamiento equivalente al ejecutar scripts generados.
- La versión GGUF Q4_K_M es un repositorio separado y su calidad frente al adaptador PEFT en precisión completa no está cuantificada en la información disponible.

## Enlaces

- Hugging Face (adaptador PEFT): https://huggingface.co/flintglass/Gemma-4-E4B-PrismAwk
- Hugging Face (GGUF Q4_K_M): https://huggingface.co/flintglass/Gemma-4-E4B-PrismAwk-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAwk-Hard-Corpus
