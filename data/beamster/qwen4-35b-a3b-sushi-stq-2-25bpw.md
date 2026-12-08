# beamster/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-2.25bpw es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen. El autor de esta version cuantizada es beamster, que la publica bajo licencia Apache 2.0 para su uso con Sushi, un runtime de inferencia optimizado para Apple Silicon. El objetivo es claro: hacer viable un modelo MoE de gran tamano en equipos con memoria unificada limitada, como los Mac con chip M-series.

La innovacion principal reside en la tecnica STQ (Sushi Trellis Quantization) con tasas mixtas: los expertos enrutados se cuantizan a 2.25 bits por peso (bpw) mediante grupos de sensibilidad (30% a K2.0, 40% a K2.25, 30% a K2.5), mientras que el tronco denso y el lm_head se mantienen a 6.0 bpw con cuantizacion trellis. El resultado son 11.85 GiB de pesos residentes en GPU, lo que permite ejecutar el modelo en Macs de 24 GB con hasta 425k tokens de contexto, y contextos de 1M de tokens en equipos de 128 GB.

El modelo conserva la torre de vision en BF16, incluye una capa MTP (multi-token prediction) para decodificacion especulativa y soporta un modo opcional de razonamiento en bucle (Looped Reasoning) mediante LoRAs de bajo rango. Con 27.400 millones de parametros reales en safetensors y un repo de 54 GB, se posiciona como una opcion practica para desarrolladores que quieran ejecutar un MoE de alta capacidad en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion GDN, capa MTP y torre de vision |
| Parametros totales | 27.414.736.275 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo base, no verificado en la informacion) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con kv-quant=8, MTP y vision activos; 425k en Macs de 24 GB |
| Tipos de cuantizacion | STQ PAIR1 2.25 bpw (expertos), STQ SPEC1 K6.0 (tronco y lm_head), STQ PAIR1 K4.0 (MTP), 8-bit affine (embeddings, gates, proyecciones), BF16/F32 (vision, routers, norms) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (54 shards, 54.0 GB de repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos por capa, segun se deduce de la descripcion de la cuantizacion. Incorpora atencion GDN (probablemente una variante de atencion lineal o gated), una capa MTP (multi-token prediction) con QSA+MoE para decodificacion especulativa, y una torre de vision que se preserva sin cuantizar. El modelo base fue entrenado por Alibaba Qwen; los detalles sobre numero de tokens, composicion del dataset y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

La cuantizacion STQ aplicada por beamster es la innovacion tecnica destacable. Los expertos enrutados usan una asignacion de tasas por sensibilidad con alineacion KL de extremo a extremo, lo que permite reducir a 2.25 bpw sin colapsar la calidad: el KLD medio frente a la referencia BF16 es de 0.175900 en el fixture 8cat (88.06% de acuerdo top-1) y 0.132691 en code8-prose8 (89.55% de acuerdo top-1). El tronco denso y el lm_head se mantienen a 6.0 bpw con trellis, y los embeddings y gates a 8-bit affine. La tabla N-gram PLE (11 shards, 38.15 GiB) se almacena solo en SSD y se mapea en memoria, sin ocupar RAM de GPU. Ademas, se incluye opcionalmente el LoRA Looped-Qwen4-35B-A3B (22.8 MiB) para razonamiento en bucle, desactivado por defecto.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 1M de tokens en configuracion completa).
- Procesamiento de vision: la torre de vision se conserva en BF16, por lo que el modelo puede manejar entradas multimodales (imagenes) sin cuantizar esa parte.
- Decodificacion especulativa mediante la capa MTP, que acelera la generacion (hasta 237.8 tok/s en M5 Max 128 GB).
- Razonamiento en bucle opcional (Looped Reasoning) con profundidad configurable y soporte de LoopCD-Hidden, activable con `--loop` y `--loop-depth`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el contexto largo y el modo de razonamiento en bucle lo hacen plausible.
- Modo thinking: la model card no menciona etiquetas think; no disponible.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede generar y revisar codigo en un entorno Apple Silicon sin depender de la nube, con 200-237 tok/s de decodificacion y contexto de hasta 425k tokens en un Mac de 24 GB, suficiente para analizar repositorios medianos.
- Analisis de documentos largos: con 1M de tokens de contexto en equipos de 128 GB, se puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada, manteniendo coherencia entre secciones.
- Procesamiento multimodal en local: al conservar la torre de vision en BF16, se pueden hacer tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de diagramas sin enviar datos a servicios externos.
- Razonamiento iterativo con Looped Reasoning: para tareas de matematicas o logica que se benefician de multiples pasadas, se puede activar `--loop --loop-depth 3` y ajustar LoopCD-Hidden para mejorar la profundidad del razonamiento sin reentrenar.
- Prototipado de agentes autonomos: el contexto largo y la decodificacion rapida permiten mantener historiales de conversacion extensos y cadenas de pasos multi-paso en un solo equipo, util para experimentar con agentes que consultan herramientas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con licencia Apache 2.0, es adecuado para sectores regulados (salud, legal, finanzas) donde los datos no pueden salir del dispositivo.
- Investigacion en cuantizacion: el repo sirve como referencia para estudiar tecnicas STQ de tasa mixta y su impacto en KLD y acuerdo top-1 frente a BF16, con datos reproducibles de `sushi kld compare`.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K), pero si datos de calidad de cuantizacion y throughput:

