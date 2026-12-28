# aiohow/Agent-Venus-125BA6B-oQ4e-mtp

## Resumen

Agent-Venus-125BA6B-oQ4e-mtp es una cuantización MLX de 4 bits en precisión mixta del checkpoint BF16 inclusionAI/Agent-Venus-125BA6B, un modelo de lenguaje y visión con arquitectura MoE dispersa (`Qwen4ExpForConditionalGeneration`, tipo `qwen4_exp`). Lo publica el usuario aiohow en Hugging Face y está orientado a Apple Silicon, con pesos en safetensors afines de MLX (`group_size: 64`, `bits: 4`, `mode: affine`).

El checkpoint conserva en BF16 la cabeza de predicción multi-token (MTP) y la torre de visión, de modo que la decodificación especulativa funciona en mlx-serve y oMLX sin un checkpoint borrador adicional. El peso efectivo es de 4,693 bits por parámetro, con 109,77 GB en disco (102,23 GiB) repartidos en 21 shards de safetensors, y soporta una longitud de contexto nativa de 262.144 tokens.

Es relevante porque permite ejecutar localmente un modelo multimodal con modo de razonamiento, tool calling y computer use sobre hardware Apple de memoria unificada alta, manteniendo la cabeza MTP operativa, algo que otras cuantizaciones de 4 bits suelen descartar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE dispersa multimodal (`Qwen4ExpForConditionalGeneration`, `qwen4_exp`) con attention lineal, hyper-connection y cabeza MTP |
| Parámetros totales | 187,11B lógicos (según formas de tensor y anchos de bit por tensor; el contador del Hub no describe un checkpoint de 4 bits) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos (`n_ctx` 262144) |
| Tipos de cuantización | 4 bits con precisión mixta; 4,693 bits por peso efectivos; grupo 64 afín; excepciones por tensor: `mlp.gate` y `mlp.shared_expert_gate` en 8 bits, `ple.ple_embedding.ngram_embedding.shards.*` con grupo 32; MTP, torre de visión y proyecciones de attention completa en BF16 |
| Idiomas soportados | inglés y chino (capacidad multilingüe) |
| Licencia | Qwen Community License 1.0 (heredada de los pesos de origen; licencia `other` en la etiqueta) |
| Formato de pesos | safetensors MLX afín en 21 shards; 32,83B elementos almacenados (22,05B payloads U32 empaquetados, 10,79B valores BF16, 35 valores I64) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con atención híbrida: mezcla de capas de attention completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `index_*`) y attention lineal (`linear_attn.*`), más un mecanismo de hyper-connection (`attn_hyper_connection.*`). Incluye una cabeza de predicción multi-token (`mtp.*`) de 2,61B parámetros para decodificación especulativa y una torre de visión de 0,45B parámetros. El reparto de parámetros lógicos del checkpoint cuantizado es: expertos MoE 124,57B (66,58%), embedding n-gram PLE 54,40B (29,07%), cabeza MTP 2,61B, attention lineal 2,15B, hyper-connection 0,66B, embedding de entrada 0,66B, `lm_head` 0,66B y attention completa 0,62B.

Sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no hay datos en la información proporcionada. En cuanto a la cuantización, se generó con `convert()` de `mlx_vlm` sobre Apple Silicon, en streaming tensor a tensor para no cargar el modelo completo en memoria; la cabeza MTP se injertó como safetensors en bruto (sus 31 claves son idénticas byte a byte a las del upstream) y el shard final contiene 74 claves: las 31 `mtp.*`, 3 de `language_model.lm_head.*`, 7 de `language_model.model.hyper_connection_mixer.*` y 33 de `language_model.model.layers.47.*` recuantizadas a 4 bits. Se declaran 224 overrides por tensor en `config.json`.

## Capacidades

- Generación de texto y razonamiento con modo thinking.
- Comprensión de imagen y vídeo (pipeline `image-text-to-text`; la plantilla de chat maneja tokens de imagen y vídeo) gracias a la torre de visión incluida en el checkpoint.
- Tool calling y function calling.
- Uso como agente, computer use e interacción con interfaces gráficas (GUI).
- Razonamiento multi-paso orientado a tareas agénticas y con consideraciones de seguridad (`safety`).
- Multilingüe, con inglés y chino como idiomas principales.
- Decodificación especulativa mediante la cabeza MTP conservada en BF16.
- Compatibilidad con clientes OpenAI a través del endpoint `/v1` de mlx-serve.

