# naiss-se/hemma-inkling-2-mini-v0.8

## Resumen
`naiss-se/hemma-inkling-2-mini-v0.8` es un modelo de razonamiento en sueco desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) mediante un merge de capacidades DARE-TIES sobre `naiss-se/hemma-inkling-2-mini-v0.7`, que a su vez deriva de `thinkingmachines/Inkling-2-Mini` (26,4B parámetros totales y aproximadamente 5,4B activos con capas en bucle de 3 pasadas). El checkpoint se distribuye en formato nativo NVFP4/MXFP8 de un solo shard (~19,5 GB) y está orientado a generación de texto conversacional, razonamiento y uso agéntico en sueco, con inglés como idioma secundario.

La relevancia de esta versión radica en que combina cinco adaptadores abiertos (razonamiento compacto, anti-bucle, escritura fundamentada, uso de herramientas y código) manteniendo el anclaje sueco de v0.7, con el objetivo declarado de mejorar la calidad en sueco sin deriva por SFT fuera de política ni contaminación de idioma inglés. La evaluación interna en Berzelius (1× NVIDIA H200) reporta una mejora de +16,6 puntos porcentuales en un juez pairwise y +0,07 en una rúbrica de klarspråk sueco de 18 prompts, aunque estos resultados no han sido validados en leaderboards públicos externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle de 3 pasadas (inkling2_loop), derivada de thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26,4B (según model card) |
| Parametros activos | ~5,4B (según model card) |
| Longitud de contexto | 16.384 tokens recomendados en el ejemplo de despliegue con vLLM (`--max-model-len 16384`) |
| Tipos de cuantizacion | NVFP4/MXFP8 nativo (8-bit, modelopt); shard único de ~19,5 GB |
| Idiomas soportados | Sueco (sv), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4/MXFP8), compatible con transformers |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura `inkling2_loop` de `thinkingmachines/Inkling-2-Mini`, un transformer con capas en bucle de 3 pasadas que reduce los parámetros activos (~5,4B) frente a los totales (26,4B). Sobre el checkpoint v0.7 se aplicó un merge DARE-TIES en BF16 con densidad 0,78: 145 tensores BF16 fusionados y 1.099 tensores de expertos NVFP4/MXFP8 copiados byte a byte. El anclaje se fijó en 0,85 sobre v0.7 y se fusionaron cinco adaptadores: `schneewolflabs/Inkling2-26B-compact-thinking` (0,25), `Chris0105/Inkling-2-Mini-AntiLoop-LoRA` (0,45), `ian139/inkling-2-mini-grounded-writer-lora` (0,20), `harness-hub/Inkling-2-Mini-hermes-adapted` (0,25) y `harness-hub/Inkling-2-Mini-codex-adapted` (0,25).

No se realizaron pasos adicionales de entrenamiento con GPU más allá de v0.7; el cómputo de merge fue de 45 segundos en Apple Silicon. La model card declara exclusiones explícitas de libros con derechos de autor, resoluciones judiciales de instancia no anonimizadas, decisiones del Defensor del Pueblo sueco (JO), datos personales (PII) y contaminación de benchmarks EuroEval/AstridEval. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset original.

## Capacidades
- Generación de texto conversacional en sueco con registro klarspråk (lenguaje claro administrativo).
- Razonamiento con trazas internas separables mediante el parser `inkling` de vLLM (etiquetas think).
- Uso de herramientas y formato agéntico, incorporado vía el adaptador hermes.
- Resolución de problemas estructurados y código, incorporado vía el adaptador codex.
- Escritura fundamentada con menor tendencia a la alucinación, vía adaptador grounded-writer.
- Mitigación de bucles y repetición en trazas de razonamiento, vía adaptador anti-loop.
- Soporte bilingüe sueco-inglés, con control declarado de deriva hacia inglés.
- Capacidad multimodal de entrada image-text-to-text según los tags del repositorio (pipeline declarado: text-generation).

## Casos de uso
- Atención al ciudadano en administraciones públicas suecas: el modelo está ajustado a klarspråk y puede redactar respuestas claras y gramaticalmente correctas en sueco administrativo con contexto de hasta 16.384 tokens, adecuado para hilos multi-turno con historial.
- Asistentes conversacionales en sueco para servicios internos: la ventana de contexto y el control de deriva hacia inglés permiten mantener conversaciones coherentes sin mezcla de idiomas en producción.
- Agentes con uso de herramientas: el adaptador hermes habilita function calling y formato agéntico, útil para orquestar consultas a APIs o bases de datos en flujos multi-paso.
- Generación de código asistida en entornos suecos: el adaptador codex aporta capacidad de resolución estructurada de problemas y generación de código, integrable en pipelines de revisión o CI/CD.
- Redacción de documentación técnica y administrativa: el adaptador grounded-writer reduce alucinaciones en prosa, adecuado para borradores de informes o resúmenes de documentos largos.
- Evaluación y anotación de datos en sueco: el modelo puede servir como juez o generador de borradores en tareas de anotación lingüística, dado su enfoque en calidad del sueco.
- Investigación académica en PLN sueco: al ser Apache-2.0 y de pesos abiertos, es reutilizable para experimentos de fine-tuning o evaluación comparativa en el ecosistema NAISS/Berzelius.

