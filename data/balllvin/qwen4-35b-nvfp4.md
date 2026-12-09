# balllvin/Qwen4-35B-NVFP4

## Resumen

Qwen4-35B-NVFP4 es una cuantización de 4 bits en formato NVFP4 (W4A16, E2M1, group_size 16) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un Mixture of Experts de Qwen con 35B parámetros totales y 3B activos. La publica el usuario balllvin bajo licencia Apache 2.0 y está pensada específicamente para Macs con Apple Silicon con memoria ajustada (32-48 GB) y para GPUs NVIDIA Blackwell (SM100/SM120), donde el formato NVFP4 tiene soporte nativo.

El modelo base es una variante "abliterated" del Qwen4 MoE, lo que implica que se han eliminado o atenuado las direcciones de rechazo del modelo original, y hereda la pipeline image-text-to-text, por lo que es multimodal (texto e imagen). El repositorio incluye los pesos cuantizados más dos complementos opcionales: adaptadores LoRA (PEFT y MLX) para tool calling multi-turno y un drafter especulativo dflash2.

Su relevancia práctica está en que comprime un MoE de 35B en 44 GB de disco (43,1 GB sin add-ons) con un consumo residente de unos 20,5 GiB al hacer streaming de los n-gramas PLE desde SSD, y en que soporta contextos de 256K, 512K y hasta 1M tokens con caché KV también en NVFP4, que ocupa 3,3 veces menos que en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (qwen4_moe) con capas DeltaNet, multimodal image-text-to-text |
| Parámetros totales | 55.964.637.075 (~56B según safetensors; el autor lo denomina 35B MoE) |
| Parámetros activos | 3B (según el autor) |
| Longitud de contexto | 256K, 512K y 1M (1.048K) tokens |
| Tipos de cuantización | NVFP4 W4A16 (E2M1, group_size 16, ws2 tied, sin fallbacks FFN en BF16); caché KV en NVFP4, INT8/FP8 y BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); conversión a MLX disponible; adaptadores PEFT y MLX |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con 35B parámetros totales y 3B activos por token, que combina capas de atención con capas DeltaNet (estado fijo independiente de la longitud de contexto). La cuantización se realizó mediante un proceso QAD (quantization-aware distillation) de 3 pasadas con STE-NVFP4, sin dejar capas FFN en BF16, lo que da como resultado pesos puramente W4A16 en formato NVFP4. El modelo es multimodal (pipeline image-text-to-text) y está afinado sobre una variante abliterated del Qwen4 original, de la que hereda la supresión de rechazos.

El repositorio añade dos componentes opcionales entrenados por el autor: un LoRA multi-turno de tool calling denominado BS v2 (6,88M parámetros, en formatos PEFT y MLX) y un drafter de decodificación especulativa dflash2-BS-r4. El pipeline de entrenamiento (LoRA + BSD-1.0-Flash + QAD + DFlash2) es reproducible y está publicado en el repositorio GitHub qwen4-mac. No se detalla en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multi-step, con modos de esfuerzo de razonamiento alto y bajo.
- Procesamiento de imagen y texto (image-text-to-text), incluyendo entrada visual.
- Tool calling y function calling multi-turno, reforzado por el adaptador opcional BS v2.
- Razonamiento agéntico y trabajo en equipo multiagente (evaluado en tareas de multi-agent teamwork).
- Ejecución de tareas de terminal y coding (evaluado en UltraTerminal y tareas held-out de coding/terminal).
- Contexto largo de hasta 1M tokens con caché KV cuantizada.
- Capacidad multilingüe limitada: la model card solo declara inglés.
- Modo de razonamiento con etiquetas think y tope configurable (se menciona un cap de 89K tokens en el benchmark de rechazo).
- Decodificación especulativa opcional mediante dflash2 para acelerar la inferencia.

## Casos de uso

- Asistente de coding en local para Macs de 32-48 GB: el modelo cabe con unos 20,5 GiB residentes y permite autocompletado, refactorización y generación de tests sin enviar código a la nube, con contexto de 256K para repositorios medianos.
- Agente de terminal automatizado: con el adaptador BS v2 alcanza 77,8% de pass@1 en UltraTerminal, por lo que es adecuado para pipelines que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Automatización de tareas multiagente: los 79,2% de pass@1 en teamwork lo hacen útil para orquestar subagentes que colaboran en un objetivo común, con el drafter dflash2 reduciendo latencia.
- Análisis de documentos largos e imágenes: la ventana de hasta 1M tokens con caché NVFP4 (6,25 GiB) permite procesar manuales, informes o capturas y responder preguntas sobre ellos en una sola pasada.
- Despliegue en GPU Blackwell para servicios de inferencia: en RTX 5090, RTX PRO 6000 o B200 el formato NVFP4 es nativo, y el modelo puede servirse con vLLM o TGI si se convierte el checkpoint, con throughput superior al de un BF16 equivalente.
- Prototipado de investigación sobre cuantización y abliteration: al incluir pipeline QAD, adaptadores y drafter reproducibles, sirve para estudiar el impacto de NVFP4 en calidad y en tasas de rechazo.
- Atención al cliente o asistentes conversacionales en inglés con contexto largo: la ventana de 256K permite mantener historiales extensos y el modo de razonamiento bajo reduce coste por turno.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 46 tareas held-out de coding/terminal y UltraTerminal-Hard dev75:

| Métrica | Base | Base + BS v2 |
|---|---:|---:|
| Held-out pass@1 (high, 46 tareas) | 61,6% | 84,8% (+23,2 pp) |
| Held-out pass@1 (low, 46 tareas) | 61,6% | 82,6% (+21,0 pp) |
| UltraTerminal pass@1 (high, 18 tareas) | 20,4% | 77,8% (3,8x) |
| Multi-agent teamwork pass@1 (high/low) | 46,3% | 79,2% |
| UltraTerminal-Hard dev75 (high/low) | 29,3% / 29,3% | 33,3% / 30,7% |
| Calidad de trayectoria BSD-1.0-Flash (0-4) | 2,64 / 1,57 | 3,20 / 1,98 |
| Tasa de rechazo (40 prompts de seguridad) | 0/40 (0,0%) | 0/40 texto (3/40 cap 89K think) |
| Coincidencia con BF16 en horizonte largo (72 sondas) | 96,79% (PTQ) | 97,57% / 98,70% (KL=0,0387; top-5 99,83%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~20,5 GiB residentes en streaming PLE con `--ple-memory 2G`; total con caché KV NVFP4 de 22,1 GiB a 256K, 23,6 GiB a 512K y 26,8 GiB a 1M.
- Caché KV en BF16: 25,7 GiB a 256K, 30,8 GiB a 512K y 41,1 GiB a 1M; INT8/FP8 intermedio (1,7x respecto a NVFP4).
- GPU recomendadas: NVIDIA Blackwell de 48 GB o más (RTX 5090, RTX PRO 6000, B200) por soporte nativo SM100/SM120 de NVFP4.
- Apple Silicon: Mac de 32-48 GB o más; en Macs de 64 GB con FP8 y concurrencia multi-lane se recomienda `--ple-memory 1G --expert-memory 23G --max-concurrent-requests 12`.
- Cabe en GPU de consumo: sí, en RTX 5090 (48 GB) y en Macs de 32 GB o más; no en GPUs de 24 GB o menos.
- Despliegue: runtime propio qwen4-mac (Metal 4) con `splash serve`; MLX nativo (oMLX / mlx_vlm) mediante scripts de conversión; transformers para los pesos safetensors. No se documenta soporte directo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor menciona 2.829 tokens medios en UltraTerminal y el uso de decodificación especulativa dflash2 para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-NVFP4 (este) | ~56B totales / 3B activos | 256K-1M | Apache 2.0 | Hugging Face, runtime qwen4-mac, MLX |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (base) | 35B / 3B activos | no disponible | no disponible | Hugging Face |
| Qwen4 MoE original (referencia de familia) | 35B / 3B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la supresión de rechazos implica que puede generar contenido dañino o inseguro; el autor reporta 0/40 rechazos en prompts de seguridad, lo que exige filtros externos en producción.
- Solo declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de factualidad.
- La cuantización NVFP4 introduce pérdida de precisión: la coincidencia con BF16 en horizonte largo es del 96,79% (PTQ), no del 100%.
- El rendimiento óptimo depende de hardware específico (Apple Silicon con Metal 4 o NVIDIA Blackwell); en otras GPUs el formato NVFP4 puede no tener aceleración nativa.
- Requiere runtime propio (qwen4-mac) o conversión a MLX; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita su integración en stacks estándar.
- El adaptador BS v2 y el drafter dflash2 son opcionales y añaden complejidad de despliegue; sin ellos el rendimiento en tareas agénticas cae drásticamente (de 84,8% a 61,6% en held-out).
- Licencia Apache 2.0 permite uso comercial, pero la variante abliterated puede incumplir políticas de proveedores o requisitos regulatorios según el contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-NVFP4
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio del runtime y pipeline: https://github.com/Balllvin/qwen4-mac
- Script de exportación MLX: https://github.com/Balllvin/qwen4-mac/blob/main/pipeline/qad/export_mlx_qwen4.py
- Script de conversión PEFT a MLX: https://github.com/Balllvin/qwen4-mac/blob/main/pipeline/adapter/convert_peft_to_mlx.py
