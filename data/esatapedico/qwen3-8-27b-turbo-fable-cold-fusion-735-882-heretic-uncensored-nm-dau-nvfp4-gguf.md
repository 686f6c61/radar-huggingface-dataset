# esatapedico/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4-GGUF es una familia de ocho ficheros GGUF derivada del modelo de DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, un tune de 27B denso construido sobre Qwen3.8 que combina las capas Fable, Cold Fusion y Heretic/Uncensored con una fusión 735/882 y capas DPO. El autor de esta ficha, esatapedico, se limita a la parte numérica: convierte el checkpoint NVFP4 original a GGUF y construye una escalera de tamano y precision para las cabezas que mas afectan a la calidad de salida y a la velocidad de decodificacion.

La relevancia tecnica del artefacto esta en el formato: NVFP4 nativo (W4A16 con escalas FP8, group size 16, weight only) sobre un backbone de 448 tensores byte-identico en siete de las ocho variantes, con decodificacion especulativa MTP horneada en cada fichero (no requiere drafter separado) y soporte de la torre de vision original de Qwen3.8. El modelo base es un hibrido denso con Gated DeltaNet mas Gated Attention cada cuarta capa, contexto nativo de 262K tokens y 27.320.698.304 parametros totales.

El resultado es un artefacto orientado a inferencia en GPUs Blackwell (sm_120) mediante llama.cpp, con un rango de 15,15 GB a 21,28 GB por fichero que permite ajustar el equilibrio entre VRAM disponible y fidelidad de las cabezas lm_head, token_embd y MTP. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: Gated DeltaNet mas Gated Attention cada cuarta capa, con cabeza MTP de decodificacion especulativa y torre de vision |
| Parametros totales | 27.320.698.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (262K nativo) |
| Tipos de cuantizacion | NVFP4 nativo (W4A16, escalas FP8, group size 16, weight only) en backbone; cabezas en Q2_K, Q3_K, Q4_K, Q5_0, IQ4_XS, Q6_K, Q8_0 y BF16 segun tier |
| Idiomas soportados | Ingles y multilingue (segun etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ocho tiers); existe repo hermano en safetensors con compressed-tensors NVFP4 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B con una arquitectura hibrida que intercala capas de atencion lineal Gated DeltaNet con capas de Gated Attention cada cuarta capa, lo que reduce el coste de atencion en contextos largos manteniendo 262K tokens de ventana nativa. Incorpora una cabeza MTP (multi-token prediction) que actua como drafter de decodificacion especulativa integrado, de modo que no hace falta un modelo borrador externo. El checkpoint incluye ademas una torre de vision nativa heredada de Qwen3.8, que en el proceso de cuantizacion se mantiene en BF16.

