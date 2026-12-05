# Climb-Ai/Climb-1.2-Photon

## Resumen

Climb 1.2 Photon es un modelo de lenguaje de menos de mil millones de parámetros (774M) desarrollado por Climb-Ai, especializado en la generación, depuración y explicación de comandos y pipelines de shell Linux/Bash. Está construido sobre la arquitectura híbrida Qwen 3.5 (`Qwen3_5ForCausalLM`), que combina atención lineal recurrente Gated DeltaNet con bloques de atención completa dispersa en un total de 24 capas.

El modelo se posiciona como un copiloto de terminal ligero y de baja latencia, pensado para entornos de borde y flujos de trabajo de administración de sistemas. Su entrenamiento se apoya en un corpus de 55.000 comandos de shell verificados, complementado con conversaciones técnicas en inglés y ruso, lo que le confiere un perfil bilingüe (inglés/ruso) orientado a tareas de CLI.

Es relevante por su enfoque verticalizado: en lugar de competir en razonamiento general, optimiza la precisión sintáctica de Bash (94,3% de tasa válida en ShellCheck según la model card) con una huella de memoria muy reducida, lo que lo hace desplegable en hardware modesto y en escenarios de automatización de terminal donde la latencia y la determinación importan más que la amplitud de conocimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen 3.5 (`Qwen3_5ForCausalLM`): 24 capas, 18 de atención lineal Gated DeltaNet + 6 de atención completa |
| Parámetros totales | 752.393.024 (~0,8B; la model card indica 774M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (evaluado a 512–2.048 tokens en automatización de shell) |
| Tipos de cuantización | bfloat16, float16; GGUF Q8_0, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | Ruso e inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer híbrida derivada de Qwen 3.5, con 24 capas en las que 18 utilizan atención lineal recurrente Gated DeltaNet y 6 emplean atención completa dispersa. Esta combinación busca reducir el coste computacional del contexto largo manteniendo capacidad de atención global en puntos clave de la red. El contexto declarado alcanza los 262.144 tokens, aunque la evaluación práctica se realizó en ventanas de 512 a 2.048 tokens para tareas de shell.

El entrenamiento se compone de tres fuentes: 55.000 comandos de shell verificados (`F-A-I-L/bash-instruct-55k`), 2.500 conversaciones técnicas en inglés (`HuggingFaceH4/no_robots`) y 2.500 instrucciones de administración de sistemas en ruso (`IlyaGusev/ru_turbo_alpaca`). La model card no detalla el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO en esta versión; el ajuste por preferencias (DPO) de seguridad se anuncia como parte de la hoja de ruta de la versión 1.3. Como innovación destacable, el modelo incorpora un modo determinista de generación (temperatura 0,1, sin muestreo) y un prefijo `??` que fuerza la salida exclusiva del comando ejecutable.

## Capacidades

- Generación de comandos y pipelines de shell Linux/Bash, incluyendo tuberías complejas de E/S, manipulación de texto y expresiones regulares.
- Depuración y explicación de comandos de terminal y servicios systemd.
- Gestión de sockets de red, ciclo de vida de contenedores y operaciones de sistema.
- Conversación técnica multi-turno en inglés y ruso.
- Modo determinista de respuesta: ante un prompt con prefijo `??`, devuelve estrictamente el comando ejecutable.
- Explicación de comandos en el idioma del prompt (comportamiento definido vía system prompt).
- No se documentan capacidades de tool calling, function calling, visión, audio ni razonamiento multi-paso autónomo en esta versión (el agente autónomo con prefijo `@@` se anuncia para la versión 1.5).

## Casos de uso

- Asistente de terminal integrado en el shell: el modelo puede recibir una consulta en lenguaje natural y devolver el comando Bash listo para ejecutar, gracias a su modo determinista con prefijo `??` y a su entrenamiento sobre 55.000 comandos verificados.
- Generación de pipelines de administración de sistemas: construcción de cadenas con `find`, `awk`, `sed` y `xargs` para tareas de mantenimiento, aprovechando su contexto de hasta 262.144 tokens para incorporar documentación o salidas de comandos previos.
- Depuración de errores de terminal: explicación de mensajes como "permission denied" o "command not found" y propuesta de corrección, adecuado por su perfil de conversación técnica bilingüe.
- Automatización de soporte en ruso e inglés: atención a administradores de sistemas en ambos idiomas, dado que el corpus incluye 2.500 instrucciones de administración en ruso y 2.500 conversaciones técnicas en inglés.
- Despliegue en entornos de borde: con cuantizaciones GGUF Q4_K_M y Q3_K_M, el modelo puede ejecutarse en dispositivos con recursos limitados para asistencia offline de CLI, gracias a su tamaño sub-1B.
- Integración en herramientas de CI/CD y linters de shell: generación de comandos que pasan validación ShellCheck (94,3% de tasa válida reportada) para su uso en scripts automatizados y revisiones de pipelines.

## Benchmarks y rendimiento

La model card reporta una evaluación empírica sobre 100 tareas que cubren pipelines de E/S, servicios systemd, sockets de red, ciclo de vida de contenedores, manipulación de texto y explicación técnica, comparando la versión 1.1 con la 1.2:

| Métrica | Climb 1.1 Photon | Climb 1.2 Photon |
|---|---|---|
| Tasa válida en ShellCheck | 84,3% (59/70) | 94,3% (66/70) |
| Consistencia conversacional | 70,0% (14/20) | 100,0% (20/20) |
| Fallos de sintaxis totales | 15/100 | 12/100 |
| Regresiones por colapso de modo | Observadas (`datetime / get_info`) | 0 regresiones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/float16: aproximadamente 1,5–1,6 GB para los pesos (el repositorio ocupa 1,5 GB), más overhead de activaciones y caché KV.
- En cuantización GGUF Q4_K_M, la huella se reduce a unos 0,5 GB, lo que permite ejecución en CPU y GPU integradas.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o más de VRAM en precisión completa; en cuantización, en iGPU y dispositivos de borde.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), llama.cpp y Ollama mediante los pesos GGUF del repositorio `Climb-Ai/Climb-1.2-Photon-GGUF`; la model card menciona optimización para WebGPU.
- No se documentan cifras de latencia ni throughput en la información disponible; la model card describe el modelo como de "baja latencia" sin cuantificar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Climb 1.2 Photon | ~0,8B | 262.144 tokens | Copiloto Linux/Bash bilingüe (en/ru) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen 2.5 Coder 0.5B | 0,5B | 32.768 tokens | Generación de código general | Apache 2.0 | Hugging Face |
| Qwen 2.5 Coder 1.5B | 1,5B | 32.768 tokens | Generación de código general | Apache 2.0 | Hugging Face |
| SmolLM2 1.7B | 1,7B | 8.192 tokens | Asistente general ligero | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre Climb 1.2 Photon y estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo está especializado en shell Linux/Bash; su rendimiento en tareas generales de lenguaje, matemáticas o código en otros lenguajes no está documentado y probablemente sea limitado.
- Idiomas soportados únicamente inglés y ruso según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación en comandos: aunque la tasa de validez ShellCheck es del 94,3%, un 5,7% de comandos generados pueden contener errores sintácticos, y la validación sintáctica no garantiza seguridad semántica.
- No incluye alineación de seguridad para operaciones destructivas (`rm -rf /`, `dd`, `mkfs`, fork bombs); esta capacidad se anuncia para la versión 1.3 mediante DPO, por lo que en producción debe aplicarse una capa externa de validación y confirmación.
- El contexto declarado de 262.144 tokens no ha sido evaluado más allá de 2.048 tokens según la propia model card, por lo que el rendimiento en ventanas largas es incierto.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar código del repositorio del autor.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene un historial muy reciente (creado en noviembre de 2026) con solo 169 descargas y 1 like, lo que limita la validación comunitaria.
- La model card menciona etiquetas think y un modo de agente con prefijo `@@` solo para versiones futuras (1.5), no para esta versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Climb-Ai/Climb-1.2-Photon
- Pesos GGUF: https://huggingface.co/Climb-Ai/Climb-1.2-Photon-GGUF
- Dataset de comandos shell: `F-A-I-L/bash-instruct-55k` (referenciado en la model card)
- Dataset de conversaciones técnicas: `HuggingFaceH4/no_robots` (referenciado en la model card)
- Dataset de administración en ruso: `IlyaGusev/ru_turbo_alpaca` (referenciado en la model card)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web; los resultados obtenidos corresponden a entidades homónimas sin relación con el modelo.
