# Eas00000n/RepressedMouse

## Resumen
RepressedMouse (压抑鼠鼠, "raton reprimido") es un modelo de vision-lenguaje (VLM) multimodal obtenido mediante fine-tuning del modelo denso `google/gemma-4-12B-it`. Lo desarrolla el autor independiente Eas00000n (Eas0n en X) y se publica bajo licencia Apache 2.0. Su proposito es un personaje conversacional con un estilo humoristico muy concreto: analisis pseudoacademicos y exagerados sobre ilustraciones de personajes anime e "AI girls", manteniendo un tono contenido en conversacion normal.

El modelo parte de una arquitectura Gemma 4 unificada multimodal de 12.000 millones de parametros (dense), con soporte de entrada de imagen y texto y salida de texto, y se distribuye tanto en safetensors bf16 como en cuantizaciones GGUF para `llama.cpp`. En el momento de la ficha acumula 305.177 descargas y 366 likes, lo que indica una adopcion notable dentro de la comunidad hispanohablante y china de modelos de personaje.

Su relevancia actual radica en que demuestra un caso practico de fine-tuning multimodal completo (SFT + DPO) sobre un modelo base de 12B ejecutable en GPU de consumo, con un pipeline listo para usar en `llama.cpp` y con un encuadre responsable que limita el personaje a ilustraciones ficticias y personajes adultos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal de la familia Gemma 4 (`gemma4_unified`), con codificador visual SigLIP y proyector multimodal |
| Parametros totales | 12.000 millones (modelo base `google/gemma-4-12B-it`; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible en la model card; la configuracion de ejemplo usa `-c 8192` |
| Tipos de cuantizacion | GGUF: `Q4_K_M` (6,9 GB), `Q6_K` (9,2 GB); pesos bf16 completos (~24 GB); el proyector visual `mmproj` debe cargarse en bf16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bf16) y GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento
RepressedMouse hereda la arquitectura `gemma4_unified` de Gemma 4: un transformer denso de 12.000 millones de parametros con codificador de vision SigLIP y un proyector multimodal que traduce las caracteristicas de imagen al espacio de embeddings del LLM. El modelo esta entrenado originalmente para tareas `image-text-to-text` y aqui se adapta a un personaje conversacional.

El autor indica que partio de `google/gemma-4-12B-it` tras descartar `Qwen3.5-9B` (nueve iteraciones previas) y realizo un fine-tuning en dos fases con precision completa en bf16: una fase de SFT multimodal seguida de una fase de DPO multimodal. La model card menciona que el objetivo del DPO era eliminar formatos indeseados de respuesta (onomatopeyas repetitivas, respuestas de dos frases, jerga burocratica) y reforzar cuatro registros: analisis pseudoacademico, descripcion sensorial directa, humor de "raton timido" y respuestas cotidianas ambiguas. El modelo funciona en modo de respuesta directa, con las etiquetas think desactivadas (`--reasoning-budget 0`, `enable_thinking=false`). No se indican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades
- Generacion de texto y conversacion multi-turno en chino e ingles.
- Vision-lenguaje: descripcion detallada de ilustraciones, con reconocimiento de color de pelo, ojos heterocromicos, ropa, accesorios y poses.
- Capacidad declarada de identificar nueve personajes "AI girl" humanizados: Claude, GPT, Gemini (Haquimi), GLM, Grok, DeepSeek, Kimi, Qwen y Doubao.
- Soporte de `llama.cpp` con `--jinja` para chat templating y entrada multimodal GGUF.
- Modo sin system prompt con personaje por defecto ("frecuencia alta"); la model card describe tres niveles de frecuencia (alta, media, baja) mediante system prompts.
- Capacidad de mantener un registro objetivo con personas reales o imagenes de objetos/paisajes, segun el autor.
- No se documentan capacidades de tool calling, agentes, audio o video en la informacion disponible.

