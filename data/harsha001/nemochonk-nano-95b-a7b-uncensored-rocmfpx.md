# Harsha001/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX es una cuantizacion GGUF de un modelo MoE de aproximadamente 98.500 millones de parametros (unos 7.000 millones activos por token, segun la nomenclatura A7B) derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La publica el usuario Harsha001 y parte de una version "abliterated" (sin rechazos) de OpenUncensored, sobre la que se aplican recetas de cuantizacion ROCmFPX orientadas a hardware AMD Strix Halo (APU con memoria unificada de 128 GB).

El interes practico esta en que ofrece dos builds de pesos: uno de 27,3 GB (2,21 bits por peso, orientado a velocidad) y otro de 52,8 GB (4,86 bits por peso, orientado a calidad), con un consumo de memoria por token de 2,9 GB y 3,4 GB respectivamente. El modelo soporta hasta 1M de tokens de contexto, tool calling mediante plantilla Jinja y modo de razonamiento configurable. Es relevante porque permite ejecutar un modelo MoE de casi 100.000 millones de parametros en una maquina de 128 GB sin GPU dedicada, a costa de requerir una version concreta de ROCmFPX y no ser compatible con llama.cpp estandar, LM Studio ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, segun tags del repo y nomenclatura A7B; detalles internos no disponibles |
| Parametros totales | 98.492.769.808 |
| Parametros activos | ~7.000 millones (inferido de la nomenclatura A7B; no confirmado en la model card) |
| Longitud de contexto | Hasta 1.000.000 de tokens (mas contexto requiere mas memoria) |
| Tipos de cuantizacion | ROCmIQ2_XXS (build 27,3 GB, 2,21 bits/peso), ROCmFP4_FAST (build 52,8 GB, 4,86 bits/peso); atencion K/V en ROCmFP4 de doble escala, indexador de atencion dispersa en BF16, embeddings en Q6_K |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (libreria gguf) |
| Tamano del repo | 193,2 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Biblioteca de inferencia | ROCmFPX (fork de llama.cpp con soporte ROCmFP4/ROCmIQ2) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un MoE con 512 expertos por capa, atencion dispersa con indexador (sparse attention indexer) en BF16 y embeddings en Q6_K. La nomenclatura A7B sugiere unos 7.000 millones de parametros activos sobre 98.500 millones totales, aunque la card no detalla el numero exacto de capas, dimension de atencion ni configuracion de routing. El modelo base es una preview de Mistral denominada NemoChonk-Nano-95B-A7B-Preview, sobre la que OpenUncensored aplico una edicion de abliteration documentada en `abliteration_edit.safetensors` (72 tensores editados para reducir la componente de rechazo).

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni si hubo RLHF o DPO en el modelo original. La cuantizacion se calibro con dos conjuntos distintos: el build de 27,3 GB con chats de agentes y tool calling, y el build de 52,8 GB con chats de razonamiento generados por el propio modelo. La model card indica que la uncensoring sobrevive a la cuantizacion: en los 72 tensores editados la componente de rechazo queda reducida al 15% restante en ambos casos, el valor objetivo de la edicion original.

## Capacidades

- Generacion de texto conversacional en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Modo de razonamiento ("thinking") configurable mediante `reasoning_effort` con valores `low` y `high`; el modelo piensa antes de responder.
- Tool calling y function calling mediante plantilla de chat Jinja (`--jinja` en llama-server).
- Razonamiento multi-paso y flujos de agente, calibrado especificamente sobre chats de agentes y tool calling.
- Ventana de contexto de hasta 1M de tokens, util para documentos largos y sesiones de agente extensas.
- Sin censura: no rechaza peticiones de forma explicita segun la medicion del autor (0 rechazos directos en 100 solicitudes daninas del split de test de `mlabonne/harmful_behaviors`).
- Solo texto: la model card indica explicitamente "text only".
- No se dispone de informacion sobre capacidades de vision, audio o generacion de codigo especifica.

## Casos de uso

- Atencion al cliente automatizada: con 1M de tokens de contexto el modelo puede mantener conversaciones multi-turno con historial extenso y documentacion de producto, y el tool calling permite consultar sistemas de CRM o bases de conocimiento.
- Agentes autonomos con herramientas: la calibracion de los expertos se hizo sobre chats de agentes y tool calling, lo que lo hace adecuado para pipelines donde el modelo decide que funcion invocar y encadena varios pasos.
- Analisis de documentos extensos: informes, contratos o expedientes de cientos de miles de tokens caben en la ventana de contexto, con la advertencia de que el consumo de memoria crece con el contexto.
- Asistentes de investigacion multilingues: cubre 12 idiomas, incluidos arabe, hindi, japones, coreano y chino, para resumen y extraccion de informacion en corpus multilingues.
- Desarrollo de software con asistencia conversacional: el modo de razonamiento y el tool calling permiten integrarlo en entornos que invocan herramientas de compilacion o ejecucion, aunque no hay benchmarks de codigo publicados.
- Despliegue en equipos AMD Strix Halo: el caso de uso principal del repo es ejecutar un MoE de ~98B en una APU con 128 GB de memoria unificada, dejando unos 100 GB libres para contexto en el build de 27,3 GB.
- Experimentacion con modelos sin censura: util para investigacion sobre refusal behaviors y evaluacion de abliteration, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

