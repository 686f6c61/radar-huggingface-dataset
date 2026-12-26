# mlboydaisuke/Qwen3.8-Flash-Next-LiteRT-LM

## Resumen

Qwen3.8-Flash-Next-LiteRT-LM es una conversión a LiteRT-LM del modelo Qwen3.8-Flash-Next de Qwen, un modelo de lenguaje de 180.000 millones de parámetros con arquitectura MoE. La conversión ha sido realizada por el usuario mlboydaisuke y empaqueta el modelo en formato `.litertlm` con cuantización int4, pensado para ejecutarse en la GPU de un Apple M4 Max con 128 GB de memoria unificada y en GPUs NVIDIA de gran formato bajo Linux.

El modelo resuelve el problema de ejecutar en local un modelo de 180.000 millones de parámetros sin necesidad de compilar nada: una única orden con `uvx` descarga el archivo y abre la inferencia. Es relevante porque demuestra que un modelo de ese tamaño, cuantizado a int4, cabe en memoria unificada de un portátil de Apple y alcanza unos 45 tokens por segundo, con un modo de pensamiento configurable mediante las etiquetas think que el modelo imprime antes de la respuesta.

El repositorio ocupa 282,7 GB e incluye dos variantes: una para Mac (98,0 GB, con plantilla de chat) y otra para GPU NVIDIA bajo Linux (92,3 GB). Solo admite texto y no dispone de información publicada sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repositorio; detalles internos no disponibles) |
| Parametros totales | 180.000 millones (según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens por defecto; ampliable a 16.384 con `--max-num-tokens 16384` (32.764 máximo indicado en la model card) |
| Tipos de cuantizacion | int4 (variante para NVIDIA) e int4 con fp16 en la ruta de atención/embeddings (variante para Mac) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (categoría "other") |
| Formato de pesos | litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, de Qwen, con 180.000 millones de parámetros y arquitectura MoE según las etiquetas del repositorio. La conversión mantiene las capacidades de razonamiento del original: el modelo imprime primero su razonamiento (etiquetas think) y a continuación la respuesta, con un modo de "esfuerzo de razonamiento" configurable (`reasoning_effort: low`) o desactivable mediante `--thinking=false`. En la model card no se especifican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni técnicas de alineación (RLHF/DPO).

La innovación técnica relevante de esta conversión no está en el entrenamiento, sino en el empaquetado: los pesos se almacenan en formato `.litertlm` con cuantización int4, y una tabla de 26 GB se lee desde el SSD pieza a pieza durante la ejecución. El archivo para Mac incorpora plantilla de chat y una ventana de 4.096 tokens compartida entre prompt, razonamiento y respuesta (ampliable hasta 16.384 a petición), mientras que el archivo para NVIDIA parte de 2.048 tokens.

## Capacidades

- Generación de texto en modo conversacional de un turno y multi-turno (conversaciones de tres turnos verificadas).
- Modo de pensamiento (etiquetas think) antes de la respuesta, configurable en esfuerzo bajo o desactivado.
- Razonamiento aritmético y de cálculo: la model card verifica 36 de 36 respuestas correctas en 12 preguntas cortas repetidas tres veces.
- Generación de código: se ha probado la escritura de un programa de lista de tareas con razonamiento activado.
- Soporte de tool calling: se verificó en Python una pregunta que requiere llamada a herramienta.
- Comprensión de textos largos: verificado con 10 preguntas sobre textos de entre 1.476 y 10.105 tokens (con pensamiento desactivado).
- Reproducción de datos largos: 12 prompts de entre 1.230 y 3.683 tokens con un número de 48 dígitos que debía reproducirse.
- Capacidades multilingües: no disponibles (el repositorio no lista idiomas).
- Visión y audio: no soportados; la model card indica explícitamente que el modelo "takes text only".

## Casos de uso

- Razonamiento local en estación de trabajo Mac: ejecutar un modelo de 180.000 millones de parámetros íntegramente en un M4 Max de 128 GB permite tareas de razonamiento complejo sin salida a la nube, con latencias de unos 45 tokens por segundo.
- Asistente conversacional en terminal: el comando sin `--prompt` abre un chat interactivo, adecuado para consultas técnicas puntuales con historial de conversación de varios turnos.
- Generación de código asistida: el soporte de tool calling y su capacidad de escribir programas completos (verificado con una lista de tareas) lo hacen apto como copiloto local para desarrollo en entornos sin conexión.
- Procesamiento de documentos largos: con `--max-num-tokens 16384` y el razonamiento desactivado, puede responder preguntas sobre textos de hasta 10.000 tokens, útil para análisis de contratos o informes extensos en local.
- Verificación de cálculos y aritmética: la precisión verificada en preguntas aritméticas (36/36) lo hace viable para comprobación de cálculos en hojas de cálculo o scripts de validación.
- Investigación y evaluación de cuantizaciones: como caso de estudio de cómo se comporta un MoE de 180.000 millones de parámetros bajo cuantización int4 en memoria unificada, útil para quienes miden trade-offs de precisión y latencia.
- Despliegue soberano en GPU NVIDIA: la variante para Linux en RTX PRO 6000 (51,3 tokens/s) permite montar un servicio de inferencia local con datos que no abandonan la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento medidos que aparecen en la model card son de velocidad de inferencia:

| Plataforma | Archivo | Velocidad de respuesta | Velocidad de lectura del prompt | Contexto |
|---|---|---:|---:|---:|
| Apple M4 Max (40 núcleos GPU, 128 GB, macOS 27.0) | `Qwen3.8-Flash-Next-int4_fp16_v0210.litertlm` (98,0 GB) | 45,04 tokens/s | 639,8 tokens/s | 2.048 |
| Apple M4 Max (mismo equipo) | `Qwen3.8-Flash-Next-int4.litertlm` (92,3 GB) | 36,78 tokens/s | 334,9 tokens/s | 2.048 |
| NVIDIA RTX PRO 6000 (97.887 MiB) bajo Linux | `Qwen3.8-Flash-Next-int4.litertlm` (92,3 GB) | 51,3 tokens/s | no disponible | no disponible |

Nota de la model card: con texto nuevo en lugar de texto repetido, las velocidades bajan a entre 42,4 y 44,3 tokens/s de respuesta y entre 298 y 572 tokens/s de lectura del prompt; justo tras el arranque, a 35,7 y 161,6 respectivamente.

## Requisitos de hardware

- Memoria: 128 GB de memoria unificada en Mac; el modelo ocupa unos 77 GB. En la model card se advierte que otros programas llegaron a ocupar hasta 43 GB adicionales durante las pruebas.
- Disco: 167 GB libres. El primer arranque escribe 68,4 GB de caché junto al archivo; con `--max-num-tokens 16384` se añaden otros 68,4 GB de caché. La tabla de 26 GB se lee del SSD pieza a pieza, por lo que se recomienda SSD.
- GPU recomendadas: Apple M4 Max con 40 núcleos GPU y 128 GB (45,04 tokens/s); NVIDIA RTX PRO 6000 con al menos 97.887 MiB bajo Linux (51,3 tokens/s). No se ha probado en otras GPU ni en CPU.
- GPU de consumo: no cabe. La model card indica además que un archivo de este tamaño no cabe en la memoria de un teléfono.
- Despliegue: LiteRT-LM 0.21.0 mediante `uvx` o `pip install` (Python 3.11 o superior). El repositorio incluye un script en `NVIDIA_LINUX.md` para GPU NVIDIA. No se han comprobado `litert-lm serve` ni frameworks alternativos (vLLM, llama.cpp, Ollama, TGI).
- Tiempos de arranque: con el archivo ya en un SSD externo, 120 segundos en la primera ejecución, 13 segundos en una segunda con la caché en memoria y unos 30 segundos adicionales sin ella.
- Latencia y throughput: los de la tabla de benchmarks; con texto nuevo, 42,4 a 44,3 tokens/s de respuesta en el M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento verificado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|---|
| Qwen3.8-Flash-Next-LiteRT-LM (este) | 180.000 M | 2.048 por defecto; 16.384 con opción | int4 / int4 fp16, litertlm | 45,04 tokens/s en M4 Max; 51,3 en RTX PRO 6000 | qwen-community-1.0 | Hugging Face, LiteRT-LM 0.21.0 |
| Qwen/Qwen3.8-Flash-Next (original) | 180.000 M | no disponible | no disponible en la información proporcionada | no disponible | licencia de Qwen (no detallada) | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no ofrece comparaciones frente a otros modelos de 180.000 millones de parámetros ni frente a otros empaquetados para ejecución local, por lo que no hay datos contrastables más allá del propio modelo base.

## Limitaciones y advertencias

- Razonamiento excesivamente largo: el modelo piensa con el máximo esfuerzo por defecto, como el original, y prompt, pensamiento y respuesta comparten 4.096 tokens en el archivo para Mac. En la prueba de un programa de lista de tareas agotó incluso 16.384 tokens sin llegar a la respuesta. Mitigación: `reasoning_effort: low` o `--thinking=false`.
- Prompts y conversaciones largos: requieren `--max-num-tokens 16384`, lo que añade otros 68,4 GB de caché y un primer arranque largo.
- Respuestas vacías: en la model card se documenta un caso de 5 respuestas en una conversación por terminal y 1 de 30 en diez conversaciones adicionales en las que la respuesta termina tras el pensamiento sin texto posterior. Repetir la pregunta con otras palabras; un reinicio devuelve la misma respuesta a las mismas palabras.
- Opciones de muestreo sin `--top-k`: LiteRT-LM 0.21.0 elige el token más probable en cada paso si se usan `--temperature`, `--top-p` o `--seed` sin `--top-k` (según el código, no ejecutado). Añadir `--top-k 20`.
- Conversaciones clonadas en Python: usar una conversación nueva en lugar de `clone()`, ya que la copia comparte parte del estado con la original (issue #3165 de LiteRT-LM).
- Dispositivos móviles: no cabe en la memoria de un teléfono.
- Sin verificar: otros equipos, otras versiones de LiteRT-LM y macOS, otro programa usando la GPU, la CPU (donde LiteRT-LM también cuantiza activaciones), programas de agentes, `litert-lm serve` y la descarga del comando en Mac.
- Licencia: qwen-community-1.0 con categoría "other"; no se detallan en la información disponible las restricciones para uso comercial, por lo que deben consultarse los términos de la licencia antes de desplegar en producción.
- Idiomas: no se ha publicado qué idiomas soporta el modelo.
- Calidad de código: con el pensamiento activado en esfuerzo bajo, el programa de lista de tareas funcionó sin errores de sintaxis pero numera los elementos desde 0; con el pensamiento desactivado, el propio test del programa falló.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.8-Flash-Next-LiteRT-LM
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- Issue #3165 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- uv (instalador de paquetes Python): https://github.com/astral-sh/uv
