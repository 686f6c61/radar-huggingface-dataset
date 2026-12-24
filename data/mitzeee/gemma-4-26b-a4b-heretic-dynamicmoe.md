# Mitzeee/Gemma-4-26B-A4B-Heretic-DynamicMoE

## Resumen
Gemma-4-26B-A4B-Heretic-DynamicMoE es una cuantizacion GGUF de precision mixta del modelo Gemma 4 en su variante MoE de 26B de parametros totales con 4B activos (A4B), derivada del checkpoint sin censura `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF`. La publica el usuario Mitzeee y su objetivo es claro: hacer que un modelo MoE de 26B pueda ejecutarse en un portatil con graficos de 6 GB de VRAM y 16 GB de RAM de sistema sin degradar la calidad del backbone.

La innovacion clave es un empalme de tensores por rangos HTTP que reemplaza 205 tensores siempre activos (las 30 capas de atencion y los 30 expertos compartidos) desde el checkpoint Q6_K del autor original, mientras deja los 128 expertos enrutados en Q3_K_M. El resultado es un archivo de 12,901 GiB (frente a 12,374 GiB del Q3_K_M uniforme, solo +4,3 %) que reduce la perplejidad de `llama-perplexity` un 62,3 % con `-fa off` y un 77,2 % con `-fa on`, manteniendo el throughput de decodificacion en ~32 tok/s en una RTX 4050 Laptop.

Es relevante porque demuestra que la cuantizacion uniforme es suboptima en MoE: los expertos raros dominan el tamano del archivo pero solo se activan esporadicamente, mientras el backbone se ejecuta en cada token y merece mayor precision. El pipeline declarado es image-text-to-text (soporta vision multimodal via mmproj).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Gemma 4, 26B totales / A4B); 30 capas de atencion, 128 expertos enrutados, 8 activos por token, 30 expertos compartidos |
| Parametros totales | 25.233.142.046 (~26B segun metadatos del Hub) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | 16.384 tokens documentados en la configuracion de referencia (`-c 16384`, KV en q4_0); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | GGUF con precision mixta: Q3_K_M en los 128 expertos enrutados; Q6_K en `attn_q`, `attn_k`, `attn_v` (25 capas), `attn_output`, `ffn_gate`, `ffn_up`; Q8_0 en `ffn_down` de expertos compartidos |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (pesos subyacentes); receta, benchmarks y documentacion del repo bajo MITNC-1.0 (MIT + No Claude License) |
| Formato de pesos | GGUF (`Gemma-4-26B-A4B-Heretic-DynamicMoE-Q3KM-Q6Backbone.gguf`, 12,901 GiB) + proyector multimodal `gemma-4-26B-A4B-it-mmproj-BF16.gguf` |

Otros datos del repositorio: tamano total del repo 13,9 GB, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 24 de diciembre de 2026, compatible con endpoints y con la libreria `llama.cpp` (version de referencia b13678).

## Arquitectura y entrenamiento
La arquitectura subyacente es Gemma 4 en configuracion MoE: 30 capas de atencion mas 30 bloques de expertos compartidos (siempre activos) y 128 expertos enrutados de los que se activan 8 por token. En el archivo Q3_K_M uniforme los 128 expertos enrutados ocupan 11,25 GiB, el 91 % del archivo, y residen en RAM del sistema porque solo se activan de forma esporadica; el backbone siempre activo (atencion y expertos compartidos) representa el ~9 % restante pero se ejecuta en el 100 % de los tokens.

El autor aplica un empalme de tensores por HTTP byte-range tomando los tensores del checkpoint Q6_K de `llmfan46`: `attn_q.weight` pasa de Q3_K a Q6_K (+150,4 MiB), `attn_k.weight` de Q3_K a Q6_K (+59,1 MiB), `attn_v.weight` de Q4_K/Q5_K a Q6_K en 25 capas (+34,1 MiB), `attn_output.weight` de Q4_K a Q6_K (+99,3 MiB), `ffn_gate.weight` y `ffn_up.weight` de los expertos compartidos de Q3_K a Q6_K (+133,0 MiB) y `ffn_down.weight` de los expertos compartidos de Q5_0/Q5_1 a Q8_0 (+63,5 MiB). En total, 205 tensores siempre activos mejorados con un coste de +539,4 MiB (+4,3 % del archivo).

