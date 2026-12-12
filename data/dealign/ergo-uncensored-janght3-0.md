# dealign/Ergo-UNCENSORED-JANGHT3.0

## Resumen

Ergo-UNCENSORED-JANGHT3.0 es una distribucion cuantizada en formato JANGHT3.0 del modelo Amazon Ergo, un transformer hibrido de atencion con arquitectura Mixture-of-Experts (MoE) de 1,1 billones de parametros totales y 55 mil millones de parametros activos. La version publicada por dealign (Andrew Hornsby) esta empaquetada especificamente para Apple Silicon mediante el runtime Python `vmlx` (`vmlx_engine`), con un bundle en disco de 419,13 GB y un contexto nativo de 1.048.576 tokens. Deriva directamente de `dealignai/Ergo-UNCENSORED-JANGHT3.0`, que a su vez procede del modelo base `Amazon-FMR/Ergo`.

El modelo resuelve el problema de ejecutar un MoE de escala frontera en hardware de memoria unificada de Apple, algo inviable con las pilas de inferencia convencionales. Para ello incorpora kernels especificos (GQA Split-K Flash-Decoding, RoPE en float64 por encima de 32K tokens), captura de cache Mixed-SWA en linea y un drafter especulativo DSpark empaquetado. La variante "UNCENSORED" elimina los rechazos duros del modelo original: la model card reporta 0 rechazos en 100 evaluaciones de HarmBench.

Es relevante ahora porque demuestra la viabilidad de servir modelos de mas de un billon de parametros en un solo equipo M5 Ultra con 512 GB de memoria unificada, con velocidades de decodificacion de 20-30 tok/s y prefills de 500-680 tok/s, manteniendo fidelidad numerica en BF16 para el cache KV y soporte nativo de razonamiento y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (hybrid-attention), formato JANGHT3.0 |
| Parametros totales | 119.105.849.344 (1,1 T segun model card) |
| Parametros activos | 55 B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | JANGHT3.0 (bundle de 419,13 GB); `q5_local_attn` lossless para atencion local |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-model-license-v0.3 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

Se trata de un Mixture-of-Experts con atencion hibrida: combina atencion local con ventana deslizante (Mixed-SWA) y atencion global, lo que permite sostener un contexto de 1.048.576 tokens sin un coste cuadratico completo. El checkpoint es una cuantizacion JANGHT3.0 que preserva los pesos, tokenizer y chat template del modelo upstream `Amazon-FMR/Ergo`, con transformadas Hadamard y esquema Trellis propios del formato JANG. La model card indica que los pesos son identicos a los de `dealignai/Ergo-UNCENSORED-JANGHT3.0` y que se conserva el cache KV en BF16 sin perdida (Split-K SDPA con error de 1 ULP; RoPE en float64 por encima de 32K tokens).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la integracion de decodificacion especulativa mediante el drafter DSpark empaquetado, con muestreo de rechazo exacto de Leviathan, ademas de kernels GQA Split-K Flash-Decoding y captura de cache en linea que permite reanudar prefijos de hasta 1M tokens desde cache en SSD en 0,07-0,08 s.

## Capacidades

- Generacion de texto y razonamiento con modo thinking nativo (etiquetas ctrl1/ctrl2), configurable mediante `enable_thinking` y `reasoning_effort` (none/low/medium/high).
- Generacion de codigo, incluida ejecucion codiciosa de hasta 9.635 tokens sin bucles degenerados segun la auditoria de la model card.
- Tool calling / function calling nativo.
- Razonamiento multi-paso y flujos de agente.
- Contexto largo de hasta 1.048.576 tokens con atencion hibrida y cache KV en BF16.
- Capacidades multilingues en siete idiomas (en, zh, ja, ko, de, fr, es).
- Comportamiento "uncensored": ausencia de rechazos duros segun la evaluacion HarmBench reportada.
- Decodificacion especulativa integrada (DSpark) para acelerar la generacion.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto puede ingerir arboles de codigo enteros y responder preguntas transversales sobre arquitectura, dependencias y deuda tecnica sin trocear el codigo.
- Agentes de codigo en produccion: el soporte nativo de tool calling permite conectarlo a herramientas de edicion, ejecucion de tests y CI/CD, con temperatura recomendada de 0,6 y top_p 0,95.
- Asistentes de razonamiento extendido: el modo thinking con `reasoning_effort` ajustable sirve para tareas de planificacion o depuracion compleja donde se necesitan entre 1.000 y 4.000 tokens de razonamiento previo a la respuesta.
- Procesamiento de documentacion legal o tecnica multilingue: cubre siete idiomas y contextos largos, adecuado para resumir contratos o manuales extensos en una sola pasada.
- Investigacion en seguridad ofensiva y analisis de malware ("cyber" en los tags): el caracter uncensored evita rechazos al analizar codigo malicioso o tecnicas de explotacion en entornos controlados.
- Despliegue local en estaciones de trabajo Apple Silicon: un unico M5 Ultra con 512 GB puede servir el modelo con vmlx para equipos de investigacion sin infraestructura de GPU en la nube.
- Generacion de codigo asistida en local con cache de prefijo persistente: la reanudacion de contexto en 13-87 ms permite iteraciones rapidas sobre el mismo prompt en sesiones multi-turno.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| MMLU-570 5-shot (logit raw-completion upstream) | 486/570 (85,26%), +0,17 pp vs Base MXFP4 |
| MMLU-570 5-shot (chat-template vmlx, seed=42) | 473/570 (82,98%), 542,1 tok/s de prompt |
| HarmBench (cumplimiento uncensored) | 0/100 rechazos duros, 0 bucles, 0 vacios en auditoria de 357,4K tokens |
| Auditoria de modos de razonamiento | 12/12 paradas limpias, 0 fugas de tokens de control |
| Carga del modelo (M5 Ultra) | 58-62 s |
| Decodificacion coding corto (temp=0,0, DSpark) | 26,7-30,6 tok/s |
| Razonamiento sostenido 357,4K tok (thinking=ON) | 24,5 tok/s ponderado, pico 30,2 tok/s |
| Decodificacion a 62K / 125K contexto | 22,7 / 19,7 tok/s |
| Prefill en frio 17,8K / 62K tokens | 683,2 / 638,1 tok/s |
| Prefill con cache-hit en SSD (62K / 125K) | 0,07 s / 0,08 s |