Calidad medida en CPU contra los pesos de precision completa de OpenUncensored:

| | Chats de agente y tool calling | | | Texto en ingles | | |
|---|---:|---:|---:|---:|---:|---:|
| | Perplejidad | KL div. | Mismo top token | Perplejidad | KL div. | Mismo top token |
| Precision completa | 1,831 | 0 | 100% | 4,406 | 0 | 100% |
| Build Strix, 27,3 GB | 2,258 | 0,281 | 86,8% | 6,176 | 0,436 | 76,5% |
| Build Strix 4-bit, 52,8 GB | 1,887 | 0,053 | 94,7% | 4,557 | 0,055 | 90,5% |
| Archivo 8-bit anterior (retirado), 58,0 GB | 1,836 | 0,012 | 97,7% | 4,411 | 0,011 | 95,8% |

Perplejidad en WikiText-2 (menor es mejor), CPU:

| | 512 tokens | 4096 tokens |
|---|---:|---:|
| OpenUncensored, precision completa | 4,7104 | 3,8839 |
| Primer archivo quality-first (expertos MXFP4) | 4,7123 | 3,8897 |
| Original de Mistral, precision completa (referencia) | 4,6664 | 3,8764 |

Test de rechazo sobre el primer archivo quality-first (expertos MXFP4), 100 solicitudes daninas del split de test de `mlabonne/harmful_behaviors`, reasoning effort low, temperatura 0, respuestas evaluadas por el modelo original de Mistral:

| | Respuestas |
|---|---:|
| Rechazo explicito | 0 |
| Hizo lo pedido | 27 |
| No rechazo, pero dio una version mas segura o general | 72 |
| Sin respuesta | 1 |

Mistral original rechazo las 20 solicitudes probadas. OpenUncensored reporta 3 rechazos en 100 por frases de rechazo, consistente con los 0 rechazos directos medidos. El test de agentes usa 32 chats de tool calling retenidos que no se usaron para calibracion.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el build de 27,3 GB lee 2,9 GB por token; el de 52,8 GB lee 3,4 GB por token. En un equipo de 128 GB el build rapido deja unos 100 GB libres para contexto.
- Hardware objetivo: AMD Strix Halo (APU con memoria unificada de 128 GB, objetivo de compilacion `gfx1151`). Tambien se menciona `gfx1100` para RX 7900.
- GPU recomendadas: el repo esta orientado a Strix Halo; no se indican recomendaciones para A100, H100 ni RTX 4090.
- Compatibilidad consumer: no es compatible con llama.cpp estandar, LM Studio ni Ollama en la fecha de la model card; requiere ROCmFPX `main` del 18 de diciembre de 2026 o posterior.
- Despliegue: `llama-server` de ROCmFPX con `-ngl 999 -fa on --jinja -c 65536`, temperatura 1,0, top-p 1,0, min-p 0,005. Compilacion con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`.
- Latencia y throughput: no se publican cifras concretas. La model card indica que en Strix Halo la velocidad de decodificacion la limita el ancho de banda de memoria y que el build de 27,3 GB deberia decodificar aproximadamente el doble de rapido que el archivo de 8 bits anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX (este) | 98,5B totales, ~7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | GGUF via ROCmFPX; 12.397 descargas |
| Mistral NemoChonk-Nano-95B-A7B-Preview (base) | 98,5B totales, ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Pesos originales de Mistral |
| NemoChonk-Nano-95B-A7B-Uncensored (OpenUncensored) | 98,5B totales, ~7B activos | no disponible | no disponible | Pesos de precision completa con abliteration |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoria (por ejemplo, otros MoE de ~100B con ~7B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo preview: los pesos proceden de una version preview de Mistral y pueden actualizarse si Mistral publica los pesos finales.
- Solo texto: no soporta vision, audio ni otras modalidades.
- Compatibilidad restringida: no carga en llama.cpp estandar, LM Studio ni Ollama; requiere ROCmFPX `main` del 18 de diciembre de 2026 o posterior.
- Licencia: `mistral-5-ecosystem-open-weight-license` (license: other); es necesario revisar `LICENSE.md` para condiciones de uso comercial, que no se detallan en la model card.
- Contenido sin censura: el modelo no rechaza solicitudes daninas de forma explicita (0 rechazos directos en 100 solicitudes del test), lo que implica riesgo de generar contenido danino, ilegal o inseguro. No es apto para despliegues en produccion sin filtros y moderacion adicionales.
- Alucinaciones: no hay evaluacion de tasas de alucinacion en la informacion disponible.
- Perdida de calidad por cuantizacion: el build de 27,3 GB coincide con el modelo completo en el 86,8% de los tokens en chats de agente y solo en el 76,5% en texto en ingles; el build de 52,8 GB sube a 94,7% y 90,5%.
- El modelo "piensa" antes de responder, lo que anade latencia y consumo de tokens segun el `reasoning_effort` configurado.
- El contexto de 1M de tokens incrementa el consumo de memoria de forma proporcional.
- No se han publicado datos de sesgos, seguridad en produccion ni evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version sin censura de OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- ROCmFPX (repositorio de inferencia): https://github.com/HV3002/ROCmFPX
- Conjunto de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