No hay informacion sobre los datos de entrenamiento originales de Gemma 4 ni sobre el proceso de RLHF/DPO en la informacion proporcionada. Si se conoce que el modelo base inmediato es una variante "heretic ultra-uncensored", es decir, un ajuste que elimina los rechazos de seguridad de la instruccion original; no se detalla la metodologia concreta de dicho ajuste.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla de chat de Gemma (soporte de `--jinja` en `llama-server`).
- Entrada multimodal imagen-texto: el pipeline es `image-text-to-text` y requiere el proyector `gemma-4-26B-A4B-it-mmproj-BF16.gguf`.
- Razonamiento tecnico y generacion de codigo (el corpus de evaluacion emplea Python de la biblioteca estandar y prosa tecnica).
- Modo conversacional sin censura (variante "uncensored/heretic"): el modelo base fue ajustado para eliminar rechazos por contenido.
- Capacidad MoE con enrutado disperso: 8 de 128 expertos activos por token, lo que habilita la estrategia de memoria propuesta (expertos en RAM, backbone en VRAM).
- Soporte de contexto amplio mediante KV en cuantizacion `q4_0` (16K tokens configurados en la receta de referencia).
- Compatibilidad con la API de `llama-server` y con endpoints (tag `endpoints_compatible`).
- Tool calling y function calling: no confirmado explicitamente en la documentacion disponible.

## Casos de uso
- Asistentes locales en portatiles de 6 GB de VRAM: la receta documentada (`-ngl 99 -cmoe --moe-cache-mib 2900 --moe-cache-cpu-share 0.75`) ocupa 5.569 MiB de VRAM con contexto de 16K, dejando 352 MiB libres, por lo que un portatil con RTX 4050 6 GB y 16 GB de DDR5 puede servir un modelo de 26B efectivos en local.
- Analisis de imagenes y documentos tecnicos: el emparejamiento con `--mmproj` BF16 y `--no-mmproj-offload` permite procesar capturas de pantalla, diagramas y documentacion escaneada en un flujo texto-imagen local sin enviar datos a la nube.
- Code review y asistencia a la programacion en equipos con hardware limitado: el corpus de evaluacion lo demuestra sobre codigo Python y prosa tecnica; 32 tok/s de decodificacion en caliente lo hace usable de forma interactiva.
- Prototipado de agentes conversacionales sin restricciones de contenido: la variante "uncensored" elimina rechazos en dominios sensibles (seguridad, redaccion de ficcion, analisis de codigo malicioso), adecuado para entornos de investigacion controlados.
- Servicios de chat self-hosted con privacidad: la combinacion de `llama-server` con `--jinja`, penalizacion DRY y preset de muestreo (temp 0.75, top-p 0.95, min-p 0.08) proporciona un endpoint OpenAI-compatible sin salida de datos.
- Pruebas de eficiencia MoE con memoria heterogenea: el repo documenta comandos reproducibles (`--load-mode none`, `--moe-cache-mib`, `--moe-cache-cpu-share`) utiles para investigar politicas de cache de expertos en un portatil.
- Despliegue en entornos con poca VRAM pero RAM abundante (mini-PC, portatiles con grafica integrada): aunque la documentacion solo detalla el caso 6 GB/16 GB, el diseno de expertos en RAM es extensible a configuraciones mayores de RAM con menos VRAM.

## Benchmarks y rendimiento
Todos los datos provienen del autor, evaluados en una NVIDIA RTX 4050 Laptop GPU de 6 GB con 16 GB de DDR5 y `llama.cpp b13678`, sobre un corpus de 28.236 bytes (Python stdlib + prosa tecnica):

| Metrica | Q3_K_M uniforme (12,374 GiB) | DynamicMoE Q6_K Backbone (12,901 GiB) | Delta |
|---|---:|---:|---:|
| `llama-perplexity` (`-fa off -c 512`, 4 chunks) | 104,31 ± 19,74 | 39,31 ± 6,71 | -62,3 % (2,65× menor) |
| `llama-perplexity` (`-fa on -c 2048`, 8 chunks) | 867,44 ± 108,86 | 197,53 ± 22,42 | -77,2 % (4,39× menor) |
| Prefill en caliente (`--load-mode none`) | 29,9 tok/s | 30,0 tok/s | Paridad |
| Decode en caliente (`--load-mode none`, KV 16K q4_0) | 36,3 tok/s (`--moe-cache-mib 3400`) | 32,2 tok/s (`--moe-cache-mib 2850`) | -4,1 tok/s |
| VRAM usada (ctx 16K + CPU mmproj) | 5.581 MiB (340 MiB libres) | 5.569 MiB (352 MiB libres) | +12 MiB de margen |

