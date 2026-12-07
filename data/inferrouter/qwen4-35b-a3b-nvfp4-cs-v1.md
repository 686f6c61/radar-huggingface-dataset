# inferRouter/Qwen4-35B-A3B-NVFP4-CS-v1

## Resumen

Qwen4-35B-A3B-NVFP4-CS-v1 es un checkpoint afinado para checo del modelo Qwen4-35B-A3B, publicado por el usuario inferRouter. Se trata de una mezcla offline que parte del checkpoint cuantizado en precisión mixta ProCreations/Qwen4-35B-A3B-NVFP4 (revisión `2cc86ab`) y le aplica un merge `0.4×` del adaptador EuroGEC-QSA sobre 40 proyecciones de atención QSA en BF16 (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Los expertos enrutados en NVFP4, los diez tensores `index_qk_proj` y el `lm_head` permanecen intactos, y la tabla PLE de n-gramas se empaqueta con offload a CPU conservando los tensores BF16 del donante.

El objetivo declarado del autor es corregir un comportamiento patológico del modelo base en checo: ante preguntas de alcance estrecho, el modelo recuperaba el dato solicitado pero añadía tiempos, cifras o contexto no pedidos. La serie de ablaciones R0–R22 comparó SFT dirigido, filtros de script, Heretic ARA, DPO contrastivo QSA y adaptadores públicos como EuroGEC-QSA, Rhein P1 y LPFchan v3.1. La configuración final combina el merge EuroGEC-QSA, una instrucción de sistema de control de alcance para rutas en checo y una detección pasiva de scripts inesperados en CPU.

La relevancia del checkpoint es fundamentalmente práctica: está optimizado y validado para inferencia de alta concurrencia (C32) en una única GPU consumer de 32 GB, la RTX 5090, con decodificación en NVFP4 y KV cache en NVFP4. El autor documenta throughput de hasta 954,7 tok/s en C32 y un p95 de ITL en torno a 16 ms, cifras poco habituales para un MoE de casi 40.000 millones de parámetros totales servido en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (variante `qwen4_moe`), con atención QSA e indexación `index_qk_proj` |
| Parametros totales | 39.858.509.680 (39,86 B) |
| Parametros activos | 3 B (según nomenclatura A3B; no se detalla el reparto por experto) |
| Longitud de contexto | Hasta 65.536 tokens en la configuración de servicio vLLM recomendada; capacidad de KV cache medida de 689.766 tokens con prefix cache desactivada |
| Tipos de cuantizacion | NVFP4 en expertos enrutados y KV cache; BF16 en proyecciones QSA fusionadas, `index_qk_proj` y `lm_head`; cuantización mixta gestionada por `modelopt_mixed` |
| Idiomas soportados | Checo (cs) e inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, cuantización mixta NVFP4/BF16, librería vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con arquitectura `qwen4_moe`, derivado de Qwen4-35B-A3B. La rama de atención emplea proyecciones QSA, que en este checkpoint se han reemplazado parcialmente por una fusión de pesos: 40 tensores BF16 (`q_proj`, `k_proj`, `v_proj`, `o_proj`) incorporan un merge offline al `0.4×` del adaptador EuroGEC-QSA. El resto de la pila cuantizada en NVFP4 (expertos enrutados, `index_qk_proj`, `lm_head`) no se modifica, lo que permite cargar el checkpoint como modelo autónomo sin LoRA en tiempo de ejecución. La tabla PLE de n-gramas se empaqueta con offload a CPU y conserva los tensores BF16 del donante original.

No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO en Qwen4-35B-A3B. El autor sí documenta el proceso de ajuste: una comparativa de 23 rondas (R0–R22) que evaluó SFT dirigido, filtros de script, Heretic ARA, DPO contrastivo QSA y adaptadores públicos, seleccionando finalmente el merge EuroGEC-QSA al `0.4×` combinado con una instrucción de sistema de control de alcance. La innovación técnica destacable es la combinación de cuantización mixta NVFP4 con detección pasiva de scripts en CPU (aproximadamente 0,235 ms en p95), que evita el coste de un logits processor activo en vLLM, el cual reducía el throughput C32 en torno a un 14 % y la capacidad de KV en un 10,5 %.

## Capacidades

- Generación de texto conversacional en checo e inglés, con especial énfasis en respuestas de alcance controlado (stop-after-fact).
- Razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (`none`, `minimal`, `medium`, `max`), mapeados a `off`, `low`, `high` y `xhigh` en el parser de razonamiento `qwen4`.
- Recuperación en contexto largo: la prueba de long-context retrieval alcanza 18/18 en el checkpoint fusionado, frente a 16/18 del ProCreations limpio.
- Tareas de despacho y enrutamiento en checo (Czech dispatch): 24–25/36 tras el merge, frente a 11/36 del modelo limpio.
- Generalización fuera de distribución (OOD) y razonamiento tipo BBH, con resultados estables respecto al base.
- Soporte de decodificación especulativa y atención con indexación (`indexer_kv_dtype` en fp8) a través de la build `qwen4` de vLLM.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Chat de atención al cliente en checo con respuestas acotadas: la instrucción de sistema R22 y el merge EuroGEC-QSA elevan los diálogos ciegos fieles y naturales de 3–6/30 a 18/30, lo que lo hace adecuado para asistentes que deben responder solo lo preguntado sin añadir datos no solicitados.
- Despacho y enrutamiento de consultas (Czech dispatch): con 24–25/36 tareas resueltas frente a 11/36 del base, encaja en sistemas de triaje que clasifican y derivan peticiones a departamentos concretos.
- Servicio de inferencia de alta concurrencia en una sola RTX 5090: con 954,7 tok/s en C32 a 500 W y p95 de ITL de 15,86–16,23 ms, es viable para backends conversacionales con decenas de sesiones simultáneas en hardware consumer.
- Recuperación en contexto largo sobre documentación: los 689.766 tokens de capacidad KV (510.938 con prefix cache activa) y el 18/18 en long-context retrieval permiten responder preguntas sobre corpus extensos en checo.
- Extracción de datos puntuales (stop-after-fact): con 22/24 pares completos y 0/24 hechos extra en la prueba R22, sirve para pipelines que extraen un único campo (importe, hora, estado) sin contaminación de contexto.
- Validación pasiva de scripts en producción: el detector en CPU (0,235 ms p95) permite filtrar respuestas con scripts inesperados sin penalizar el throughput, útil en pasarelas de moderación lingüística.
- Evaluación académica en checo: los conjuntos CERMAT (179–183/192) y BBH (185–187/192) lo hacen utilizable como baseline en pruebas de razonamiento y comprensión lectora en lengua checa.

## Benchmarks y rendimiento

| Benchmark / metrica | ProCreations limpio | CS-v1 sin prompt de alcance | CS-v1 con prompt R22 |
|---|---:|---:|---:|
| Diálogos ciegos en checo, fieles y naturales (/30) | 3–6 | 6 (pre-check R22 emparejado) | 18 |
| Contrastes stop-after-fact, pares completos (/24) | 0–2 | 2 (R22 emparejado) | 22, con 0/24 hechos extra |
| Tareas de despacho en checo (/36) | 11 | 24–25 (25 en R22 emparejado) | 25 |
| Recuperación en contexto largo (/18) | 16 | 18 | — |
| Generalización OOD, dos semillas (/400) | 318 | 325–327 | — |
| CERMAT (/192) | 183 | 179–183 | — |
| BBH (/192) | 184 | 185–187 | — |
| KV cache, prefix cache desactivada | 689.766 tokens | 689.766 tokens | — |
| Throughput de salida C32, R22 a 500 W / 450 W | — | 954,7 / 935,1 tok/s | — |
| p95 ITL C32, R22 a 500 W / 450 W | — | 15,86–16,23 / 15,77–16,17 ms | — |

Las pruebas sintéticas C32 usaron 32 secuencias concurrentes, 8.192 tokens de entrada y 512 de salida, con vLLM `0.1.dev26393+gf247de72b`. Las comparaciones cualitativas emplearon `reasoning_effort="high"`, `temperature=1.0`, `top_p=0.95`, `top_k=20` y `presence_penalty=0.5`. El promedio de 947,5 tok/s a 500 W proviene de una ejecución anterior de EuroGEC. En el preflight del checkpoint empaquetado, activar prefix cache redujo la capacidad medida a 510.938 tokens KV y reutilizó 14.784 de 16.279 tokens en la sonda de prefijo repetido.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 67,4 GB en disco, pero el autor lo sirve en una única RTX 5090 de 32 GB gracias a la cuantización NVFP4 de expertos y KV cache, con `--gpu-memory-utilization 0.94` y offload de la tabla PLE a CPU.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) como plataforma objetivo validada; para mayor margen, A100 80 GB o H100 80 GB permitirían servir sin offload de PLE y con mayor capacidad KV.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB con la configuración documentada; no se han validado otras consumer (RTX 4090 de 24 GB no alcanzaría sin reducir contexto o secuencias).
- Opciones de despliegue: vLLM con la build `qwen4` (imagen base `vllm/vllm-openai@sha256:5db74326...`), `VLLM_USE_RUST_FRONTEND=1`, `--quantization modelopt_mixed`, `--kv-cache-dtype nvfp4`, `--attention-config '{"indexer_kv_dtype":"fp8"}'` y `--reasoning-parser qwen4`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 954,7 tok/s en C32 a 500 W y 935,1 tok/s a 450 W, con p95 de ITL de 15,86–16,23 ms y 15,77–16,17 ms respectivamente. Cambiar a `4096 + FULL_DECODE_ONLY` eleva la capacidad KV a 750.387 tokens pero dispara el p95 de ITL a 161,33 ms, por lo que el autor recomienda mantener `8192 + FULL_AND_PIECEWISE` para chat interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-CS-v1 (este) | 39,86 B totales / 3 B activos | 65.536 tokens en servicio; 689.766 tokens KV | MoE NVFP4 afinado para checo y alta concurrencia en RTX 5090 | no disponible | Hugging Face, 0 descargas |
| ProCreations/Qwen4-35B-A3B-NVFP4 | 39,86 B totales / 3 B activos | no disponible | Checkpoint base cuantizado en NVFP4, sin ajuste checo | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 39,86 B totales / 3 B activos | no disponible | Modelo original en BF16, sin cuantizar | no disponible | Hugging Face |
| Qwen3.8-27B (archivado) | 27 B (aproximado) | no disponible | Modelo denso previo, referencia en diálogos checos (12/30) | no disponible | Archivado |

