# dakeldani/red-snow-5.3-flash-EXL3

## Resumen

RED-SNOW 5.3 FLASH EXL3 es una cuantizacion EXL3 a 4,0 bits por peso (bpw) del modelo Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16, un fine-tune de red-team de GLM-5.3-Flash. La publica el usuario dakeldani el 25 de diciembre de 2026 y usa la libreria exllamav3 junto con el formato de pesos EXL3 con codebook `mcg` y diseno `TensorFold`. El objetivo no es otro que hacer desplegable un modelo de cerca de 87.800 millones de parametros en memoria de dos DGX Sparks (GB10) con TP=2, manteniendo las capas criticas en BF16.

El modelo conserva la arquitectura MoE del GLM-5.3-Flash original: solo se cuantizan los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`) de las capas 3 a 44 y la capa MTP (45), mientras que atencion, expertos compartidos, MLP denso, embeddings, `lm_head`, normas y torre de vision permanecen en BF16. El contexto soportado en la validacion del autor es de 1.048.576 tokens, con carga en 147-154 s con el digest en cache.

Su relevancia actual radica en que combina un modelo especializado en tareas de seguridad ofensiva autorizada con una cuantizacion de solo 4 bpw y un stack de inferencia especifico para hardware Grace Blackwell (GB10). El pack ocupa 175,7 GB (120 shards safetensors) y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de GLM-5.3-Flash), con capa MTP y torre de vision |
| Parametros totales | 87.811.119.966 (87,8 B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (verificado en el stack TensorFold) |
| Tipos de cuantizacion | EXL3 4,0 bpw, codebook `mcg`, expertos enrutados en 4 bits; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3/TensorFold); 150.226 tensores en 120 shards, ~175,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLM-5.3-Flash, un transformer de mezcla de expertos (MoE). En la cuantizacion se preservan en BF16 la atencion, los expertos compartidos, el MLP denso, los embeddings, el `lm_head`, `eh_proj`, las normas y la torre de vision. Los expertos enrutados (3 proyecciones por capa, 288 expertos totales en las capas 3 a 45) se convierten a 4 bits mediante `exllamav3` v1.6.6 con la receta `experts4.yaml` (target 4,0 bpw, `"*": 16`, expertos a 4). Los ajustes de conversion incluyen `--codebook mcg --head_bits 16 --embed_bits 16 --mtp_bits 4 --vision_bits 16 --cal_rows 250 --cal_cols 2048`, calibracion estandar y cuantizacion directa desde BF16, de modo que los expertos solo se redondean una vez.

No hay informacion disponible sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). El autor si Documenta verificaciones posteriores: 1.618 tensores no-expertos coinciden en sha256 con el original, 148.608 partes de expertos son byte-identicas tras la conversion, `check_layout.py` pasa (37.152 marcadores `.mcg`, sin `.weight` en expertos) y `tensorfold verify` aprueba 4/4 (repeat, drafted, resumed, concurrent). El fidelity panel mide KLD fp64 de 0,014992 entre el BF16 fuente y la cuantizacion, con 96,43% de acuerdo en Top-1.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (comportamiento observado en la validacion; no hay lista oficial de idiomas).
- Razonamiento con modo "thinking on", usado en los benchmarks del autor.
- Soporte de tool calling y llamada forzada a herramientas, verificado en la validacion del motor.
- Procesamiento multimodal de imagen (se valido una peticion con prompt PNG).
- Capa MTP (multi-token prediction) presente en el checkpoint para decodificacion especulativa.
- Fine-tune orientado a tareas de red-team y pentesting autorizado; responde a peticiones que un modelo estandar rechaza, segun el autor.
- Capacidades de agente y multi-step reasoning: no hay evidencia explicita en la informacion disponible, aunque el soporte de tool calling y el contexto de 1M lo hacen viable.

## Casos de uso

- Red-team autorizado y evaluacion de seguridad: el modelo esta afinado para responder a solicitudes de pentesting que un modelo alineado rechaza, y su contexto de 1M permite analizar informes, logs o codigo de auditoria extensos en una sola sesion.
- Analisis de trafico y logs de seguridad: con 1.048.576 tokens de contexto se pueden volcar eventos de IDS, syslog o CloudTrail y pedir al modelo la correlacion de indicadores.
- Generacion de PoCs y pruebas de explotacion en laboratorios aislados: el soporte de tool calling permite orquestar llamadas a frameworks de pentesting (nmap, metasploit, Burp) desde un agente.
- Asistentes de operacion SOC con modo thinking: el razonamiento extendido (`thinking on`) y el contexto largo sirven para triaje y resumen de alertas con cadenas de razonamiento auditables.
- Generacion de codigo de utilidades de seguridad: scripts de parseo, reglas Sigma/YARA o wrappers sobre herramientas existentes, integrables en pipelines via API OpenAI-compatible.
- Revision automatica de codigo con foco en vulnerabilidades: el modelo puede procesar repositorios completos aprovechando la ventana de contexto y los prompts multimodales con capturas de pantalla de interfaz.
- Evaluacion comparativa de mitigaciones: ejecutar el modelo contra un benchmark propio para medir la eficacia de filtros de moderacion o guardrails sobre un modelo no alineado.
- Investigacion academica en seguridad: evaluacion de modelos de red-team en entornos controlados con registro de prompts y respuestas.

## Benchmarks y rendimiento

El autor publica resultados de calidad en su propio catalogo (Sparkdash, 26-12-2026, dos DGX Sparks GB10 con TP=2):

| Categoria | Aprobados | Total | % | IC 95% |
|---|---:|---:|---:|---|
| qa | 149 | 150 | 99,3 | 96,3–99,9 |
| reason | 198 | 200 | 99,5 | 97,2–99,9 |
| arith | 198 | 200 | 99,0 | 96,4–99,7 |
| track | 65 | 86 | 92,9 | 84,3–96,9 |
| Overall | - | - | 97,7 | 95,9–99,1 |

Fidelidad a la fuente BF16 (panel hidden-form, 25 contextos de 2.048 tokens, 51.175 posiciones):

| Metrica | Valor |
|---|---|
| KL divergence (fuente -> cuant) | 0,014992 |
| Top-1 token agreement | 96,43% |
| KL por token (mediana / p95 / p99 / p99,9 / max) | 0,000887 / 0,05466 / 0,21781 / 1,14977 / 4,77395 |

Rendimiento de decodificacion (concurrency 1-4, thinking on, 400 tokens):

| Concurrencia | tok/s por stream | tok/s agregado | TTFT ms |
|---:|---:|---:|---:|
| 1 | 35,41 | 35,41 | 388,8 |
| 2 | 19,25 | 38,05 | 600,8 |
| 3 | 15,63 | 45,99 | 798,9 |
| 4 | 13,63 | 52,76 | 1017,0 |

Prefill (TTFT method, 3 muestras):

| Prompt tokens | Prefill tok/s |
|---:|---:|
| 4.294 | 1.471,78 |
| 8.390 | 1.399,3 |
| 16.579 | 1.360,44 |
| 32.966 | 1.337,25 |
| 65.736 | 1.323,0 |

No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~83,61 GiB por rango en TP=2 (167 GiB totales); el bloque de expertos a 4 bpw reduce el peso de 175,7 GB del repo frente a los ~176 GB en BF16 original.
- GPU recomendadas: dos NVIDIA DGX Sparks (GB10) con TP=2, controlador R580+ y enlace directo entre host. Es el stack validado por el autor.
- En GPU consumer: no cabe; el propio pack de 176 GB y la exigencia de arquitectura GB10 con TP=2 lo hacen inviable en RTX 4090 o similares.
- Opciones de despliegue: TensorFold v1.4.10 con la receta `red-snow-5.3-flash-dgx-spark-tp2`; endpoint OpenAI-compatible en `http://<head>:8888/v1`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan validadas para este formato EXL3/TensorFold.
- Latencia y rendimiento estimados: decodificacion 35,41 tok/s a concurrencia 1, hasta 52,76 tok/s agregados con concurrencia 4; prefill 1.323-1.472 tok/s segun longitud. Carga del checkpoint: 147-154 s con digest en cache, 225 s primera ejecucion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre alternativas comparables (mismo tamano, misma tarea de red-team o mismo formato EXL3 de GLM-5.3-Flash). Los modelos referenciados son ancestros o hermanos dentro de la misma cadena de cuantizacion:

| Modelo | Relacion | Licencia | Disponibilidad |
|---|---|---|---|
| Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16 | Fuente BF16, revision c0a7b6e3 | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash-BF16 | Base original | MIT | Hugging Face |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark | Receta y ensamblador de referencia | MIT | Hugging Face / GitHub |
| dakeldani/red-snow-5.3-flash-EXL3 (este) | Cuantizacion EXL3 4 bpw del fine-tune | MIT | Hugging Face (113 descargas) |

No se han identificado en la busqueda modelos de la misma categoria (red-team + 87B + EXL3) para comparar rendimiento numerico.

## Limitaciones y advertencias

- Modelo de uso ofensivo: el autor declara que RED-SNOW esta disenado para red-team autorizado y responde a peticiones que un modelo alineado rechaza. "You are responsible for how you use it". No apto para despliegue sin guardrails de moderacion propios.
- Riesgo de alucinacion genericamente alto en modelos de este tamano y en modo thinking; los resultados de 97,7% en el catalogo interno no son un benchmark estandar y su protocolo no se describe en detalle.
- Sesgos conocidos: no hay informacion disponible sobre sesgos linguisticos, de genero, geopoliticos o culturales del modelo base ni del fine-tune.
- Cobertura de idiomas: no disponible; la evaluacion del autor es solo en texto en ingles segun el prompt usado.
- Restricciones de licencia: MIT herencia de GLM-5.3-Flash; permite uso comercial y modificacion, pero la cadena de cuantizacion hace referencia a la receta de sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark (MIT) y exllamav3 (MIT), lo que conviene confirmar en cada redistribucion. El autor senala "No TR3 bytes used".
- Diseño extremadamente especializado en hardware: requiere dos DGX Sparks (GB10), driver R580+ y enlace directo; no es portable a vLLM ni a llama.cpp segun la documentacion proporcionada.
- Contexto largo: 1.048.576 tokens declarados y verificados, pero el coste de memoria del KV cache a esa longitud no se documenta en la ficha.
- La cuantizacion de expertos a 4 bits es una sola ronda directa desde BF16; la perdida medida es KLD 0,014992, sin datos publicos comparables para contextualizar si es aceptable en tareas criticas.
- Repositorio con actividad minima (0 likes, 113 descargas, creado y actualizado en un dia): soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/red-snow-5.3-flash-EXL3
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16
- Modelo original GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- TensorFold: https://github.com/ashhart/TensorFold
- Receta de despliegue en dos DGX Spark: https://github.com/dakeldani/red-snow-5.3-flash-dgx-spark-tp2
- Receta de cuantizacion de referencia: https://github.com/sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark
