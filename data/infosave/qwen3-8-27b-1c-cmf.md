# infosave/Qwen3.8-27B-1C-cmf

## Resumen

Qwen3.8-27B-1C-cmf es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B publicado por el usuario infosave, orientado a la generación de consultas en el lenguaje de consultas de 1C:Enterprise 8 (1С:Предприятие 8). El modelo conserva los pesos base de Qwen3.8-27B sin reentrenarlos y añade una "habilidad" (skill) de 4,7 MB compuesta por 1,11 millones de multiplicadores, uno por cada neurona FFN en las 64 capas, insertados en los pesos en formato q8_2f mediante el método DTG-MA implementado en la herramienta cortiq.

El modelo resuelve un problema muy específico: que un LLM escriba consultas 1C válidas a partir de un esquema de metadatos proporcionado en el mensaje del usuario, sin sustituir el lenguaje por SQL ni por el lenguaje integrado, y explicando la solución. Según la model card, la habilidad eleva la tasa de respuestas completamente correctas en diálogos retenidos del 23,0 % (base) al 98,7 % (con skill), y la perplejidad del token de referencia baja de 2,914 a 1,034.

Es relevante ahora porque demuestra un enfoque de adaptación de bajo coste (multiplicadores por neurona en lugar de LoRA o fine-tuning completo) para lenguajes de dominio muy verticales, con versiones cuantizadas de 8 bits (27,4 GB) y 4 bits q4tp (14,3 GB) que caben en GPU de consumo de 16-24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.8-27B); adaptación mediante multiplicadores por neurona FFN en 64 capas (método DTG-MA de cortiq) |
| Parametros totales | 27B (heredados del modelo base; no se especifica el desglose exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | q8_2f (8 bits, 27,4 GB) y q4tp (4 bits, 14,3 GB) |
| Idiomas soportados | Ruso (ru), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propio de cortiq); repo de 41,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y no reentrena los pesos base. La adaptación consiste en una skill de 4,7 MB con 1,11 millones de multiplicadores, uno por cada neurona FFN en las 64 capas del transformer, insertados en los pesos existentes en el mismo formato q8_2f. El método de entrenamiento se denomina DTG-MA y está implementado en el proyecto cortiq (Rust). La skill se entrenó con un system prompt concreto (archivo `system_prompt.txt`) y sin bloque de razonamiento, por lo que la model card recomienda ejecutar con `--system` y `--no-think`.

Los datos de entrenamiento provienen de un dataset de consultas 1C con taxonomía etiquetada, proporcionado por Andrey Drusd (Андрей Друздь). No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset. El ejemplo de la model card muestra que la base Qwen3.8-27B comete errores típicos en el lenguaje de consultas 1C (prefijo `ВиртуальнаяТаблица.` inexistente, segundo parámetro de `Остатки()` como valor en lugar de condición, `ПО УБЫВАНИЮ` en lugar de `УБЫВ`), errores que la skill corrige. La salida se estructura en secciones «Запрос», «Параметры» con tipos y «Почему так» con la explicación.

## Capacidades

