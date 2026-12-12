# atdev-company/Qwen3.8-27B-atdev-c1

## Resumen

atdev-company/Qwen3.8-27B-atdev-c1 es un paquete de artefactos de inferencia (no un modelo autónomo) publicado por atdev-company para servir el modelo base Qwen/Qwen3.8-27B en una única GPU A100 de 80 GB con vLLM 0.31.0. Combina una superposición de cuantización de 3 bits (W3, formato compressed-tensors/GPTQ con esquema w4a16) sobre el checkpoint INT4 de RedHatAI y un modelo borrador DFlash2 d16 para decodificación especulativa, empaquetados junto al motor atdev-serve. El repositorio ocupa 13,9 GB e incluye dos perfiles de despliegue: c1m (un cliente, multi-turno, con caché de prefijo) y c1s (un cliente, petición única).

El problema que resuelve es el coste de latencia y energía al servir un modelo denso de 27B en producción con un solo usuario concurrente: según la model card, el perfil c1m alcanza 198,6 tokens de salida por segundo frente a 24,1 del modelo bf16 en vLLM estándar (8,2x) y 58,4 de la mejor configuración INT4 estándar (3,40x) sobre una traza de agente de 2 sesiones y 38 turnos con contexto de hasta 111k tokens. El perfil c1s llega a 408,9 tok/s en decodificación (14,2x frente a bf16 y 2,08x frente a la mejor configuración estándar) en 96 prompts de hasta 1.024 tokens de salida.

Es relevante ahora porque demuestra una vía práctica de aceleración en pila completa (cuantización más drafter más motor) sin modificar vLLM, manteniendo la API compatible con OpenAI y una ventana de 131.072 tokens con caché de prefijo. La licencia del paquete es Apache 2.0 y los perfiles publicados están ajustados específicamente a A100 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B) con superposición de cuantización W3 y drafter DFlash2 d16 para decodificación especulativa |
| Parametros totales | 27B (modelo base); el paquete no declara recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (perfil c1m, con caché de prefijo; tasa de acierto 0,95 en la traza de 111k) |
| Tipos de cuantizacion | 3-bit (W3) sobre INT4, esquema w4a16, GPTQ / compressed-tensors; variantes c1m-accuracy y c1s-accuracy sin la superposición de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vLLM; compatible con compressed-tensors) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: parte de Qwen/Qwen3.8-27B como modelo base, del checkpoint cuantizado RedHatAI/Qwen3.8-27B-INT4 como objetivo de inferencia y de z-lab/Qwen3.8-27B-DFlash2 como familia de drafter. Sobre el objetivo INT4 se aplica una superposición de cuantización de 3 bits (W3) en formato compressed-tensors con esquema w4a16, y se añade un drafter DFlash2 d16 que actúa como modelo borrador para decodificación especulativa. El motor atdev-serve se instala junto a vLLM 0.31.0 sin modificarlo y expone una API compatible con OpenAI.

Los perfiles c32 (hermano atdev-company/Qwen3.8-27B-atdev-c32) usan un sidecar Hadamard W4A4 y MTP integrado, y no emplean los ficheros de drafter de este repositorio; los perfiles c1 documentados aquí sí los usan. La model card cita los datasets HuggingFaceH4/ultrachat_200k y openai/gsm8k, presumiblemente para las compuertas de precisión (accuracy gates) con las que se validan las variantes aceleradas, aunque no se detalla el proceso de entrenamiento ni el volumen de datos. Las cifras de rendimiento se midieron en frío, mediana de 3 ejecuciones, sobre una A100 80 GB, comparando contra ejecuciones únicas de vLLM 0.31.0 en bf16 (MTP k=3, caché de prefijo activada) en otra A100 de la misma máquina.

## Capacidades

