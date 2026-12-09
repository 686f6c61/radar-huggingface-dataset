# needmorevramog/Inkling-2-Mini-exl3-4.0bpw

## Resumen

Inkling-2-Mini-exl3-4.0bpw es una cuantización EXL3 en formato de 4 bits del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y publicado bajo licencia Apache 2.0. La cuantización la firma el usuario needmorevramog y está pensada para su uso con exllamav3 (versión 1.6.9 o superior), la librería de inferencia de turboderp. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad de procesamiento de imagen y texto, etiquetado en Hugging Face con el pipeline image-text-to-text.

El checkpoint cuantizado ocupa 14,6 GB en disco y contiene 7.285.686.544 parámetros según los tensores safetensors. La receta de cuantización es mixta: capas del decodificador a 4,0 bits por peso (bpw), cabeza de salida a 8 bpw, embeddings en FP16 sin cuantizar, torre de visión a 6 bpw y una cabeza draft DSpark (MTP, multi-token prediction) a 4 bpw que habilita decodificación especulativa. Los pesos de origen son el checkpoint oficial NVFP4 del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una cuantización de alta calidad que conserva el 95,8-96,1 % del top-1 del modelo NVFP4 de referencia, con un incremento de perplejidad de solo el 0,11-0,49 %; por otro, demuestra que un MoE multimodal de 7,3 mil millones de parámetros totales puede ejecutarse en una GPU de consumo como la RTX 3090 con velocidades de generación superiores a 100 tokens por segundo, gracias a la combinación de EXL3 y la cabeza especulativa DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP DSpark |
| Parametros totales | 7.285.686.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación de rendimiento usa ventanas de 2.048 y 8.192 tokens) |
| Tipos de cuantizacion | EXL3 mixta: decodificador 4,0 bpw, cabeza de salida 8 bpw, embeddings FP16, torre de visión 6 bpw, cabeza DSpark 4 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, exllamav3 1.6.9+) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos corresponden a la ficha del modelo original y aquí figuran como no disponibles. Lo que sí se documenta es la presencia de una cabeza DSpark de predicción multi-token (MTP) que actúa como draft head para decodificación especulativa.

