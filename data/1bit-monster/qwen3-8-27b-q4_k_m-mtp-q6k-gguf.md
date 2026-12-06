# 1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF

## Resumen

Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF es una cuantizacion GGUF del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario 1bit-MONSTER. Se trata de una cuantizacion k-quant estandar Q4_K_M del tronco completo del modelo, con el bloque de prediccion multi-token (MTP, `blk.64`) fijado en Q6_K para preservar la calidad del cabezal de drafting. El autor la presenta como la receta que utiliza para medir todos sus numeros de velocidad, no como la opcion de maxima fidelidad.

El modelo base tiene 27.320.697.856 parametros (unos 27,3 mil millones) y esta pensado para generacion de texto conversacional. La cuantizacion ocupa 15,73 GiB en disco y esta orientada a ejecucion en iGPU Strix Halo (Radeon 8060S, gfx1151) mediante la ruta GGUF de llama.cpp dentro del motor propietario del autor, aunque el formato GGUF es compatible con el ecosistema estandar.

La relevancia de esta ficha es doble: por un lado documenta una tecnica concreta de cuantizacion selectiva del cabezal MTP para decodificacion especulativa; por otro, el propio autor advierte que el archivo queda por debajo de su umbral de calidad (93,627 % de coincidencia top-1 frente a BF16, con un liston del 95 %) y recomienda alternativas para quienes prioricen fidelidad sobre velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con cabezal de prediccion multi-token (MTP); detalles de la arquitectura base no disponibles |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las pruebas se hicieron con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M para el tronco; Q6_K para el bloque MTP (`blk.64`, 15 tensores, 8 cuantizables) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano en disco | 15,73 GiB |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 16,9 GB |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente la capa de cuantizacion, no el entrenamiento del modelo base. El modelo subyacente es Qwen3.8-27B, un transformer decoder-only de 27,3 mil millones de parametros publicado por Qwen. La innovacion que documenta esta ficha es la presencia de un cabezal de prediccion multi-token (MTP) en el bloque `blk.64`, compuesto por quince tensores de los cuales ocho son cuantizables. Este cabezal actua como borrador (drafter) interno para decodificacion especulativa: propone varios tokens candidatos que el modelo principal verifica en paralelo.

La receta de cuantizacion mantiene el tronco en Q4_K_M uniforme y eleva el bloque MTP a Q6_K, con un coste de 0,08 GiB adicional respecto a un Q4_K_M plano. El autor senala que este incremento no mejora la calidad medible (el instrumento de perplejidad ni siquiera carga el bloque MTP), pero si afecta al comportamiento del drafting. La eleccion de un tronco uniforme Q4_K_M, frente a esquemas de cuantizacion mixta con quantos-i, se justifica porque permite verificar cuatro posiciones de borrador a un coste mucho menor, lo que se traduce en mayor velocidad de decodificacion especulativa y de prefill.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Decodificacion especulativa mediante el cabezal MTP interno (`--spec-type draft-mtp --spec-draft-n-max 3`), con una tasa de aceptacion de borradores del 37,85 % medida en el servidor.
- Compatibilidad con endpoints estandar (etiqueta `endpoints_compatible` en el repositorio).
- Ejecucion mediante llama.cpp en la ruta GGUF del motor 1bit, con soporte para `llama-server` y `llama-bench`.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Inferencia local en hardware Strix Halo: el archivo esta dimensionado (15,73 GiB) para ejecutarse en la iGPU Radeon 8060S con `-ngl 99`, lo que permite desplegar un modelo de 27B en un equipo integrado sin GPU discreta.
- Servicio conversacional de baja concurrencia: con `llama-server -c 4096 -np 1` y decodificacion especulativa activada se obtienen 18,93 tok/s, suficiente para un asistente interactivo de un solo usuario.
- Pruebas de decodificacion especulativa: sirve como banco de pruebas para medir tasas de aceptacion de borradores y comparar el rendimiento del cabezal MTP cuantizado a Q6_K frente a otras configuraciones.
- Evaluacion de compromiso velocidad/calidad: util para equipos que necesiten cuantificar cuanto se pierde (93,627 % top-1, KLD 0,020742) a cambio de velocidad en prefill (560,3 tok/s en pp512) frente a cuantizaciones dinamicas.
- Prototipado de pipelines con contexto de 4K: las pruebas documentadas usan `-c 4096`, por lo que encaja en tareas de resumen o generacion con prompts de hasta unos pocos miles de tokens.
- Referencia para comparativas de cuantizacion: el repositorio incluye una escalera de k-quants medida con el mismo instrumento y la misma referencia BF16, lo que lo hace util como punto de comparacion reproducible en estudios de cuantizacion.

## Benchmarks y rendimiento

