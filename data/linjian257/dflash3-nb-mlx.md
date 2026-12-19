# linjian257/DFLASH3-NB-MLX

## Resumen

DFLASH3-NB-MLX es un modelo borrador (draft model) para decodificación especulativa, empaquetado específicamente para el cargador DFlash2 integrado en oMLX sobre Mac. Lo publica el usuario linjian257 y su función es proponer tokens candidatos —incluidos tokens de nombres de herramientas y argumentos JSON— que el modelo objetivo Qwen4-35B-A3B verifica antes de emitir la respuesta final. El usuario sigue invocando el ID de Qwen4 en su cliente de chat o API; el borrador actúa de forma transparente por debajo.

El modelo tiene 395.158.784 parámetros en 81 tensores BF16 (790 MB, repo de 0,8 GB) y se distribuye en formato safetensors para la librería MLX. Es una adaptación de los pesos originales de RadixArk/Qwen4-35B-A3B-Dflash2, con la configuración ajustada para oMLX 0.8.7 sobre MLX 0.32.5 y MLX-VLM 0.8.1. Su relevancia es práctica: permite acelerar la generación de Qwen4-35B-A3B en Apple Silicon sin cambiar el modelo principal, con la opción de cuantizar el borrador a 4 bits en tiempo de carga para reducir memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa (DFlash2), basado en Qwen4; arquitectura interna no detallada |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16; cuantización opcional a 4 bits del borrador en tiempo de carga en oMLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (81 tensores BF16, 790 MB) |

## Arquitectura y entrenamiento

DFLASH3-NB-MLX es un modelo borrador de 395 millones de parámetros pensado para decodificación especulativa: propone secuencias de tokens que el modelo objetivo Qwen4-35B-A3B valida en paralelo, reduciendo el número de pasos de decodificación. La model card no detalla la arquitectura interna del borrador (tipo de transformer, número de capas, atención) ni datos de entrenamiento como número de tokens, composición del dataset o si hubo RLHF/DPO. Tampoco se indica si el borrador fue entrenado específicamente para cubrir tool calling o si esa capacidad emerge de los datos de entrenamiento; la model card solo afirma que propone tokens en nombres de herramientas y argumentos JSON.

Los pesos son una versión modificada de RadixArk/Qwen4-35B-A3B-Dflash2 (copyright 2026 RadixArk), adaptada para el cargador DFlash2 de oMLX. El release conserva los mismos archivos de pesos que la edición original DFLASH3-NB BF16. La verificación realizada por el autor cubrió el descubrimiento del modelo por el escáner de oMLX, el filtrado en el selector de borradores, la carga en BF16 y con cuantización 4-bit, y el enganche a la clase de modelo Qwen4 de oMLX; estas pruebas se ejecutaron en el backend CPU de MLX bajo Linux con configuración real de Qwen4 y pesos compartidos de marcador de posición. La generación completa, la tasa de aceptación y el rendimiento en Apple Silicon quedan sin probar según la propia model card.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen4-35B-A3B en oMLX.
- Propuesta de tokens dentro de nombres de herramientas y argumentos JSON, lo que permite acelerar flujos de tool calling.
- Integración con el cargador DFlash2 de oMLX 0.8.7 (MLX 0.32.5, MLX-VLM 0.8.1).
- Carga en BF16 o con cuantización 4-bit opcional en tiempo de carga.
- Verificación de integridad mediante SHA256SUMS.txt y hash SHA-256 publicado para DFLASH3-NB.safetensors.
- No es un modelo de chat autónomo: no genera respuestas finales ni se invoca directamente desde el cliente; el modelo objetivo Qwen4 verifica las propuestas.
- Capacidades multilingües: no disponibles (la model card incluye instrucciones en inglés y chino, pero no especifica idiomas del modelo).

## Casos de uso

