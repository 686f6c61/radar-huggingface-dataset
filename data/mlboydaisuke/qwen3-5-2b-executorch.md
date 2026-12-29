# mlboydaisuke/Qwen3.5-2B-ExecuTorch

## Resumen

Qwen3.5-2B-ExecuTorch es una conversión a formato ExecuTorch (fichero `.pte`) del modelo Qwen3.5-2B de Alibaba Qwen, publicada por el usuario mlboydaisuke. El objetivo es habilitar la inferencia completamente en dispositivo (*on-device*) mediante el backend XNNPACK de ExecuTorch, sin necesidad de GPU ni de un servidor. El fichero principal, `qwen3_5_2b_xnnpack_8da4w_e8.pte`, ocupa 1483,7 MB y aplica cuantización 8da4w en las capas lineales junto con embeddings de 8 bits.

La relevancia de esta conversión radica en dos factores: la cuantización del embedding de 248 320 filas (que en fp32 supondría alrededor de 1 GB y constituye la mayor parte del peso de un modelo pequeño) y la activación de `use_sdpa_with_kv_cache`, una opción que no viene habilitada por defecto en la configuración upstream de `qwen3_5` pero que prácticamente duplica el rendimiento medido, de 8,20 tok/s a 16,64 tok/s. El modelo mantiene el idioma japonés y el razonamiento con "etiquetas think" del Qwen3.5 original.

El autor verificó la exportación en un Mac arm64 (21 de agosto de 2026), obteniendo 33,25 tok/s en decodificación greedy con una ventana máxima de 2048 tokens y formas estáticas (seq_len=1). No hay mediciones en teléfono para esta variante de 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (base Qwen3.5-2B; detalles de capas no disponibles) |
| Parametros totales | 2B (según nombre del modelo base; desglose no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 tokens (max_seq_length en la exportación) |
| Tipos de cuantizacion | 8da4w en lineales + embedding 8-bit (`embedding_quantize: "8,0"`) |
| Idiomas soportados | No disponible (verificados inglés y japonés en la prueba del autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK) |
| Tamano del fichero | 1483,7 MB |
| Exportación | executorch 1.4.0 `export_llm`, forma estática seq_len=1, XNNPACK `extended_ops` |
| Plantilla de chat | ChatML; BOS 248045, EOS [248046, 248044] |
| Vocabulario | 248 320 tokens |
| Backend | XNNPACK con `use_sdpa_with_kv_cache: True` |

## Arquitectura y entrenamiento

La ficha describe únicamente la exportación, no el entrenamiento del modelo base Qwen/Qwen3.5-2B, del cual no se proporcionan datos en la información disponible (composición del dataset, número de tokens, métodos de alineación como RLHF o DPO). Lo que sí se detalla es que la configuración upstream de `qwen3_5` deja `use_sdpa_with_kv_cache` desactivado por defecto, igual que sucedía con el modelo `lfm2`, de arquitectura igualmente híbrida. Activar esta opción implica un intercambio de kernel, no un modelo distinto: tres de cuatro prompts produjeron salidas idénticas token a token, y los logits del primer paso concordaron con correlación 0,995 y el mismo top-1; a 338 tokens de profundidad la correlación fue 0,990, con los mismos top-1 y top-2. El único prompt divergente corresponde a una decisión de duración del razonamiento, prácticamente un empate.

La cadena de exportación se realizó con `export_llm` de executorch 1.4.0, con forma estática de seq_len=1. Requiere cargar `from executorch.kernels import quantized` antes de ejecutar el programa, ya que sin ese import falla el kernel `quantized_decomposed::embedding_byte.dtype_out`.

## Capacidades

- Generación de texto en inglés y japonés (idiomas adicionales no disponibles en la información).
- Razonamiento con "etiquetas think": el modelo abre un bloque think y desglosa el problema (verificado con la pregunta "17 times 4").
- Aritmética básica y preguntas factuales (capital de Francia).
- Inferencia local y offline mediante el runtime ExecuTorch.
- Api de ejecución token a token con decodificación greedy.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multistep: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- **Asistentes integrados en apps móviles offline**: el fichero de 1,48 GB se despliega con ExecuTorch en iOS o Android y genera texto sin conexión; el autor mide 33,25 tok/s en Mac arm64, lo que hace viables interacciones conversacionales sencillas sin servidor.
- **Autocompletado y generación en el cliente con privacidad**: los datos del usuario no salen del dispositivo, porque el modelo se ejecuta en proceso con XNNPACK y no realiza llamadas de red.
- **Procesamiento de textos cortos en japonés**: el modelo responde correctamente en japonés (ejemplo verificado: "日本の首都は東京都です。"), lo que lo hace apto para clasificación, resumen o extracción en aplicaciones japonesas en dispositivo.
- **Demostraciones de razonamiento embebido**: la presencia de "etiquetas think" permite mostrar el proceso de razonamiento al usuario en apps educativas o de resolución de problemas, con coste computacional bajo al ser un modelo 2B cuantizado a 8da4w.
- **Pipelines de CI/CD y pruebas de regresión de modelos**: con una forma estática de seq_len=1 y decodificación greedy, las salidas son reproducibles, lo que facilita comparar versiones de exportación y detectar regresiones (el propio autor usó este enfoque para comparar con y sin `use_sdpa_with_kv_cache`).
- **Prototipado de investigación sobre cuantización**: la combinación 8da4w más embedding de 8 bits es un punto de partida útil para estudiar el impacto de la cuantización del embedding en modelos con vocabulario de 248 320 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí aporta mediciones de velocidad y de verificación funcional.

| Medición | Valor | Entorno |
|---|---|---|
| Decodificación greedy (cuatro prompts, run exclusivo) | 33,25 tok/s | Mac arm64, sin otra carga |
| Decodificación con una exportación simultánea | 16,6 tok/s | Mac arm64 |
| `use_sdpa_with_kv_cache` desactivado | 8,20 tok/s | Mac arm64, mismo run |
| `use_sdpa_with_kv_cache` activado | 16,64 tok/s | Mac arm64, mismo run |
| Concordancia de logits con y sin SDPA (paso 1) | correlación 0,995, mismo top-1 | — |
| Concordancia a 338 tokens | correlación 0,990, mismos top-1 y top-2 | — |

Verificación funcional (greedy, proceso nuevo por prompt):

| Prompt | Respuesta | Decodificación |
|---|---|---|
| "capital of France?" | "The capital of France is **Paris**." | 33,25 tok/s |
| "日本の首都は?" | "日本の首都は**東京都**です。" | 33,25 tok/s |
| "17 times 4?" | Abre un bloque think y lo resuelve | 33,25 tok/s |

## Requisitos de hardware

- Fichero `.pte` de 1,48 GB; la inferencia se realiza en CPU mediante XNNPACK, sin necesidad de GPU.
- Memoria estimada para inferencia: no disponible de forma oficial; además del peso de 1,48 GB hay que sumar la caché KV para hasta 2048 tokens y el runtime de ExecuTorch.
- GPU recomendadas: no aplica (backend CPU XNNPACK); no se han probado aceleradores como CUDA ni NPU.
- Cabida en hardware de consumo: el autor lo verificó en Mac arm64; no se ha medido en teléfono para esta variante de 2B (la variante 0,8B del mismo autor midió 10,5 tok/s en iPhone 17 Pro, con una compilación anterior sin `use_sdpa_with_kv_cache`).
- Opciones de despliegue: runtime ExecuTorch con backend XNNPACK y `extended_ops`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (el formato `.pte` no es GGUF).
- Latencia y throughput: 33,25 tok/s en Mac arm64 (greedy, único proceso activo); 16,6 tok/s con carga paralela.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-2B-ExecuTorch (esta ficha) | ExecuTorch `.pte` | 8da4w + embedding 8-bit | 2048 | 33,25 tok/s (Mac arm64) | Apache-2.0 |
| Qwen3.5-0.8B-ExecuTorch | ExecuTorch `.pte` | No disponible | No disponible | 10,5 tok/s en iPhone 17 Pro (compilación anterior) | Apache-2.0 |
| Qwen/Qwen3.5-2B (original) | No disponible en la información | No cuantizado (presumible) | No disponible | No disponible | Apache-2.0 |

Otras alternativas de 2B con soporte on-device o GGUF (por ejemplo, Llama 3.2 1B/3B o Gemma 2 2B): no disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no se ha medido en teléfono en esta variante de 2B; las cifras de 33,25 tok/s corresponden a Mac arm64 y no deben extrapolarse a móviles.
- La longitud de contexto está fijada en 2048 tokens en la exportación; no se ha verificado un límite mayor.
- `use_sdpa_with_kv_cache` debe activarse manualmente en la configuración de exportación; de lo contrario, el rendimiento se reduce aproximadamente a la mitad (8,20 tok/s frente a 16,64 tok/s).
- Es imprescindible importar `from executorch.kernels import quantized` antes de cargar el programa; en caso contrario, el error que aparece (`kernel 'quantized_decomposed::embedding_byte.dtype_out' not found`) se asemeja a una exportación rota.
- La forma estática (seq_len=1) y la decodificación greedy son las únicas condiciones verificadas; no se documenta parámetros de muestreo, top-p ni decodificación especulativa.
- Riesgo de alucinación y sesgos: no documentados en la información; al ser un modelo base transformado únicamente por cuantización, hereda los sesgos y límites de Qwen3.5-2B, que no se especifican.
- Idiomas: solo se verifican inglés y japonés; el resto no disponible.
- Licencia Apache-2.0: permite uso comercial y modificación, pero exige conservar el aviso de licencia; debe verificarse también la licencia del modelo base (Apache-2.0 según la ficha).
- No se documenta la compatibilidad con otros backends ni el rendimiento en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.5-2B-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 0,8B del mismo autor: https://huggingface.co/mlboydaisuke/Qwen3.5-0.8B-ExecuTorch
- Scripts de conversión: https://github.com/john-rocky/executorch-models
- Ejemplo para iOS: https://github.com/john-rocky/executorch-samples