## Benchmarks y rendimiento

| Benchmark / Metrica | v0.7 | v0.8 | Delta |
|---|---:|---:|---:|
| Juez pairwise con orden intercambiado (gemma-4-31B-it, n=18 prompts × 2 órdenes) | 41,7% (3W/6L/9T) | 58,3% (6W/3L/9T) | +16,6 pp |
| Rúbrica Klarspråk sueco de 18 prompts (juez gemma-4-31B-it) | 4,51/5 (90,2/100) | 4,58/5 (91,6/100) | +0,07 |
| ↳ Språkkänsla & idiom | 4,39 | 4,50 | +0,11 |
| ↳ Trohet & saklighet | 4,56 | 4,67 | +0,11 |
| ↳ Klarspråk | 4,56 | 4,61 | +0,06 |
| ↳ Koncishet & flöde | 4,56 | 4,61 | +0,06 |
| ↳ Grammatik & kongruens | 4,50 | 4,50 | 0,00 |
| sv-open-data (60 ítems Kolada y SCB verificados con RLVR) | 85,0% (51/60) | 85,0% (51/60) | 0,0 |

Nota: todas las cifras son evaluación interna en Berzelius (1× NVIDIA H200) con vLLM y `--reasoning-parser inkling`; el checkpoint no ha sido evaluado en leaderboards públicos externos. El intervalo de confianza de Wilson al 95% para el 58,3% del juez pairwise es [35,8%, 77,9%] con n=18.

## Requisitos de hardware
- VRAM estimada para inferencia: el shard nativo NVFP4/MXFP8 ocupa ~19,5 GB, por lo que se requiere al menos ~24 GB de VRAM para cargar pesos y overhead de contexto; con `--gpu-memory-utilization 0.88` en H200 funciona con holgura.
- GPU recomendadas: NVIDIA H200 (validado en Berzelius), H100, A100 80 GB. En GPUs consumer de 24 GB (RTX 4090) el margen es ajustado y puede requerir reducir `--max-model-len`.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) de forma ajustada; no en GPUs de 16 GB sin cuantización adicional no documentada.
- Opciones de despliegue: vLLM con `--reasoning-parser inkling --trust-remote-code --max-model-len 16384 --gpu-memory-utilization 0.88`; compatible con transformers; no se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; solo se reporta un coste de evaluación de 0,18 H200 GPU-horas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemma-inkling-2-mini-v0.8 | 26,4B totales / ~5,4B activos | 16.384 (recomendado) | Juez pairwise 58,3%; rúbrica 4,58/5 (interno) | Apache-2.0 | Hugging Face |
| hemma-inkling-2-mini-v0.7 | 26,4B totales / ~5,4B activos | no disponible | Juez pairwise 41,7%; rúbrica 4,51/5 (interno) | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / ~5,4B activos | no disponible | no disponible | no disponible | Hugging Face (referenciado) |

No se dispone de datos de benchmarks de los modelos comparables fuera de los reportados internamente para v0.7 y v0.8.

## Limitaciones y advertencias
- Evaluación interna únicamente: los resultados provienen de un juez automático (gemma-4-31B-it) con n=18 prompts y amplio intervalo de confianza; no hay validación en leaderboards públicos.
- Regresiones documentadas: v0.8 pierde en 3 prompts individuales frente a v0.7 (`explain_inflation`, `cultural_swedish_idioms`, `lex_stress_november_tech`).
- Riesgo de alucinación: aunque el adaptador grounded-writer lo reduce, no se han publicado tasas de alucinación medidas.
- Cobertura lingüística limitada a sueco e inglés; no se garantiza calidad en otros idiomas.
- El contexto máximo no está especificado formalmente; el valor de 16.384 tokens proviene del ejemplo de despliegue, no de una ficha técnica.
- Requiere `--trust-remote-code` y código personalizado (`inkling2_loop`), lo que implica revisar el código remoto antes de producción.
- Licencia Apache-2.0 permite uso comercial, pero los adaptadores fusionados deben verificarse individualmente (la model card los lista como Apache-2.0).
- El formato NVFP4/MXFP8 nativo limita la portabilidad a GPUs con soporte de esas precisiones; no se documentan conversiones a GGUF.

## Enlaces
- Hugging Face: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.8
- Modelo base v0.7: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.7
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador compact-thinking: https://huggingface.co/schneewolflabs/Inkling2-26B-compact-thinking
- Adaptador anti-loop: https://huggingface.co/Chris0105/Inkling-2-Mini-AntiLoop-LoRA
- Adaptador grounded-writer: https://huggingface.co/ian139/inkling-2-mini-grounded-writer-lora
- Adaptador hermes: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Adaptador codex: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
