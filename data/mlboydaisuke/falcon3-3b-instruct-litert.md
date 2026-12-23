# mlboydaisuke/Falcon3-3B-Instruct-LiteRT

## Resumen

Falcon3-3B-Instruct-LiteRT es una conversión del modelo tiiuae/Falcon3-3B-Instruct al formato LiteRT-LM (`.litertlm`), realizada por el usuario mlboydaisuke para su ejecución en dispositivos de borde (on-device) mediante el runtime LiteRT-LM de Google. El objetivo es ofrecer un modelo de 3.000 millones de parámetros cuantizado a int4 en bloques de 128, con embeddings en INT8 y una caché KV de 2048 tokens, empaquetado en un único fichero de aproximadamente 1,74 GB que incluye tokenizador y plantilla de chat.

La relevancia de esta conversión radica en que demuestra que un modelo instruct de razonamiento y matemáticas puede ejecutarse íntegramente en un teléfono de gama alta o en un portátil Apple Silicon con velocidades prácticas (unos 27 tokens por segundo en iPhone 17 Pro con GPU Metal y unos 89 tokens por segundo en Mac M4 Max), manteniendo la precisión de referencia: en GSM8K (n=100, greedy, 0-shot con cadena de pensamiento) obtiene un 77%, frente al 75% del modelo en bf16 y el 76% de una cuantización MLX 4-bit de control.

Se trata de una conversión solo de texto (el decodificador de Falcon3, sin torres de visión ni audio) pensada para despliegues locales y de borde, no para servidores de alta concurrencia. El modelo base es de arquitectura estándar `LlamaForCausalLM`, lo que permite usar el conversor y el runtime existentes sin código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM` en el modelo base) |
| Parametros totales | 3B (modelo base Falcon3-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (caché KV configurada en la conversión) |
| Tipos de cuantizacion | int4 en bloques de 128 simétrico (pesos), INT8 (embeddings), cómputo entero |
| Idiomas soportados | no disponible |
| Licencia | falcon-llm-license (other) |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM con tokenizador y plantilla de chat incluidos) |

## Arquitectura y entrenamiento

El modelo base, tiiuae/Falcon3-3B-Instruct, es un transformer decoder-only de 3.000 millones de parámetros con arquitectura compatible con `LlamaForCausalLM`. La conversión a LiteRT-LM se realizó con la herramienta oficial `litert-torch` mediante una receta de cuantización int4 en bloques de tamaño 128 (simétrica) para los pesos y INT8 para los embeddings, con una caché KV de 2048 tokens y la plantilla de chat nativa de Falcon3 (formato `<|user|>` / `<|assistant|>`, token de parada `<|endoftext|>`). El fichero resultante, `model.litertlm`, ocupa aproximadamente 1,74 GB e incluye tokenizador y plantilla de prompt, por lo que no requiere ficheros adicionales.

La decisión técnica más destacable es el uso de cuantización int4 en bloques en lugar de por canal (*channelwise*), que es la opción por defecto de la herramienta y que degrada la precisión de modelos pequeños. La receta `falcon_int4_block128.json` se incluye en el repositorio para reproducir la conversión. El modelo es de respuesta directa (instruct sin bloque de razonamiento, es decir, sin etiquetas think) y termina limpiamente en el token de parada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo instruct con respuestas directas (sin bloque de razonamiento ni etiquetas think).
- Razonamiento matemático y aritmético: el autor reporta paridad con bf16 en GSM8K (77% frente a 75%).
- Soporte de tool calling / function calling: el fichero lleva `llm_model_type qwen2p5` y una plantilla de chat que renderiza llamadas y resultados de herramientas; el runtime parsea la llamada y el resultado llega al modelo. Pasar `tools` funciona en litert-lm 0.18.0.
- Ejecución on-device en GPU Metal (iPhone, Mac) y en escritorio macOS/Linux/Windows mediante el CLI de LiteRT-LM.
- Servidor local con API compatible con OpenAI (`litert-lm serve`).
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Sin capacidades de visión ni audio (conversión solo de texto).

## Casos de uso

- Asistente de chat local en móvil: el bundle de 1,74 GB cabe en el almacenamiento de un teléfono y se ejecuta a unos 27 tok/s en iPhone 17 Pro con GPU Metal, lo que permite un asistente conversacional sin conexión con contexto de 2048 tokens.
- Aplicaciones de escritorio con privacidad: en Mac M4 Max el modelo alcanza unos 89 tok/s (greedy), adecuado para asistentes integrados en herramientas de escritorio que no envían datos a la nube.
- Resolución de problemas matemáticos y razonamiento de un solo paso: con un 77% en GSM8K (greedy, 0-shot con cadena de pensamiento), sirve para calculadoras conversacionales, tutores de aritmética y validación de ejercicios escolares en local.
- Agentes locales con herramientas: gracias al soporte de tool calling en litert-lm 0.18.0, puede invocar funciones locales (calendario, ficheros, APIs del dispositivo) en flujos de varios pasos.
- Servidor local compatible con OpenAI para desarrollo: `litert-lm serve` expone el modelo como API local, útil para prototipar aplicaciones que luego se desplegarán en la nube sin cambiar el código cliente.
- Generación de texto en entornos sin conectividad: dispositivos de borde, vehículos o equipos industriales aislados donde no es viable una inferencia remota.
- Evaluación y benchmarking de cuantización on-device: la receta blockwise-128 y el script de exportación incluidos permiten reproducir y comparar esquemas de cuantización en modelos de 3B.

## Benchmarks y rendimiento

| Configuracion | GSM8K (n=100, greedy, 0-shot CoT) |
|---|---|
| bf16 (referencia) | 75% |
| MLX 4-bit (control) | 76% |
| Este modelo — LiteRT int4 | 77% |

Medido con prompt idéntico y extracción de respuesta `#### <n>` en todas las filas. El autor señala que la diferencia de ±1 punto es ruido de muestreo con n=100. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