Nota del autor: los valores crudos de `llama-perplexity` sobre codigo y markdown sin tokens de turno de chat (`<|turn>`) son elevados en checkpoints Gemma-4 ajustados con instrucciones; ambos modelos se evaluaron sobre la misma secuencia de bytes tokenizada con las mismas opciones. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 5.569 MiB con contexto de 16K y KV q4_0 en la configuracion de referencia (GPU de 6 GB da 352 MiB libres). El archivo completo ocupa 12,901 GiB; el backbone en GPU + expertos en RAM es la estrategia recomendada.
- GPU objetivo declarada: NVIDIA RTX 4050 Laptop 6 GB. Otras GPU no se han probado en la informacion proporcionada.
- Memoria del sistema: 16 GB de DDR5 recomendados para alojar los 128 expertos Q3_K_M en RAM.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB con 16 GB de RAM; no existe dato para 4 GB.
- Opciones de despliegue: `llama-server` de `llama.cpp` (comando documentado con `-ngl 99 -np 1 -cmoe --moe-cache-mib 2900 --moe-cache-cpu-share 0.75 --load-mode none -ub 1024 -b 2048 -fa on -ctk q4_0 -ctv q4_0 -c 16384` y preset de muestreo). No hay documentacion de vLLM, Ollama o TGI para este archivo.
- Latencia/throughput estimados: prefill 30,0 tok/s y decode 32,2 tok/s en caliente en la RTX 4050; el autor advierte que `--load-mode none` casi duplica el throughput en caliente respecto a `mmap` por defecto (~32-40 tok/s frente a ~22-27 tok/s) y evita los limites de pinning de `mmap` en Windows.
- Proyector de vision: `gemma-4-26B-A4B-it-mmproj-BF16.gguf` se ejecuta en CPU (`--no-mmproj-offload`).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Perplexity (mismo corpus, -fa off) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| DynamicMoE Q6_K Backbone (este) | 25,2B totales / ~4B activos | 16K en la receta | 39,31 | Gemma Terms + MITNC-1.0 | GGUF 12,901 GiB, 0 descargas |
| Q3_K_M uniforme del mismo base | 25,2B totales / ~4B activos | 16K en la receta | 104,31 | Gemma Terms | GGUF 12,374 GiB |
| `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF` (Q6_K) | 25,2B totales / ~4B activos | no disponible | no disponible | Gemma Terms | GGUF, tamano no indicado |
| Otros modelos Gemma 4 A4B GGUF (base original de Google) | ~26B totales / ~4B activos | no disponible | no disponible | Gemma Terms | GGUF publico |

No hay datos de benchmarks sobre MMLU u otros estandares para ninguna de las variantes.

## Limitaciones y advertencias
- Perplejidad elevada de base: incluso con la mejora, 39,31 ± 6,71 en `-fa off` y 197,53 ± 22,42 en `-fa on` indican que los expertos enrutados a Q3_K_M degradan significativamente la distribucion de probabilidad frente al base Q6_K; el modelo es usable pero no es indistinguible del checkpoint original.
- Solo hay evaluacion de rendimiento en una RTX 4050 Laptop de 6 GB; no hay datos para RTX 4060/4070/4090 ni para vLLM o TensorRT-LLM.
- Riesgo de alucinacion: no existe evaluacion factual ni de hallazgos de seguridad publicada; el ajuste "uncensored" elimina rechazos, lo que agrava el riesgo de contenido inapropiado o incorrecto en produccion.
- La licencia subyacente es Gemma Terms of Use; el uso comercial esta sujeto a dichos terminos. La seccion MITNC-1.0 adicional prohibe explicitamente el uso en Claude (No Claude License), algo que debe revisarse si el flujo de trabajo empresarial pasa por esa herramienta.
- Sin datos sobre idiomas soportados mas alla de la composicion de Gemma 4; no se ha verificado calidad en castellano.
- La configuracion requiere parametros especificos de `llama.cpp`; fuera de `llama-server` con `-cmoe` y cache de expertos el rendimiento puede degradarse o ni cargar.
- No hay veredicto de seguridad ni de sesgos; el origen del ajuste ("heretic ultra-uncensored") implica que el modelo no cumple politicas de moderacion tipicas.
- Capturas de calidad o fine-tuning de vision no documentadas; el mmproj proveniente de `llmfan46` debe alinearse con el modelo base para que el emparejamiento sea correcto.
- Con 0 descargas y 0 likes, no existe evidencia comunitaria de estabilidad; el autor solo verifico el archivo en un unico entorno.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Mitzeee/Gemma-4-26B-A4B-Heretic-DynamicMoE
- Modelo base (Q6_K reparado): https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF
- Documentacion y comandos en la model card del repo anterior; no se proporcionan enlaces adicionales (papers, blogs, demos) en la informacion disponible.
- Repositorio de `llama.cpp` (herramienta de ejecucion): no se incluye enlace especifico en la informacion proporcionada.
