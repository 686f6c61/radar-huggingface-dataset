# kivlor/quoll-2b

## Resumen

quoll-2b es un fine-tune del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario kivlor y publicado bajo licencia Apache 2.0. El modelo está especializado en el bucle de herramientas "jailed" (restringido) de quoll, que expone únicamente las operaciones `find`, `read` y `write` sobre un directorio raíz controlado. Se distribuye como un único fichero GGUF cuantizado en Q4_K_M, generado con llama.cpp a partir de un checkpoint fusionado en BF16.

El modelo resuelve un problema muy concreto: ejecutar tareas de manipulación de ficheros mediante tool calling de forma determinista y segura dentro del entorno de quoll, sin acceso a red ni a operaciones de borrado. Con 1.881.825.088 parámetros totales (aproximadamente 1,88 mil millones), está pensado para ejecutarse en hardware modesto y para integrarse en flujos de agentes acotados.

Su relevancia actual es limitada y de nicho: no es un modelo de propósito general, sino un artefacto de entrenamiento derivado de transcripciones de quoll, con una evaluación interna de solo 18 tareas. La model card advierte explícitamente de que solo está ajustado para el bucle de herramientas y el formato de prompt de quoll, y que otras plantillas de chat no han sido probadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); detalles específicos no disponibles |
| Parámetros totales | 1.881.825.088 (~1,88 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (única distribución publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M); adaptador PEFT no publicado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, en la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`. Sobre esa base se aplicó QLoRA con rango 16 durante 3 épocas sobre 585 ejemplos calificados: 258 filas de profesor procedentes de 136 trayectorias aceptadas de un modelo de 27B, más datos sintéticos "gold" validados. Las trayectorias se calificaron por rechazo en la ejecución `run-2` de quoll (revisión `b5e898f5de529d7208edb2b57e3d0869e7ef3b28`).

Tras el entrenamiento, el checkpoint se fusionó en BF16 y se cuantizó a Q4_K_M mediante `llama-quantize` de llama.cpp (commit `ee467158`) partiendo de un GGUF en f16. No se documentan innovaciones arquitectónicas propias más allá del ajuste; el interés técnico está en el pipeline de destilación desde trayectorias de un modelo mayor y en la calificación por rechazo de las mismas.

## Capacidades

- Tool calling restringido a tres herramientas: `find`, `read` y `write`, dentro del directorio raíz configurado en quoll.
- Ejecución de tareas de manipulación de ficheros en bucle multi-paso (el agente encadena llamadas a herramientas hasta completar la tarea).
- Formato de cable y renderizado de prompt específicos de quoll; otras plantillas de chat no han sido probadas.
- Modo "thinking" desactivado en la evaluación (`-thinking=false`), con un límite de 8192 tokens de salida.
- No dispone de herramienta de borrado ni de acceso a red por diseño.
- Capacidades multilingües: no disponibles (no documentadas).
- Generación de texto general, razonamiento o código fuera del bucle de herramientas: no evaluadas y, según el autor, no probadas.

## Casos de uso

- Automatización de tareas de inspección de repositorios: el modelo puede localizar ficheros con `find` y leer su contenido con `read` para responder preguntas sobre una base de código acotada, sin salir del directorio raíz.
- Edición guiada de ficheros de configuración: dado un objetivo concreto, el modelo localiza el fichero, lo lee y aplica cambios con `write`, lo que encaja en pipelines de aprovisionamiento reproducibles.
- Agentes de refactorización acotada: dentro de un fixture controlado, puede renombrar o reescribir fragmentos de ficheros de texto siguiendo instrucciones, con la ventaja de que el conjunto de herramientas es mínimo y auditable.
- Generación de parches en entornos de CI: al no tener acceso a red ni borrado, puede integrarse en un paso de CI que solo permita lectura y escritura sobre un árbol de trabajo temporal, reduciendo el riesgo de efectos colaterales.
- Evaluación de pipelines de tool calling: sirve como modelo de referencia pequeño para probar el arnés de quoll, comparar formatos de prompt o medir la fiabilidad del bucle de herramientas antes de escalar a modelos mayores.
- Despliegue en hardware de gama baja para tareas de manipulación de ficheros: al ser un GGUF Q4_K_M de ~1,3 GB, puede ejecutarse en CPU o en GPUs de consumo para tareas de automatización local sin dependencia de servicios externos.
- Extracción de información de documentación local: combinando `find` y `read`, puede recorrer un directorio de documentos y resumir o clasificar su contenido dentro de un flujo supervisado.

## Benchmarks y rendimiento

La única evaluación publicada es la suite determinista de 18 tareas de quoll, ejecutada con `-thinking=false -max-tokens 8192`:

| Modelo | Resultado |
|---|---|
| q4km-base (Qwen3.5-2B en Q4_K_M) | 11/18 |
| q4km-tuned-run2 (quoll-2b) | 14/18 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB con Q4_K_M, incluyendo overhead de contexto; el fichero GGUF ocupa aproximadamente 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegues en servidor, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs de consumo actuales, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros runners compatibles con GGUF. vLLM y TGI no se documentan para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| quoll-2b | ~1,88 B | no disponible | Tool loop de quoll (`find`/`read`/`write`) | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen3.5-2B (base) | ~1,88 B | no disponible | Propósito general | no disponible en la información | safetensors |
| Alternativas de ~2 B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ajustado exclusivamente para el bucle de herramientas de quoll; otras plantillas de chat y tareas no han sido probadas y pueden degradar el comportamiento.
- Solo opera dentro del directorio raíz de quoll y carece de herramientas de borrado y de red; cualquier caso de uso que requiera esas operaciones queda fuera de su alcance.
- Evaluación muy reducida (18 tareas deterministas) y sin benchmarks estándar publicados; la evidencia de calidad es escasa.
- Riesgo de alucinación en la selección de rutas o en la interpretación del contenido de ficheros no documentado; conviene validar las escrituras antes de aplicarlas.
- Sesgos conocidos: no documentados, pero hereda los del modelo base Qwen3.5-2B y de los datos de entrenamiento.
- Idiomas soportados: no documentados; el entrenamiento se realizó sobre transcripciones de quoll, presumiblemente en inglés, sin confirmación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el adaptador PEFT no se publica, lo que limita la reproducibilidad del ajuste.
- El repositorio tiene muy poca tracción (257 descargas, 0 likes) y una única revisión publicada; no hay historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kivlor/quoll-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp (herramienta de cuantización): https://github.com/ggml-org/llama.cpp