La innovación técnica destacable de esta versión es la propia receta de cuantización EXL3 con anchos de bits diferenciados por componente: se preservan los embeddings en FP16 y se da más precisión a la cabeza de salida (8 bpw) y a la torre de visión (6 bpw), mientras que las capas del decodificador y la cabeza draft bajan a 4 bpw. La calibración se realizó con la traza de autocalibración de turboderp (`cal_trace.safetensors`), compuesta por 250 filas y 433.932 tokens de conversaciones con las propias respuestas de razonamiento del modelo. La decodificación especulativa con DSpark y `--dynamic_draft` es la palanca de rendimiento principal en producción.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat propia del modelo.
- Razonamiento explícito: la model card menciona "reasoning on" y respuestas de razonamiento del propio modelo en la traza de calibración (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión cuantizada a 6 bpw.
- Decodificación especulativa mediante la cabeza DSpark (MTP), con modo dinámico de draft.
- Capacidad de agente y código: los benchmarks de velocidad incluyen cargas "agentic, code", "agentic, curl" y "coding".
- Traducción y generación creativa, tanto con razonamiento como sin él.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 14,6 GB en disco y aproximadamente 105 tokens/s de generación en una RTX 3090, el modelo puede servir chat multi-turno en una sola GPU de 24 GB, adecuado para prototipos y uso personal.
- Agentes de código en pipelines de CI/CD: la carga "agentic, code" alcanza 165,1 tokens/s con DSpark (1,86x de aceleración), lo que lo hace viable para tareas de edición y generación de código con múltiples pasos donde la latencia importa.
- Automatización de tareas de red y shell: la carga "agentic, curl" rinde 126,6 tokens/s con draft (1,56x), útil para agentes que generan y ejecutan comandos de terminal o peticiones HTTP.
- Traducción automática de documentos: la carga de traducción rinde 112,8 tokens/s con DSpark (1,22x) y el modelo mantiene calidad de razonamiento, por lo que sirve para traducción con contexto largo en ventanas de 8.192 tokens.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios y responder en texto, desplegado con exllamav3 o tabbyAPI.
- Generación creativa y redacción asistida: con 109,4 tokens/s en modo razonamiento creativo (1,13x con draft), es adecuado para borradores largos donde se prioriza calidad sobre velocidad punta.
- Evaluación e investigación de cuantizaciones: la model card ofrece métricas KLD y de perplejidad frente a NVFP4, lo que lo convierte en un caso de estudio reproducible para quien investigue técnicas de cuantización mixta.

## Benchmarks y rendimiento

Calidad frente al NVFP4 de referencia (GGUF en llama.cpp b12962, RTX 3090):

| Metrica | WikiText-2 test | Chat calibracion (in-sample) | Chat held-out |
|---|---|---|---|
| Tokens evaluados | 155.496 | 65.472 | 38.874 |
| Top-1 igual a NVFP4 | 95,80 % ± 0,05 | 96,08 % ± 0,08 | 95,91 % ± 0,10 |
| KLD media | 0,00988 | 0,01368 | 0,01653 |
| KLD mediana | 0,00477 | 0,00256 | 0,00257 |
| Perplejidad NVFP4 | 5,9363 | 2,3180 | 2,5612 |
| Perplejidad EXL3 | 5,9651 (+0,49 %) | 2,3205 (+0,11 %) | 2,5737 (+0,49 %) |

Velocidad en RTX 3090 (EXL3 4.0 bpw frente a NVFP4 GGUF):

| Procesamiento de prompt (tokens/s) | EXL3 4.0 bpw | NVFP4 GGUF |
|---|---|---|
| 256 tokens | 1.187 | 1.611 |
| 512 tokens | 2.078 | 2.087 |
| 1.024 tokens | 2.658 | 1.998 |
| 2.048 tokens | 3.152 | 1.931 |
| 4.096 tokens | 3.608 | 1.855 |
| 8.192 tokens | 3.587 | 1.784 |

| Generacion (tokens/s, 100 tokens) | EXL3 4.0 bpw | NVFP4 GGUF |
|---|---|---|
| Profundidad 0 | 105,3 | 83,6 |
| Profundidad 1.024 | 104,9 | 83,6 |
| Profundidad 2.048 | 104,5 | 82,4 |
| Profundidad 4.096 | 103,2 | 81,6 |
| Profundidad 7.936 | 102,0 | 80,2 |

Decodificación especulativa DSpark (greedy, hasta 1.024 tokens nuevos):

| Carga | Sin draft | Con DSpark | Aceleracion |
|---|---|---|---|
| Agentic, code | 88,6 t/s | 165,1 t/s | 1,86x |
| Agentic, curl | 81,1 t/s | 126,6 t/s | 1,56x |
| Translation | 92,1 t/s | 112,8 t/s | 1,22x |
| Translation (reasoning) | 93,0 t/s | 112,9 t/s | 1,21x |
| Creative (reasoning) | 97,1 t/s | 109,4 t/s | 1,13x |
| Coding | 98,2 t/s | 98,7 t/s | 1,00x |
| Creative | 95,6 t/s | 90,6 t/s | 0,95x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,6 GB de pesos más caché KV y overhead de exllamav3; en la RTX 3090 (24 GB) las pruebas se ejecutaron con `--max_length 8192 --cache_size 16384`, por lo que el modelo cabe holgadamente en 24 GB.
- GPU recomendadas: RTX 3090 (referencia medida), RTX 4090, A100 y H100. Cualquier GPU con al menos 20-24 GB de VRAM es suficiente para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090; en GPUs de 16 GB requeriría reducir contexto o caché.
- Opciones de despliegue: exllamav3 (librería nativa, requisito 1.6.9 o superior), tabbyAPI con `draft_mode: mtp`, y el script `examples/chat.py -m Inkling-2-Mini-exl3-4.0bpw --mtp --dynamic_draft`. No es compatible con llama.cpp ni Ollama en este formato.
- Latencia y throughput: generación de 102-105 tokens/s sin draft y hasta 165 tokens/s con DSpark en cargas de código agéntico; procesamiento de prompt de 1.187 a 3.608 tokens/s según longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini EXL3 4.0 bpw (este) | 7.285.686.544 | no disponible | EXL3 4.0 bpw mixto | Apache 2.0 | Hugging Face, exllamav3 |
| Inkling-2-Mini NVFP4 GGUF | no disponible | no disponible | NVFP4 GGUF | Apache 2.0 | ggml-org/Inkling-2-Mini-GGUF, llama.cpp |
| Inkling-2-Mini (base) | no disponible | no disponible | safetensors oficiales | Apache 2.0 | thinkingmachines/Inkling-2-Mini |
| turboderp/Inkling-2-Mini-exl3 | no disponible | no disponible | EXL3 (varias bpw) | Apache 2.0 | Hugging Face |

La comparativa de rendimiento entre este checkpoint y el NVFP4 está documentada en la sección de benchmarks: el EXL3 gana en generación (105,3 frente a 83,6 tokens/s) y en procesamiento de prompts largos (3.587 frente a 1.784 tokens/s a 8.192 tokens), mientras que el NVFP4 es más rápido en prompts cortos de 256 tokens (1.611 frente a 1.187 tokens/s).

## Limitaciones y advertencias

- Requiere exllamav3 1.6.9 o superior; no funciona con llama.cpp, Ollama ni TGI en este formato.
- El formato EXL3 está atado al ecosistema de turboderp; la portabilidad a otros motores de inferencia es nula.
- Los datos de sesgos, alucinación e idiomas del modelo base no están documentados en esta ficha; se remiten a la model card de thinkingmachines/Inkling-2-Mini.
- La cuantización introduce una pérdida medible: entre el 3,9 % y el 4,2 % de los tokens top-1 no coinciden con NVFP4, y la perplejidad sube hasta un 0,49 % en texto de WikiText-2.
- La calibración se hizo con respuestas del propio modelo; el rendimiento en dominios muy alejados del chat y el código puede degradarse más de lo que indican las métricas in-sample.
- La decodificación especulativa DSpark no acelera todas las cargas: en generación creativa sin razonamiento rinde un 0,95x, es decir, ligeramente más lenta que sin draft.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base y de los datos de calibración de turboderp antes de redistribuir.
- El número de descargas (29) y likes (1) es muy bajo, lo que sugiere poca validación comunitaria independiente de esta cuantización concreta.

## Enlaces

- Modelo cuantizado: https://huggingface.co/needmorevramog/Inkling-2-Mini-exl3-4.0bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización de referencia de turboderp: https://huggingface.co/turboderp/Inkling-2-Mini-exl3
- GGUF NVFP4 de referencia: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