## Casos de uso

- Automatización de agentes de navegador y GUI: el modelo soporta computer use y tool calling, y con 262.144 tokens de contexto puede mantener el historial de acciones y capturas de una sesión larga sin truncar.
- Asistentes de escritorio en macOS con acceso a visión: la torre de visión BF16 permite describir pantallas, leer diálogos y generar acciones encadenadas en local sobre Apple Silicon.
- Atención al cliente multimodal multi-turno: acepta imágenes y vídeo junto con texto en un contexto muy amplio, adecuado para conversaciones con adjuntos recurrentes.
- Revisión de documentos e interfaces en inglés y chino: el soporte bilingüe cubre extracción de información de capturas y documentos en ambos idiomas.
- Pipelines de razonamiento con verificación: el modo thinking permite separar razonamiento de respuesta final en tareas de análisis o clasificación compleja.
- Servidor local compatible con OpenAI: cualquier cliente que hable con `/v1` puede consumir el modelo vía mlx-serve sin adaptadores propios.
- Generación asistida con baja latencia: la cabeza MTP en BF16 permite decodificación especulativa en mlx-serve y oMLX sin borrador separado.
- Prototipado de investigación en cuantización: el checkpoint documenta el reparto exacto de bits por componente (expertos MoE a 4,36 bits, PLE a 4,71 bits, atención completa a 16 bits), útil para estudiar el impacto de la precisión mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card menciona una medición en un M5 Ultra con 25 (dato truncado en la fuente), sin valores de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM o memoria unificada: pesos de 109,77 GB en disco (102,23 GiB). Con 192 GB o más, todo residente con contexto completo de 262.144 tokens y Lightning MTP activado. Con 128 GB se espera que quepa con la caché KV deshabilitada, aunque el autor indica que no se ha medido y que es un ajuste justo, no una recomendación. Con 96 GB o menos no cabe.
- Plataforma: exclusivamente Apple Silicon (librería `mlx`); no hay soporte CUDA en este repositorio.
- GPU recomendadas: no aplica GPU discreta; se requiere un Mac con memoria unificada de 192 GB o superior para el uso completo.
- Opciones de despliegue: mlx-serve 26.12.x y oMLX, que cargan la arquitectura `qwen4_exp` sin fichero shim. Comando: `mlx-serve --model aiohow/Agent-Venus-125BA6B-oQ4e-mtp`.
- Almacenamiento: 110 GB para el modelo más espacio para el desbordamiento de la caché KV.
- Latencia y throughput: no disponible; solo se menciona una medición en M5 Ultra con un dato truncado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aiohow/Agent-Venus-125BA6B-oQ4e-mtp | 187,11B lógicos | 262.144 tokens | safetensors MLX 4 bits precisión mixta, MTP en BF16 | Qwen Community License 1.0 | Hugging Face, 477 descargas |
| inclusionAI/Agent-Venus-125BA6B | no disponible (checkpoint BF16 de origen) | no disponible en la información proporcionada | BF16 | Qwen Community License 1.0 | Hugging Face (modelo base) |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es desplegable en GPU NVIDIA ni en entornos Linux con CUDA sin conversión adicional.
- Con 128 GB de memoria unificada el ajuste es muy justo y el propio autor no lo ha medido; con 96 GB o menos no cabe.
- El modelo base es de 187,11B parámetros lógicos, por lo que el consumo de memoria y disco (110 GB) es elevado y no apto para equipos de gama de consumo.
- Licencia Qwen Community License 1.0: conviene revisar las condiciones de uso comercial antes de producción, ya que es una licencia `other` con términos específicos.
- Los idiomas principales son inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos del modelo base: no hay información publicada al respecto en la model card.
- La cuantización de 4 bits puede degradar la precisión frente al checkpoint BF16 de origen; no se publican benchmarks comparativos que lo cuantifiquen.
- El recuento de parámetros de 187,11B es una estimación del autor basada en formas de tensor y anchos de bit; el contador del Hub no refleja correctamente un checkpoint de 4 bits empaquetado.
- La medición de rendimiento en M5 Ultra aparece truncada en la fuente ("con 25"), por lo que no debe citarse como dato completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiohow/Agent-Venus-125BA6B-oQ4e-mtp
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Perfil del cuantizador: https://huggingface.co/aiohow
- Licencia: `LICENSE` del repositorio (Qwen Community License 1.0)
