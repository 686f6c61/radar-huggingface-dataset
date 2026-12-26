# cooler8/Gemma-4-yejintuning5

## Resumen

`cooler8/Gemma-4-yejintuning5` es un checkpoint de 29.9014B parámetros derivado de `VIDraft/JGOS-31B-VID` y, en última instancia, de `google/gemma-4-31B-it`. Lo publica el usuario `cooler8` en Hugging Face y está orientado a la generación de texto e imagen-texto en coreano (con inglés como idioma secundario). El modelo aplica una fusión selectiva de vectores de tarea por capas mediante una rampa coseno, separando las capas inferiores y medias (L0–33) dedicadas a morfología y léxico coreano de las capas superiores (L42–59) centradas en seguimiento de instrucciones y razonamiento.

La propuesta técnica combina adaptadores DPO on-policy auto-generados íntegramente en coreano nativo (sin traduccionalés), una transición coseno suave entre L34 y L41 para evitar interferencias entre capas, y cuantización FP8 dinámica mediante `compressed-tensors`. El autor reporta métricas en un conjunto propio de evaluación local de 8,209 ítems (`kai7_strict` = 0.6811), con resultados destacados en `CLIcK` (0.9850) y `Com2-main(ko)` (0.7900). Es relevante ahora porque muestra una receta reproducible de posentrenamiento y compresión bajo el umbral de 30B con foco en coreano, un idioma con menor cobertura que el inglés en los modelos abiertos.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y una plantilla de chat que desactiva el modo de razonamiento por defecto (`enable_thinking=false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), 60 capas de texto, `text_config.intermediate_size = 20608`, `vision_config.num_hidden_layers = 2` |
| Parametros totales | 29,901,352,796 (29.9014B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de vLLM usa `max_model_len=8192`) |
| Tipos de cuantizacion | FP8 dinámica (`FP8_DYNAMIC` con `compressed-tensors`); el checkpoint publicado está cuantizado en FP8 |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 31.39 GB; repo de 31.4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y del checkpoint intermedio `VIDraft/JGOS-31B-VID`, manteniendo las 60 capas del transformer de texto sin eliminar ninguna y con el `lm_head.weight` atado. La adaptación de anchura del MLP se realiza mediante *float64 Multi-Ridge Cholesky-Wanda* sobre 86,302 tokens coreanos balanceados por licencia, con un error relativo medio del MLP de 1.2403 %. La cuantización es `FP8_DYNAMIC` con `compressed-tensors`, lo que reduce el peso a 31.39 GB distribuidos en 7 shards.

El posentrenamiento se estructura por capas: en L0–33 se aplica un adaptador DPO anclado (anchored DPO) on-policy en coreano puro con factor 1.05x (`v4R2B_dpo_r16`, 0 % traduccionalés); en L34–41 una rampa coseno que preserva fase; y en L42–59 un DPO on-policy normalizado por longitud con factor 1.00x (`v4R2A_lndpo_r32`, `beta_ln = 18.0`). El autor afirma que la verificación de contaminación arroja 0 coincidencias frente a un índice de 13-gramas de 1,170,030 entradas cubriendo 14 benchmarks de evaluación (KMMLU-Pro, KMMLU-test, CLIcK, SNU Ko-MuSR, Com2, KoBALT-700, IFEval-Ko, HAE-RAE, KoBEST, entre otros).

## Capacidades

- Generación de texto en coreano e inglés, con foco específico en morfología y léxico coreano en las capas inferiores y en seguimiento de instrucciones en las superiores.
- Entrada multimodal imagen-texto, según el pipeline declarado (`image-text-to-text`) y la configuración de visión con 2 capas ocultas.
- Razonamiento matemático y STEM: el autor reporta 0.7880 en `Hard-STEM-500` y 0.7467 en `Ko-MuSR`.
- Evaluación de conocimiento en coreano: 0.7140 en `KMMLU-Pro` y 0.9850 en `CLIcK`.
- Seguimiento de instrucciones multirrestricción: `IFEval-Ko` con 0.8304 en `prompt_strict` y 0.8559 en `mean4`.
- Modo de razonamiento desactivado por defecto mediante `enable_thinking=false` en la plantilla de chat; el README no documenta soporte de tool calling ni de agentes.
- El autor declara 0 % de truncamiento en modo nativo con la plantilla de chat de la versión publicada.
- Capacidades de audio y vídeo desactivadas explícitamente en el ejemplo de vLLM (`limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}`).

## Casos de uso

- Atención al cliente en coreano: el modelo mantiene conversaciones multi-turno con plantilla de chat y razonamiento desactivado por defecto, lo que reduce latencia y verbosidad en respuestas cortas de soporte.
- Clasificación y análisis morfológico de textos coreanos: las capas inferiores fueron ajustadas específicamente con datos nativos sin traduccionalés, lo que favorece tareas de normalización léxica, POS y análisis gramatical sobre corpus nativos.
- Generación de código y resolución de problemas STEM en contextos coreanos: el 0.7880 en `Hard-STEM-500` y el 0.7467 en `Ko-MuSR` lo sitúan como opción para asistentes técnicos en coreano.
- Evaluación y benchmarking de modelos coreanos: el checkpoint y su receta (fusion por capas + DPO on-policy) sirven como línea base reproducible para investigación en posentrenamiento en coreano, con un composite `kai7_strict` de 0.6811 reportado.
- Despliegue en entornos con VRAM limitada: al estar cuantizado en FP8 y quedar por debajo de 30B parámetros, cabe en GPUs de 48 GB o en configuraciones multi-GPU de 24 GB (por ejemplo, dos RTX 4090) con vLLM y `gpu_memory_utilization=0.90`.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite extraer y responder sobre contenido visual junto a texto, útil en digitalización de formularios o atención con capturas.

## Benchmarks y rendimiento

| Benchmark | Items | Score |
|---|---:|---:|
| `KMMLU-Pro` | 2,822 | 0.7140 |
| `CLIcK` | 1,995 | 0.9850 |
| `Ko-MuSR` | 750 | 0.7467 |
| `Com2-main(ko)` | 500 | 0.7900 |
| `KoBALT-700` (strict / relaxed) | 700 | 0.6429 / 0.6443 |
| `IFEval-Ko` (prompt_strict / mean4) | 342 | 0.8304 / 0.8559 |
| `Hard-STEM-500` | 500 | 0.7880 |
| `Multi-Marker-600` | 600 | 0.8083 |
| Composite `kai7_strict` / `kai7_mean4` | 8,209 | 0.6811 / 0.6847 |

No se han publicado resultados de benchmarks comparativos con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 31.39 GB en disco; con vLLM y `gpu_memory_utilization=0.90`, se requiere una GPU con al menos 40–48 GB de VRAM para cargar los pesos junto al runtime y KV cache.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX A6000 48 GB.
- En GPU de consumo: no cabe en una única RTX 4090 (24 GB) en FP8; cabe en configuraciones multi-GPU de dos RTX 4090 si el framework de inferencia reparte capas.
- Opciones de despliegue: vLLM (documentado en el README con `LLM(model=..., max_model_len=8192, gpu_memory_utilization=0.90)`). Los tags soportan `compressed-tensors`, lo que facilita la carga en frameworks compatibles (vLLM, TGI). No se documenta compatibilidad con llama.cpp ni Ollama, ni versiones GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Interfaz | Notas |
|---|---|---|---|---|---|
| `cooler8/Gemma-4-yejintuning5` | 29.9014B | No disponible (ejemplo con 8192) | Apache 2.0 | image-text-to-text | FP8, safetensors, ko/en |
| `VIDraft/JGOS-31B-VID` | No disponible | No disponible | No disponible | No disponible | Modelo base declarado del checkpoint |
| `google/gemma-4-31B-it` | No disponible | No disponible | No disponible | No disponible | Modelo raíz declarado |
| Otros modelos de ~30B en coreano | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Cobertura lingüística limitada a coreano e inglés; otros idiomas no están declarados ni evaluados.
- El modo de razonamiento está desactivado por defecto (`enable_thinking=false`); el autor indica que la plantilla está ajustada para un 0 % de truncamiento en "modo pico nativo". Activar el modo de razonamiento podría cambiar ese comportamiento y no está documentado.
- La evaluación se realizó con un conjunto local propio (`eval8`, 8,209 ítems), no con la suite oficial de los benchmarks; las cifras no son directamente comparables con las publicaciones oficiales de benchmarks como KMMLU-Pro, CLIcK o IFEval.
- El autor reporta verificación de contaminación con un índice de 13-gramas, pero no se han publicado medias estándar, intervalos de confianza ni desviaciones.
- No se documenta soporte de tool calling, agentes ni function calling; los casos de uso que los requieran deben validarse empíricamente.
- El pipeline declarado es `image-text-to-text`, pero el ejemplo de vLLM desactiva imagen, vídeo y audio (`limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}`), lo que sugiere que la ruta texto es la validada; las capacidades de visión deben probarse antes de usarse en producción.
- La licencia Apache 2.0 es permisiva, pero el modelo hereda del modelo base `google/gemma-4-31B-it`; el autor no documenta cómo se compatibiliza la licencia Apache 2.0 con las condiciones del modelo base.
- El repositorio tiene 52 descargas y 0 likes; el modelo es reciente y no tiene validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning5
- Modelo base declarado: `VIDraft/JGOS-31B-VID` (referenciado en la model card; no se han encontrado más enlaces en la información disponible)
- Modelo raíz declarado: `google/gemma-4-31B-it` (referenciado en la model card; no se han encontrado más enlaces en la información disponible)