| Metrica | Resultado |
|---|---|
| KLD medio (8cat, 16x512) | 0.175900 |
| Acuerdo top-1 (8cat) | 88.06% |
| KLD medio (code8-prose8, 16x512) | 0.132691 (0.133878 completo) |
| Acuerdo top-1 (code8-prose8) | 89.55% |
| Prefill 4k (M5 Max 128 GB) | 4.611 tok/s, TTFT 0.93 s |
| Prefill 8k | 4.250 tok/s, TTFT 1.04 s |
| Prefill 16k | 4.205 tok/s, TTFT 2.02 s |
| Decode 4k (MTP) | 200.8 tok/s |
| Decode 8k (MTP) | 237.8 tok/s |
| Decode 16k (MTP) | 204.8 tok/s |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11.85 GiB de pesos residentes en GPU; factura total del modelo de 14.75 GiB con prefill de 4096 filas, 13.08 GiB con prefill de 512 filas y vision activa, y 12.75 GiB con presupuesto de 20 GiB y vision desactivada (permite 425k de contexto en Macs de 24 GB).
- Contexto completo de 1M de tokens: 30.68 GiB totales de GPU con kv-quant=8, MTP y vision activos.
- GPU recomendadas: Apple Silicon M-series con memoria unificada; el benchmark se realizo en un M5 Max de 128 GB. No se proporcionan datos para GPUs NVIDIA (A100, H100, RTX 4090).
- Cabe en consumer GPU: si, en Macs de 24 GB o mas con vision desactivada; en Macs de 128 GB con contexto de 1M.
- Opciones de despliegue: runtime Sushi (github.com/beamivalice/sushi), con comandos `sushi serve`, `sushi bench`, `sushi memory-bill` y `sushi kld compare`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 50.26 GiB en disco (12.11 GiB de pesos + 38.15 GiB de shards N-gram PLE solo en SSD).
- Latencia y throughput: TTFT de 0.93-2.02 s y decodificacion de 200-237 tok/s en M5 Max 128 GB con MTP y kv-quant=8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 27.4B (3B activos) | Hasta 1M | STQ 2.25 bpw mixta | Apache 2.0 | Apple Silicon |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (3B activos) | no disponible | BF16 | Apache 2.0 | GPUs de datacenter |
| sliderforthewin/Looped-Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 + LoRA | no disponible | GPUs de datacenter |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de capacidad para comparar con alternativas de otros fabricantes. La ventaja principal de esta version es la reduccion de huella (11.85 GiB frente a los ~70 GiB en BF16) manteniendo un 88-89% de acuerdo top-1 con la referencia.

## Limitaciones y advertencias

- La cuantizacion a 2.25 bpw introduce degradacion medible: KLD de 0.176 y acuerdo top-1 del 88% en 8cat, lo que puede afectar a tareas de alta precision.
- El modelo esta disenado exclusivamente para el runtime Sushi en Apple Silicon; no es directamente utilizable con vLLM, llama.cpp, Ollama o TGI.
- La tabla N-gram PLE ocupa 38.15 GiB en SSD y requiere almacenamiento rapido; en discos lentos el rendimiento puede degradarse.
- El contexto de 1M de tokens requiere 30.68 GiB de GPU, lo que limita su uso a equipos de 128 GB o mas.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento multilingue equilibrado.
- El modo Looped Reasoning esta desactivado por defecto y su calidad no esta validada en la informacion disponible.
- No se han publicado evaluaciones de sesgos, alucinacion o seguridad para esta cuantizacion concreta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener terminos adicionales no reflejados en esta ficha.
- El numero de parametros reales (27.4B) difiere del nombre comercial (35B), lo que puede generar confusion en estimaciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Sushi: https://github.com/beamivalice/sushi
- LoRA Looped Reasoning: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
