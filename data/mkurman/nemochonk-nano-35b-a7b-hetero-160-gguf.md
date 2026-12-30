# mkurman/nemochonk-nano-35b-a7b-hetero-160-GGUF

## Resumen

NemoChonk-Nano-35B-A7B-Hetero-160 GGUF es una distribucion cuantizada para llama.cpp del modelo multimodal mkurman/nemochonk-nano-35b-a7b-hetero-160. Combina un tronco MoE hibrido GDP/DSA de 40 bloques con 4.480 expertos, una cabeza MTP (multi-token prediction) de una capa integrada en el propio fichero y un codificador de vision Pixtral de 30 capas con adaptador de patch-merge. El autor empaqueta los tres componentes en 22,64 GiB, lo que permite ejecutar vision, texto y decodificacion especulativa simultaneamente en una sola GPU de 24 GB.

La arquitectura es un MoE disperso con 34.238.187.695 parametros totales y aproximadamente 7B activos por token (denominacion A7B), con enrutado heterogeneo por capa: el numero de expertos varia entre bloques segun un array de 41 elementos. Los expertos enrutados se conservan en MXFP4 sin perdida y el resto del tronco, atencion y expertos compartidos en Q8_0. El codificador de vision se distribuye en BF16.

Es relevante ahora porque reduce el huella de un modelo de 95B-A7B (63,28 GB) a 22,64 GiB manteniendo alineacion con el profesor: 85,21% de acuerdo Top-1 y 3,198 de perplejidad en held-out. Ademas, la cabeza MTP integrada permite decodificacion especulativa sin duplicar memoria de embeddings, con una aceptacion Top-1 del 66,77%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido GDP/DSA con tronco heterogeneo de 40 bloques + cabeza MTP de 1 capa (bloque 41) + vision encoder Pixtral de 30 capas con adaptador patch-merge |
| Parametros totales | 34.238.187.695 |
| Parametros activos | 7B (denominacion A7B; no se detalla el desglose exacto) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 16384`, pero no se especifica el limite oficial) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, sin perdida), Q8_0 (tronco, atencion, expertos compartidos), BF16 (mmproj de vision) |
| Idiomas soportados | en |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (llama.cpp); mmproj separado en GGUF BF16 |

## Arquitectura y entrenamiento

El tronco es un MoE disperso de 40 bloques con 4.480 expertos enrutados distribuidos de forma heterogenea: cada capa tiene un numero distinto de expertos (`nemochonk.expert_count` es un array de 41 enteros `uint32`, con valores como 176, 144, ..., 184, 120 en el tronco y 160 en la capa MTP). El bloque 41 es una cabeza MTP de 160 expertos que actua como borrador especulativo de una capa, compartiendo `tok_embd` y `output` en VRAM. El modelo emplea atencion GDP/DSA segun la nomenclatura del autor; no se detalla en la informacion disponible la composicion exacta de los datos de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO.

La innovacion principal del empaquetado GGUF es el soporte de arrays de expertos por capa (`n_expert_arr` / `n_expert_layer(il)`), necesario porque el numero de expertos no es uniforme. Cuando se ejecuta sin `--spec-type draft-mtp`, llama.cpp omite la carga del bloque 41 mediante `TENSOR_SKIP`, reduciendo el peso activo a unos 18,92 GiB (mas 3,14 GiB de mmproj si se carga vision). El codificador de vision Pixtral admite imagenes de hasta `max_image_size = 1540`.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con etiquetas think para razonamiento explicito (el autor reporta 83,98% de acuerdo Top-1 en razonamiento `[THINK]`).
- Comprension de imagenes: pipeline `image-text-to-text` con codificador Pixtral y adaptador de patch-merge (diagramas, documentos, capturas).
- Razonamiento multi-paso y soporte de tool calling / function calling (acuerdo Top-1 del 92,17% frente al profesor en tool calling).
- Generacion de codigo (83,49% de acuerdo Top-1 con el profesor en la tarea de coding).
- Conocimiento del mundo (86,38% de acuerdo Top-1 en world knowledge frente al profesor).
- Decodificacion especulativa integrada mediante cabeza MTP: 66,77% de aceptacion Top-1 y 83,74% de recall Top-3, con longitud media de 1,89 tokens por paso.
- Solo ingles: el campo `language` de la model card declara unicamente `en`.

## Casos de uso

- Asistente tecnico multimodal en local: usar `llama-mtmd-cli` con el mmproj BF16 para explicar diagramas de arquitectura, planos o capturas de error en una GPU de 24 GB sin salida a la nube, gracias a que vision + tronco + MTP caben en 22,64 GiB.
- Servidor compatible con OpenAI para equipos pequenos: levantar `llama-server` con `--spec-type draft-mtp --spec-draft-n-max 1` y exponer un endpoint multimodal con decodificacion especulativa, util para prototipos y entornos con requisitos de privacidad.
- Automatizacion de analisis documental con imagenes: procesar capturas de facturas, formularios o paneles y extraer datos estructurados; el modelo combina entrada visual con generacion de texto y soporte de tool calling para emitir JSON.
- Agentes con llamada a herramientas: el 92,17% de acuerdo con el profesor en tool calling lo hace adecuado para flujos de agente con varios pasos donde cada decision debe invocar funciones externas.
- Generacion asistida de codigo en pipelines internos: integrar el servidor llama.cpp como backend de autocompletado o revision de codigo en CI/CD, con la cabeza MTP reduciendo pasos de decodificacion (1,89 tokens por paso frente a 1 en decodificacion autoregresiva simple).
- Evaluacion e investigacion de MoE dispersos: el empaquetado heterogeneo por capa y los datos de alineacion frente al profesor (perplejidad 3,198, KL directa 0,2021) permiten reproducir comparativas de destilacion en hardware de consumo.
- Despliegue en estaciones de trabajo con L40S o RTX 4090: el autor verifico 97,6 tok/s en L40S con `mean len = 1,89` tokens por paso, un rendimiento suficiente para uso interactivo individual.

## Benchmarks y rendimiento

Resultados publicados por el autor para el modelo base (heredados de `mkurman/nemochonk-nano-35b-a7b-hetero-160`):

| Benchmark | Resultado |
|---|---|
| Knowledge-4 (1.056 preguntas, 0-CoT) | 60,23% |
| ARC-Challenge | 87,71% |
| MMLU | 66,32% |
| MMLU-Pro | 43,93% |
| GPQA-Diamond | 33,84% |
| REAP-160 uniforme (referencia) | 48,48% (+11,75% de mejora) |
| Perplejidad held-out vs. profesor 95B-A7B | 3,198 (profesor: 3,259) |
| Forward KL vs. profesor | 0,2021 |
| Acuerdo Top-1 con el profesor | 85,21% |
| Acuerdo Top-1 en tool calling | 92,17% |
| Acuerdo Top-1 en world knowledge | 86,38% |
| Acuerdo Top-1 en razonamiento (etiquetas think) | 83,98% |
| Acuerdo Top-1 en coding | 83,49% |
| Aceptacion Top-1 de la cabeza MTP | 66,77% |
| Recall Top-3 de la cabeza MTP | 83,74% |

## Requisitos de hardware

- Huella total multimodal con MTP: 22,64 GiB, cabe en una GPU de 24 GB (RTX 4090, RTX 3090, L40S, A10G de 24 GB).
- Huella sin MTP activo: unos 18,92 GiB de tronco (mas 3,14 GiB de mmproj si se carga vision).
- Componentes: tronco + MTP en MXFP4/Q8_0 de 19,501 GiB (20,94 GB) y mmproj Pixtral BF16 de 3,144 GiB (3,38 GB).
- Throughput verificado: 97,6 tok/s en L40S con decodificacion especulativa MTP activa (`--spec-draft-n-max 1`) y longitud media de 1,89 tokens por paso.
- Opciones de despliegue: `llama-server` (API compatible con OpenAI) y `llama-mtmd-cli` para vision directa; es necesario un build de llama.cpp con soporte de arrays de expertos por capa (`n_expert_arr` / `n_expert_layer(il)`).
- Latencia estimada en otras GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-35B-A7B-Hetero-160 GGUF | 34,24B totales, ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Vision Pixtral + MTP integrado, 22,64 GiB en 24 GB |
| NemoChonk-Nano-35B-A7B-Hetero-160-text-GGUF | 34,24B totales, ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Variante solo texto + MTP sin mmproj |
| mkurman/nemochonk-nano-35b-a7b-hetero-160 (base) | 34,24B totales, ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Pesos completos; referencia de benchmarks |
| Profesor 95B-A7B citado por el autor | 95B totales, ~7B activos | no disponible | no disponible | 63,28 GB de huella, fuente de destilacion |

No se dispone en la informacion proporcionada de comparativas con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Solo admite ingles (`language: en`); no hay soporte multilingue declarado.
- La licencia es `mistral-5-ecosystem-open-weight-license` con fichero `LICENSE.md`; hay que revisar sus restricciones antes de uso comercial, ya que no es una licencia permisiva tipo Apache 2.0.
- Requiere un build de llama.cpp con soporte de arrays de expertos por capa (`n_expert_arr` / `n_expert_layer(il)`); los builds sin ese parche no cargaran el modelo.
- La model card no detalla el dataset de entrenamiento, el numero de tokens, ni si se aplicaron RLHF o DPO; la transparencia sobre datos es limitada.
- Los benchmarks se han obtenido sin cadena de razonamiento (0-CoT) y contra el propio profesor; no hay evaluacion independiente publicada.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento muy reciente (creado el 30 de diciembre de 2026).
- El contexto efectivo de entrenamiento y las tareas de longitud larga no estan documentadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-GGUF
- Modelo base: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160
- Variante solo texto: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-text-GGUF
- Licencia: LICENSE.md (referenciado en la model card, sin URL directa disponible)
- Papers, blogs o demos adicionales: no disponible
