# deeplunar/NemoChonk-Nano-95B-256e-top6-MIX-GUQ2K-imat.gguf

## Resumen

NemoChonk-Nano-95B-256e-top6-MIX-GUQ2K-imat es una cuantizacion GGUF agresiva, creada por deeplunar, del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El autor aplica una receta en tres pasos: poda de expertos mediante REAP v2 (de 512 a 256 expertos), reduccion del numero de expertos activos por token (de top-10 a top-6) y una cuantizacion mixta con imatrix que protege las capas mas sensibles a los valores atipicos. El resultado es un fichero de 19,44 GiB con 3,34 bits por peso (BPW) y 50.073.255.567 parametros totales, pensado para equipos con 24-32 GB de RAM DDR4 y GPUs con poca VRAM.

El modelo es relevante porque demuestra una via practica para ejecutar un MoE de gran tamano en hardware de consumo: la reduccion de expertos activos recorta un 40 % las lecturas de memoria DDR4 por token frente a top-10, mientras que la cuantizacion mixta evita los bucles de repeticion que aparecen en configuraciones uniformes Q2_K o IQ2_XS. El autor reporta 17,1 tokens por segundo en decodificacion sobre un equipo con dos GTX 1060 de 6 GB, lo que lo situa como una opcion viable para inferencia local de modelos MoE de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada del modelo base de Mistral AI |
| Parametros totales | 50.073.255.567 (metadatos del Hub); el nombre del modelo indica 95B |
| Parametros activos | A7B segun el nombre del modelo base (7B activos aproximados); no disponible el desglose exacto tras la poda |
| Longitud de contexto | No disponible en la informacion proporcionada; el comando recomendado usa `-c 65536` |
| Tipos de cuantizacion | Mixta: Q5_K (embeddings y salida), Q4_K (atencion, capas densas y bloques de borde), Q3_K (ffn_down_exps), Q2_K + imatrix (ffn_gate_exps y ffn_up_exps en bloques intermedios); 3,34 BPW |
| Idiomas soportados | No disponibles (la model card menciona calibracion con chat en ruso, codigo, SQL, matematicas y tool calling) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 19,44 GiB |
| Expertos | 256 totales, 6 activos por token (top-6) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un MoE de Mistral AI con 512 expertos en el original, reducido a 256 mediante REAP v2. La poda se calibro con renormalizacion de pesos del router a top-8 sobre ejemplos de chat en ruso, codigo (Python, JavaScript, HTML, PowerShell), SQL, matematicas y tool calling. Segun el autor, se retuvo el 95,65 % de la masa del router renormalizada a top-8 (minimo 86,11 %, maximo 99,86 %).

Tras la poda se redujo `expert_used_count` de 10 a 6, con `nemochonk.expert_weights_norm = true` para mantener normalizados los pesos activos restantes. La cuantizacion mixta con imatrix asigna Q5_K a `token_embd.weight` y `output.weight`, Q4_K a atencion, capas densas y bloques de borde (`blk.0..3`, `blk.36..39`), Q3_K a `ffn_down_exps.weight` y Q2_K con imatrix a `ffn_gate_exps.weight` y `ffn_up_exps.weight` en los bloques intermedios (`blk.4..35`). Esta asignacion busca evitar los bucles de valores atipicos en las etiquetas think que aparecen con Q2_K o IQ2_XS uniformes. No se realizo fine-tuning tras la poda ni la cuantizacion.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento con modo de pensamiento (etiquetas think) y presupuesto de razonamiento configurable (`--reasoning-budget`).
- Generacion de codigo en Python, JavaScript, HTML y PowerShell, segun los ejemplos de calibracion.
- Consultas y generacion de SQL.
- Matematicas basicas y aritmetica (el autor reporta aciertos en `17×24=408` y `2.5×1440=3600`).
- Tool calling y function calling (incluido en la calibracion del router).
- Conversaciones multi-turno con contexto largo (el comando recomendado usa 65.536 tokens).
- Capacidad multilingue parcial: la calibracion incluye chat en ruso, aunque el autor advierte de que puede fallar en jerga coloquial rusa poco frecuente.

## Casos de uso

