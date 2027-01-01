# mlboydaisuke/Qwen3.8-Flash-Next-LiteRT-LM

## Resumen

Qwen3.8-Flash-Next-LiteRT-LM es una conversión cuantizada a formato LiteRT-LM del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario mlboydaisuke. El modelo base es un MoE de 180.000 millones de parámetros que aquí se empaqueta en un único archivo `.litertlm` de 90,4 GB (versión para Mac con GPU) o 92,3 GB (versión int4 para GPU NVIDIA bajo Linux), pensado para ejecutarse en local con la librería LiteRT-LM 0.21.0 de Google AI Edge.

La relevancia de esta ficha no está en el modelo base, sino en el empaquetado: permite ejecutar un MoE de 180B en un Apple M4 Max con 128 GB de memoria unificada a entre 38 y 53 tokens por segundo, o en una RTX PRO 6000 a 51,3 tokens por segundo, sin depender de un servidor remoto. El repositorio ocupa 471,1 GB e incluye dos variantes de pesos, documentación de ejecución y scripts de comprobación.

El modelo es solo de texto y el autor documenta exhaustivamente los modos de fallo (pensamiento excesivamente largo, respuestas vacías, opciones de muestreo ignoradas sin `--top-k`), lo que lo convierte en un caso interesante de empaquetado experimental más que de un despliegue listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; conversión del modelo base Qwen/Qwen3.8-Flash-Next |
| Parametros totales | 180.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens por defecto en el archivo de Mac (con `--max-num-tokens 16384` se amplía a 16.384; máximo probado 32.764). El archivo para NVIDIA admite 2.048 tokens |
| Tipos de cuantizacion | int4 (cuantización de pesos a 4 bits; en CPU LiteRT-LM además cuantiza activaciones) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer con arquitectura MoE de 180.000 millones de parámetros totales. No se dispone de información en la model card sobre el número de expertos, la tasa de activación, la composición del dataset ni si hubo fases de RLHF o DPO; todos esos datos figuran como no disponibles.

La innovación técnica de esta publicación es el empaquetado para LiteRT-LM: la conversión a int4 con dos targets de hardware diferenciados (GPU de Apple Silicon y GPU NVIDIA bajo Linux), incluyendo una tabla de 26 GB que se lee desde el SSD por partes durante la inferencia. El autor reporta también una métrica de fidelidad frente al modelo original: en 8.290 posiciones de 29 textos donde la elección del original es inequívoca, el token más probable del archivo de Mac coincide con el del original en el 98,2 % de los casos, frente al 97,4 % de una de las dos builds públicas int4 para MLX.

## Capacidades

- Generación de texto en modo conversacional (chat en terminal sin `--prompt`).
- Razonamiento explícito con etiquetas think: el modelo imprime primero su pensamiento y después la respuesta; se desactiva con `--thinking=false`.
- Control del esfuerzo de razonamiento mediante `extra_context = {"reasoning_effort": "low"}` en un preset de Python.
- Capacidad de resolución de problemas aritméticos y generación de código verificada en las pruebas del autor (programas que se ejecutaron tal cual se generaron).
- Plantilla de chat incluida en el archivo de Mac (el archivo para NVIDIA no la incorpora).
- Solo texto: no hay soporte de visión, audio ni entrada multimodal.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta uso como agente ni razonamiento multi-paso más allá del bloque de pensamiento.

## Casos de uso

- Inferencia local en estación de trabajo con Apple Silicon: ejecutar un MoE de 180B en un M4 Max de 128 GB con un único comando mediante `uvx`, útil para prototipado de prompts y evaluación de calidad de un modelo grande sin costes de API.
- Pruebas de fidelidad de cuantización: la metodología del autor (comparar el token más probable con el del modelo original sobre textos de referencia) sirve como plantilla para validar builds int4 propias frente a los pesos originales.
- Evaluación de despliegue en hardware heterogéneo: el repositorio incluye dos builds con distintos requisitos (M4 Max frente a RTX PRO 6000 con 97.887 MiB), lo que permite comparar rendimiento y fidelidad de cuantización entre plataformas.
- Generación de código en entornos aislados: con `--thinking=false` o esfuerzo bajo, el modelo escribió programas funcionales en las pruebas del autor, apto para asistentes de código sin conexión a la nube.
- Investigación sobre formatos de ejecución: LiteRT-LM 0.21.0 como objeto de estudio para entender cómo los formatos `.litertlm` gestionan memoria mapeada y lectura parcial de pesos desde SSD.
- Aritmética y tareas de razonamiento breve: el ejemplo de la model card (17 + 25) muestra el flujo completo de pensamiento y respuesta, útil como caso de referencia en documentación y tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia, medidos por el autor:

| Archivo | Hardware | Tokens/s respuesta | Tokens/s lectura de prompt | Instante |
|---|---|---|---|---|
| `Qwen3.8-Flash-Next_int4_gpu_v0210_r2.litertlm` (90,4 GB) | Apple M4 Max, 40 núcleos GPU, 128 GB, macOS 27.0 | 53,38 (prompt 1.024, respuesta 256, contexto 2.048) | 649,6 | 2026-12-30 |
| `Qwen3.8-Flash-Next-int4.litertlm` (92,3 GB) | RTX PRO 6000 (97.887 MiB) | 51,3 | no disponible | 2026-12-20 |
| `Qwen3.8-Flash-Next-int4.litertlm` (92,3 GB) | Apple M4 Max | 36,78 | 334,9 | no disponible |

El autor indica que, con un texto nuevo, la respuesta baja a entre 49,2 y 53,4 tokens por segundo (y 38 a 51 tokens por segundo en 46 comprobaciones desde Python, mediana 46), porque hay que leer primero desde SSD la parte correspondiente de una tabla de 26 GB. Tras un arranque en frío, los primeros 36 tokens llegaron a tardar 47 segundos.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo consume aproximadamente 67 GB de los 128 GB del M4 Max. El archivo de NVIDIA está probado en una GPU con 97.887 MiB de VRAM.
- GPU recomendadas: Apple M4 Max con 40 núcleos GPU y 128 GB de memoria unificada; NVIDIA RTX PRO 6000.
- ¿Cabe en GPU de consumo? No se documenta; la model card señala explícitamente que un archivo de este tamaño no cabe en la memoria de un teléfono. Para la build de NVIDIA no se cita ninguna RTX 4090.
- Almacenamiento: 154 GB de disco libre, con 63,4 GB adicionales de caché que se escriben en el primer arranque (y otros 63 GB si se amplía el contexto a 16.384). El archivo conviene tenerlo en SSD por la lectura parcial de la tabla de 26 GB.
- Despliegue: LiteRT-LM 0.21.0 (vía `uvx` o `pip install litert-lm==0.21.0` con Python 3.11 o superior), backend `--backend=gpu`. Para NVIDIA bajo Linux, un script de Python descrito en `NVIDIA_LINUX.md`. No se ha probado `litert-lm serve`, el backend CPU, ni versiones distintas de LiteRT-LM o macOS.
- Latencia y throughput: primera ejecución 90 segundos con el archivo ya en SSD externo; segunda ejecución con caché en memoria 9 segundos; 31 segundos releyendo desde SSD. Throughput entre 38 y 53 tokens por segundo en M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-LiteRT-LM | 180B (MoE) | 4.096 por defecto, hasta 32.764 | qwen-community-1.0 | Publicado, builds int4 para Mac y NVIDIA |
| Qwen3.8-Flash-Next (original) | 180B (MoE) | no disponible | qwen-community-1.0 | Modelo base en Hugging Face |
| Builds públicas int4 para MLX | no disponible | no disponible | no disponible | Coincidencia del token más probable del 97,4 % frente al 98,2 % de este archivo |

No se dispone de otros modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el autor no reporta tasas de error factico.
- Pensamiento demasiado largo: prompt, pensamiento y respuesta comparten 4.096 tokens, y el modelo piensa con el esfuerzo máximo por defecto. En una petición de programa de lista de tareas consumió incluso 16.384 tokens de pensamiento sin escribir código. Mitigaciones: `--thinking=false` o `reasoning_effort: low` en un preset.
- Respuestas vacías: una respuesta puede terminar tras el pensamiento sin texto visible. Con el archivo anterior de Mac ocurrió en 1 de 150 respuestas; con este archivo no se probó con la misma intensidad. Reformular la pregunta.
- Reproducibilidad baja del muestreo: con `--temperature`, `--top-p` o `--seed` pero sin `--top-k`, LiteRT-LM 0.21.0 selecciona siempre el token más probable. Hay que añadir `--top-k 20`. Dos arranques del mismo comando dieron la misma respuesta letra por letra.
- Conversaciones clonadas: en Python, `clone()` comparte estado con la conversación original (issue #3165 de LiteRT-LM); hay que iniciar una conversación nueva.
- Contexto: el archivo de NVIDIA no tiene plantilla de chat y acepta solo 2.048 tokens. Ampliar a 16.384 en Mac exige `--max-num-tokens 16384` y añade 63 GB de caché con un primer arranque largo.
- Idiomas: no disponibles; no se documenta cobertura multilingüe.
- Licencia: qwen-community-1.0, que no es una licencia permisiva tipo Apache 2.0. No se detalla en la información disponible si sus restricciones permiten uso comercial; es necesario consultar `LICENSE`.
- Descarga: una descarga interrumpida reinicia desde cero; los restos quedan en `~/.litert-lm/downloading/`.
- Sin verificar: otras versiones de LiteRT-LM y macOS, otro programa compitiendo por la GPU, el backend CPU, programas de agente, `litert-lm serve` y la descarga mediante el comando en Mac.
- Uso en móvil inviable por tamaño de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.8-Flash-Next-LiteRT-LM
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Issue de `clone()` en LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Documentación de ejecución en NVIDIA: `NVIDIA_LINUX.md` (en el repositorio)
- Detalles de fidelidad de cuantización: `DETAILS.md` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
