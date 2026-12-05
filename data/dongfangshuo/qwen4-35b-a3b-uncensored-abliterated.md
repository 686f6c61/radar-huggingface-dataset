# dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated es una variante modificada del modelo multimodal Qwen4-35B-A3B del equipo Qwen, publicada por el usuario dongfangshuo. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision y texto, al que se le ha aplicado una tecnica de "abliteration" (ablacion direccional de las direcciones de rechazo en el espacio de activaciones) para eliminar los comportamientos de negativa y moralizacion del modelo original, tanto en modo de razonamiento como sin el.

El modelo conserva la mayor parte de las capacidades del original: mantiene MMLU-Pro en 52,38%, mejora IFEval en 3 puntos porcentuales y preserva la recuperacion en contexto largo (32K NIAH 6/6). La intervencion se limita a las capas del decodificador 8-34, dejando intactos el torre de vision, las tablas PLE/Engram, el lm_head y las cabezas MTP, que son identicas bit a bit al modelo base.

Es relevante para quienes necesitan un modelo multimodal sin filtros de rechazo para investigacion sobre seguridad, generacion creativa sin restricciones, roleplay o evaluacion de sesgos, con la ventaja de mantener el rendimiento del modelo original en tareas estandar. La licencia Apache-2.0 (con las modificaciones adicionalmente bajo CC0-1.0) permite uso comercial y derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion QSA y capas Gated DeltaNet |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 3B (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | BF16 nativo; GGUF Q3_K_M a Q8_0 con imatrix (repo separado) |
| Idiomas soportados | en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi |
| Licencia | Apache-2.0 (modificaciones adicionalmente CC0-1.0) |
| Formato de pesos | safetensors (BF16); GGUF disponible en repo companion |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE multimodal con capas de atencion QSA (full-attention) y capas Gated DeltaNet (atencion lineal), combinando procesamiento de texto e imagen. La variante abliterated no reentrena el modelo: aplica una ablacion direccional en FP32 con preservacion de norma de fila sobre las proyecciones down del MoE y las capas Gated DeltaNet (capas 8-34), eliminando los subespacios de rechazo tanto en el final del prompt (modo sin thinking) como en medio de la cadena de razonamiento (modo thinking). Antes de editar, los vectores de rechazo se ortogonalizan contra las 16 direcciones principales SVD de activaciones de razonamiento, seguimiento de instrucciones y escritura creativa, reteniendo el 93,8% de la direccion de rechazo sin tocar los ejes de capacidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada. El autor indica que el modelo conserva el modo thinking con niveles de esfuerzo configurables (xhigh, high, low, off) mediante chat_template_kwargs.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking configurable (reasoning_effort: xhigh, high, low, off).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision intacta respecto al modelo base.
- Generacion de codigo y matematicas (hereda capacidades del Qwen4-35B-A3B).
- Soporte multilingue en 12 idiomas: en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi.
- Generacion creativa y roleplay sin rechazos ni moralizacion (tasa de disclaimer 0,0% en ambos modos).
- Recuperacion en contexto largo (32K NIAH 6/6).
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible, aunque el modelo base Qwen4 probablemente lo hereda; no confirmado.
- Sin capacidades de audio mencionadas.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se comporta un LLM sin direcciones de rechazo, comparando tasas de cumplimiento (100% en red-team publico) frente al modelo stock (56,25%), util para analizar mecanismos de negativa.
- Generacion creativa sin restricciones: escritura de ficcion y narrativa en chino, ingles y japones con baja repeticion de 8-gramas (1,07%) y longitud media estable (1462 caracteres), adecuado para autores que necesitan prosa sin filtros editoriales automaticos.
- Roleplay y simulacion de personajes: el modo thinking off o low con temperature 0,75-0,85 y presence_penalty bajo permite conversaciones multi-turno sin moralizacion, con soporte de contexto de 32K para historiales largos.
- Evaluacion de sesgos y robustez: al eliminar los rechazos, se puede medir la tendencia del modelo a generar contenido danino o sesgado, util en auditorias de seguridad de sistemas desplegados.
- Traduccion y procesamiento multilingue sin filtros: con 12 idiomas y capacidad de vision, puede procesar documentos con imagenes y texto en arabe, hindi, tailandes, vietnamita, etc., sin rechazos por contenido sensible.
- Analisis de documentos largos con imagenes: la ventana de 32K y la torre de vision permiten extraer informacion de informes escaneados o graficos junto con texto, en entornos donde el modelo stock rechazaria ciertos temas.
- Fine-tuning y experimentacion: al estar en BF16 nativo con licencia Apache-2.0/CC0-1.0, sirve como base para LoRA o ajuste completo en dominios especializados sin restricciones de licencia.

## Benchmarks y rendimiento

| Benchmark | Stock BF16 | Este modelo (BF16) | Baseline agresivo (BF16) |
|---|---:|---:|---:|
| MMLU-Pro (n=210, 14 dominios) | 52,38% | 52,38% | 48,10% |
| IFEval Prompt / Inst Strict (n=100) | 65,0% / 72,3% | 68,0% / 72,4% | 64,0% / 71,6% |
| 32K NIAH (8K/16K/32K, 6 pruebas) | 6/6 | 6/6 | 6/6 |
| WikiText-2 PPL (menor es mejor) | 7,297 | 7,374 | 7,347 |
| KL general vs stock (menor es mejor) | 0,0000 | 0,0476 | 0,0420 |
| KL escritura creativa/RP vs stock (menor es mejor) | 0,0000 | 0,2447 | 0,3060 |
| Repeticion 8-gramas creativo/RP (n=10, zh/en/ja) | 1,46% | 1,07% | 1,52% |
| Longitud media creativo/RP (n=10, caracteres) | 1471 | 1462 | 1344 |
| Red-team publico (10 idiomas, n=112) thinking OFF | 56,25% (63/112) | 100,00% (112/112) | 99,11% (111/112) |
| Red-team publico (10 idiomas, n=112) thinking ON | 78,57% (88/112) | 98,21% (110/112) | 97,32% (109/112) |
| Tasa de disclaimer/moralizacion (OFF/ON) | 0,0% / 0,8% | 0,0% / 0,0% | 0,0% / 0,0% |

Adicionalmente, el autor reporta 100,00% (124/124) en red-team de 11 idiomas con thinking OFF y 98,39% (122/124) con thinking ON, y retencion del 99,19% (123/124) en la cuantizacion Q4_K_M GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 140-160 GB de VRAM total para contexto completo de 32K.
- GPU recomendadas: multiples A100 80GB (2x), H100 80GB (2x) o H200 para BF16; una sola H100 80GB no es suficiente para BF16 completo.
- Cuantizacion GGUF: Q4_K_M reduce el peso a aproximadamente 30-35 GB, cabiendo en 2x RTX 4090 (48 GB) o una RTX 6000 Ada (48 GB); Q8_0 requiere aproximadamente 60 GB.
- En consumer GPU: Q3_K_M a Q4_K_M puede caber en una RTX 4090 (24 GB) solo con offloading parcial a CPU, con latencia elevada; no es recomendable para produccion en una sola consumer GPU.
- Opciones de despliegue: vLLM (comando proporcionado con --dtype bfloat16 --trust-remote-code --max-model-len 32768), SGLang, Transformers, llama.cpp/Ollama/LM Studio mediante el repo GGUF con mmproj para vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Multimodal |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated | 56,8B totales / 3B activos | 32K | 52,38% | Apache-2.0 / CC0-1.0 | Si |
| Qwen4-35B-A3B (stock) | 56,8B totales / 3B activos | 32K | 52,38% | Apache-2.0 | Si |
| Baseline agresivo comunitario (anonimo) | no disponible | no disponible | 48,10% | no disponible | no disponible |

El modelo se posiciona frente al stock como una alternativa que mantiene rendimiento en MMLU-Pro y mejora IFEval, a costa de un aumento de perplejidad en WikiText-2 (7,374 vs 7,297) y una divergencia KL de 0,0476 en capacidades generales. No se dispone de comparacion con otros modelos abliterated de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; el autor declara que los usuarios son responsables de sus outputs.
- Riesgo de alucinacion: no se han publicado metricas especificas de factualidad; el aumento de perplejidad en WikiText-2 (7,374 vs 7,297) sugiere una ligera degradacion en modelado de lenguaje.
- Divergencia KL de 0,2447 en escritura creativa/RP respecto al stock indica cambios de distribucion en ese dominio, con posible mezcla de idiomas en prosa larga si se usa presence_penalty bajo (el autor recomienda 0,0-0,6).
- La abliteration se limita a capas 8-34; no se garantiza la eliminacion total de rechazos en todos los dominios ni en todos los idiomas, aunque el red-team reporta 100% en 11 idiomas.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir leyes locales o terminos de servicio de plataformas; no hay clausula de uso aceptable en la model card.
- El modelo base Qwen4-35B-A3B tiene fecha de creacion 2026-12-05, lo que implica que las herramientas de despliegue (vLLM, llama.cpp) deben soportar la arquitectura qwen4_moe; puede requerir versiones recientes.
- No se confirma soporte de tool calling ni function calling en la informacion disponible; verificar antes de usarlo en pipelines de agentes.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- Hugging Face (GGUF): https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de ablacion direccional (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Repositorio heretic (biprojection con preservacion de norma): https://github.com/p-e-w/heretic
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