- Aceleración de inferencia local en Mac: usar DFLASH3-NB-MLX como borrador en oMLX para reducir la latencia de generación de Qwen4-35B-A3B en Apple Silicon, manteniendo el modelo objetivo como único punto de entrada en el cliente.
- Agentes con tool calling: al proponer tokens en nombres de herramientas y argumentos JSON, el borrador acelera las llamadas a funciones en pipelines de agentes donde Qwen4 encadena múltiples herramientas.
- Asistentes de código en local: integrado en oMLX con Qwen4-35B-A3B, acelera la generación de código y de llamadas a herramientas en un entorno de desarrollo sobre Mac sin depender de la nube.
- Despliegue con memoria limitada: activando la cuantización 4-bit del borrador en tiempo de carga, se reduce el consumo de memoria del helper manteniendo el modelo objetivo en 4 bits (por ejemplo, mlx-community/Qwen4-35B-A3B-4bit).
- Evaluación de infraestructura de decodificación especulativa: el release sirve para probar el cargador DFlash2 de oMLX y medir tasa de aceptación y throughput en Apple Silicon, que la model card deja como trabajo pendiente.
- Automatización de API local: al mantener el ID de Qwen4 en el cliente de chat o API, el borrador se activa de forma transparente en flujos existentes sin cambiar el código de integración.
- Verificación de integridad en producción: el hash SHA-256 y SHA256SUMS.txt permiten validar los archivos del borrador antes de desplegarlo en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la generación completa, la tasa de aceptación y el throughput en Apple Silicon no han sido probados; las verificaciones realizadas se limitaron al descubrimiento, carga y enganche del modelo en el backend CPU de MLX bajo Linux con pesos compartidos de marcador de posición.

## Requisitos de hardware

- VRAM/memoria del borrador: 790 MB en BF16 (81 tensores); menor con la cuantización 4-bit opcional de oMLX.
- Memoria total: debe sumarse al modelo objetivo Qwen4-35B-A3B en formato MLX (la referencia es la build 4-bit de mlx-community).
- GPU recomendadas: no disponibles; el release está orientado a Apple Silicon mediante MLX y oMLX, no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no se especifica; el entorno objetivo es Mac con Apple Silicon.
- Opciones de despliegue: oMLX 0.8.7 con MLX 0.32.5 y MLX-VLM 0.8.1; descarga mediante Hugging Face CLI (`hf download linjian257/DFLASH3-NB-MLX --local-dir ./DFLASH3-NB-MLX`).
- Latencia y throughput: no disponibles; no se han medido en Apple Silicon según la model card.
- Requisito de configuración: el objetivo debe ser un Qwen4 MoE en el motor VLM (`qwen4_moe`); comprobar conflictos con Lightning MTP o VLM MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFLASH3-NB-MLX | 395.158.784 | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (linjian257) |
| DFLASH3-NB (original) | 395.158.784 (mismos pesos BF16) | no disponible | no disponible | Apache 2.0 | Hugging Face (linjian257) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (RadixArk) |
| Qwen4-35B-A3B (objetivo) | 35B totales, A3B activos | no disponible | no disponible | no disponible | Hugging Face (mlx-community, build 4-bit) |

Los tres primeros son variantes del mismo borrador: DFLASH3-NB-MLX y DFLASH3-NB comparten archivos de pesos idénticos y solo difieren en el empaquetado para oMLX; RadixArk/Qwen4-35B-A3B-Dflash2 es el origen del que derivan. Qwen4-35B-A3B es el modelo objetivo que verifica las propuestas, no un sustituto del borrador. No hay datos de benchmarks ni de contexto para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- No es un modelo autónomo: no genera respuestas finales; debe usarse junto con Qwen4-35B-A3B en oMLX.
- Sin mediciones de rendimiento: la tasa de aceptación, la latencia y el throughput en Apple Silicon no están verificados; las pruebas del autor se hicieron en CPU de MLX bajo Linux con pesos de marcador de posición.
- Dependencia de versión: el release está verificado para oMLX 0.8.7, MLX 0.32.5 y MLX-VLM 0.8.1; otras versiones pueden requerir ajustes.
- Requisito de configuración del objetivo: en oMLX 0.8.7 el objetivo debe reconocerse como `qwen4_moe` en el motor VLM; pueden aparecer conflictos con Lightning MTP o VLM MTP.
- Estructura de carpetas obligatoria: el borrador y el objetivo deben estar en carpetas separadas y mantenerse el nombre de archivo de pesos junto con el índice (`DFLASH3-NB.safetensors` y `model.safetensors.index.json`).
- Idiomas y contexto: no disponibles en la información proporcionada.
- Sesgos y alucinación: no hay información sobre sesgos del borrador; al ser un modelo de propuesta verificado por Qwen4, el riesgo de alucinación recae en el modelo objetivo.
- Licencia: Apache 2.0 permite uso comercial, pero los pesos son una versión modificada de RadixArk/Qwen4-35B-A3B-Dflash2 (copyright 2026 RadixArk); conviene revisar las condiciones del proyecto original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linjian257/DFLASH3-NB-MLX
- Edición original DFLASH3-NB: https://huggingface.co/linjian257/DFLASH3-NB
- Origen de los pesos (RadixArk/Qwen4-35B-A3B-Dflash2): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo de referencia (build 4-bit): https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- oMLX 0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
- Guía de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/en/guides/cli