- Generación de texto y conversación multi-turno con contexto largo: el perfil c1m mantiene conversaciones crecientes con caché de prefijo y ventana de 131.072 tokens.
- Razonamiento y matemáticas: el paquete se valida con compuertas de precisión sobre openai/gsm8k, lo que indica que el pipeline conserva capacidad de resolución de problemas aritméticos.
- Codificación y agentes: el perfil c1m está explícitamente orientado a agentes de programación y trazas de agente de múltiples turnos (2 sesiones x 38 turnos en la evaluación publicada).
- Decodificación especulativa: el drafter DFlash2 d16 acelera la generación sin cambiar la distribución del modelo objetivo en la práctica.
- Servicio compatible con OpenAI: el motor expone la API habitual de chat completions, lo que facilita la integración con clientes existentes.
- Modo de precisión alternativa: las variantes c1m-accuracy y c1s-accuracy ofrecen las mismas pilas sin la superposición de 3 bits para casos donde la fidelidad numérica es prioritaria.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación en solitario: un desarrollador ejecuta un agente de código que encadena decenas de turnos con contexto creciente; c1m mantiene 198,6 tok/s de salida en una traza de 38 turnos y 111k tokens, lo que reduce el tiempo de pared de 2.716 s a 301 s frente a bf16.
- Asistente de chat de sesión larga: con caché de prefijo y tasa de acierto de 0,95, el perfil c1m evita recalcular el historial en cada turno, adecuado para atención al usuario con conversaciones que superan las decenas de miles de tokens.
- Generación de documentación o código en lote: el perfil c1s, orientado a peticiones independientes, alcanza 408,9 tok/s en decodificación con 96 prompts de hasta 1.024 tokens, útil para pipelines de generación masiva donde cada petición es autocontenida.
- Evaluación comparativa de modelos: las variantes c1m-accuracy y c1s-accuracy permiten medir el impacto de la superposición de 3 bits frente a la pila sin cuantización adicional sobre los mismos datos de validación (ultrachat_200k, gsm8k).
- Despliegue en una sola GPU para prototipos de investigación: el paquete cabe en una A100 80 GB y se instala con install.sh y serve.sh, lo que simplifica levantar un endpoint compatible con OpenAI en un servidor único.
- Reducción de coste energético en inferencia: la model card reporta 2,22 J por token de salida frente a 6,10 J de vLLM estándar a max_tokens 2048, relevante para despliegues con restricciones de consumo.
- Servicio de razonamiento aritmético verificado: las compuertas de precisión sobre gsm8k permiten usar el perfil c1s en tareas de matemáticas de un solo turno donde se exige exactitud numérica.

## Benchmarks y rendimiento

Datos publicados en la model card (A100 80 GB, mediana de 3 ejecuciones en frío para c1m; ejecución única para bf16):

| Metrica | bf16 vLLM 0.31.0 | Mejor config. INT4 estandar | atdev c1m / c1s |
|---|---|---|---|
| Multi-turno, tok/s salida (max_tokens 2048) | 24,1 | 58,4 | 198,6 (c1m) |
| Multi-turno, tiempo de pared (s) | 2.716,3 | 1.136,3 | 301,2 (c1m) |
| Multi-turno, tok/s (max_tokens 128) | no disponible | no disponible | 5,3x vs bf16 (c1m) |
| Multi-turno, tok/s (max_tokens 512) | no disponible | no disponible | 7,7x vs bf16 (c1m) |
| Single-turn, tok/s decodificacion | 28,9 | 196,5 | 408,9 (c1s) |
| Single-turn, tok/s (solo motor, sin drafter) | no disponible | no disponible | 284,4 (c1s) |
| Energia por token de salida (J) | 6,10 | no disponible | 2,22 (c1m) |
| Energia total de la traza (kJ) | 405 | no disponible | 133 (c1m) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; la model card solo menciona que las variantes superan "compuertas de precisión" sin detallar puntuaciones.

## Requisitos de hardware