El tune de DavidAU aplica sobre Qwen3.8-27B una fusion 735/882 con las capas Fable, Cold Fusion y Heretic/Uncensored, seguida de capas DPO; el resultado se orienta a reducir los rechazos del modelo y a modificar el estilo de respuesta. La conversion de esatapedico toma el checkpoint NVFP4 (compressed-tensors) y lo traslada a GGUF, manteniendo las capas lineales en NVFP4 y las rutas de atencion lineal, torre de vision, lm_head, embeddings y cabeza MTP en BF16 en el origen de la cuantizacion. Siete de los ocho ficheros comparten un backbone NVFP4 de 448 tensores byte-identico y solo difieren en la precision de lm_head, token_embd y la cabeza MTP; el tier HIGHEST preserva mas precision (256 tensores NVFP4 mas Q8_0 en atencion y SSM, BF16 en token_embd y MTP). No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 262K tokens.
- Razonamiento y respuesta en modo conversacional; el modelo base declara etiquetas think para modos de razonamiento.
- Procesamiento de vision gracias a la torre de vision nativa de Qwen3.8, que se empareja con el proyector original.
- Decodificacion especulativa mediante cabeza MTP integrada, activable con `--spec-type draft-mtp` en llama.cpp.
- Capacidades multilingues segun las etiquetas del repositorio (ingles y multilingue).
- Estilo de respuesta sin censura (Heretic/Uncensored) por el tune del modelo base.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Asistente conversacional de contexto largo: con 262K tokens de ventana se pueden mantener sesiones extensas o procesar documentos completos sin truncar, usando los tiers de 16-17 GB para maximizar velocidad.
- Analisis de documentos extensos con vision: la torre de vision en BF16 permite pasar imagenes junto a texto largo, util para revision de informes, capturas o diagramas en un mismo prompt.
- Generacion de texto creativo sin filtros: el tune Heretic/Uncensored esta pensado para escenarios donde los rechazos del modelo base resultan un obstaculo, como ficcion o guiones con contenido sensible.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: los tiers MID-HIGH (16,91 GB) y HIGH (17,83 GB) caben en VRAM junto con la cache KV, lo que permite servir el modelo en local sin infraestructura de centro de datos.
- Prototipado e investigacion sobre cuantizacion NVFP4: la escalera de ocho tiers con backbone byte-identico sirve para medir el impacto aislado de la precision de lm_head, embeddings y cabeza MTP sobre la perplejidad y la velocidad de decodificacion.
- Aceleracion de inferencia con decodificacion especulativa: al llevar la cabeza MTP horneada, se puede activar `--spec-type draft-mtp` para reducir la latencia de decodificacion en tareas interactivas.
- Evaluacion comparativa de tunes: util para investigadores que quieran contrastar el comportamiento del tune de DavidAU frente al Qwen3.8-27B original en las mismas condiciones de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por tier (tamano decimal del fichero mas cache KV): VERY-LOW 15,15 GB, COMPACT-LOW 15,16 GB, LOW 15,75 GB, MEDIUM 16,60 GB, MID-HIGH 16,91 GB, HIGH 17,83 GB, VERY-HIGH 19,33 GB (unos 18 GiB mas KV), HIGHEST 21,28 GB (19,82 GiB reportados mas KV).
- GPUs recomendadas: Blackwell sm_120 para aprovechar NVFP4 nativo; tarjetas de 24 GB (RTX 4090, RTX 5090, A10G, L4 de 24 GB) cubren los tiers hasta HIGH con holgura y HIGHEST justo; VERY-HIGH y HIGHEST requieren reparto en doble GPU o tarjetas de 24 GB o mas para ejecucion completamente en GPU.
- Cabe en GPU de consumo: si, los tiers VERY-LOW a MID-HIGH caben en tarjetas de 16 GB; VERY-HIGH necesita unos 18 GiB mas KV y en tarjetas de 16 GB hara offload a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de `--spec-type draft-mtp`); el repositorio declara compatibilidad con endpoints. No se documenta soporte en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no se publican cifras concretas; el autor indica que MID-HIGH es la opcion compacta de decodificacion mas rapida esperada en reparto de doble GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4-GGUF (este) | 27,3B densos | 262K | GGUF NVFP4, 8 tiers | Apache 2.0 | MTP integrado, vision, tune sin censura |
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU (base) | 27,3B densos | 262K | safetensors / NVFP4 | Apache 2.0 | Modelo de origen sin conversion a GGUF |
| Qwen3.8-27B-NVFP4-BUDGET-GGUF (repo hermano) | 27,3B densos | 262K | GGUF, 1.107 tensores, sin MTP | Apache 2.0 | Variantes de 14,59-14,72 GB sin cabeza MTP |
| Qwen3.8-27B original | 27,3B densos | 262K | safetensors | no disponible en la informacion | Sin tune Heretic ni cuantizacion NVFP4 |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- El tune Heretic/Uncensored reduce los rechazos del modelo, lo que implica mayor riesgo de generar contenido inapropiado, ofensivo o factualmente erroneo sin advertencia; requiere filtros propios en produccion.
- Riesgo de alucinacion inherente a los modelos de 27B, agravado por el ajuste DPO orientado a estilo y no a verificacion factual.
- El soporte de idiomas declarado es ingles y multilingue sin detalle; el rendimiento en castellano no esta documentado y deberia validarse antes de usarlo en produccion en espanol.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor de la conversion no ofrece garantias sobre la cadena de licencias del tune de DavidAU; conviene verificar los terminos del modelo base antes de uso comercial.
- NVFP4 nativo requiere hardware Blackwell (sm_120) para aprovecharse; en GPUs anteriores el rendimiento puede degradarse o requerir rutas alternativas de llama.cpp.
- Los tiers VERY-HIGH y HIGHEST no caben en GPUs de 16 GB sin offload a CPU, lo que reduce drasticamente el throughput.
- La cabeza MTP esta horneada en los ocho ficheros de este repositorio; las variantes BUDGET y STARVED del repo hermano no la incluyen.
- El repositorio ocupa 255,7 GB en total, por lo que la descarga selectiva de un solo tier es imprescindible en la practica.
- No se documentan resultados de benchmarks ni evaluaciones de sesgo; no hay evidencia publica del rendimiento real frente al Qwen3.8-27B original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/esatapedico/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4-GGUF
- Repositorio safetensors NVFP4: https://huggingface.co/esatapedico/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4
- Repositorio BUDGET GGUF: https://huggingface.co/esatapedico/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-NVFP4-BUDGET-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Sitio del autor de la conversion: https://www.esatapedico.com
