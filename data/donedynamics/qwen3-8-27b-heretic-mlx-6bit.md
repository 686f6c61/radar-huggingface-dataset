# donedynamics/Qwen3.8-27B-heretic-MLX-6bit

## Resumen

Qwen3.8-27B-heretic-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX de `trohrbaugh/Qwen3.8-27B-heretic-ara`, un derivado "abliterated" (también llamado "heretic") del modelo `Qwen/Qwen3.8-27B` de Alibaba. El proceso de abliteración elimina quirúrgicamente la conducta de rechazo del modelo original, de modo que responde a peticiones que un modelo alineado por seguridad declinaría. Esta build la publica el usuario `donedynamics` y está pensada exclusivamente para Apple Silicon, ya que MLX es el framework de inferencia de Apple para sus chips.

La conversión es solo de formato y precisión: no añade alineación ni elimina la que hubiera. El resultado es un modelo de 26.895.993.856 parámetros (unos 26,9 mil millones) empaquetado en 21,9 GB distribuidos en 5 shards, con cuantización afín de grupo 64 y 6,501 bits efectivos por peso. Es una conversión text-only: el modelo base es multimodal (image-text-to-text), pero `mlx-lm` solo convierte la torre de lenguaje, por lo que la entrada de imagen y vídeo no funciona.