La comparativa se limita a los modelos citados en la documentación del autor; no se dispone de datos de benchmarks de alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar afinado sobre checo e inglés, el comportamiento en otros idiomas no está validado.
- Riesgo de alucinación: el modelo base mostraba tendencia a añadir hechos no solicitados; el merge y el prompt R22 lo mitigan (0/24 hechos extra en la prueba emparejada), pero el autor reporta que una ejecución posterior en `xhigh` volvió a producir un bucle.
- Bucles periódicos: se observaron bucles con `presence_penalty=0.0`; se recomienda un suelo de `0.5`.
- Dependencia del prompt: los resultados de 18/30 y 22/24 requieren la instrucción de sistema R22 exacta en checo; sin ella, el rendimiento cae a 6/30 y 2/24.
- Limitaciones de contexto: activar prefix cache reduce la capacidad KV de 689.766 a 510.938 tokens; configuraciones de chunked prefill más agresivas degradan la latencia interactiva.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto experimental sin validación comunitaria.
- Dependencia de build: requiere la build `qwen4` de vLLM y `--trust-remote-code`; no es portable a otros runtimes sin conversión.
- El detector pasivo de scripts no es un filtro activo: no bloquea la generación, solo la señaliza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inferRouter/Qwen4-35B-A3B-NVFP4-CS-v1
- Modelo base cuantizado: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Donante BF16 fijado (revisión `849378c8db0d4537b7c6731738147378729d8920`): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Artículo de benchmarks y ablaciones R0–R22: https://inferrouter.com/blog/benchmarky-qwen4-35b-a3b-rtx-5090
