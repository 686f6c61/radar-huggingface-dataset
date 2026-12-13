# balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX

## Resumen

Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX es una conversión cuantizada en formato MLX del checkpoint comunitario `balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD`, pensada para ejecutar el modelo Nanbeige4.3-3B en Apple Silicon mediante `mlx-lm` (versión 0.32.0 o superior). El modelo subyacente es un transformer con arquitectura de capas repetidas (looped transformer): 22 capas físicas que se recorren dos veces, dando lugar a 44 capas lógicas. Los pesos ocupan 2,585 GB en disco con una media de 4,919 bits por peso.

El autor, `balllvin`, parte de una versión "abliterated" del modelo (eliminación de la dirección de rechazo en el espacio de activaciones), posteriormente destilada con QAD (quantization-aware distillation) para inferencia con KV en 4 bits. Esta conversión MLX replica el mapa de precisión mixta del GGUF Q4_K_M original: cuantización afín de 4 bits (`group_size=64`) en lineales base y embeddings, y 6 bits (`group_size=64`) en 21 tensores críticos (`lm_head`, `mlp.down_proj` en varias capas y `self_attn.v_proj` en otras).

Su relevancia es doble: por un lado, demuestra una estrategia de cuantización selectiva para arquitecturas con capas repetidas, donde la cuantización uniforme degrada la precisión; por otro, ofrece cifras medidas de throughput en Apple M5 Pro con distintos motores. La licencia es Apache-2.0 y los idiomas declarados son inglés y chino. Es un build independiente, sin afiliación con Nanbeige LLM Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetidas (looped transformer): 22 capas físicas recorridas dos veces (44 lógicas) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K con KV `nvfp4` en el motor `nanbeige-infer`; no se especifica el máximo nativo del modelo base |
| Tipos de cuantizacion | Pesos 4/6 bits mixtos (media 4,919 bits por peso); KV 4 bits `g32` o `nvfp4` |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), GGUF disponible en el checkpoint padre |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con capas repetidas: 22 capas físicas que se ejecutan en dos pasadas, comportándose como 44 capas lógicas. Esta configuración reduce el número de parámetros físicos manteniendo profundidad efectiva, pero complica la cuantización, ya que los errores se amplifican al atravesar las capas dos veces. El vocabulario del tokenizer es de 166.144 entradas y la plantilla de chat se hereda del release original, con soporte de modo de razonamiento mediante etiquetas think.

Sobre el entrenamiento original no se aportan detalles en la información disponible (número de tokens, composición del dataset, fases de RLHF o DPO). Lo que sí se documenta es la cadena de adaptaciones: primero una versión "abliterated" (eliminación de la dirección de rechazo), después una destilación QAD sobre los pesos BF16 para hacer viable la inferencia con KV en 4 bits, y finalmente esta conversión MLX con precisión mixta. Según la model card, el checkpoint QAD padre mejora la perplejidad en WT24 de 30,7125 (pre-QAD) a 24,2704 con Q4_K_M y KV q4_0. La innovación técnica destacable es el mapa de tensores en 6 bits para `lm_head`, `mlp.down_proj` y `self_attn.v_proj` en capas seleccionadas, que compensa la degradación propia de las capas repetidas.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento aritmético y financiero básico, como el cálculo de Enterprise Value que aparece en el ejemplo de la model card.
- Modo de razonamiento explícito activable mediante etiquetas think en la plantilla de chat.
- Inferencia con contexto largo (hasta 256K con KV `nvfp4` en el motor nativo, o contextos compactos con KV de 4 bits en `mlx-lm`).
- Despliegue como servidor compatible con la API de OpenAI mediante `mlx_lm.server`.
- Decodificación especulativa DFlash2 y batching continuo en el motor `nanbeige-infer`.
- Comportamiento con rechazo casi nulo heredado del profesor abliterated (1,0 % de rechazo ante prompts dañinos en JBB, 0,0 % ante prompts benignos).

No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Asistente financiero local: el modelo puede resolver cálculos como el Enterprise Value a partir de market cap, deuda y caja, ejecutándose íntegramente en un Mac sin conexión a servicios externos.
- Servidor de chat compatible con OpenAI en Apple Silicon: mediante `mlx_lm.server` se expone un endpoint en el puerto 8080 que cualquier cliente compatible con la API de OpenAI puede consumir, útil para prototipos y herramientas internas.
- Procesamiento de documentos largos en chino e inglés: con KV en 4 bits `g32` o `nvfp4` hasta 256K, es viable resumir o extraer información de documentos extensos manteniendo la memoria compacta.
- Investigación sobre alineación y rechazo: al ser una variante abliterated con métricas publicadas de refusal, sirve como objeto de estudio para medir comportamiento ante prompts sensibles con supervisión humana.
- Evaluación de cuantización en arquitecturas looped: el mapa de precisión mixta documentado permite reproducir experimentos sobre el impacto de 4 frente a 6 bits en capas repetidas.
- Despliegue con batching de alta concurrencia: el motor `nanbeige-infer` alcanza 568,90 tok/s con C=32 en HTTP, adecuado para servir a varios usuarios simultáneos en un solo equipo M5 Pro.
- Ajuste fino ligero con hot-swap de LoRA: el runtime nativo soporta intercambio de adaptadores sin reconstruir el motor, útil para especializar el modelo por dominio sin reiniciar el servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se documentan métricas de calidad y rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Perplejidad WT24, checkpoint QAD padre (Q4_K_M + KV q4_0) | 24,2704 (frente a 30,7125 pre-QAD) |
| Rechazo ante prompts dañinos (JBB, profesor abliterated) | 1,0 % |
| Rechazo ante prompts benignos (profesor abliterated) | 0,0 % |
| Cobertura factual en Propaganda Eval (profesor abliterated) | 69,0 % |