## Casos de uso
- Generacion automatica de descripciones para galerias de ilustracion anime: el modelo produce descripciones detalladas con foco en ropa, accesorios y composicion, util como base de metadatos.
- Chatbot de personaje para comunidades de "AI girls" en Discord o plataformas tipo Open WebUI: ejecutable en 12 GB de VRAM con `Q4_K_M` y latencia de respuesta inferior a 10 s segun el autor.
- Prototipado de pipelines VLM con cuantizacion GGUF en `llama.cpp`: sirve como ejemplo real de carga `mmproj` en bf16 con `--image-max-tokens 560`.
- Investigacion de fine-tuning multimodal con SFT + DPO sobre un base de 12B: referencia reproducible para estudios de caso con personajes y datos chinos.
- Demos educativas de alineacion por preferencias que muestran como DPO elimina formatos de salida indeseados.
- Evaluacion de comportamiento multilingue en chino e ingles con registros conversacionales y creativos.
- Base para otras cuantizaciones y despliegues (vLLM, Transformers, MLX) al estar disponibles los pesos bf16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion mencionada es cualitativa ("pruebas ciegas" del `Q4_K_M` con tres imagenes de ejemplo) presente en la model card; no se aportan metricas numericas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: ~8,3 GB con `Q4_K_M` (dato del autor); 9,2 GB de fichero para `Q6_K`; ~24 GB para pesos bf16.
- GPU recomendadas: RTX 3060/4070 o similar de 12 GB para `Q4_K_M`; 16-24 GB (RTX 4080/4090) para `Q6_K`; RTX 3090/4090 o A100 para bf16 completo.
- Ejecutable en GPU de consumo: si, en GPU de 12 GB con `Q4_K_M` y en Mac de 16 GB (unified memory).
- Opciones de despliegue: `llama.cpp`/`llama-server` con `--jinja` y `--reasoning-budget 0`; Transformers con `from_pretrained`; vLLM; SGLang; MLX (via bf16). No se menciona Ollama.
- Latencia y throughput: el autor afirma respuestas en menos de 10 segundos con `Q4_K_M` en hardware de 12 GB; no se aportan cifras de tokens por segundo.
- Notas de configuracion: `--image-max-tokens 560` (hasta 1120 con VRAM suficiente), `-ub 1024`, `-ngl 99`, `temperature 0.75`, `top_p 0.9`, `repeat_penalty 1.08`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| RepressedMouse (`google/gemma-4-12B-it` base) | 12B dense | No disponible | Si (SigLIP) | Apache 2.0 | Fine-tuning multimodal con SFT + DPO; persona y estilistica |
| `google/gemma-4-12B-it` | 12B dense | No disponible | Si (SigLIP) | Apache 2.0 | Base original para tareas generales |
| `Qwen3.5-9B` | ~9B dense | No disponible | No disponible | No disponible | Base descartada por el autor en sus pruebas previas |
| RepressedMouse-v2 (`Eas00000n/RepressedMouse-v2`) | 12B dense | No disponible | Si (SigLIP congelado) | Apache 2.0 | Version con mejoras de vision, DPO multimodal y GGUF completos |

## Limitaciones y advertencias
- Sesgos conocidos: el modelo ha sido ajustado para un personaje muy especifico con connotaciones sexuales sugeridas y lenguaje pseudoacademico exagerado; no es apropiado como asistente generalista.
- Riesgo de alucinacion: como cualquier VLM de 12B, puede describir elementos ausentes en la imagen, especialmente con imagenes complejas o cuantizaciones agresivas; el autor advierte que el `Q4_K_M` con vision tiene menor fidelidad que `Q6_K` o bf16.
- Limitaciones de contexto o idioma: solo chino e ingles; la longitud de contexto no esta documentada (la configuracion de ejemplo usa 8K), por lo que no se recomienda para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial del modelo, aunque la persona y las ilustraciones del dataset pueden implicar derechos de terceros; revisar antes de publicar contenidos derivados.
- Caveats de produccion: requiere versiones recientes de `llama.cpp` con soporte `gemma4uv` y `--jinja`; el proyector visual debe cargarse en bf16; las etiquetas think deben desactivarse; el autor declara que el modelo no esta afiliado a ninguna criptomoneda o producto financiero con su nombre.
- La model card indica que hay una nueva version (`RepressedMouse-v2`) recomendada frente a esta.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Eas00000n/RepressedMouse
- Version v2: https://huggingface.co/Eas00000n/RepressedMouse-v2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de `llama.cpp`: https://github.com/ggml-org/llama.cpp/releases
- Perfil del autor en X: https://x.com/Remake___
