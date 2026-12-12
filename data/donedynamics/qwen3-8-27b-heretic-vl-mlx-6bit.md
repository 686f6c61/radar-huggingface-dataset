# donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit

## Resumen

Qwen3.8-27B-heretic-VL-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, publicada por el usuario donedynamics. Está pensada específicamente para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`, y conserva el codificador visual intacto (333 de los 2180 tensores pertenecen a `vision_tower`), por lo que acepta entradas de imagen y texto. El modelo base es una derivación "abliterated" (denominada heretic) de Qwen/Qwen3.8-27B, a la que se le ha eliminado quirúrgicamente el comportamiento de rechazo; esta conversión solo cambia formato y precisión, sin añadir ni retirar alineamiento.

El interés de esta ficha radica en tres factores concretos: es una de las pocas conversiones MLX de un modelo de 27.781 millones de parámetros que mantiene la torre de visión funcional, incluye la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa, y ofrece tasas de generación medidas (29,2 tok/s sin MTP, hasta 84,3 tok/s con MTP en prompts de 4K) en un Mac Studio M3 Ultra. El repositorio ocupa 23,2 GB y se distribuye en 5 shards safetensors.

La relevancia práctica es doble: por un lado, permite inferencia multimodal local en hardware de consumo de gama alta (Apple Silicon con memoria unificada), sin depender de GPUs NVIDIA ni de servicios en la nube; por otro, al estar abliterated, requiere que el integrador aplique sus propios filtros de seguridad, ya que el modelo responderá a peticiones que un modelo alineado rechazaría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Qwen3.8 + torre de visión), con cabeza MTP para decodificación especulativa; formato MLX |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits (6,661 bits/peso efectivos); existen builds hermanos en 4 bits, 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 21,3 GB; shard adicional `model-mtp.safetensors` |
| Tamaño del repositorio | 23,2 GB |
| Pipeline | image-text-to-text |
| Librería | mlx-vlm |
| Hardware objetivo | Apple Silicon (memoria unificada) |
| Memoria pico medida | 27,0 GB (6 bits, prompt multimodal de 470 tokens) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de la familia Qwen3.8, con una torre de lenguaje de 27,78 B de parámetros y una torre de visión separada que procesa parches de imagen. Esta conversión no entrena el modelo: parte de trohrbaugh/Qwen3.8-27B-heretic-ara (a su vez derivado de Qwen/Qwen3.8-27B) y aplica cuantización de 6 bits en formato MLX. El detalle del dataset de entrenamiento original, el número de tokens y la composición del corpus no están disponibles en la información proporcionada.

La innovación técnica destacable es la cabeza de predicción multi-token (MTP): una capa densa de 15 tensores, distribuida en su propio shard `model-mtp.safetensors`, que propone varios tokens por adelantado y deja que el modelo completo los verifique en una sola pasada forward. Cada token aceptado cuesta un paso en lugar de varios, pero la elección final de cada token sigue siendo la del modelo completo. La cabeza se entrenó sobre el modelo original y se conserva tal cual en esta conversión. Es importante notar que `mlx-lm` 0.32.0 o superior y `mlx-vlm` descartan la cabeza al cargar, mientras que `mlx-lm` 0.31.x e inferiores la interpretan como señal de checkpoint no convertido, desplazan los pesos de normalización y generan texto corrupto.

El modelo base heretic se obtuvo mediante ablación de la conducta de rechazo; esta conversión no aplica ningún proceso adicional de alineamiento (RLHF, DPO ni similar) ni elimina el ya ausente.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible.
- Comprensión de imágenes: el codificador visual está presente y verificado; en las pruebas del autor identificó correctamente formas, colores, posiciones y cadenas de texto en una imagen sintética.
- Razonamiento explícito: la plantilla de chat admite `enable_thinking` y `reasoning_effort`; el modo thinking está activado por defecto y consume tokens antes de la respuesta.
- Decodificación especulativa mediante la cabeza MTP, con aceleraciones de 3,08x a 6,59x según el tipo de prompt.
- Respuestas sin rechazo (abliterated): atiende peticiones que un modelo alineado declinaría.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y la ventana de contexto (no especificada) podrían habilitarlo.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos escaneados en local: el modelo lee imágenes y extrae texto y estructura (el autor verificó lectura exacta de cadenas como `7391-ZQ`), lo que permite procesar facturas, formularios o capturas sin enviar datos a la nube.
- Asistencia en escritorio para macOS: integrado vía `mlx-vlm` u oMLX con API compatible con OpenAI, puede servir como backend de un asistente que describa capturas de pantalla o imágenes pegadas por el usuario.
- Edición y revisión de texto a gran velocidad: con MTP activado alcanza 184,7 tok/s en tareas de copy edit con 100% de aceptación de borradores, adecuado para reescritura masiva de documentación.
- Investigación sobre alineamiento y seguridad: al ser abliterated, sirve para estudiar la conducta de rechazo, comparar respuestas frente al modelo original y evaluar mecanismos de filtrado externos.
- Prototipado multimodal sin GPU NVIDIA: un equipo Apple Silicon con 32 GB o más de memoria unificada puede ejecutar el build de 6 bits (27,0 GB pico) para validar ideas antes de escalar a infraestructura dedicada.
- Generación de descripciones de imágenes para accesibilidad: el pipeline image-text-to-text permite producir texto alternativo automático en lotes, con la ventaja de que los datos no salen del dispositivo.
- Evaluación comparativa de cuantizaciones: los cuatro builds (4, 6, 8 bits y bf16) del mismo modelo permiten medir el impacto de la precisión en calidad y velocidad sobre el mismo hardware.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí aporta mediciones de velocidad e inferencia realizadas en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, `mlx-vlm` 0.6.13, con un prompt multimodal de 470 tokens y una sola ejecución:

| Build | Tamaño | Bits/peso | Generación (tok/s) | Memoria pico |
|---|---|---|---|---|
| 4 bits | 15,0 GB | 4,695 | 38,9 | 19,2 GB |
| 6 bits (este repo) | 21,3 GB | 6,661 | 29,2 | 27,0 GB |
| 8 bits | 27,5 GB | 8,627 | 23,1 | 34,7 GB |
| bf16 | 51,0 GB | 16 | 13,2 | 55,8 GB |

Procesamiento de prompt: 303-331 tok/s en los cuatro builds. Aceleración con MTP en el build de 6 bits:

| Prompt | Thinking | MTP off | MTP on | Aceleración | Aceptación de borradores |
|---|---|---|---|---|---|
| 4K | off | 27,4 tok/s | 84,3 tok/s | 3,08x | 87% |
| Copy edit | off | 28,0 tok/s | 184,7 tok/s | 6,59x | 100% |

El autor advierte que son mediciones de una sola máquina y un solo prompt, útiles como guía de orden de magnitud, no como benchmark reproducible. Además, con MTP activado la salida greedy no es idéntica a la de MTP desactivado: en una prueba de 384 tokens, ambas respuestas coincidieron en los primeros 608 de 1562 caracteres y luego divergieron por reordenación de operaciones en la verificación.

## Requisitos de hardware

- VRAM/memoria unificada: 27,0 GB de pico medidos para el build de 6 bits con prompt multimodal; aproximadamente 4-6 GB por encima del equivalente solo-texto por la torre de visión y las activaciones de parches.
- GPU recomendadas: Apple Silicon con memoria unificada; la medición de referencia usa un Mac Studio M3 Ultra con 512 GB. Para 27,0 GB de pico se necesita un equipo con al menos 32 GB de memoria unificada, con margen para el sistema.
- GPU de consumo: no está pensado para GPUs NVIDIA ni AMD; el formato MLX es específico de Apple Silicon. En un Mac con 32 GB el margen es ajustado; 64 GB o más es lo recomendable.
- Opciones de despliegue: `mlx-vlm` (CLI y API Python), oMLX (`omlx serve`, con API compatible con OpenAI y soporte de MTP configurable mediante `mtp_enabled` y `mtp_adaptive_max_depth`), y `mlx_lm.server` para texto (con la advertencia de fallo por límite de recursos de Metal tras unos 10K tokens generados en una sola petición con la versión 0.32.2).
- Latencia y throughput: 29,2 tok/s de generación y 303-331 tok/s de prefill en el build de 6 bits; hasta 84,3 tok/s (prompt 4K) y 184,7 tok/s (copy edit) con MTP activado.
- Requisito de versión: `mlx-lm` 0.32.0 o superior y `mlx-vlm` actualizado; versiones 0.31.x o anteriores generan salida corrupta por el manejo de la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-6bit (este) | 27,78 B | no disponible | MLX, Apple Silicon | Apache 2.0 | Visión + MTP, abliterated |
| Qwen3.8-27B-heretic-VL-MLX-4bit | 27,78 B | no disponible | MLX, Apple Silicon | Apache 2.0 | Mismo modelo, 38,9 tok/s, 19,2 GB pico, menor precisión |
| Qwen3.8-27B-heretic-VL-MLX-8bit | 27,78 B | no disponible | MLX, Apple Silicon | Apache 2.0 | Mismo modelo, 23,1 tok/s, 34,7 GB pico, mayor precisión |
| trohrbaugh/Qwen3.8-27B-heretic-ara (base) | 27,78 B | no disponible | Safetensors (formato original) | no disponible | Modelo fuente abliterated; sin cuantizar para MLX |
| Qwen/Qwen3.8-27B (original) | 27,78 B | no disponible | Safetensors | no disponible | Modelo alineado; rechaza peticiones que la variante heretic acepta |

No se dispone de datos de benchmarks que permitan comparar rendimiento de calidad frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo abliterated: responde a peticiones que un modelo alineado rechazaría. El autor recomienda evaluarlo antes de exponerlo a usuarios y aplicar filtrado propio según el caso de uso.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser una conversión de cuantización, puede degradar ligeramente respecto a bf16, aunque no se aportan métricas de calidad.
- Divergencia con MTP: la salida greedy con la cabeza activada no es idéntica a la de sin ella (coincidencia de 608 de 1562 caracteres en la prueba del autor); para reproducibilidad estricta, desactivar MTP.
- Modo thinking activado por defecto: consume tokens antes de la respuesta; con `max_tokens` bajo puede devolver solo razonamiento.
- Fallo conocido en `mlx_lm.server` 0.32.2 y `main`: error `[metal::malloc] Resource limit (499000) exceeded` tras unos 10K tokens generados en una petición, por un contador de padding perezoso en capas recurrentes; no es un problema de memoria real.
- Incompatibilidad con `mlx-lm` 0.31.x e inferiores: la cabeza MTP se interpreta mal y produce texto corrupto.
- Específico de Apple Silicon: no ejecutable en GPUs NVIDIA/AMD ni en CPU x86 mediante este formato.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Contexto máximo no documentado; planificar despliegues con prompts largos requiere validación propia.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineamiento traslada al integrador la responsabilidad sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Build 8 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Build solo-texto 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