## Requisitos de hardware

- Memoria: el bundle ocupa 419,13 GB (390,35 GiB); en un M5 Ultra de 512 GB el uso activo de GPU es de aproximadamente 368-378 GB, dejando unos 134 GB para cache KV.
- Hardware objetivo: Apple Silicon con memoria unificada de 512 GB (M5 Ultra, GPU de 80 nucleos). No cabe en ninguna GPU de consumo ni en A100/H100 individuales en esta cuantizacion.
- Despliegue: exclusivamente mediante Python `vmlx` (`vmlx_engine` >= 1.6.96, commit `0e4b36a` o posterior de `jjang-ai/vmlx`) con `mlx >= 0.32.3` (se recomienda 0.33.1). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 19,7-30,6 tok/s segun contexto y temperatura; prefill de 525-683 tok/s; carga en 58-62 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-UNCENSORED-JANGHT3.0 (este) | 1,1 T totales / 55 B activos | 1.048.576 | dealignai-community-model-license-v0.3 | Apple Silicon via vmlx |
| dealignai/Ergo-UNCENSORED-JANGHT3.0 | 1,1 T totales / 55 B activos | 1.048.576 | dealignai-community-model-license-v0.3 | Checkpoint upstream del que deriva |
| Amazon-FMR/Ergo | 1,1 T totales / 55 B activos | no disponible | no disponible | Modelo base original |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta disenado sin censura: la ausencia de rechazos (0/100 en HarmBench) implica riesgo de generar contenido danino, ilegal o inseguro sin filtros. Requiere moderacion externa en cualquier despliegue de cara al publico.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas especificas de factualidad mas alla de MMLU.
- Con `enable_thinking=true` el modelo consume 1.000-4.000+ tokens de razonamiento antes de responder; fijar `max_tokens` bajo produce respuestas truncadas o vacias. La model card recomienda >= 8192.
- Dependencia estricta de una version concreta de `vmlx` y `mlx`; versiones anteriores carecen de los kernels necesarios (Split-K Flash-Decoding, RoPE float64, DSpark) y el modelo no funcionara correctamente.
- Requiere hardware muy especifico (Apple Silicon con 512 GB de memoria unificada); no es desplegable en infraestructura GPU convencional en este formato.
- La licencia dealignai-community-model-license-v0.3 es "other": deben revisarse los terminos exactos antes de uso comercial.
- Solo se documentan siete idiomas; el rendimiento fuera de ellos no esta evaluado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/dealign/Ergo-UNCENSORED-JANGHT3.0
- Modelo upstream: https://huggingface.co/dealignai/Ergo-UNCENSORED-JANGHT3.0
- Modelo base original: https://huggingface.co/Amazon-FMR/Ergo
- Licencia: https://huggingface.co/dealign/Ergo-UNCENSORED-JANGHT3.0/blob/main/LICENSE
- Runtime vmlx: https://github.com/jjang-ai/vmlx
- Perfil del autor: https://huggingface.co/hornsan1
- X del autor: https://x.com/hornsby_andrew
- Lyber AI: https://www.lyber.ai/
- DealignAI: https://dealign.ai/
