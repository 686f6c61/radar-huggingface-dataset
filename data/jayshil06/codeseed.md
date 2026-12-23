# jayshil06/CodeSeed

## Resumen

CodeSeed es un modelo de lenguaje experimental orientado a generación de código Python, desarrollado por el usuario Jayshil06 y publicado en Hugging Face. Se trata de un Transformer pequeño entrenado desde cero en CPU, con 6,37 millones de parámetros, seis capas, ocho cabezas de atención y una anchura de 256 dimensiones. Forma parte de un proyecto mayor (CodeSeed CLI) pensado como asistente de programación para la terminal.

El modelo no está pensado para ser usado de forma aislada mediante la librería `transformers`: los pesos son personalizados de PyTorch y requieren la CLI propia del proyecto, que descarga los archivos la primera vez y después funciona sin conexión. El repositorio incluye además un tokenizador BPE a nivel de byte con 6.144 tokens, un pequeño modelo clasificador de intención, un decodificador auxiliar y un fichero `references.jsonl` con ejemplos de código enlazados a sus fuentes.

Su relevancia es principalmente didáctica y experimental: demuestra que es posible entrenar un asistente de código funcional para tareas cortas en hardware muy limitado, aunque con capacidades muy restringidas y sin resultados de benchmarks estándar publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parámetros totales | 6,37 millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 posiciones |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch personalizado (`transformer.pt`, `language.bin`, `weights.bin`); no compatible con `transformers` |

## Arquitectura y entrenamiento

CodeSeed es un Transformer de tipo decoder con seis capas, ocho cabezas de atención y dimensión de modelo de 256, con una ventana máxima de 256 posiciones. Usa un tokenizador BPE a nivel de byte con un vocabulario de 6.144 tokens.

El entrenamiento se realizó desde cero en CPU, sobre ejercicios locales de Python junto con funciones y cambios de código extraídos de 16 proyectos open source. No se ha documentado en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal.

El repositorio incluye componentes auxiliares: un pequeño modelo de reconocimiento del tipo de petición (`language.bin`), un decodificador previo usado como ayuda (`weights.bin`) y un fichero `references.jsonl` con ejemplos de código buscables y enlazados a sus fuentes.

## Capacidades

- Generación de texto y código Python para tareas cortas.
- Reconocimiento del tipo de petición mediante el modelo auxiliar incluido.
- Búsqueda de ejemplos de código en `references.jsonl` como apoyo a la generación.
- Funcionamiento offline a través de la CLI de CodeSeed.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés en la documentación, aunque genera código Python.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente de terminal para tareas cortas de Python: el modelo está diseñado para responder a peticiones breves (menos de 80 tokens) desde la CLI, generando fragmentos de código o cambios sencillos sin salir del entorno local.
- Autocompletado y sugerencias en scripts pequeños: gracias a su ventana de 256 posiciones y a su entrenamiento sobre funciones de proyectos open source, puede proponer funciones o fragmentos para ejercicios y utilidades de pocas líneas.
- Apoyo educativo en aprendizaje de Python: la CLI permite practicar con un asistente local que no requiere GPU ni conexión, útil en entornos con recursos limitados.
- Prototipado de pipelines de generación de código en CPU: sirve como banco de pruebas para experimentar con tokenizadores BPE propios y arquitecturas Transformer pequeñas.
- Clasificación de intenciones en herramientas de desarrollo: el modelo auxiliar `language.bin` puede usarse para identificar el tipo de petición antes de enrutarla a otra herramienta.
- Recuperación de ejemplos de código: el fichero `references.jsonl` permite localizar fragmentos de proyectos open source con sus enlaces, como apoyo documental en un flujo de trabajo de desarrollo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluaciones sobre sintaxis, no sobre ejecución):

| Comprobación | Aciertos |
|---|---|
| 30 tareas Python reformuladas, modelo solo | 21 |
| 30 tareas Python reformuladas, CLI completa | 28 |
| 25 funciones no vistas, coincidencia exacta | 0 |
| 25 cambios de código no vistos, coincidencia exacta | 0 |

El autor indica que las dos primeras filas comparan árboles de sintaxis sobre un conjunto de desarrollo y que ninguna de estas comprobaciones demuestra que el código funcione. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 6,37 millones de parámetros y pesos en `transformer.pt`, el modelo cabe holgadamente en memoria de CPU.
- GPU recomendadas: no requiere GPU; está entrenado y pensado para ejecutarse en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: CLI propia de CodeSeed (descarga los archivos y funciona offline); no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CodeSeed | 6,37 M | 256 | MIT | Hugging Face + CLI propia |
| Modelos de código de tamaño medio (p. ej. CodeGen-350M) | cientos de millones | 2.048 | permisiva/variable | Hugging Face, `transformers` |
| Asistentes de código basados en LLM generales (7B+) | miles de millones | 4K-32K+ | variable | Hugging Face, múltiples runtimes |

La comparación directa con modelos de mayor tamaño no es equilibrada: CodeSeed es un modelo experimental de escala muy reducida y su rendimiento en coincidencia exacta sobre funciones no vistas es 0. No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Modelo experimental para tareas cortas de Python; no está pensado para producción.
- Puede generar código incorrecto o inseguro; el autor recomienda revisar cada respuesta.
- Funciona mejor con prompts de menos de 80 tokens.
- Ventana de contexto muy limitada (256 posiciones), lo que restringe el tamaño de las entradas.
- Coincidencia exacta de 0 en funciones y cambios de código no vistos.
- Idiomas: documentado solo para inglés, aunque genera código Python.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no documentado explícitamente, pero inherente a un modelo de este tamaño.
- Licencia MIT para el modelo; `references.jsonl` contiene extractos de proyectos open source que mantienen sus propias licencias (véase `NOTICE.txt`).
- Los pesos no cargan con `transformers`; el uso requiere la CLI propia del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/jayshil06/CodeSeed
- Repositorio GitHub: https://github.com/Jayshil06/CodeSeed
- Guía de entrenamiento: https://github.com/Jayshil06/CodeSeed/blob/main/docs/training.md
- Lista de proyectos usados en el dataset: https://github.com/Jayshil06/CodeSeed/blob/main/data/projects.json
- Licencia: https://huggingface.co/jayshil06/CodeSeed/blob/main/LICENSE
- Aviso de licencias de terceros: https://huggingface.co/jayshil06/CodeSeed/blob/main/NOTICE.txt
