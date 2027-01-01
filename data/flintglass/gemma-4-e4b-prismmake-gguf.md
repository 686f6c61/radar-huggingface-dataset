# flintglass/Gemma-4-E4B-PrismMake-GGUF

## Resumen

Gemma-4-E4B-PrismMake es un ajuste fino (LoRA PEFT, empaquetado en GGUF) de google/gemma-4-e4b-it, publicado por el usuario flintglass, especializado en la generación y corrección de ficheros GNU Make 4.3 para sistemas de construcción (build systems). El problema que aborda es concreto: los modelos generalistas producen Makefiles que a menudo fallan en aspectos sutiles (reglas de patrón, variables automáticas, prerequisitos order-only, reconstrucciones incrementales, VPATH, etc.). Este modelo se entrena y evalúa ejecutando cada Makefile generado contra GNU Make 4.3 real en espacios de trabajo aislados, incluyendo fixtures adversarios ocultos.

El modelo parte de la familia Gemma 4 en su variante E4B (edge, orientada a dispositivos y despliegue local), con unos 7.463.013.674 parámetros de pesos completos según los metadatos del Hub y un repositorio de 5,3 GB que contiene el fichero cuantizado GEM-4-E4B-PrismMake-Q4_K_M.gguf (4,94 GB). La relevancia actual radica en que, con una huella de 4,94 GB y licencia Apache-2.0, un operador puede desplegar localmente un asistente de Makefiles que, según las cifras publicadas por el autor, pasa del 62,20 % al 81,20 % de Pass@1 en el conjunto hard_test (n=500), igualando a modelos mucho mayores como Gemma-4-31B-IT (81,00 %) o GPT-OSS-120B (81,00 %) y reduciendo el número medio de tokens generados en un 40,4 %.

La ficha se apoya exclusivamente en la información publicada en el Hub y en la model card; cualquier dato ausente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/gemma-4-e4b-it; no se detalla en la model card) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el example de llama-server usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); adaptador LoRA PEFT en flintglass/Gemma-4-E4B-PrismMake |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base google/gemma-4-e4b-it; la model card no describe capas, mecanismos de atención ni detalles del tokenizer. Sobre ese base se aplica un ajuste fino con adaptadores PEFT LoRA, publicado por separado en flintglass/Gemma-4-E4B-PrismMake y exportado a GGUF en el formato Q4_K_M. El dataset de entrenamiento es sintético: flintglass/PrismMake-Hard-Corpus, generado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en vivo con GNU Make 4.3 sobre pares de espacios de trabajo visibles y ocultos.

La innovación metodológica es el bucle de verificación de ejecución: cada Makefile propuesto se ejecuta realmente con GNU Make 4.3 y se comprueba frente a fixtures visibles y adversarios ocultos que cubren reglas de patrón, variables automáticas ($@, $<, $^), prerequisitos order-only (|), objetivos .PHONY, reconstrucciones incrementales y comprobaciones de "up-to-date", .ONESHELL, VPATH y builds por directorios con ficheros stamp, sobrescrituras de variables (?=, variables específicas de objetivo) y limpieza con clean. La selección de checkpoint se hizo únicamente con el conjunto de validación (best_epoch=2). No se especifica en la información disponible el número de tokens de entrenamiento, la mezcla exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación y corrección de Makefiles compatibles con GNU Make 4.3, con verificación de ejecución real frente a workspaces visibles y ocultos.
- Dominio de mecanismos avanzados de Make: reglas de patrón, variables automáticas ($@, $<, $^), prerequisitos order-only, .PHONY, .ONESHELL, VPATH y builds con ficheros stamp.
- Reconstrucción incremental y comprobaciones de actualización (up-to-date), además de variables con sobrescritura (?=) y variables específicas de objetivo.
- Higiene de objetivos, incluida la regla clean (tasa de higiene reportada del 99,2 %).
- Reducción del verbo: los outputs generados pasan de 576,7 a 344,0 tokens de media en hard_test (-40,4 %).
- Uso conversacional: el Hub etiqueta el modelo como conversational y endpoints_compatible.
- Despliegue local con llama.cpp y Ollama (los fragmentos de uso están en la model card).
- Detección de errores en Makefiles existentes mediante ejecución: el modelo se entrenó para producir recetas que pasan la ejecución de GNU Make, lo que se traduce en correcciones más fiables en CI.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación de Makefiles para proyectos C/C++ en pipelines de CI/CD: el modelo puede recibir la estructura del repositorio y las dependencias y devolver un Makefile que se valida ejecutando make en una imagen de build; el ajuste en verificación de ejecución reduce el ciclo de fallos y la tasa de re-trabajo respecto al base (62,20 % → 81,20 % de Pass@1).
- Migración y reparación de Makefiles heredados: se puede usar para diagnosticar y reescribir reglas defectuosas (reglas de patrón, prerequisitos order-only, variables específicas de objetivo) en proyectos existentes, ejecutando make en un workspace aislado antes de aplicar el parche.
- Asistente local en estaciones de trabajo de desarrolladores: con 4,94 GB de peso en Q4_K_M se puede servir con llama-server o Ollama en un portátil o una máquina sin GPU dedicada, útil en entornos con restricciones de red o de confidencialidad.
- Documentación y explicación de sistemas de build: el modelo puede explicar por qué una regla provoca reconstrucciones innecesarias o por qué falla el up-to-date en un árbol VPATH concreto, apoyándose en el análisis de reglas y timestamps.
- Integración en revisión de código (pull requests): un bot puede generar o verificar el Makefile de un PR ejecutando make en un contenedor y publicar un comentario con las correcciones propuestas (la model card indica que los benchmarks son autocontenidos, sin descargas de red).
- Generación de plantillas de build para proyectos Linux/DevOps: con Make como capa de orquestación en scripts de CI y tareas de empaquetado, el modelo puede proponer plantillas con objetivos .PHONY, clean y variables con ?= aptas para ficheros de configuración de entorno.
- Evaluación interna de calidad de modelos: el conjunto de evaluación hard_test (n=500) y el corpus sintético sirven como referencia para comparar modelos frente a GNU Make real, lo que permite a equipos de plataforma fijar un benchmark reproducible.

## Benchmarks y rendimiento

La model card publica resultados en hard_test (n=500) con espacios de trabajo visibles y ocultos, comparando el modelo base con el ajustado y con modelos de referencia:

| Modelo | All-Make Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 86,00 % | 99,2 % | 90,0 % | 86,0 % | 397,0 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 81,40 % | 98,8 % | 84,6 % | 81,4 % | 367,6 |
| flintglass/Gemma-4-E4B-PrismMake (E4B Edge) | 81,20 % | 99,2 % | 83,4 % | 81,2 % | 344,0 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 81,00 % | 100,0 % | 84,4 % | 81,0 % | 386,1 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 81,00 % | 99,2 % | 84,8 % | 81,0 % | 673,0 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 79,40 % | 98,8 % | 83,2 % | 79,4 % | 485,1 |
| Base idéntico (google/gemma-4-e4b-it) | 62,20 % | 99,0 % | 63,6 % | 62,2 % | 576,7 |

Resumen de la mejora respecto al base: +19,00 puntos en All-Make Pass@1 (62,20 % → 81,20 %), +19,8 puntos en visible (63,6 % → 83,4 %), +19,0 puntos en oculto (62,2 % → 81,2 %) y -40,4 % de tokens medios (576,7 → 344,0). No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q4_K_M ocupa 4,94 GB, por lo que se necesita espacio para los pesos (del orden de 5,0 GB en GPU) más el contexto KV; el example de la model card usa -c 8192.
- GPU recomendadas (estimación orientativa a partir del tamaño del fichero, no publicada en la model card): cualquier GPU con 8 GB de VRAM o más para Q4_K_M (RTX 3060/4060/4070, RTX 4090 si se busca margen); en servidor, A100/H100 no son necesarias, una L4 o A10 bastarían.
- Uso en consumer GPU: sí. Con 4,94 GB de artefacto cabe en tarjetas de 8, 12, 16 y 24 GB con margen para el contexto; también es ejecutable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server -hf ...:Q4_K_M --port 8080 -c 8192), Ollama (ollama run hf.co/...:Q4_K_M). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El único dato indirecto de coste es la longitud media de salida (344,0 tokens por respuesta en hard_test), que reduce el tiempo de generación frente al base (576,7 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Make Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/Gemma-4-E4B-PrismMake | 7,46 B (pesos del Hub) | no disponible | 81,20 % | Apache-2.0 | GGUF en el Hub; LoRA PEFT |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | 62,20 % | no disponible en la info |
| google/gemma-4-31b-it | no disponible | no disponible | 81,00 % | no disponible en la info |
| deepseek/deepseek-v3.2 | no disponible | no disponible | 86,00 % | no disponible en la info |
| openai/gpt-oss-120b | no disponible | no disponible | 81,00 % | no disponible en la info |
| qwen/qwen3.8-27b | no disponible | no disponible | 81,40 % | no disponible en la info |

La comparativa se limita al dominio evaluado (Make). En tamaño, el PrismMake es el menor de la tabla (7,46 B de pesos) y aun así se sitúa a la altura de modelos de 27 B a 120 B en Pass@1, lo que subraya el efecto del ajuste sobre un dominio estrecho.

## Limitaciones y advertencias

- Dominio estrecho: el ajuste está orientado a GNU Make 4.3; no hay evidencia de que sus capacidades generales de conversación, razonamiento o código fuera de Make no se degraden o se hayan mantenido. No disponible información sobre evaluación en tareas generales.
- Sesgos: no disponibles en la información proporcionada (el base es Gemma 4, cuyos sesgos no se detallan en la model card).
- Riesgo de alucinación: las métricas publicadas son de generación verificada por ejecución; aun así, un 18,8 % de las pruebas de hard_test no pasan, por lo que en producción los Makefiles generados deben ejecutarse en un contenedor antes de fusionarse.
- Evaluación autocontenida: la model card declara que los benchmarks usan espacios de trabajo GNU Make locales (tabs, reglas de patrón, rebuilds incrementales, ficheros stamp, variables específicas de objetivo) sin descargas de red ni registros remotos de artefactos; proyectos con dependencias de red o toolchains complejos pueden quedar fuera de la distribución de evaluación.
- Corpus sintético: el entrenamiento se realizó sobre un corpus generado por profesores (Gemma-4-26b-a4b-it, gpt-oss-120b) y verificado con GNU Make 4.3; puede heredar patrones de los profesores o un sesgo hacia los estilos de Makefile que produce el corpus.
- Licencia: Apache-2.0 para el ajuste, pero la model card no especifica condiciones adicionales heredadas del base google/gemma-4-e4b-it; conviene revisar la licencia del modelo base antes de uso comercial. El propio autor declara "100 % Apache-2.0".
- Idiomas: no disponible; no se confirma soporte multilingüe ni del castellano.
- Trazabilidad y madurez: el repositorio se creó y actualizó el 2027-01-01, con 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado en el Hub; el modelo no ha sido validado por terceros.
- No se documentan capacidades de tool calling, agentes ni visión; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismMake-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/Gemma-4-E4B-PrismMake
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMake-Hard-Corpus
- Fichero GGUF: Gemma-4-E4B-PrismMake-Q4_K_M.gguf (4,94 GB)
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la información disponible.
