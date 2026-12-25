# halt95/Hy4.1-flash-W4A16-Merlin

## Resumen
Hy4.1-flash-W4A16-Merlin es un checkpoint cuantizado en INT4 por el usuario halt95 del modelo Hy4.1 Flash de Tencent, un modelo de mezcla de expertos (MoE) con 220B parametros y capacidades opcionales de imagen (pipeline image-text-to-text). La cuantizacion W4A16 reduce el peso total a 142 GiB, de forma que un contexto de 262.144 tokens cabe en cuatro GPU de 24 GB (RTX 3090), servido mediante el motor Merlin 3.0.3.3 en desarrollo por el mismo autor.

El objetivo es hacer desplegable un MoE de gran tamano en hardware consumer Ampere (sm86) manteniendo la calidad cerca del modelo BF16 original, con cuantizacion GPTQ/compressed-tensors en los expertos enrutados, FP8 en parte de las proyecciones de atencion y en las tablas Engram, y KV cache FP8 (`fp8_ds_mla`). Ademas incorpora un drafter DFly2.1 de 5 capas para decodificacion especulativa.

Es relevante porque ofrece una receta concreta de ejecucion local de unMoE de 220B con contexto largo en GPUs asequibles, aunque el proyecto esta en estado de pruebas y depende de un motor propio en lugar de vLLM estandar pese a la etiqueta de libreria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con expertos enrutados (latent-MoE), tablas Engram, atencion MLA, drafter DFly2.1 |
| Parametros totales | 220B (modelo base Hy4.1-flash) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16 (INT4 g128 simetrica GPTQ en expertos), FP8 block-128 y FP8 por fila, BF16 (residuales), FP8 KV cache |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License 1.0) |
| Formato de pesos | safetensors (compressed-tensors), KV cache `fp8_ds_mla` |

## Arquitectura y entrenamiento
El modelo base es un MoE de Tencent con 512 expertos enrutados por capa en las capas 1 a 41, atencion de tipo MLA (multi-head latent attention) y tablas Engram (4 tablas, 660M filas de 96 elementos). Este checkpoint de halt95 no reentrena el modelo: repaqueta y cuantiza sus pesos. Los expertos enrutados se cuantizan a INT4 con grupo de 128 simetrico usando GPTQ sobre pesos rotados, con calibracion propia de halt95 (296 filas de texto, 1.011.210 tokens, mayoritariamente de datasets publicos de chat, codigo, tool calling, matematicas y JSON, con respuestas finales generadas por Qwen4-35B-A3B BF16). Las proyecciones `q_b_proj`, `o_proj` y `linear_gate` de las capas 1 a 41 usan los bytes FP8 block-128 originales de Tencent en `Hy4.1-flash-INT4`. Las tablas Engram van en FP8 con una escala por fila y se mantienen en RAM de host fijada durante el servicio.

El resto de componentes (capa 0, otras proyecciones de atencion, expertos compartidos, proyecciones latentes, routers, indexadores, normas, embedding, lm_head y codificador de vision) permanecen en BF16, con algunos tensores pequenos en F32 (hiper-conexion, attention sink, proyecciones del indexador comprimido). El drafter especulativo DFly2.1 tiene 5 capas: sus proyecciones de atencion y MLP se cuantizan a INT4 g128 simetrico, mientras que `q_a`, `kv_a`, `kv_b`, correccion de logits, compuertas de fusion, cabeza de confianza y normas quedan en BF16. No se detalla en la informacion disponible el dataset de pretraining del modelo base ni si hubo RLHF/DPO.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagenes como opcion (pipeline image-text-to-text; desactivado por defecto, se activa con `--vision` o `VISION=1`).
- Razonamiento con modo "thinking" activado y esfuerzo alto por defecto.
- Escritura de codigo en Python, C++, SQL y otros lenguajes.
- Matematicas y generacion de JSON estructurado.
- Tool calling y conversaciones con resultados de herramientas.
- Casos de agente y registros de agente (agent logs) empleados en la calibracion, lo que indica soporte para flujos multietapa.
- Contexto largo de hasta 262.144 tokens con KV cache en FP8.
- Decodificacion especulativa mediante el drafter DFly2.1.

