# flintglass/PrismAwk-4B-GGUF

## Resumen

PrismAwk-4B-GGUF es la version cuantizada en formato GGUF del modelo ajustado por flintglass, un especialista en procesamiento de flujos Unix y logs mediante `awk` y `sed`. Se trata de un fine-tuning LoRA en version Wave 65 sobre el modelo base Qwen/Qwen3.5-4B, con 4.205.751.296 parametros totales y una licencia Apache-2.0. El modelo esta disenado para generar scripts de Bash no interactivos centrados en `awk` y `sed` que sean ejecutables y verificables, no solo sintacticamente plausibles.

El problema que resuelve es concreto: los modelos generalistas cometen errores frecuentes al escribir scripts de procesamiento de texto para Linux (manejo de espacios en `sed`, holds spaces, joins multi-fichero, extraccion de rangos con estado, normalizacion CSV/TSV), y fracasan cuando se evaluan contra ficheros de entrada ocultos que no han visto. PrismAwk-4B se entrena y evalua ejecutando cada script en directorios temporales aislados contra ficheros visibles y adversariales ocultos, lo que eleva su tasa de exito Pass@1 en la tarea "All-Awk" del 51,60% del modelo base al 75,60%.

Es relevante ahora porque demuestra que un modelo de 4B puede acercarse al rendimiento de modelos de 27B-120B en una tarea de sistema especifica mediante datos sinteticos verificados por ejecucion, y porque su empaquetado en GGUF (Q4_K_M, 2,55 GB) lo hace desplegable en hardware de consumo con `llama.cpp` u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning LoRA sobre Qwen/Qwen3.5-4B; detalles de la arquitectura base no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado: `PrismAwk-4B-Q4_K_M.gguf`, 2,55 GB) |
| Idiomas soportados | no disponible (tags de especialidad en ingles/CLI; idiomas del modelo base no declarados) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (version cuantizada del adaptador LoRA publicado en `flintglass/PrismAwk-4B`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante un adaptador PEFT LoRA, del que se publica ademas la version GGUF cuantizada a Q4_K_M. El entrenamiento se realizo exclusivamente sobre el dataset sintetico `flintglass/PrismAwk-Hard-Corpus`, generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y verificado mediante ejecucion real con GNU `awk` y `sed` sobre fixtures de ficheros visibles y ocultos. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacable es la metodologia de verificacion por ejecucion ("execution-verified"): cada script Bash no interactivo con `awk`/`sed` se ejecuta en un directorio temporal aislado contra ficheros de entrada visibles y contra ficheros ocultos adversariales, cubriendo agregacion de logs, joins multi-fichero, extraccion de rangos con estado, normalizacion CSV/TSV, transformaciones con regex, hold space y branching de `sed`, reordenacion de columnas, deduplicacion y estadisticas en streaming. La seleccion de checkpoint se hizo de forma estricta solo con el conjunto de validacion (`best_epoch=2`), sin que se indique en la informacion disponible el rango de aprendizaje ni los hiperparametros del LoRA.

## Capacidades

- Generacion de scripts de Bash no interactivos centrados en `awk` y `sed` para procesamiento de texto y logs en Unix/Linux.
- Transformaciones con regex y `sed` avanzado, incluidos hold space, branching y sustituciones complejas.
- Agregacion de logs, joins entre multiples ficheros, extraccion de rangos con estado y estadisticas en streaming.
- Normalizacion de CSV/TSV, reordenacion de columnas y deduplicacion.
- Generacion de codigo orientada a ejecucion verificable contra ficheros de entrada, no solo a correccion sintactica.
- Soporte conversacional (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en `llama.cpp` y Ollama.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles de forma declarada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Procesamiento de logs en pipelines de operaciones: el modelo puede generar comandos `awk` que agreguen y filtren logs por campos, rangos de fecha o patrones regex, ejecutables directamente en produccion; su ventaja es que fue entrenado contra ficheros ocultos adversariales, lo que reduce el riesgo de scripts que solo funcionan con el ejemplo del prompt.
- Normalizacion de CSV y TSV en ingestion de datos: generacion de scripts `awk`/`sed` que reordenen columnas, limpien espacios, unifiquen delimitadores y deduzcan duplicados en flujos de datos heterogeneos antes de cargarlos en un almacen.
- Extraccion de rangos con estado sobre ficheros de telemetria: por ejemplo, generar scripts que extraigan bloques comprendidos entre marcas de inicio y fin, utiles en parseo de informes, certificados o volcados de configuracion.
- Joins entre multiples ficheros de log o tablas para informes ad-hoc: el modelo puede producir un script de una sola pasada con `awk` que cruce dos ficheros por clave sin depender de herramientas externas, lo que simplifica la ejecucion en entornos restringidos.
- Automatizacion de tareas de DevOps en contenedores: al ser un GGUF de 2,55 GB desplegable con `llama-server` u Ollama, puede ejecutarse en el propio nodo de build o en un runner modesto para generar o revisar comandos de mantenimiento.
- Asistente local de CLI para desarrolladores: integrado en un editor o terminal (por ejemplo, via `llama.cpp` con la API de endpoints compatibles), ofrece sugerencias de `awk`/`sed` sin salida de red, util en entornos aislados donde no se puede consultar un servicio en la nube.
- Revision de scripts existentes en repositorios de infraestructura: el modelo puede reescribir `sed` fragiles en `awk` o anadir manejo explicito de campos, aprovechando que fue entrenado contra casos adversariales para detectar fallos de citacion y de escapes.

## Benchmarks y rendimiento

| Modelo | All-Awk Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B | 79,40% | 92,2% | 80,8% | 79,4% | 396,9 |
| Gemma-4-31B-IT | 76,80% | 95,4% | 78,2% | 76,8% | 374,2 |
| PrismAwk-4B (4B Edge) | 75,60% | 93,8% | 76,8% | 75,6% | 394,2 |
| Qwen3.6-35B-A3B | 72,80% | 89,4% | 74,2% | 72,8% | 446,9 |
| DeepSeek-V3.2 | 71,20% | 96,2% | 73,6% | 71,2% | 360,0 |
| GPT-OSS-120B | 61,80% | 91,4% | 63,6% | 61,8% | 557,9 |
| Qwen/Qwen3.5-4B (base identico) | 51,60% | 89,2% | 52,2% | 51,6% | 363,6 |

Resultados de `hard_test` con n=500, comparando el modelo base y el ajustado con una configuracion identica. Mejoras declaradas: +24,00 puntos en All-Awk Pass@1, y una reduccion del 8,4% en tokens de salida promedio (363,6 a 394,2 en la tabla, segun se cita en la model card). La metrica "Hygiene" no define su calculo en la informacion disponible. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0-3,5 GB con la cuantizacion Q4_K_M (2,55 GB de pesos + overhead de contexto y calculo en `llama.cpp`).
- GPU recomendadas: adecuado para cualquier GPU con 4 GB o mas de VRAM; funciona con RTX 3060 12GB, RTX 4070, RTX 4090 y, para mayor margen de contexto, A10G, L4, A100 o H100. En GPU de gama baja con 4 GB (por ejemplo, GTX 1650) el margen es reducido al aumentar el contexto.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas con Q4_K_M, y en CPU con RAM suficiente (2,55 GB de pesos mas el overhead).
- Opciones de despliegue: `llama.cpp` mediante `llama-server -hf flintglass/PrismAwk-4B-GGUF:Q4_K_M --port 8080 -c 8192`, y Ollama mediante `ollama run hf.co/flintglass/PrismAwk-4B-GGUF:Q4_K_M`. No se ha confirmado soporte en TGI ni en vLLM para el formato GGUF concreto en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El ejemplo de despliegue fija el contexto en 8192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | All-Awk Pass@1 | Visible / Hidden | Avg Tokens | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| PrismAwk-4B (este modelo) | 4,2B | 75,60% | 76,8% / 75,6% | 394,2 | Apache-2.0 | GGUF + LoRA en Hugging Face |
| Qwen/Qwen3.5-4B (base identico) | 4,2B | 51,60% | 52,2% / 51,6% | 363,6 | no disponible en la informacion proporcionada | Hugging Face |
| Qwen3.8-27B | 27B (aprox.) | 79,40% | 80,8% / 79,4% | 396,9 | no disponible | referencia de la model card |
| Gemma-4-31B-IT | 31B (aprox.) | 76,80% | 78,2% / 76,8% | 374,2 | no disponible | referencia de la model card |
| Qwen3.6-35B-A3B | 35B totales / 3B activos (segun nombre) | 72,80% | 74,2% / 72,8% | 446,9 | no disponible | referencia de la model card |

PrismAwk-4B supera a modelos mucho mayores en la tarea especifica All-Awk (Qwen3.6-35B-A3B y DeepSeek-V3.2), se situa por debajo de Qwen3.8-27B y Gemma-4-31B-IT por menos de 2-5 puntos, y lo hace con alrededor de una septima parte de los parametros de un 27B. No hay en la informacion disponible comparativas con otros modelos de 4B especializados en `awk`/`sed`.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al estar entrenado exclusivamente sobre un corpus sintetico de scripts Unix, puede favorecer un estilo de solucion (`awk` en una sola pasada) frente a alternativas validas, y no se informa de evaluaciones de sesgo en dominios linguisticos.
- Riesgo de alucinacion: aunque la verificacion por ejecucion reduce el sesgo a errores ejecutables, no lo elimina. Las tareas fuera de su dominio (por ejemplo, programacion general o consultas de sistema que requieran red) no se han evaluado y ofrecen el perfil de fiabilidad de un modelo de 4B.
- Limitaciones de contexto o idioma: la longitud de contexto del modelo base y los idiomas soportados no estan indicados en la informacion disponible; el ejemplo de despliegue usa 8192 tokens de contexto.
- Restricciones de licencia: el modelo y el dataset se declaran 100% Apache-2.0, con lo que no se identifican restricciones de uso comercial en la informacion proporcionada; conviene revisar ademas los terminos del modelo base Qwen/Qwen3.5-4B, cuyo detalle de licencia no se incluye en la model card.
- Caveats para produccion: los benchmarks se realizaron con fixtures sinteticos autocontenidos en directorios temporales aislados, sin red externa ni dependencia de terminal interactiva; el rendimiento en entornos reales con `awk` no GNU, busybox, `mawk`, `gawk --posix`, locales no estandar o ficheros de gran tamano puede diferir. No se dispone de datos sobre el comportamiento con prompts adversarios de seguridad o con instrucciones inyectadas.
- La version GGUF publicada solo existe en cuantizacion Q4_K_M; si se necesita mayor fidelidad numerica o menor huella, no consta otro tipo de cuantizacion en el repositorio.
- El modelo se publica como GGUF y como LoRA; no se publica el merged completo en `safetensors` en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismAwk-4B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismAwk-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAwk-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Profesores utilizados en la generacion sintetica: https://huggingface.co/google/gemma-4-26b-a4b-it y https://huggingface.co/openai/gpt-oss-120b
- Uso con `llama.cpp`: `llama-server -hf flintglass/PrismAwk-4B-GGUF:Q4_K_M --port 8080 -c 8192`
- Uso con Ollama: `ollama run hf.co/flintglass/PrismAwk-4B-GGUF:Q4_K_M`