Velocidad de decodificación reportada: ~27 tok/s en iPhone 17 Pro (GPU Metal) y ~89 tok/s en Mac M4 Max (LiteRT-LM, greedy). Las filas de GPU de teléfono se midieron con un fichero anterior; una comprobación en GPU de Mac pasó en litert-lm 0.18.0.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero `model.litertlm` ocupa ~1,74 GB; el repo completo ocupa 11,3 GB (incluye artefactos de conversión y la receta).
- Cabe en GPU de consumo: sí, en iPhone 17 Pro (GPU Metal) y Mac M4 Max; no se especifican requisitos para GPU de escritorio NVIDIA.
- GPU recomendadas: no disponible (el modelo está orientado a GPU Metal de Apple y a ejecución on-device; no se documentan pruebas en A100, H100 o RTX 4090).
- Opciones de despliegue: LiteRT-LM (CLI `litert_lm_main` con `--backend gpu`, CLI `litert-lm` en escritorio, servidor local compatible con OpenAI con `litert-lm serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~27 tok/s (iPhone 17 Pro, Metal GPU) y ~89 tok/s (Mac M4 Max, greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Falcon3-3B-Instruct-LiteRT (este) | 3B | 2048 | 77% (int4) | falcon-llm-license | `.litertlm`, on-device |
| tiiuae/Falcon3-3B-Instruct (bf16) | 3B | no disponible | 75% | falcon-llm-license | safetensors en HF |
| Falcon3-3B-Instruct en MLX 4-bit (control) | 3B | no disponible | 76% | falcon-llm-license | MLX 4-bit |

No se dispone de datos en la información proporcionada para comparar con otros modelos de 3B de la misma categoría (por ejemplo, Llama 3.2 3B o Qwen2.5 3B) en parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Licencia `falcon-llm-license` (other): es necesario revisar los términos en https://falconllm.tii.ae/falcon-terms-and-conditions.html antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Contexto limitado a 2048 tokens en la caché KV configurada, insuficiente para documentos largos o conversaciones muy extensas.
- Conversión solo de texto: no hay visión ni audio.
- Modelo de respuesta directa sin bloque de razonamiento (sin etiquetas think); no es adecuado para tareas que requieran cadena de pensamiento explícita larga.
- Riesgo de alucinación inherente a un modelo de 3B; no se han publicado evaluaciones de sesgo ni de seguridad.
- Problema conocido del runtime: desde un prefacio de conversación con herramientas y sin mensajes, la plantilla de chat lee `messages[0]` sin comprobar que la lista no esté vacía y falla con `Failed to apply template: undefined value`; ocurre al prellenar el prefacio en la creación (`prefillPrefaceOnInit = true` en Kotlin, `prefillPrefaceOnInit: true` en web, `SetPrefillPrefaceOnInit(true)` en C++; por defecto es false) y en el render del prefacio.
- Problema conocido de importación: el CLI de litert-lm (0.14.0 a 0.19.2 y nightly 0.20.0.dev20261112) puede conservar una descarga incompleta en `~/.litert-lm/cache/huggingface/mlboydaisuke/Falcon3-3B-Instruct-LiteRT/` e importarla sin comprobar el tamaño; si `run` falla con bus error (código 138 en Mac) o con `too large for file size`, hay que borrar el fichero y repetir `import`.
- Las métricas de velocidad en GPU de teléfono se midieron con un fichero anterior; solo la comprobación en GPU de Mac está confirmada en litert-lm 0.18.0.
- El tipo de modelo declarado (`qwen2p5`) selecciona los valores por defecto del ejecutor GPU del runtime (allow_src_quantized_fc_conv_ops activado, OpenCL hint_waiting_for_completion desactivado, kernel batch size sin fijar), compartidos por todos los tipos de modelo no genéricos de LiteRT-LM.
- Si la exportación falla por falta del directorio `ai_edge_quantizer/recipes/`, hay que crearlo vacío (hueco de empaquetado en algunas versiones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Falcon3-3B-Instruct-LiteRT
- Modelo base: https://huggingface.co/tiiuae/Falcon3-3B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- CLI LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversor litert-torch: https://github.com/google-ai-edge/litert
- Términos y condiciones de la licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
