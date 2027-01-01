# fish123444/CYBER-FROST-3.8-122726-UD-IQ4_XS-Q8PLE-MTP-Basalt

## Resumen

CYBER-FROST-3.8-122726-UD-IQ4_XS-Q8PLE-MTP-Basalt es una conversion comunitaria no oficial al formato Basalt v2 de una familia de modelos orientados a ciberseguridad y analisis de texto, derivada de Blackfrost-AI/CYBER-FROST-3.8-122726 (finetune) y de la arquitectura base Qwen/Qwen3.8-Flash-Next. El paquete integra el backbone principal en cuantizacion UD-IQ4_XS, una tabla de embeddings por capa (per-layer token embedding, PLE) en Q8_0 y una capa drafter nativa MTP (multi-token prediction) afinada para decodificacion especulativa.

El modelo parte de una arquitectura tipo mixture-of-experts (`qwen4_exp`) de 180 000 millones de parametros totales con 6 000 millones activos, pensada para tareas de red team, paleado de seguridad, ingenieria inversa y generacion de texto tecnica. El paquete Basalt ocupa 123,625 GiB (132 741 222 144 bytes) y contiene solo texto (`--no-vision`), con una ventana de contexto configurada hasta 131 072 tokens en el runtime de referencia.

Su relevancia radica en la combinacion de tres elementos: formato single-file verificable con SHA-256, soporte nativo de MTP para acelerar decodificacion con una ventana de verificacion de 8 tokens (hasta 3,4x frente a llama.cpp en el mismo hardware segun el autor), y un runtime (Basalt v0.12.0) que expone niveles de esfuerzo de razonamiento (`none`, `low`, `medium`, `high`, `xhigh`, `max`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_exp`), con MTP nativo y PLE (per-layer token embeddings) |
| Parametros totales | 180B (arquitectura base Qwen/Qwen3.8-Flash-Next) |
| Parametros activos | 6B (arquitectura MoE) |
| Longitud de contexto | Hasta 131 072 tokens en la configuracion de runtime recomendada (`--max-context 131072`) |
| Tipos de cuantizacion | Backbone: IQ4_XS / IQ4_NL (capas 6-41) y Q4_K / Q8_0 (capas 0-5 y 42-47); PLE: Q8_0; drafter MTP: `q2_0` en expertos + BF16 denso; KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (licencia `other` en el repo, con nombre especifico indicado) |
| Formato de pesos | Basalt v2 single-file `.basalt` (15 secciones, verificable por SHA-256); `config.json` solo como metadatos |

## Arquitectura y entrenamiento

La arquitectura base es `qwen4_exp`: un transformer de tipo mixture-of-experts con 180B parametros totales y 6B activos por token, derivado de Qwen/Qwen3.8-Flash-Next. Sobre esa arquitectura, Blackfrost-AI produjo un finetune (CYBER-FROST-3.8-122726) orientado a ciberseguridad, red team, ingenieria inversa y generacion de texto tecnico, con una capa MTP afinada que actua como drafter de decodificacion especulativa.

El paquete Basalt se construye combinando componentes: el backbone GGUF `UD-IQ4_XS` (71,20 GiB) y la tabla PLE `Q8_0` (50,66 GiB) provienen de Zapdev-Labs/CYBER-FROST-3.8-122726-GGUF; los 31 tensores BF16 `mtp.*` provienen de Blackfrost-AI/CYBER-FROST-3.8-122726. Las capas 0-5 y 42-47 se convirtieron de Q6_K/IQ4_NL a Q4_K/Q8_0 mediante `libggml` de referencia (coseno de 0,997197 en gate y 0,999986 en down para L0 E0), dado que los pares originales no satisfacian las condiciones de los kernels fusionados de Basalt v0.12.0. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generacion de texto tecnico y analisis en el dominio de ciberseguridad (red team, seguridad ofensiva y defensiva, ingenieria inversa).
- Razonamiento multi-paso con niveles de esfuerzo configurables en el runtime (`none`, `low`, `medium`, `high`, `xhigh`, `max`).
- Decodificacion especulativa nativa mediante capa MTP afinada integrada en el paquete, con ventana de verificacion de 8 tokens.
- Procesamiento de contexto largo: la configuracion de referencia usa hasta 131 072 tokens con KV cache FP16.
- Capacidades de chat/instrucciones implicitamente derivadas de la arquitectura base y del finetune (no se documentan detalles).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de vision: no disponible; el paquete indica explicitamente `--no-vision` (solo texto).
- Capacidades multilingues: no disponibles.

## Casos de uso

- **Asistencia en auditorias de seguridad y red team**: uso para generar hipotesis de ataque, analisis de superficies expuestas y redaccion de informes tecnicos, aprovechando el finetune especifico y los niveles de esfuerzo de razonamiento.
- **Analisis de ingenieria inversa sobre trazas extensas**: con hasta 131 072 tokens de contexto se pueden cargar logs, salidas de desensamblado o trazas de red de gran tamano para correlacionar eventos en una sola pasada.
- **Investigacion de incidentes (DFIR) con contexto largo**: carga de registros y artefactos sospechosos para resumir cronologias y proponer indicadores, con `--max-context 131072` y PLE en RAM.
- **Generacion y revision de codigo defensivo/ofensivo controlado**: asistentes en entornos de laboratorio que necesitan explicaciones tecnicas detalladas; el modo de razonamiento `high`/`max` permite profundizar en cadenas complejas.
- **Simulacion de adversarios y redaccion de reglas de deteccion**: el modelo puede proponer reglas estilo Sigma/YARA o patrones de deteccion como borrador para revision humana, con la ventana amplia permitiendo incluir corpus de reglas existentes.
- **Asistente de documentacion tecnica de seguridad**: redaccion y adaptacion de manuales, catalogos de vulnerabilidades y notas de version con tono y estructura controlados mediante prompts de sistema.
- **Evaluacion comparativa de pipelines de inferencia**: gracias a la integracion de MTP y verificacion SHA-256 de los componentes, el paquete es util como referencia reproducible para medir decodificacion especulativa en hardware de gama alta.

## Benchmarks y rendimiento

Datos medidos en NVIDIA RTX PRO 6000 Blackwell 96GB con Basalt v0.12.0 (`--max-running 4 --max-context 131072 --kv fp16 --ple-io ram`, temperatura 0,4, top-p 0,9, top-k 20), segun el autor:

| Metrica | llama.cpp (`sm_120`, sin MTP) | Basalt v0.12.0 (sin MTP) | Basalt v0.12.0 + MTP nativo (verify-window=8) | Aceleracion vs llama.cpp |
|---|---|---|---|---|
| Decodificacion single-stream (T1/T2/T5) | 94,3 - 115,3 t/s | 184,1 - 187,0 t/s | 287,6 - 322,7 t/s (acc=72%-76%, dl=2,7-3,3) | 3,0x - 3,4x |
| Agregado 4x concurrente | 129,7 t/s (35/stream) | 315,0 / pico 397 t/s | 402,2 t/s e2e / pico 469 t/s (105-128/stream) | 3,1x - 3,6x |
| Prefill en frio con contexto largo | 4 470 t/s (32K en 7,26 s) | 13 664 t/s (78,8K en 5,77 s) | 13 650 - 13 798 t/s (78,8K en 5,77 s) | 3,1x |
| TTFT con prefijo cacheado | 56 ms (32K) | 36 ms (78,8K) | 28 ms (78,8K) | 2,0x |
| Decodificacion con contexto largo | 100,1 - 115,3 t/s (32K) | 177,0 - 181,4 t/s (78,8K) | 239,4 - 279,9 t/s (78,8K, acc=66%-78%) | 2,4x - 2,8x |
| Huella de memoria | 75,7 GiB VRAM | 72,6 GiB VRAM / 91 GiB RAM | 74,2 GiB VRAM / 93 GiB RAM (cuda0=69,8G, ram=29,1G, PLE=50,7G) | - |
| Tiempo de carga en frio | 226,1 s | 203,9 s | 216,2 s | - |

Carga real sostenida (contexto 29K-38K, `max_tokens=16384`):

- Single stream 29,6K ctx (97% cacheado, 5 361 tokens de salida): 273,8 t/s promedio, pico 303,1 t/s, acc=74%, dl=2,7, TTFT 0,3 s.
- Single stream 38,3K ctx (99% cacheado, 590 tokens de salida): 229,9 t/s promedio, pico 307,4 t/s, acc=83%, dl=3,3, TTFT 0,2 s.
- Dos streams concurrentes (28,8K + 37,9K): 259 t/s combinados (147,9 + 110,8 t/s).
- Utilizacion GPU: 78,1 / 97,9 GiB VRAM, 100% compute, 371,7 W.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 74,2 GiB en la configuracion de referencia con KV cache FP16 y `--max-running 4 --max-context 131072`; el backbone GGUF ocupa 71,20 GiB y el PLE 50,66 GiB (cargable en RAM con `--ple-io ram`).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96GB (unica medicion publicada); otras GPUs con 80-96 GiB de VRAM son plausibles, pero no hay datos confirmados.
- No cabe en GPUs consumer (RTX 4090 de 24 GiB queda muy por debajo de los ~74 GiB de VRAM requeridos); al menos dos GPUs de 48 GiB serian necesarias para el modo VRAM-only, aunque no esta verificado.
- RAM del sistema: 93 GiB en la configuracion medida (176 GiB de RAM total en la maquina de pruebas).
- Opciones de despliegue: Basalt v0.12.0 o superior; se menciona llama.cpp como comparativa, pero con el backbone original sin MTP. No se documentan despliegues con vLLM, TGI ni Ollama.
- Latencia y throughput: TTFT 0,2-0,3 s en flujos cacheados con contexto 29K-38K; 287-322 t/s en decodificacion single-stream con MTP.
- Espacio en disco: 132 741 222 144 bytes (123,625 GiB) del archivo `.basalt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en esta prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CYBER-FROST-3.8-122726-UD-IQ4_XS-Q8PLE-MTP-Basalt (este) | 180B MoE, 6B activos | Hasta 131 072 tokens | 287,6-322,7 t/s single stream con MTP en RTX PRO 6000 96GB | qwen-community-license-1.0 | Hugging Face (Basalt single-file) |
| CYBER-FROST-3.8-122726-GGUF (Zapdev-Labs) | 180B MoE, 6B activos | Segun runtime GGUF | 94,3-115,3 t/s en `sm_120` sin MTP | qwen-community-license-1.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.8-Flash-Next (base) | 180B MoE, 6B activos | Segun model card base | Sin datos en esta informacion | Sin datos en esta informacion (probablemente licencia Qwen) | Hugging Face |

La comparativa cuantitativa con modelos de ciberseguridad similares no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada a Blackfrost-AI, Zapdev-Labs, Qwen ni Basalt; conviene revisar los model cards originales antes de usar.
- Ciberseguridad ofensiva: el finetune esta orientado a red team e ingenieria inversa; en produccion conviene aplicar filtros y politicas de uso responsable.
- Solo texto: el paquete se construyo con `--no-vision` y carece de capacidades multimodales.
- Idiomas: la informacion del repo indica “no disponibles”; no se documenta cobertura multilingue ni la calidad esperada en castellano.
- Licencia: qwen-community-license-1.0 (etiquetada como `other`); es necesario verificar las restricciones de uso comercial y condiciones de atribucion antes de cualquier despliegue productivo.
- Requisitos muy altos: 123,625 GiB en disco y ~74 GiB VRAM / 93 GiB RAM de la configuracion medida; no es viable en GPUs consumer.
- Riesgo de alucinacion: no se documentan evaluaciones publicas de fiabilidad; en dominio de seguridad conviene validacion humana de las salidas.
- Cambios de cuantizacion: 12 capas (0-5 y 42-47) se convirtieron de Q6_K/IQ4_NL a Q4_K/Q8_0; puede haber pequeñas perdidas de calidad respecto al original (el autor mide cos>=0,997 en las comprobaciones indicadas).
- Compatibilidad: solo Basalt v0.12.0 o superior; no se documenta soporte en otros runtimes (vLLM, TGI, Ollama).
- Reproducibilidad: se recomienda verificar la integridad con `sha256sum -c SHA256SUMS` y el SHA-256 del archivo `CF38-UD-IQ4_XS-Q8PLE-MTP.basalt` (`5268f3753b9aef018ace0c04ed97570558bbe849e5eeda00ed2d0a36bd7e1772`).

## Enlaces

- Repositorio principal (este paquete): https://huggingface.co/fish123444/CYBER-FROST-3.8-122726-UD-IQ4_XS-Q8PLE-MTP-Basalt
- Modelo base finetune: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-122726
- Fuente GGUF original: https://huggingface.co/Zapdev-Labs/CYBER-FROST-3.8-122726-GGUF
- Modelo base de arquitectura: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime y conversor Basalt: https://github.com/jesdga95/basalt
- Otros enlaces (papers, blog, demos): no disponibles en la informacion proporcionada.
