# mlboydaisuke/Qwen3.5-4B-ExecuTorch

## Resumen

Qwen3.5-4B-ExecuTorch es la exportación en formato ExecuTorch (`.pte`) del modelo Qwen3.5-4B, publicada por el usuario mlboydaisuke para ejecución en dispositivo (*on-device*) con el backend XNNPACK. El paquete cuantiza las capas lineales a 8da4w (pesos de 8 bits con activaciones de 4 bits por grupo) y la matriz de embeddings a 8 bits, con el objetivo de reducir el peso de un vocabulario de 248.320 filas, que en fp32 supondría por sí solo alrededor de un gigabyte.

Se trata de una exportación con formas estáticas (`seq_len=1`) y longitud máxima de 2048 tokens generada con `export_llm` de ExecuTorch 1.4.0. Su relevancia radica en que permite desplegar un modelo híbrido de 4B en entornos móviles y de escritorio sin GPU dedicada, con un artefacto único de 2.810,9 MB y una licencia Apache-2.0 heredera de la del modelo base. La model card documenta la verificación en un Mac con ARM64 a 19,10 tok/s, pero no hay mediciones en teléfono.

El repositorio tiene un tamaño total de 5,6 GB e incluye el `.pte` junto con scripts de configuración (`gen_static.py`, YAML de parámetros). Las descargas registradas son 38 y no consta ningún *like* en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (familia Qwen3.5); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4B (según el nombre del modelo base Qwen/Qwen3.5-4B); recuento exacto no disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 2048 tokens (max_seq_length de la exportación) |
| Tipos de cuantizacion | Lineal 8da4w + embeddings a 8 bits (`embedding_quantize: "8,0"`) |
| Idiomas soportados | No disponibles en la metadata; la model card muestra pruebas en inglés, japonés y capacidad de lectura multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (`qwen3_5_4b_xnnpack_8da4w_e8.pte`, 2810,9 MB) |
| Backend de ejecución | XNNPACK con `extended_ops` |
| Herramienta de exportación | ExecuTorch 1.4.0 (`export_llm`, forma estática `seq_len=1`) |
| Plantilla de chat | ChatML; BOS 248045, EOS [248046, 248044] |

## Arquitectura y entrenamiento

El artefacto es una exportación cuantizada de Qwen/Qwen3.5-4B, un modelo de la familia Qwen3.5 descrita por la model card como «igualmente híbrida» que `lfm2`, sin especificar la composición exacta de capas. La exportación emplea formas estáticas con `seq_len=1`, es decir, decodificación token a token, y un límite de 2048 tokens de contexto. El proceso de cuantización aplica 8da4w a las proyecciones lineales y cuantización de 8 bits a `embedding_byte`, decisión motivada por el tamaño del vocabulario (248.320 filas): en fp32 la matriz de embeddings pesa cerca de 1 GB, una fracción dominante en un modelo de este tamaño.

Una innovación destacable documentada por el autor es activar `use_sdpa_with_kv_cache: True`. La configuración upstream de `qwen3_5` viene con esta opción desactivada, mientras que `lfm2` la tiene activada. Medido sobre el modelo de 2B del mismo autor, pasar de desactivado a activado lleva el rendimiento de 8,20 a 16,64 tok/s. El autor verificó que no se trata de un modelo distinto con tres comprobaciones: tres de cuatro *prompts* generaron salida idéntica a nivel de token, los logits del primer paso coincidieron con correlación 0,995 y el mismo top-1, y a 338 tokens de profundidad coincidieron con correlación 0,990 y los mismos top-1 y top-2. La cuarta salida divergía en el punto donde el modelo decide cuánto «pensar».

No se dispone de información en la fuente sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y japonés verificado en la model card; capacidad multilingüe parcial inferida del comportamiento de lectura bilingüe observada.
- Razonamiento con modo de pensamiento activo (etiquetas think). El modelo tiende a activar el razonamiento en preguntas que su versión de 2B responde directamente.
- Decodificación codiciosa (*greedy*) como único modo documentado en los scripts de la model card.
- Contexto de 2048 tokens, suficiente para conversaciones cortas y tareas de un turno.
- *Tool calling* y *function calling*: no documentado en la información proporcionada.
- Uso de agentes y razonamiento multi-paso: no documentado.
- Capacidades de visión o audio: no documentadas (el paquete es `text-generation`).

## Casos de uso