- Inferencia local en equipos de consumo: el fichero de 19,44 GiB cabe en 24-32 GB de RAM DDR4 y permite ejecutar un MoE de gran escala con GPUs de 6 GB mediante descarga parcial de expertos a CPU (`-ot "\.ffn_.*_exps\.=CPU"`).
- Asistente de codigo en el puesto de trabajo: el modelo genera Python, JavaScript, HTML y PowerShell y soporta tool calling, por lo que puede integrarse en editores o agentes locales sin depender de la nube.
- Generacion y revision de SQL: la calibracion incluye SQL y el autor reporta SQL valido en las pruebas, lo que lo hace adecuado para asistentes de consulta sobre bases de datos.
- Razonamiento matematico con modo de pensamiento: con un presupuesto de razonamiento de 1024 o mas tokens, el modelo resuelve operaciones aritmeticas y problemas de varios pasos.
- Chat conversacional multi-turno con contexto largo: la ventana de 65.536 tokens configurada en el comando recomendado permite mantener conversaciones extensas o procesar documentos largos.
- Prototipado de agentes con tool calling: el soporte de function calling y el modo de razonamiento multi-paso permiten construir agentes locales que invocan herramientas.
- Despliegue en servidor llama.cpp: el comando recomendado expone un servidor HTTP (`llama-server`) compatible con endpoints, util para entornos de desarrollo internos.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un equipo de prueba con Intel i9-11900 (8C/16T), 32 GB DDR4-3200, dos GTX 1060 de 6 GB (GPU 0 en PCIe Gen3 x16, GPU 1 en PCIe Gen3 x4), SSD y llama.cpp b13608 con CUDA 12.

| Metrica | Valor |
|---|---|
| Prefill | 54,8 t/s |
| Decode | 17,1 t/s (+20 % frente a 256e top-6 UD-IQ3_XXS) |
| Comprobacion de cascada | Matematicas correctas (17×24=408, 2.5×1440=3600), SQL valido, Python `is_palindrome` con asserts funcionales, sin bucles de repeticion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 19,44 GiB; con descarga de expertos a CPU, la VRAM necesaria se reduce a la de las capas no expertas (atencion, embeddings y capas densas).
- GPUs recomendadas: el autor valida el modelo con dos GTX 1060 de 6 GB; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, el autor lo ejecuta en dos GTX 1060 de 6 GB con reparto `-ngl 99 -ts 0.6,0.4` y expertos en CPU.
- RAM del sistema: disenado para 24-32 GB DDR4; la cache MoE recomendada es `--moe-cache-mib 4096`.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli`), con soporte CUDA; el modelo es GGUF y compatible con endpoints.
- Latencia y throughput: 54,8 t/s en prefill y 17,1 t/s en decode en el equipo de prueba citado.
- Parametros de muestreo recomendados: `--temp 0.4 --top-p 0.95 --min-p 0.05 --repeat-penalty 1.08 --repeat-last-n 256`, con KV cache `q8_0` y contexto de 65.536 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos activos | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-256e-top6-MIX-GUQ2K-imat (este) | 50.073.255.567 (metadatos) | top-6 de 256 | No disponible (comando usa 65.536) | GGUF mixta, 19,44 GiB, 3,34 BPW | mistral-5-ecosystem-open-weight-license | Hugging Face (deeplunar) |
| NemoChonk-Nano-95B-A7B-Preview (base) | No disponible | A7B segun nombre | No disponible | Pesos originales de Mistral AI | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (unsloth, UD-IQ3_XXS) | No disponible | top-10 de 512 | No disponible | GGUF UD-IQ3_XXS, 38,56 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (unsloth) |
| NemoChonk-Nano-95B-256e-top6 UD-IQ3_XXS | No disponible | top-6 de 256 | No disponible | GGUF UD-IQ3_XXS | mistral-5-ecosystem-open-weight-license | No disponible |

La comparativa se limita a variantes del mismo modelo base, ya que no hay datos de modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Puede fallar ocasionalmente en jerga coloquial rusa poco frecuente; el autor recomienda la build UD-IQ3_XXS para un vocabulario general mas limpio.
- El modelo fue podado y cuantizado sin fine-tuning posterior, lo que puede degradar la calidad frente al modelo base.
- Riesgo de bucles de repeticion dentro de las etiquetas think; se recomienda mantener `--repeat-penalty 1.08 --repeat-last-n 256`.
- Para tareas de codigo y matematicas se recomienda un presupuesto de razonamiento de 1024 tokens o mas.
- La cuantizacion a 3,34 BPW implica perdida de precision respecto al modelo original; el autor disena la mezcla de tipos para mitigar valores atipicos, pero no hay evaluaciones estandar que cuantifiquen la degradacion.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados oficialmente ni evaluaciones de seguridad.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/deeplunar/NemoChonk-Nano-95B-256e-top6-MIX-GUQ2K-imat.gguf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizacion de referencia de unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
