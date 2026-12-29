# envblex/yellow-lfm-3-1.7b

## Resumen
`envblex/yellow-lfm-3-1.7b` es un ajuste fino (fine-tuning) del checkpoint Instruct de `LiquidAI/LFM3-1.7B`, desarrollado por el usuario envblex y publicado en Hugging Face el 29 de diciembre de 2026. El objetivo declarado es optimizar el modelo base para razonamiento conciso, seguimiento de instrucciones en japones, precision en la sintaxis XML de tool calls y abstencion ante preguntas fuera de dominio (OOD), todo dentro de un presupuesto de despliegue de aproximadamente 2 GB de VRAM.

El ajuste se realizo sobre un tamano de referencia de 1,7 mil millones de parametros y se distribuye como adaptador LoRA PEFT (MLP-only, rango 16, 11,2 millones de parametros entrenables) junto con dos cuantizaciones GGUF listas para usar (`Q4_K_M` de 1,02 GiB y `Q4_0` de 0,98 GiB). Es relevante para desarrolladores que necesitan un asistente compacto con function calling fiable y razonamiento acotado en entornos de baja VRAM, por ejemplo GPUs de consumo o despliegues en CPU.

La evaluacion publicada por el autor sobre un holdout de 250 elementos muestra mejoras medibles frente al modelo base en exactitud, tasa de sintaxis correcta de tool calls y reduccion de tokens de razonamiento, con un p-valor de McNemar exacto de 0,00244.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B) con adaptador LoRA PEFT (MLP-only, rango r=16) |
| Parametros totales | No verificado; model card del adaptador indica 11,2M parametros entrenables en LoRA; tamano nominal del base 1.7B |
| Parametros activos | No disponible |
| Longitud de contexto | 65 536 tokens (segun ejemplo de despliegue con `-c 65536`) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q4_0; pesos PEFT en safetensors |
| Idiomas soportados | Japones declarado en tags; no se especifica lista exhaustiva |
| Licencia | no disponible |
| Formato de pesos | PEFT (safetensors) y GGUF |
| Libreria | peft |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tamano del repositorio | 2,2 GB |
| Metodo de entrenamiento | LoRA + GRPO (v5) |

## Arquitectura y entrenamiento
El modelo parte de `LiquidAI/LFM3-1.7B` en su variante Instruct. Sobre esa base se aplica un adaptador LoRA restringido a las capas MLP (`w1`, `w2` y `w3`) con rango `r=16`, que suma 11,2 millones de parametros entrenables. El autor reporta una secuencia de experimentos: `t1_2_lora` (ReST^EM + OPSD), `t1_3_lora` (GRPO v1) y finalmente `t1_9_lora` (GRPO v5), que es la version publicada. El ajuste busca reducir la longitud de la cadena de razonamiento (etiquetas think) e incrementar el cumplimiento de la sintaxis XML en llamadas a herramientas.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso adicional de RLHF o DPO fuera de GRPO. Tampoco se detallan innovaciones arquitectonicas propias del base que no sean las heredadas de LFM3.

## Capacidades
- Generacion de texto y razonamiento conciso (cadena de pensamiento reducida a 221,4 tokens de media en el holdout).
- Seguimiento de instrucciones en japones.
- `tool calling` con formato XML de alta precision (85,29% de tasa de sintaxis correcta en la evaluacion del autor).
- Abstencion ante preguntas fuera de dominio (25% tras el ajuste, frente al 45% del base).
- Conversacion atmosferica multilingue (tag `conversational`).
- Compatibilidad declarada con `endpoints_compatible`.
- Integracion con servidores tipo `llama-server` para despliegue GGUF.

## Casos de uso
- Asistentes agenticos con tool calling fiable: el ajuste privilegia la sintaxis XML de llamadas a herramientas (85% de acierto), lo que reduce errores de parseo en pipelines donde el modelo invoca busquedas, APIs o funciones locales.
- Despliegue en hardware modesto: las cuantizaciones Q4_K_M (1,02 GiB) y Q4_0 (0,98 GiB) estan pensadas para caber en ~2 GB de VRAM, lo que permite ejecutar el asistente en GPUs de consumo, portatiles o incluso CPU con llama.cpp.
- Atencion al cliente en japones con contexto largo: la ventana de 65 536 tokens y el ajuste en japones lo hacen apto para conversaciones multi-turno largas y consultas de documentacion.
- Agentes multi-paso con presupuesto de razonamiento reducido: la reduccion del 63,7% en tokens de razonamiento acelera el ciclo de agente y abarata el coste por turno.
- Filtrado de solicitudes fuera de dominio: la tasa de abstencion (25%) permite usarlo como primer eslabon en una cadena que derive al modelo mayor cuando la consulta queda fuera de su alcance.
- Prototipado rapido de aplicaciones con LiquidAI/LFM3: al distribuirse como adaptador PEFT, puede cargarse sobre el base y combinarse con otras adaptaciones o cuantizaciones sin reentrenar.
- Evaluacion e investigacion sobre RLHF ligero: el autor publica `metrics.json` con el resumen de 250 items, utiles como referencia para replicar comparativas con GRPO sobre modelos pequenos.

## Benchmarks y rendimiento
Evaluacion sobre holdout de 250 items con decodificacion greedy (datos del autor):

| Modelo | Tokens / Acierto | Exactitud (250) | Alucinacion (abstention_ood) | Tasa sintaxis tool | Tasa Qwenese | Tokens de thinking (media) |
|---|---:|---:|---:|---:|---:|---:|
| Base LiquidAI/LFM3-1.7B | 1304,73 | 68,0% (170) | 45,0% | 0,0% | 5,2% | 609,5 |
| t1_2_lora (ReST^EM + OPSD) | 710,64 (-45,5%) | 76,4% (191) | 30,0% | 56,25% | 2,4% | 344,3 |
| t1_3_lora (GRPO v1) | 585,60 (-55,1%) | 78,8% (197) | 20,0% | 62,50% | 2,4% | 271,7 |
| t1_9_lora (GRPO v5) | 502,40 (-61,5%) | 78,8% (197) | 25,0% | 85,29% | 0,8% | 221,4 (-63,7%) |

Prueba estadistica: McNemar exacto frente al base `p = 0,00244`; IC bootstrap pareado al 95% `[+4,4, +17,2]` puntos porcentuales. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 2 GB segun el autor para el Q4_K_M de 1,02 GiB (margen para contexto y overhead del servidor).
- GPU recomendadas: no hay recomendaciones explicitas; por tamano caben GTX 1650/1660, RTX 3050/3060, RTX 4060, RTX 4090 (holgada), y GPUs de centro de datos tipo A100/H100 para despliegues multiusuario con contexto lleno.
- Caben en GPU de consumo: si, con cuantizaciones Q4_0 o Q4_K_M.
- Despliegue: `llama-server` con flag `-ngl 99`, `-c 65536`, `-ctk q8_0 -ctv q8_0`; tambien compatible con llama.cpp, Ollama y frameworks PEFT/Hugging Face para cargar el adaptador sobre el base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| envblex/yellow-lfm-3-1.7b (este) | 1,7B base + LoRA 11,2M | 65 536 | 78,8% exactitud holdout; 85,3% sintaxis tool | no disponible | Hugging Face (GGUF + PEFT) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible en esta ficha | 68,0% exactitud holdout; 0% sintaxis tool | no disponible | Hugging Face |
| Alternativas de ~1-2B con function calling (p. ej. Qwen2.5-1.5B Instruct, Llama-3.2-1B Instruct) | ~1-2B | 32k a 128k segun modelo | no comparado en la evaluacion del autor | no disponible | amplia en Hugging Face |

No se dispone de una comparativa sistematica del autor frente a otros modelos de la misma clase; la tabla anterior recoge solo los datos disponibles en esta ficha.

## Limitaciones y advertencias
- El alcance del recuento de parametros esta sin verificar; no debe inferirse el tamano exacto de los pesos ni la VRAM a partir del dato del repo.
- Licencia no disponible: no es posible confirmar los terminos de uso comercial antes de desplegarlo en produccion.
- La evaluacion es de solo 250 items y decodificacion greedy; puede no reflejar el comportamiento en muestreo o dominios distintos.
- Riesgo de alucinacion: la tasa de abstencion OOD baja al 25% (frente al 45% del base), lo que significa que el modelo se abstiene menos y puede responder de forma incorrecta en dominios no cubiertos.
- Persiste una tasa residual de "Qwenese" (0,8%) en la que el modelo mezcla tokens de otro modelo; conviene filtrarla en produccion.
- Cobertura de idiomas no detallada; solo japones esta explicitamente declarado.
- El adaptador es MLP-only LoRA; su fusion con cuantizaciones GGUF puede introducir pequenas diferencias respecto a la evaluacion PEFT.
- No hay informacion sobre sesgos conocidos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/envblex/yellow-lfm-3-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- No se encontraron otros enlaces (papers, blogs, demos) en la informacion proporcionada.