## Casos de uso
- Asistente de chat en ingles y chino: el modelo soporta conversaciones multi-turno de hasta 262K tokens con KV pool de 609.398 tokens en 4x RTX 3090, suficiente para dos sesiones completas simultaneas o cuatro de 131K.
- Analisis de codigo sobre repositorios grandes: el contexto de 262K permite cargar varios archivos y preguntar sobre ellos; la calibracion incluye Python, C++, SQL y otros lenguajes, y el drafter acelera la generacion de codigo.
- Razonamiento matematico y resolucion de problemas: modo thinking con esfuerzo alto por defecto; adecuado para tareas que requieren cadena de razonamiento visible.
- Agentes con tool calling: el modelo se calibro con datos de tool calling, JSON de herramientas y logs de agente, por lo que encaja en pipelines de agente con llamadas a funciones.
- Atencion al cliente automatizada en chino e ingles: ventana de 262K para historial extenso y conversaciones con resultados de herramientas; en servidor OpenAI-compatible expone 8 solicitudes concurrentes (16 con `--swarm` experimental).
- Procesamiento de documentos con imagenes: activando `--vision` el modelo acepta imagen y texto, util para extraer informacion de capturas o documentos escaneados.
- Despliegue local en laboratorios con 4x RTX 3090: alternativa a clusteres A100/H100 para evaluar un MoE de 220B en contexto largo; reporta 133,2 tok/s en decodificacion de una corriente con 4K y 113,5 tok/s con 262K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Si se ofrecen metricas de rendimiento de inferencia y de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| GPUs de prueba | 4x RTX 3090 (24 GB) |
| Decodificacion, una corriente (4K / 262K) | 133,2 / 113,5 tok/s |
| Decodificacion, 8 concurrentes (ocho conversaciones de 16K) | 404,2 tok/s (suma) |
| Prefill con prompt de 100K | 4.082 tok/s |
| Contexto maximo | 262K |
| KV pool | 609.398 tokens (2 sesiones completas o 4 de 131K) |
| Con `--swarm` (experimental) | 16 peticiones concurrentes, KV pool de 542.135 tokens |

Fidelidad frente al modelo BF16 (38 textos fijos, 95.639 tokens, divergencia KL media por token en nats, limite inferior calculado sobre los 20 tokens mas probables):

| Modelo comparado | KL todos los textos | 31 textos cortos (9.623 tokens) | 7 textos largos (86.016 tokens) | Misma primera eleccion |
|---|---:|---:|---:|---:|
| Este pack | 0,234 | 0,100 | 0,248 | 88,2 % |
| Release INT4 de Tencent | 0,246 | 0,114 | 0,261 | 87,9 % |
| BF16 con embedding movido un paso de redondeo | 0,134 | 0,054 | 0,143 | 92,5 % |

## Requisitos de hardware
- VRAM: el checkpoint ocupa 142 GiB, por lo que con overhead de ejecucion requiere 4 GPU de 24 GB como minimo en la configuracion probada.
- GPUs recomendadas segun la informacion: 4x RTX 3090 (Ampere, sm86); el autor enlaza una matriz de hardware adicional en el repositorio de Merlin.
- No cabe en una unica GPU consumer.
- Despliegue: motor Merlin 3.0.3.3 o superior (`./setup.sh --model hy4.1flash`), que levanta un servidor OpenAI-compatible en `127.0.0.1:8000`. Aunque el repo esta etiquetado con libreria `vllm`, no se documenta en la info disponible un despliegue con vLLM estandar, llama.cpp, Ollama o TGI.
- Se recomienda fijar `min_p` 0.1 junto a temperatura 0.9 y top_p 1 (valores de Tencent); sin `min_p` aparecen palabras chinas aisladas en texto ingles.
- Las tablas Engram (FP8) residen en RAM de host fijada, por lo que se necesita memoria de sistema adicional no cuantificada en la info disponible.
- Throughput y latencia: 133,2 tok/s por corriente en 4K y 113,5 tok/s en 262K; 404,2 tok/s agregados con 8 peticiones; prefill de 4.082 tok/s con 100K en 4x RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Hy4.1-flash-W4A16-Merlin | 220B MoE (INT4 expertos) | 262K | Tencent Hy License 1.0 | safetensors, Merlin 3.0.3.3 |
| Hy4.1-flash (BF16, Tencent) | 220B MoE | no disponible | Tencent Hy License 1.0 | BF16, requiere mas VRAM |
| Hy4.1-flash-INT4 (Tencent) | 220B MoE (INT4) | no disponible | Tencent Hy License 1.0 | FP8/INT4 originales de Tencent, despliegue no detallado |

No se dispone en la informacion proporcionada de datos de rendimiento de terceros ni de otros modelos comparables de mismo tamano o tarea.

## Limitaciones y advertencias
- Estado del proyecto: "testing"; depende del motor Merlin 3.0.3.3, con `--swarm` aun experimental.
- La divergencia KL frente al BF16 es apreciable (0,234) y el modelo es sensible a cambios minimos en los pesos; las metricas KL solo son comparables con pruebas sobre los mismos textos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; se trata de un modelo de lenguaje instructivo de 220B con generacion auto-regresiva.
- Contexto: maximo de 262K tokens, pero en 4x RTX 3090 solo caben 2 sesiones completas simultaneas o 4 de 131K.
- Idiomas: solo ingles y chino; sin garantias en castellano.
- Sin `min_p` 0.1 aparecen palabras chinas aisladas en texto en ingles, lo que afecta a la calidad percibida si se sirve sin Merlin.
- Licencia Tencent Hy License 1.0: revisar restricciones de uso comercial en el archivo LICENSE antes de produccion.
- La vision esta desactivada por defecto y las tablas Engram consumen RAM de host fijada, que debe dimensionarse aparte de la VRAM.
- El tamano del repositorio es 152,7 GB; prever espacio en disco y tiempo de descarga/verificacion.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/halt95/Hy4.1-flash-W4A16-Merlin
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Release INT4 de Tencent: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.3/benchmarks/2026-12-24/Hy4.1-Flash-BENCH-CARD.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.3/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Hy4.1-flash-W4A16-Merlin/blob/main/LICENSE