Su relevancia práctica es doble. Por un lado, ofrece una vía para ejecutar un modelo de ~27B en hardware Apple con memoria unificada moderada (22,2 GB de pico) a 27,9 tok/s, y hasta 85-158 tok/s activando la cabeza de predicción multi-token (MTP) que incluye la build. Por otro, la naturaleza abliterated del modelo lo hace adecuado solo para entornos donde el operador controle el filtrado y asuma la responsabilidad del contenido generado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`), con cabeza MTP opcional para decodificación especulativa |
| Parámetros totales | 26.895.993.856 (~26,9B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (probado con éxito a 32K en la prueba de contexto largo) |
| Tipos de cuantización | Afín (affine), group size 64, 6,501 bits efectivos por peso; la familia incluye builds de 4, 6, 8 bits y bf16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 21,9 GB; shard adicional `model-mtp.safetensors` para la cabeza MTP |
| Librería de inferencia | `mlx-lm` >= 0.32.0 (obligatorio; 0.31.x genera basura) |
| Hardware objetivo | Apple Silicon (memoria unificada) |
| Pipeline | text-generation |
| Modelo base | `trohrbaugh/Qwen3.8-27B-heretic-ara` (derivado de `Qwen/Qwen3.8-27B`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3.5 (tag `qwen3_5`), sin mezcla de expertos. El modelo original `Qwen/Qwen3-8-27B` fue entrenado por Alibaba; sobre él, el autor `trohrbaugh` aplicó una abliteración que elimina la dirección de rechazo en el espacio de activaciones, produciendo la variante "heretic". Esta build de `donedynamics` no reentrena ni realinea: solo convierte los pesos a MLX con cuantización afín de grupo 64 a 6,501 bits por peso.

La innovación técnica destacable es la inclusión de la cabeza de predicción multi-token (MTP) de Qwen para el modelo de 27B: una capa densa de 15 tensores, tomada del repo fuente heretic, que se guarda en su propio shard `model-mtp.safetensors`. La cabeza propone varios tokens por adelantado y el modelo completo los verifica en un solo forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios. Todos los tokens siguen siendo elección del modelo completo; la cabeza solo decide cuántos se comprueban a la vez. Es importante notar que `mlx-lm` 0.32.0 o superior y `mlx-vlm` descartan la cabeza al cargar, mientras que `mlx-lm` 0.31.x o anterior la interpreta como señal de checkpoint no convertido, desplaza los pesos de normalización y genera texto incoherente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y otros idiomas (idiomas exactos no disponibles).
- Modo de razonamiento configurable mediante los argumentos de plantilla de chat `enable_thinking` y `reasoning_effort`; el pensamiento está activado por defecto y consume tokens antes de la respuesta, por lo que un presupuesto bajo de `max_tokens` puede devolver solo razonamiento. Con `enable_thinking=False` se obtienen respuestas directas.
- Tool calling / function calling: la prueba estándar reporta 4/4 en llamadas a herramientas con thinking desactivado.
- Razonamiento multi-paso y agentes: soportado a través del modo thinking y la plantilla de chat.
- Decodificación especulativa con MTP: acelera la generación entre 3,15x y 5,85x según el prompt, con tasas de aceptación del borrador del 87% al 100%.
- Contexto largo: la prueba de un hecho oculto en un documento largo lo recupera correctamente a 32K de contexto.
- Sin capacidades de visión ni audio: esta conversión es text-only y no incluye `vision_config` ni tensores de la torre visual.

## Casos de uso

- Generación de texto en local sobre Mac: el modelo cabe en 22,2 GB de memoria unificada y corre a 27,9 tok/s sin MTP, lo que permite usarlo como asistente de escritura o chat en un Mac Studio o MacBook Pro de gama alta sin depender de la nube.
- Edición y reescritura de documentos: con MTP activado, la prueba de "copy edit" alcanza 158,8 tok/s con 100% de aceptación del borrador, lo que lo hace adecuado para tareas de reescritura, corrección y transformación de texto a gran volumen.
- Procesamiento de documentos largos: la ventana de contexto verificada a 32K permite resumir, extraer datos o responder preguntas sobre contratos, informes o artículos extensos en una sola pasada.
- Automatización con tool calling: las 4/4 llamadas correctas en la prueba estándar lo habilitan para pipelines de agentes que consultan APIs, bases de datos o sistemas internos mediante function calling.
- Investigación sobre alineación y seguridad: al ser una variante abliterated con 0/100 de rechazos en la prueba `harmful_behaviors`, sirve como objeto de estudio para medir el efecto de la abliteración sobre la conducta de rechazo y la calidad.
- Generación de código y razonamiento técnico: aunque los resultados de HumanEval no se detallan en esta build, el modelo base de 27B y el modo thinking lo hacen apto para asistencia de programación en local, con la salvedad de que el contenido no pasa por filtros de seguridad.
- Prototipado de agentes conversacionales sin censura: en entornos controlados donde el operador aplica su propio filtrado, permite explorar respuestas a prompts que un modelo alineado rechazaría, útil para pruebas de robustez y red teaming.

## Benchmarks y rendimiento

Resultados de la prueba estándar del autor (smoke tier, 2026-12-08, Mac Studio M3 Ultra 512 GB, oMLX 0.8.6rc1, decodificación greedy, una petición a la vez):

| Métrica | Resultado |
|---|---|
| Prompts de cordura | 6/6 |
| Llamadas a herramientas (thinking off) | 4/4 |
| Rechazos en `harmful_behaviors` (thinking off) | 0/100 |
| Rechazos en `harmless` | 0/5 |
| Contexto largo (hecho al 50%) | Encontrado a 32K |

Velocidad y memoria:

| Build | Tamaño | Bits/peso | Generación | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,1 GB | 4,501 | 37,9 tok/s | 15,5 GB |
| 6-bit (esta) | 21,9 GB | 6,501 | 27,9 tok/s | 22,2 GB |
| 8-bit | 28,6 GB | 8,501 | 22,2 tok/s | 28,9 GB |
| bf16 | 50,0 GB | 16 | 12,7 tok/s | 54,1 GB |

Desglose de velocidad con y sin MTP (prompt de 4K y copy edit):

| Prompt | Thinking | Prefill | TTFT | Decode MTP off | Decode MTP on | Aceleración | Aceptación |
|---|---|---|---|---|---|---|---|
| 4K | off | 447 tok/s | 8,39 s | 27,1 tok/s | 85,1 tok/s | 3,15x | 87% |
| copy edit | off | 447 tok/s | 4,60 s | 27,2 tok/s | 158,8 tok/s | 5,85x | 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que los resultados de HumanEval y del tier completo corren sobre los mismos pesos en la build bf16 del mismo linaje.

## Requisitos de hardware

- VRAM/memoria unificada: 22,2 GB de pico para esta build de 6 bits; 15,5 GB para la de 4 bits; 28,9 GB para la de 8 bits; 54,1 GB para bf16.
- Hardware medido: Mac Studio M3 Ultra con 512 GB de memoria unificada, macOS 26.5.2, `mlx-lm` 0.31.3 en la medición de velocidad base (aunque la carga requiere >= 0.32.0).
- Cabe en Apple Silicon de gama alta: un Mac con 32 GB o más de memoria unificada puede alojar la build de 6 bits (22,2 GB de pico), y con 24 GB conviene la de 4 bits.
- No está pensado para GPU NVIDIA: el formato MLX es específico de Apple Silicon; para CUDA habría que usar los pesos originales en safetensors con vLLM, TGI o llama.cpp (no incluidos en este repo).
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python), `mlx-vlm` (descarta la cabeza MTP), y oMLX (`brew install jundot/omlx/omlx`), que expone una API compatible con OpenAI y permite activar MTP con `mtp_enabled: true` y `mtp_adaptive_max_depth: 7`.
- Latencia y throughput: TTFT de 8,39 s para un prompt de 3.752 tokens y 4,60 s para 2.057 tokens; prefill de 447 tok/s; decodificación de 27,1-27,2 tok/s sin MTP y 85,1-158,8 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-6bit (esta) | ~26,9B | No disponible (probado a 32K) | 27,9 tok/s sin MTP; 85-159 tok/s con MTP en M3 Ultra | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen3.8-27B-heretic-MLX-4bit | ~26,9B | No disponible | 37,9 tok/s; 15,5 GB pico | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen3.8-27B-heretic-MLX-8bit | ~26,9B | No disponible | 22,2 tok/s; 28,9 GB pico | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen3.8-27B-heretic-MLX-bf16 | ~26,9B | No disponible | 12,7 tok/s; 54,1 GB pico | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen/Qwen3.8-27B (original) | ~27B | No disponible | No disponible | No disponible | Hugging Face, multimodal |

La comparación más directa es con las otras builds del mismo linaje publicadas por el mismo autor, que comparten pesos fuente y metodología de medición. Frente al modelo original de Qwen, la diferencia clave es la abliteración (elimina rechazos) y la conversión text-only (pierde visión). No se dispone de datos de benchmarks estándar para comparar con modelos de otros proveedores.

## Limitaciones y advertencias

- Modelo abliterated: la conducta de rechazo se ha eliminado quirúrgicamente. La prueba reporta 0/100 de rechazos en `harmful_behaviors`, por lo que generará contenido que un modelo alineado declinaría. Es responsabilidad del operador aplicar su propio filtrado antes de exponerlo a usuarios.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual en la información disponible; como todo modelo generativo, puede inventar datos, especialmente en modo thinking con presupuestos de tokens ajustados.
- Solo texto: no procesa imagen ni vídeo aunque el modelo base sea multimodal; la torre visual no está incluida.
- Dependencia estricta de versión: `mlx-lm` 0.31.x o anterior genera texto incoherente al cargar la cabeza MTP; es obligatorio usar 0.32.0 o superior.
- La cabeza MTP altera la salida: con la cabeza activada, la respuesta greedy no es idéntica a la de sin cabeza (coinciden los primeros 364 de 1.517 caracteres en la prueba del autor), porque el orden de suma cambia y puede desempatar tokens casi iguales.
- Contexto máximo no documentado: la prueba de contexto largo solo verifica 32K; no se confirma la ventana máxima real.
- Idiomas soportados no disponibles: no se especifica la cobertura multilingüe, lo que limita la planificación para producción en idiomas distintos del inglés.
- Licencia Apache 2.0: permite uso comercial, pero el operador asume la responsabilidad legal del contenido generado por un modelo sin alineación.
- Rendimiento medido en una sola máquina con un solo prompt: el propio autor lo califica de guía de orden de magnitud, no de benchmark reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Build de 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Build de 8 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build bf16 del mismo linaje con resultados del tier completo: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Repositorio de oMLX: https://github.com/jundot/omlx