Calidad medida con `llama-perplexity` 0.8.0-dev (commit `8a263c4fa`), solo CPU (`-ngl 0`, 16 hilos), sobre `wiki.test.raw`, 16 chunks de 512 tokens (4.080 posiciones puntuadas) contra una referencia BF16 completa de 248.320 tokens de vocabulario:

| Metrica | Valor |
|---|---|
| KLD media | 0,020742 ± 0,000743 |
| Coincidencia top-1 | 93,627 ± 0,382 % |
| PPL(Q) / PPL(base) | 1,007025 ± 0,003702 |
| PPL(Q) media | 7,510092 ± 0,296156 |
| PPL(base) media | 7,457703 ± 0,293709 |
| Cor(ln PPL(Q), ln PPL(base)) | 99,56 % |
| RMS Δp | 3,592 ± 0,144 % |

Velocidad medida en Strix Halo (Radeon 8060S, gfx1151), mismo build:

| Prueba | Resultado | Estado MTP |
|---|---|---|
| pp512 (prefill) | 560,3 ± 65,5 tok/s | no aplica |
| Decodificacion simple | 12,51 tok/s | desactivado |
| Decodificacion con drafting | 18,93 tok/s | activado (`--spec-draft-n-max 3`) |
| Aceptacion de borradores | 335 / 885 = 37,85 % | activado |

Comparativa interna del autor frente a otras cuantizaciones del mismo modelo base:

| Variante | Coincidencia top-1 | KLD media | Tamano | Decodificacion con drafting |
|---|---|---|---|---|
| Este archivo (Q4_K_M + MTP Q6_K) | 93,627 % | 0,020742 | 15,73 GiB | 19,18 tok/s |
| Unsloth UD-Q4_K_M | 95,980 % | 0,009719 | 15,43 GiB | 14,17 tok/s |
| Q5_K_M + MTP Q6_K | 95,833 % | no disponible | 18,23 GiB | no disponible |

Advertencia del autor: `llama-perplexity` registra `unused tensor blk.64.*` quince veces, de modo que la columna KLD no evalua el bloque MTP en absoluto.

## Requisitos de hardware

- VRAM/espacio en disco: 15,73 GiB para el archivo GGUF; el repositorio completo ocupa 16,9 GB.
- GPU de referencia probada: iGPU Radeon 8060S (gfx1151) en plataforma Strix Halo, con `-ngl 99`.
- GPU discretas: no se documentan pruebas en A100, H100 ni RTX 4090; no disponible.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM efectiva (RTX 4080/4090, RX 7900 XTX) o en iGPU con memoria unificada de 16 GB o mas; no verificado por el autor.
- Opciones de despliegue: llama.cpp (ruta GGUF del motor 1bit), `llama-server`, `llama-bench`, `llama-perplexity`; compatibilidad con vLLM, TGI u Ollama no documentada.
- Latencia y throughput: 12,51 tok/s en decodificacion simple y 18,93 tok/s con drafting en Strix Halo; 560,3 tok/s en prefill pp512; tasa de aceptacion de borradores del 37,85 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (top-1 vs BF16) | Tamano | Licencia |
|---|---|---|---|---|---|
| Este archivo (Q4_K_M + MTP Q6_K) | 27,3 B | no disponible | 93,627 % | 15,73 GiB | apache-2.0 |
| Unsloth UD-Q4_K_M (mismo base) | 27,3 B | no disponible | 95,980 % | 15,43 GiB | apache-2.0 |
| Q5_K_M + MTP Q6_K (mismo base) | 27,3 B | no disponible | 95,833 % | 18,23 GiB | apache-2.0 |

No se dispone de datos para comparar con modelos de otros fabricantes de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: 93,627 % de coincidencia top-1 frente al liston del 95 %; el autor lo describe explicitamente como una eleccion de velocidad, no de calidad.
- Inferior a Unsloth UD-Q4_K_M en fidelidad (KLD 0,020742 frente a 0,009719) y en tamano (0,31 GiB mas grande), aunque superior en velocidad de drafting y prefill.
- El instrumento de perplejidad no carga el bloque MTP, por lo que la metrica KLD no refleja el efecto de la cuantizacion Q6_K del cabezal; la calidad del drafting solo se evalua indirectamente mediante la tasa de aceptacion.
- Solo ingles: la etiqueta de idioma del repositorio es `en`.
- Contexto documentado en pruebas limitado a 4.096 tokens; no se especifica la ventana nativa del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base Qwen3.8-27B.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.
- El repositorio tiene 1.100 descargas y 1 like, lo que sugiere validacion comunitaria escasa.
- Las mediciones de velocidad se realizaron en un equipo compartido y el autor toma el maximo de cinco repeticiones, lo que puede sobreestimar el rendimiento sostenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion de variantes Qwen3.8 del autor: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Pagina de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