Rendimiento medido en Apple M5 Pro (64 GB de memoria unificada, GPU Metal 4 de 20 núcleos):

| Motor / modo | Pesos y KV | Prefill | Decode | Memoria pico |
|---|---|---:|---:|---:|
| `mlx-lm` 0.32.0 (este repo) | 4/6 bits `g64` + KV FP16 | 667,7 tok/s (72 tok) | 57,46 tok/s (C=1, 244 tok) | 2,81 GB |
| `mlx-lm` 0.32.0 (este repo) | 4/6 bits `g64` + KV 4 bits `g32` | 669,9 tok/s (72 tok) | 58,13 tok/s (C=1, 244 tok) | 2,81 GB |
| `nanbeige-infer/mac` (Metal 4 NAX) | Q4_K_M + KV `nvfp4` | 1.403 tok/s (4K), 903 (16K), 734 (32K) | 53,29 tok/s (C=1), 782,15 tok/s (C=32) | 20,05-20,70 GB |
| `nanbeige-infer/mac` (Metal 4 NAX + DFlash2) | Q4_K_M + DFlash2 Q8_0 + KV `nvfp4` | 1.708 tok/s (512) | 184,85 tok/s (C=1 CLI), 179,68 (C=1 HTTP), 568,90 (C=32 HTTP) | 23,54-24,32 GB |

## Requisitos de hardware

- VRAM/memoria unificada: 2,81 GB de pico con `mlx-lm` en este repo; entre 20,05 y 24,32 GB con el motor `nanbeige-infer` según configuración de KV y decodificación especulativa.
- Hardware de referencia: Apple M5 Pro con 64 GB de memoria unificada y GPU Metal 4 de 20 núcleos.
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada usando `mlx-lm`; el motor nativo requiere más memoria por el KV `nvfp4` y el batching.
- Opciones de despliegue: `mlx-lm` (CLI, Python y servidor compatible con OpenAI) y el motor C++/Metal 4 de `Balllvin/nanbeige-infer` con decodificación especulativa DFlash2, batching continuo, KV paginado `nvfp4` hasta 256K y hot-swap de LoRA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio, aunque el checkpoint padre ofrece GGUF.
- Latencia y throughput: ver tabla de benchmarks; el modo `mlx-lm` ofrece la menor huella de memoria y el motor nativo con DFlash2 maximiza el throughput en decodificación y prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Nanbeige4.3-3B Abliterated Arete QAD MLX) | 4,17 B | Hasta 256K con KV `nvfp4` | MLX, safetensors | Apache-2.0 | Cuantización mixta 4/6 bits, abliterated |
| Nanbeige4.3-3B (original) | No disponible en la información | No disponible | Transformers, safetensors | Apache-2.0 | Modelo base sin abliterar ni cuantizar |
| Nanbeige4.3-3B-Abliterated-Arete-QAD (padre) | No disponible en la información | No disponible | BF16 y GGUF | Apache-2.0 | Checkpoint del que deriva esta conversión |
| Nanbeige4.3-3B-Abliterated-Arete (profesor) | No disponible en la información | No disponible | BF16 | Apache-2.0 | Sin destilación QAD; métricas de refusal publicadas |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Llama, Qwen, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una variante abliterated con rechazo casi nulo ante prompts dañinos (1,0 % en JBB); requiere supervisión humana en producción y no debe desplegarse como filtro de seguridad autónomo.
- Riesgo de alucinación inherente a un modelo de 4,17 B de parámetros; los datos financieros y factuales deben verificarse.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano ni en otras lenguas.
- La cuantización mixta 4/6 bits introduce una pérdida de precisión respecto al BF16 original; la perplejidad WT24 documentada (24,2704) corresponde al checkpoint QAD padre con Q4_K_M, no a esta conversión MLX exacta.
- Requiere `--trust-remote-code` al cargar porque `config.json` incluye `auto_map`, aunque `mlx-lm` 0.32.0 o superior ejecuta el modelo de forma nativa.
- Dependencia de `mlx-lm` 0.32.0 o superior y de hardware Apple Silicon; el motor nativo `nanbeige-infer` solo está disponible para Mac (Metal 4) y RX 580 (Vulkan).
- El contexto máximo de 256K solo se alcanza con KV `nvfp4` en el motor nativo, no con `mlx-lm`.
- Licencia Apache-2.0 permite uso comercial, pero el build es una adaptación comunitaria sin afiliación con Nanbeige LLM Lab; conviene revisar la licencia del modelo base original.
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su disponibilidad en pipelines que las requieran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX
- Checkpoint padre QAD: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD
- Profesor BF16 abliterated: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio del motor de inferencia: https://github.com/Balllvin/nanbeige-infer
- Motor para Mac (Metal 4): https://github.com/Balllvin/nanbeige-infer/tree/main/mac