- Generación de consultas en el lenguaje de consultas de 1C:Enterprise 8 a partir de un esquema de metadatos incluido en el mensaje del usuario (objetos, campos, tablas virtuales).
- Explicación de la solución en la sección «Почему так» y listado de parámetros con sus tipos.
- Generación de texto general y código (etiqueta `code`), heredada del modelo base Qwen3.8-27B.
- Capacidad multilingüe limitada a ruso, inglés y chino.
- Modo sin razonamiento (`--no-think`): la skill se entrenó sin bloque de razonamiento y la model card recomienda desactivarlo.
- Decodificación greedy soportada (`--greedy`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de consultas 1C para informes y selecciones: el modelo recibe el esquema de metadatos (catálogos, registros, tablas virtuales) y la tarea en lenguaje natural, y devuelve la consulta 1C válida con parámetros tipados. Es adecuado porque la skill está entrenada específicamente para no sustituir el lenguaje por SQL y para respetar la sintaxis real de 1C.
- Asistente integrado en el IDE o en el entorno de desarrollo de 1C:Enterprise: el desarrollador describe el informe que necesita y el modelo produce la consulta y su explicación, reduciendo el tiempo de escritura y los errores de sintaxis típicos (prefijos inexistentes, parámetros mal pasados, ordenación incorrecta).
- Revisión y corrección de consultas existentes: dado un esquema y una consulta con errores, el modelo puede generar la versión corregida y explicar los cambios, útil en revisiones de código y formación de desarrolladores junior.
- Documentación y formación: la sección «Почему так» convierte cada consulta en una explicación didáctica, aprovechable en materiales de formación sobre el lenguaje de consultas 1C.
- Automatización de migraciones o refactorizaciones de informes: el modelo puede reescribir consultas según un esquema actualizado de metadatos, manteniendo la lógica de negocio descrita en el mensaje.
- Despliegue en entornos con GPU de 16-24 GB: la versión q4tp (14,3 GB) permite ejecutar el modelo en tarjetas de consumo, lo que facilita prototipos locales de asistencia a desarrolladores 1C sin infraestructura de servidor.
- Generación de código general y texto en ruso, inglés y chino: al estar basado en Qwen3.8-27B, puede usarse para tareas de programación fuera de 1C, aunque la skill está orientada a 1C.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre diálogos retenidos (195 diálogos de la partición val, sin solapamiento con entrenamiento) y pares correcto/incorrecto (161 pares de preference.val, métrica de la suma de log-probabilidad en los tokens donde difieren las respuestas, tomada del artículo NERVE):

| Metrica | Base | Con skill |
|---|---:|---:|
| Diálogos retenidos: respuesta completa correcta (media por tipo de tarea) | 23,0 % | 98,7 % |
| Diálogos retenidos: respuesta completa correcta (todos los diálogos) | 33,6 % | 98,0 % |
| Diálogos retenidos: tokens de respuesta correctos | 78,0 % | 99,2 % |
| Pares correcto/incorrecto: el correcto es más probable | 10,6 % | 99,4 % |
| Perplejidad del token de referencia | 2,914 | 1,034 |

| Configuracion | Fragmentos distintos | Respuesta completa | Log-probabilidad por token: correcto / incorrecto | NLL del correcto |
|---|---:|---:|---:|---:|
| Base, q8_2f | 10,6 % | 20,5 % | −1,12 / −3,64 | 1,081 |
| Con skill, q8_2f | 99,4 % | 99,4 % | −0,02 / −5,22 | 0,028 |
| Base, q4tp | 9,9 % | 17,4 % | no disponible | 1,125 |
| Con skill, q4tp | 98,8 % | 99,4 % | no disponible | 0,052 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para q8_2f: 32 GB o más (VRAM de GPU o memoria del sistema en ejecución por CPU).
- VRAM/RAM para q4tp: 14,3 GB de pesos; pensado para GPU de 16-24 GB.
- Rendimiento conocido: en una RTX PRO 6000, la decodificación con q8_2f alcanza 44 tokens por segundo.
- Cabe en GPU de consumo: sí, con la versión q4tp en tarjetas de 16-24 GB (por ejemplo, RTX 4090 de 24 GB).
- Opciones de despliegue: herramienta cortiq (CLI en Rust), instalable con `cargo install cortiq-cli --features cuda` para NVIDIA; sin esa feature usa CPU, Vulkan o Apple Metal. Hay builds para Linux, macOS y Windows en la página de releases del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 44 tokens/s en RTX PRO 6000 con q8_2f; no se proporcionan datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas 1C | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3.8-27B-1C-cmf (este) | 27B | no disponible | 98,7 % respuestas correctas en diálogos retenidos (con skill) | Apache 2.0 | Hugging Face, formato CMF |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | 23,0 % respuestas correctas en diálogos retenidos | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables especializados en el lenguaje de consultas de 1C:Enterprise 8.

## Limitaciones y advertencias

- La skill se entrenó con un system prompt concreto (`system_prompt.txt`) y sin bloque de razonamiento; la model card indica ejecutar con `--system` y `--no-think`. Usar otro system prompt o activar el razonamiento puede degradar los resultados.
- El formato de salida esperado sigue la estructura del dataset (secciones «Запрос», «Параметры», «Почему так»); fuera de ese formato el comportamiento no está documentado.
- La evaluación se limita a 195 diálogos retenidos y 161 pares correcto/incorrecto del propio dataset; no hay benchmarks generales publicados.
- La cuantización q4tp reduce ligeramente el rendimiento (98,8 % frente a 99,4 % en pares correcto/incorrecto).
- El modelo está orientado a ruso, inglés y chino; no se garantiza un buen comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en esquemas de metadatos no vistos durante el entrenamiento: la model card no documenta evaluación fuera de la distribución del dataset.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B tiene su propia licencia, no detallada en la información proporcionada.
- El formato CMF y la herramienta cortiq son específicos del proyecto; no hay soporte documentado en ecosistemas estándar como vLLM, llama.cpp u Ollama.
- El tamaño del repositorio (41,7 GB) incluye varias cuantizaciones; hay que descargar solo el archivo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen3.8-27B-1C-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio cortiq / cmf: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Artículo NERVE (referencia de la métrica de pares): https://habr.com/ru/articles/1104848/
- README en inglés: https://huggingface.co/infosave/Qwen3.8-27B-1C-cmf/blob/main/README.en.md
- README en chino: https://huggingface.co/infosave/Qwen3.8-27B-1C-cmf/blob/main/README.zh.md
