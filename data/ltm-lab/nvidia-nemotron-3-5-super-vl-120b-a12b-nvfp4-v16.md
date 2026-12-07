# LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v16

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v16 es una conversión comunitaria, publicada por LTM-Lab, del checkpoint vision-language Nemotron 3.5 Super VL de NVIDIA en formato NVFP4 (FP4 de precisión mixta vía NVIDIA ModelOpt). Sobre la base cuantizada del release v15, esta revisión añade una capa de memoria episódica sin entrenamiento adicional: las claves y valores de atención y los factores de bajo rango del estado recurrente de Mamba2 se almacenan en un banco de eventos que puede recuperarse en conversaciones posteriores. El modelo conserva la arquitectura híbrida original (atención, Mamba2 y mezcla de expertos) y el tokenizador, procesador y plantilla de chat del release anterior.

El checkpoint ocupa 75,0 GB en 88 ficheros safetensors y declara 65.769.840.138 parámetros reales, pese a que el nombre comercial aluda a 120B; se trata, por tanto, de un modelo de algo más de 65B parámetros efectivos con 12B activos por token en su componente MoE. Su interés actual reside en dos frentes: la cuantización NVFP4, orientada a servir el modelo en una única GPU Blackwell de 96 GB, y el mecanismo de memoria episódica persistente entre peticiones, una funcionalidad poco habitual en modelos abiertos de esta escala.

La ficha debe leerse con cautela: el autor no publica resultados de benchmarks del checkpoint completo en esta revisión, y las únicas métricas de recuperación de memoria proceden de una prueba anterior (V14) sobre los mismos pesos. La licencia es OpenMDW 1.1, no una licencia permisiva estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 8 capas de atención + 40 bloques Mamba2 + 40 bloques MoE (familia nemotron_h_omni) |
| Parámetros totales | 65.769.840.138 (según safetensors) |
| Parámetros activos | 12B (denominación A12B del checkpoint) |
| Longitud de contexto | 262.144 tokens (configurada en el ejemplo de servicio SGLang) |
| Tipos de cuantización | NVFP4 con precisión mixta (modelopt_mixed); caché KV en FP8 E4M3; estado Mamba en BF16; banco de memoria en FP8 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | safetensors (88 ficheros, 75.010.188.240 bytes), código custom con trust_remote_code |

## Arquitectura y entrenamiento

El backbone lingüístico combina ocho capas de atención con dos cabezas KV cada una, intercaladas con 40 bloques Mamba2 y 40 bloques de mezcla de expertos. El componente visual y de audio se integra mediante la clase `NemotronHV16ForConditionalGeneration`, que expone `AutoModelForImageTextToText` y una clase adicional de generación solo texto. La conversión no reentrena pesos: mantiene el conjunto NVFP4, el tokenizador, el procesador y la plantilla de chat del release v15, y verifica tamaño y SHA-256 de los 88 ficheros contra la publicación anterior.

La innovación de esta revisión es la memoria episódica sin entrenamiento. Cada aparición de un contenido recibe un identificador de ocurrencia propio y conserva su fuente; las correcciones mantienen accesibles las versiones anteriores con el campo corregido y las ocurrencias que las respaldan. Cuando un prompt nuevo "vota" por un evento, las claves y valores seleccionados entran en la atención y los factores de bajo rango reinstauran el estado recurrente de Mamba2. Con `recall_while_decoding=false`, la selección de recuerdo depende únicamente del prompt. Durante el tiempo de inactividad, un proceso de "sueño" revisa observaciones y relaciones posibles; el tiempo de espera por defecto es de 600 segundos. No se documentan en esta revisión el volumen de tokens de entrenamiento, la composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Comprensión de imagen y texto (pipeline image-text-to-text), con forwards verificados sobre imagen, dos grupos de fotogramas de vídeo y una muestra de audio con una torre Parakeet pequeña.
- Memoria episódica entre peticiones: recuperación de hechos de conversaciones anteriores, correcciones versionadas y consulta de revisiones previas.
- Razonamiento multi-paso y modo de razonamiento, con parser `nemotron_3` en el motor de servicio.
- Tool calling y function calling, con parser `qwen3_coder`.
- Decodificación especulativa EAGLE soportada por el motor SGLang.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes con memoria de cliente a largo plazo: el banco de eventos permite recuperar hechos de sesiones previas sin reinyectar todo el historial, lo que reduce el coste de contexto en conversaciones recurrentes.
- Atención al cliente multi-turno: con 262.144 tokens de ventana y recuperación episódica, el modelo puede mantener el hilo de incidencias largas y recordar correcciones aplicadas por el usuario.
- Análisis de documentos e imágenes combinados: al aceptar entrada image-text-to-text, sirve para extraer y razonar sobre capturas, formularios o figuras dentro de un mismo flujo conversacional.
- Revisión de vídeo por fotogramas: los forwards verificados sobre grupos de fotogramas permiten construir pipelines de descripción y pregunta-respuesta sobre secuencias.
- Agentes con tool calling: el parser `qwen3_coder` y el razonamiento multi-paso habilitan agentes que encadenan llamadas a funciones dentro de SGLang con salida estructurada.
- Despliegue en una sola GPU Blackwell: la cuantización NVFP4 y el perfil de servicio con `--tp-size 1` permiten servir el checkpoint en 96 GB de VRAM, útil para entornos con una única máquina.
- Aislamiento multi-tenant: el volumen `/memory` puede separarse por usuario o inquilino, de modo que cada historial episódico quede aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta revisión. El autor solo reporta mediciones de la prueba SGLang sobre V14 con estos mismos pesos: 5/6 hechos recuperados entre chats, 4/4 prompts no relacionados correctamente tratados, 1/6 correcciones y 1/6 preguntas de dos pasos. La precisión de recuerdo de V16, los juicios del proceso de sueño y la velocidad de decodificación del checkpoint completo de 65,8B no se midieron en este release; la cualificación GPU end-to-end de SGLang se realizó con Qwen3.5-0.8B.

