# karwin7664/AX-NemoChonk-Flash-422B-Pruned-FITQ

## Resumen

AX-NemoChonk-Flash-422B-Pruned-FITQ es una cuantización mixta estratégica en formato FITQ 1.0 del checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario karwin7664. Se trata de un modelo MoE de gran escala (422B parámetros nominales, 24B activos según el identificador del checkpoint base) al que se ha aplicado primero una poda de anchura por neuronas muertas en 16 subcapas MoE tempranas y después una cuantización trellis de precisión mixta con un presupuesto objetivo de 3,35 bits por peso.

El problema que resuelve es el de desplegar un MoE de 422B en hardware asequible: el contenedor final ocupa 150,227 GB en disco (139,91 GiB) y los pesos de texto en GPU suman 139,890 GiB, lo que permite ejecutarlo íntegramente en VRAM con 2x 80 GB o con offload híbrido GPU+CPU en 2x 24 GB. Está construido específicamente para el motor CUDAXceed (mistral5) y no incluye visión ni MTP (multi-token prediction), que deben aportarse como sidecar externo.

Es relevante ahora porque demuestra un pipeline reproducible de poda más cuantización con verificación criptográfica completa (56.945 tensores verificados, hashes SHA-256 publicados) sobre un modelo frontera de tipo MoE, aunque con adopción nula en el momento de la ficha (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta mistral5), con capas de atención densa, atención lineal, MLP y expertos compartidos |
| Parametros totales | 422B nominales en el checkpoint base; 350,170B de pesos empaquetados verificados en el artefacto de texto |
| Parametros activos | 24B (según el identificador A24B del modelo base) |
| Longitud de contexto | No disponible (la model card no la declara) |
| Tipos de cuantizacion | FITQ 1.0 trellis: t6, t4, t3p5, t3, plain8, exact, int8row (sin t2 ni t2p5); bpw objetivo 3,35 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | other (derivada de mistralai/NemoChonk-Flash-422B-A24B-Preview; ver LICENSE.md incluido) |
| Formato de pesos | FITQ 1.0 (contenedor único `model.fitq`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE mistral5 con 512 expertos enrutados por capa MoE y anchura intermedia nativa de 7168 en cada experto. La primera etapa del pipeline elimina neuronas muertas por anchura en 16 subcapas MoE tempranas (índices raw L05 a L40), manteniendo anchuras alineadas a 128 y dejando intactas las capas densas en BF16 antes de cuantizar: por ejemplo L05 pasa de 7168 a 2560, L16 de 7168 a 1792, L28 a 3072 y L40 a 7040. La propia model card reporta una autoverificación MXFP4 round-trip sobre L5.E0.w2 con error máximo absoluto 0,0e+00, lo que respalda la afirmación de poda sin pérdida.

La segunda etapa es FITQ 1.0 (fitq v1.0.2) con `--bpw 3.35 --prefer-speed --cards 2 --quality fast`: conserva atención densa, atención lineal, MLP y proyecciones de expertos compartidos en t6 (trellis de 6 bits), protege `lm_head` y `mixer` en plain8, promociona automáticamente 48 tensores diminutos de atención e indexación a exact, guarda `tok_embeddings.weight` en int8row y reparte los expertos enrutados entre t4 (2.560), t3p5 (17.408) y t3 (16.896). Usa transformadas Hadamard rotatorias (rht=true, had_block_in=1024, had_block_out=128, tp_safe=2). La calibración empleó un corpus de 7 dominios con 436 filas de 2048 tokens (agentic 0,20, code 0,16, chat 0,15, multilingual 0,14, stem 0,13, raw_anchor 0,12, structured 0,10). No consta información sobre datos de entrenamiento, RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en inglés, coreano, chino y japonés.
- Código y tareas STEM, favorecidas por la mezcla de dominios usada en la calibración (code 0,16 y stem 0,13).
- Escenarios agénticos, uno de los dominios ponderados en la calibración (agentic 0,20).
- Precisión mixta orientada a velocidad (`--prefer-speed`) con decodificación especulativa mediante drafter MTP externo (sidecar GGUF mistral5_mtp o nemochonk).
- Soporte de offload híbrido GPU+CPU con fijación de expertos calientes en VRAM mediante `fitq_stats.json`.
- Capacidades de visión y MTP no incluidas en el artefacto (`--vision omit --mtp omit`).
- Soporte de tool calling: no disponible explícitamente en la model card.

## Casos de uso

- Inferencia de un MoE de 422B en clúster pequeño: los 139,890 GiB de pesos en GPU caben en 2x A100 80GB sin paginación a RAM, adecuado para equipos con un solo nodo de dos aceleradores.
- Despliegue en estaciones con 2x RTX 4090 o 2x RTX 3090: el offload híbrido con `fitq_stats.json` mantiene en VRAM los expertos más activos según los conteos de activación por experto.
- Generación asistida con decodificación especulativa: emparejando un sidecar MTP (por ejemplo MTP-VTQ-mixed-160g.gguf vía `--drafter`) se reduce el coste por token, relevante dado el tamaño del modelo.
- Evaluación de pipelines de cuantización: el repositorio incluye checksums SHA-256 de `model.fitq`, pesos y firma, y un recibo de verificación con 56.945 tensores, útil como caso de estudio reproducible de FITQ 1.0.
- Investigación en poda de MoE: la tabla de anchuras podadas en 16 capas (de 7168 hasta 1792) sirve como referencia de hasta dónde se puede recortar cada subcapa sin degradación verificada en MXFP4.
- Servicio multilingual en mercados asiáticos: cubre inglés, coreano, chino y japonés en un único modelo, con calibración que asigna 0,14 a multilingual.
- Distribución de expertos por EP/TP en dos GPUs: el motor mistral5 particiona expertos enrutados por índice entre GPUs (`--stages 0,1`), permitiendo CPU-only como alternativa con `vx serve`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de verificación interna del artefacto: `max_abs_err = 0.000000e+00` en la autorprueba MXFP4 de L5.E0.w2, proxy LDLQ de `lm_head` de 5,497e-06, 0 reejecuciones por truncamiento en 52 capas y 140.994.560 escalas FP16 finitas. No hay MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al modelo base no cuantizado.

## Requisitos de hardware

- VRAM: 139,890 GiB de pesos de texto en GPU; el contenedor en disco ocupa 150,227 GB (139,91 GiB).
- Configuración completa en VRAM: 2x 80 GB (por ejemplo 2x A100 80GB) con TP+EP nativo (`--stages 0,1`), sin paginación a RAM del host.
- Configuración con offload: 2x 24 GB (2x RTX 3090 o 2x RTX 4090) en modo híbrido GPU+CPU con fijación de expertos calientes vía `fitq_stats.json`.
- Servidor: `vx serve model.fitq --stages 0,1 --host 127.0.0.1 --port 8080`; con drafter MTP añadir `--drafter /ruta/MTP-VTQ-mixed-160g.gguf`.
- Opciones de despliegue: exclusivamente el motor CUDAXceed (mistral5) y herramientas `fitq`; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF ni safetensors.
- Restricción de sharding: `fitq verify` informa de compatibilidad TP=1 nativa porque anchuras podadas como 1792 no son divisibles por 2 * had_block_in; el particionado por experto (EP) de mistral5 no se ve afectado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-NemoChonk-Flash-422B-Pruned-FITQ | 422B totales, 24B activos; 350,170B empaquetados | No disponible | FITQ 1.0 / CUDAXceed mistral5 | other | 0 descargas, 0 likes |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales, 24B activos | No disponible | Checkpoint upstream BF16 | No disponible | Modelo base en Hugging Face |
| Otros MoE cuantizados de escala comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables con datos en la información proporcionada; la única referencia segura es el checkpoint base del mismo autor upstream, que conserva todos los expertos sin podar y sin cuantización FITQ 1.0.

## Limitaciones y advertencias

- Licencia "other" heredada del modelo base: es imprescindible revisar LICENSE.md antes de cualquier uso comercial; no se detallan aquí los términos concretos.
- Al ser una cuantización derivada, la calidad frente al checkpoint BF16 no está medida con benchmarks públicos; solo existe verificación numérica de integridad y de la poda.
- El artefacto omite visión y MTP; sin un sidecar MTP externo compatible no hay decodificación especulativa.
- El formato FITQ 1.0 solo es utilizable con CUDAXceed/mistral5 y las herramientas fitq; no es portable a vLLM, llama.cpp, Ollama o TGI.
- La compatibilidad TP nativa es TP=1; el escalado requiere particionado por experto (EP) del motor mistral5.
- El requisito de VRAM (139,890 GiB) obliga a al menos 2x 80 GB para ejecución íntegra en GPU; en 2x 24 GB el rendimiento depende del offload y no se publican cifras de latencia.
- Riesgo de alucinación y sesgos: no hay documentación específica del autor del artefacto; deben evaluarse por separado sobre el modelo base.
- Cobertura de idiomas limitada a en, ko, zh y ja; no se declara soporte de español.
- Adopción nula del repositorio (0 descargas, 0 likes) y fecha de creación del 25 de diciembre de 2026: se recomienda validar los hashes publicados antes de confiar en el artefacto.

## Enlaces

- https://huggingface.co/karwin7664/AX-NemoChonk-Flash-422B-Pruned-FITQ
- https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Ficheros del repositorio: model.fitq, model.fitq.sha256, fitq_stats.json, tekken.json, config.json, params.json, LICENSE.md