- VRAM estimada: los perfiles publicados están ajustados a una A100 80 GB; el repositorio de pesos ocupa 13,9 GB, pero el requisito real incluye el objetivo INT4, la superposición W3, el drafter y la caché KV para 131.072 tokens, por lo que no cabe holgadamente en GPUs de consumo de 24 GB.
- GPU recomendadas: NVIDIA A100 80 GB (objetivo declarado de los perfiles c1m y c1s). Otras GPUs NVIDIA con suficiente VRAM y CUDA compatible no están validadas en la información disponible.
- GPU de consumo: no disponible; no se documenta soporte para RTX 4090 u otras tarjetas de 24 GB con estos perfiles.
- Entorno: Linux, toolkit CUDA 13.0 con nvcc y acceso a Hugging Face.
- Opciones de despliegue: vLLM 0.31.0 sin modificar más el motor atdev-serve (install.sh, serve.sh c1m o serve.sh c1s). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 198,6 tok/s de salida en multi-turno (c1m) y 408,9 tok/s de decodificación en single-turno (c1s) sobre A100 80 GB; arranque en frío y mediana de 3 ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atdev-company/Qwen3.8-27B-atdev-c1 | 27B (base) | 131.072 | 198,6 tok/s multi-turno; 408,9 tok/s single-turno (A100 80 GB) | Apache 2.0 | Hugging Face (repo de artefactos, requiere atdev-serve) |
| Qwen/Qwen3.8-27B (bf16) | 27B | no disponible en la informacion | 24,1 tok/s multi-turno; 28,9 tok/s single-turno (vLLM estándar) | no disponible en la informacion | Hugging Face |
| RedHatAI/Qwen3.8-27B-INT4 | 27B (INT4) | no disponible en la informacion | 58,4 tok/s multi-turno; 196,5 tok/s single-turno (mejor config. estándar) | no disponible en la informacion | Hugging Face |
| atdev-company/Qwen3.8-27B-atdev-c32 | 27B (base) | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face (perfiles c32m y c32s, sidecar Hadamard W4A4) |

## Limitaciones y advertencias

- No es un modelo autónomo: el repositorio contiene artefactos (superposición W3 y drafter) que deben cargarse junto al objetivo INT4 mediante atdev-serve; no funciona con un pipeline estándar de transformers.
- Dependencia de hardware concreta: los perfiles están ajustados a una A100 80 GB con CUDA 13.0; el rendimiento en otras GPUs no está validado y podría degradarse o fallar.
- Cuantización de 3 bits: la superposición W3 puede introducir pérdida de precisión; la model card solo indica que se superan compuertas de precisión sin publicar puntuaciones de benchmarks de calidad.
- Riesgo de alucinación: inherente al modelo base Qwen3.8-27B; no se documentan mitigaciones específicas en el paquete.
- Sesgos: no disponible en la información proporcionada.
- Idiomas: no disponible; no se declara cobertura multilingüe para este paquete.
- Contexto: la ventana de 131.072 tokens se declara para c1m con caché de prefijo; no se especifica el comportamiento de c1s en contextos largos.
- Licencia: Apache 2.0 para el paquete, pero el uso comercial del modelo base y del checkpoint INT4 depende de sus respectivas licencias, no detalladas en la información disponible.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card está truncada, por lo que parte de la documentación técnica no está disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/atdev-company/Qwen3.8-27B-atdev-c1
- Repositorio hermano c32: https://huggingface.co/atdev-company/Qwen3.8-27B-atdev-c32
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint INT4: https://huggingface.co/RedHatAI/Qwen3.8-27B-INT4
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor atdev-serve: https://github.com/atdev-company/atdev-serve
- Guía de instalación con agente de IA: https://github.com/atdev-company/atdev-serve/blob/main/AI_SETUP.md
- Organización en Hugging Face: https://huggingface.co/atdev-company
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset gsm8k: https://huggingface.co/datasets/openai/gsm8k