## Requisitos de hardware

- VRAM estimada: el repo pesa 75,0 GB en NVFP4; el perfil de servicio documentado reserva el 90 % de la memoria estática (`--mem-fraction-static 0.90`) y hasta 1.016.382 tokens totales de caché.
- GPU objetivo del ejemplo: una Blackwell de 96 GB, con `--tp-size 1`.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) sin offload o cuantizaciones adicionales no documentadas.
- Despliegue recomendado: SGLang mediante la imagen `lovewin10/sglang-v16:nightly-dev-cu13-20260924-ffac53d7-v16`, con backend de atención FlashInfer, caché KV FP8 E4M3, estado Mamba BF16 y decodificación especulativa EAGLE (top-k 1, 3 pasos, 4 tokens borrador).
- Transformers 5.19.0 con `trust_remote_code=True` para cargar la configuración; el autor recomienda SGLang para servir los pesos NVFP4 completos con memoria entre peticiones.
- Límites de servicio del ejemplo: `--max-running-requests 2`, `--chunked-prefill-size 1024`, `--max-prefill-tokens 16384`, `--max-mamba-cache-size 25`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v16 (este) | 65,8B totales, 12B activos | 262.144 | OpenMDW 1.1 | Hugging Face, 66 descargas | Memoria episódica añadida, NVFP4 |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v15 | 65,8B totales, 12B activos | no disponible | OpenMDW 1.1 | Hugging Face | Mismo conjunto de pesos sin capa de memoria V16 |
| Qwen3.5-0.8B | 0,8B | no disponible | no disponible | Hugging Face | Usado por el autor solo para cualificar SGLang, no comparable en escala |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay benchmarks publicados del checkpoint completo en esta revisión; las métricas de memoria proceden de V14 y son bajas en correcciones (1/6) y preguntas de dos pasos (1/6).
- El nombre comercial indica 120B, pero los safetensors declaran 65,8B parámetros totales; conviene verificar la cifra antes de dimensionar infraestructura.
- La licencia OpenMDW 1.1 no es una licencia permisiva al uso; deben revisarse sus términos antes de un despliegue comercial.
- El modelo requiere `trust_remote_code=True` y código propio (`configuration_nemotron_h_v16.py`, `modeling_nemotron_h_v16.py`), lo que implica auditar el código antes de ejecutarlo en producción.
- La memoria episódica persiste observaciones de chat y respuestas del asistente en un volumen; sin separación por inquilino puede filtrar historial entre usuarios.
- El proceso de sueño se ejecuta tras 600 segundos de inactividad por defecto y consume recursos en ese intervalo.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del inglés sin evaluación propia.
- Riesgo de alucinación y sesgos: no documentados por el autor.
- El soporte de audio se validó solo con una torre Parakeet pequeña en pruebas de CPU con pesos reducidos, no con el checkpoint completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v16
- Checkpoint de origen (v15): https://huggingface.co/LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v15/tree/55d6616a42a7b67fcfb482b532a1aecee5643351
- Resultados anteriores (V14): https://huggingface.co/LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v15/blob/55d6616a42a7b67fcfb482b532a1aecee5643351/README.md#measured
- Imagen SGLang parcheada: https://hub.docker.com/r/lovewin10/sglang-v16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