- **Asistente conversacional local en dispositivo**: el `.pte` de 2,8 GB puede cargarse en macOS ARM64 y, presumiblemente, en otros entornos XNNPACK, con 2048 tokens de contexto suficientes para conversaciones cortas y sin dependencia de red.
- **Despliegue en aplicaciones iOS/Android con XNNPACK**: la exportación con `seq_len=1` estática y `use_sdpa_with_kv_cache` activado encaja con un patrón de decodificación por token, y las cuantizaciones 8da4w reducen el peso frente al fp32 original.
- **Procesamiento lingüístico bilingüe inglés-japonés**: las pruebas documentadas cubren preguntas en ambos idiomas, lo que lo hace apto para traductores de bolsillo o correctores locales en esos dos idiomas.
- **Chat offline con privacidad**: al ejecutarse sin servicio externo, permite procesar consultas que no deben salir del dispositivo.
- **Prototipado de cuantización de LLM**: el paquete sirve como referencia reproducible de cómo funciona `embedding_quantize: "8,0"` y la ruta de carga `from executorch.kernels import quantized`.
- **Banco de pruebas de rendimiento XNNPACK**: el script `gen_static.py` con prefill token a token y proceso nuevo por *prompt* permite medir sin contaminación de caché y comparar el efecto de `use_sdpa_with_kv_cache`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Como dato de rendimiento operativo (no de benchmark académico), la model card documenta dos ejecuciones en Mac arm64 con decodificación greedy:

| Prompt | Respuesta | Decodificación |
|---|---|---|
| capital of France? | Abre bloque de etiquetas think, razona, responde París | 19,10 tok/s |
| 日本の首都は? | Lee la pregunta en ambos idiomas y responde | 19,10 tok/s |

Ambas tasas provienen de una única ejecución sin otra carga en la máquina. No se han medido en teléfono.

## Requisitos de hardware

- Tamaño del artefacto: 2810,9 MB en disco para el `.pte`; la cuantización 8da4w no permite una compresión adicional significativa más allá de eso.
- RAM/VRAM necesaria: no medida; el propio autor describe el modelo como el más grande de la «estantería» de exportaciones ExecuTorch que publica, frente al 0.8B y el 2B.
- GPU dedicadas: no requeridas por construcción del backend, ya que XNNPACK está orientado a CPU.
- Como referencia de la familia del mismo autor, el Qwen3.5-0.8B-ExecuTorch se midió a 10,5 tok/s en un iPhone 17 Pro sobre una build anterior a `use_sdpa_with_kv_cache`.
- Despliegue: ExecuTorch 1.4.0 con el script `gen_static.py`; requiere `from executorch.kernels import quantized` antes de cargar el programa.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no documentada y fuera del formato `.pte`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3.5-4B-ExecuTorch | 4B | 2048 | 8da4w + embedding 8-bit | `.pte` (ExecuTorch) | Apache-2.0 | 19,10 tok/s (macOS arm64) | HF, 38 descargas |
| Qwen3.5-2B-ExecuTorch | 2B | no disponible | no disponible | `.pte` | Apache-2.0 | 8,20 → 16,64 tok/s según `use_sdpa_with_kv_cache` | HF |
| Qwen3.5-0.8B-ExecuTorch | 0.8B | no disponible | no disponible | `.pte` | Apache-2.0 | 10,5 tok/s en iPhone 17 Pro | HF |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | fp (original) | safetensors presumiblemente | Apache-2.0 | no disponible | HF |

Los tres modelos ExecuTorch comparten autor y backend, por lo que la comparación se centra en tamaño y velocidad. No se dispone de benchmarks comunes para comparar capacidad de razonamiento entre ellos.

## Limitaciones y advertencias

- No se ha medido el rendimiento en teléfono; la cifra de 19,10 tok/s corresponde a un Mac arm64.
- Con una longitud máxima de 2048 tokens y activación del modo de pensamiento, un `max_new` corto puede truncar la cadena de razonamiento a mitad de frase. La model card recomienda presupuestar la salida teniendo en cuenta ese comportamiento.
- La cuantización 8da4w y el embedding a 8 bits degradan la fidelidad frente al modelo original; las pruebas de correlación (0,990–0,995) son sobre la variación de `use_sdpa_with_kv_cache`, no sobre la cuantización.
- Requiere cargar explícitamente los kernels cuantizados (`executorch.kernels.quantized`) antes del programa; sin ello aparece el error `kernel 'quantized_decomposed::embedding_byte.dtype_out' not found`, que puede confundirse con una exportación defectuosa.
- Los únicos idiomas verificados en la model card son inglés y japonés; el soporte en otros idiomas no está documentado en la información disponible.
- La metadata de Hugging Face no declara idiomas soportados (`no disponibles`).
- Licencia Apache-2.0: permite uso comercial con atribución y los deberes habituales de distribución de avisos; no se han examinado restricciones adicionales del modelo base Qwen3.5-4B en el material proporcionado.
- No hay benchmarks públicos vinculados a esta exportación; cualquier afirmación de rendimiento comparativo debe tratar de verificarse en el propio entorno.
- Riesgo de alucinación: no se han publicado evaluaciones de sesgo ni de tasa de alucinación; al ser un modelo pequeño quantizado, debe tomarse con cautela en tareas factuales en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.5-4B-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 0.8B ExecuTorch: https://huggingface.co/mlboydaisuke/Qwen3.5-0.8B-ExecuTorch
- Variante 2B ExecuTorch: https://huggingface.co/mlboydaisuke/Qwen3.5-2B-ExecuTorch
- Scripts de conversión: https://github.com/john-rocky/executorch-models
- Ejemplo iOS: https://github.com/john-rocky/executorch-samples
