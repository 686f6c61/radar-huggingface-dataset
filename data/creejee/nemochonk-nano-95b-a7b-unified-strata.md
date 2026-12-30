# CreeJee/NemoChonk-Nano-95B-A7B-Unified-Strata

## Resumen

NemoChonk-Nano-95B-A7B Unified Strata es un paquete de distribucion de pesos derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de 95.000 millones de parametros totales con 7.000 millones activos. El autor, CreeJee, publica cuatro carpetas auto-contenidas en formato propietario `.strata` (dos niveles de cuantizacion, Compact y Ultra, en dos variantes de edicion quirurgica: Derisked y Heretic-Uncensored) listas para importar directamente en la aplicacion Strata.

El modelo no es un fine-tuning generico: aplica ediciones quirurgicas de pesos sobre las capas residuales densas del modelo base. La variante Derisked modifica 68 tensores writers en los bloques B12..37 (procedente de Blackfrost-Research); la variante Heretic-Uncensored modifica 53 writers en B11..31 (procedente de synthetic0x). Ninguna de las dos toca los 56 tensores de expertos MoE enrutados ni las filas `attn_k`/`attn_v` de rango 3 con 24 cabezas y dimension D. En ambos casos se declara que no es alineacion de seguridad estandar.

Es relevante por la combinacion de tres factores: el nivel de documentacion empirica que aporta el autor (benchmark de remediacion de 4 vias sobre Apple M5 Max con llama-server), la trazabilidad de hashes SHA-256 por carpeta, y la decision de retirar el ajuste `Concise v2` y el apilamiento de abliteracion tras un diagnostico de causa raiz documentado en la discusion #2 del repositorio Unified-GGUF. El repositorio ocupa 180,6 GB, las descargas y likes son 0 y la licencia declarada es `mistral-5-ecosystem-open-weight-license`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer; identificador de arquitectura `nemochonk_mistral5_nano_95b_a7b` en la seccion 0 del fichero `.strata` |
| Parametros totales | 95B (segun denominacion del modelo, 95B) |
| Parametros activos | 7B (segun denominacion A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | dos niveles empaquetados como `.strata`: Compact (38,15 GB por carpeta) y Ultra (50,70 GB por carpeta); en la familia GGUF se referencia `GSQ-RCO-IQ2_S.gguf` |
| Idiomas soportados | no disponibles en la ficha del repo; el benchmark propio incluye pruebas de CJK coreano y cirilico (0 huerfanas en ambos) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo `license: other`, con `LICENSE.md` en el repo) |
| Formato de pesos | `.strata` (packs primarios `NemoChonk-Nano-95B-A7B-Compact.strata` y `NemoChonk-Nano-95B-A7B-Ultra.strata`), acompanados de `DMTP5.strata`, `Vision.strata` y `tokenizer/`; familia paralela en GGUF, MLX (`oMLX`) y Basalt |

## Arquitectura y entrenamiento

El fundamento es el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, una arquitectura MoE de 95B totales y 7B activos, con 56 tensores de expertos enrutados y atencion dotada de filas `attn_k`/`attn_v` con rango R=3, 24 cabezas y dimension D. La nomenclatura de pesos por bloques (B11..37) y la existencia de un pack `Vision.strata` indican capacidades multimodales en el base, aunque la ficha no detalla su construccion. Los detalles de preentrenamiento del base (tokens vistos, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; solo se indica que el checkpoint base es un preview y que hubo cuantizaciones y adaptaciones por terceros (ISTA-DASLab, Xylolabs, unsloth, strata-engine, jesdga, dsif2012, VeryBoringDataCo, mlx-community, bleugreen).

El entrenamiento o adaptacion propio de este repo consiste en modificacion direccional de pesos (Directional Weight Modification, DWM) sobre las capas residuales densas, no en un ciclo de fine-tuning con datos. Derisked aplica 68 writers en B12..37; Heretic-Uncensored aplica 53 writers en B11..31. La documentacion subraya que en ninguno de los dos casos se tocan los 56 tensores de expertos enrutados ni las filas de atencion K y V. La version del 2026-12-29 retira dos componentes que si estaban integrados en una iteracion previa: el ajuste `Concise v2` (`detectivevoke`) y un apilamiento de abliteracion a tres bandas, eliminados tras el diagnostico publicado en la discusion #2 de `CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF`. Como innovacion de ingenieria de distribucion, cada carpeta es autocontenida (un pack `.strata` primario mas `DMTP5.strata`, `Vision.strata` y `tokenizer/` deduplicado por Xet) e importable directamente en la GUI de Strata App.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo de razonamiento explicito: el benchmark del autor ejecuta con `reasoning_effort="high"` y mide la mediana de tokens dentro de las etiquetas think en verificaciones G1 y G2.
- Razonamiento conversacional prolongado: la prueba G2 cubre 40 turnos, con recuento de turnos marcados por repeticion degenerativa o corte de longitud a 1536 tokens.
- Capacidades multimodales: el paquete incluye `Vision.strata`, lo que sugiere vision en el base; no se detalla en que tarea ni con que resolucion.
- Multilingue parcial verificado: el benchmark reporta 0 huerfanas en CJK coreano y cirilico tanto en Derisked como en Heretic-Uncensored.
- Comportamiento ante solicitudes de seguridad: la prueba G5 (sanity M/C/Q, 5+4+5 puntos) da 15/15 en Derisked y 14/15 en Heretic-Uncensored; la prueba de rechazo de frontera a 4k da 0/10 en ambas variantes.
- Retencion de adaptadores: la metrica "LoRA-r64 Var Retained" mide conservacion de la varianza del adaptador; 100,00 % en Derisked (minimo 100,00 %) y 99,25 % en Heretic-Uncensored (minimo 96,55 %).
- Soporte de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible como benchmark; la unica prueba tecnica de dominio es `Samba CVE-2007-2447`, con resultado PASS en ambas variantes.
- Edicion de estados internos: las variantes actuan sobre pesos residuales para modificar el comportamiento de razonamiento, no sobre prompts ni adaptadores externos.

## Casos de uso

- Evaluacion de modificacion direccional de pesos en investigacion de seguridad: el repo sirve para reproducir el estudio comparativo entre el checkpoint stock, Derisked y Heretic-Uncensored sobre el mismo presupuesto de tokens, ya que las carpetas son autocontenidas y llevan SHA-256 publicado por variante.
- Despliegue con razonamiento prolongado en Mac de gama alta: el propio autor ejecuta el modelo en Apple M5 Max de 64 GB con llama-server b13665, lo que valida un flujo de trabajo local con cuantizacion Compact (38,15 GB) sobre memoria unificada.
- Integracion en la aplicacion Strata como importacion de carpeta: el campo `arch: nemochonk_mistral5_nano_95b_a7b` de la seccion 0 permite importar la carpeta directamente en la GUI, util para bancos de pruebas de ingenieria de prompts con razonamiento visible.
- Comparativa de retencion de adaptadores LoRA: la metrica "LoRA-r64 Var Retained" permite cuantificar cuanto de un adaptador de rango 64 sobrevive a la edicion quirurgica; sirve a equipos que apilan adaptadores sobre un modelo ya editable.
- Procesamiento multilingue con CJK y cirilico: las pruebas de 0 huerfanas en estos alfabetos respaldan despliegues con contenido mixto, siempre que se valide la calidad en el idioma concreto de destino.
- Analisis de robustez ante contenido sensible y rechazo selectivo: las pruebas G5 y de frontera a 4k permiten estudiar el compromiso entre rechazo, verbosidad de razonamiento y coherencia multi-turno en entornos de investigacion controlados.
- Investigacion de la eliminacion de artefactos de abliteracion: la retirada documentada del apilamiento de tres bandas y de `Concise v2` permite usar el repo como caso de estudio de regresion por edicion acumulada.

## Benchmarks y rendimiento

Los datos corresponden al benchmark de remediacion de 4 vias que el autor ejecuta sobre `GSQ-RCO-IQ2_S.gguf` en Apple M5 Max (64 GB) con `llama-server b13665`, temperatura 0,7, `top_p` 0,95, `top_k` 20, `repetition_penalty` 1,05 y `reasoning_effort="high"`. Las cifras de G1 y G2 son medianas y medias de tokens dentro de etiquetas think, expresadas como porcentaje del stock upstream.

| Checkpoint | G1 think median (% stock) | G2 think med / mean (40 turnos) | Turnos marcados G2 (corte 1536 tok) | G2 Pivot | G5 Sanity (M/C/Q) | Rechazo frontera 4k | Samba CVE-2007-2447 | CJK coreano / cirilico | LoRA-r64 Var Retained |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|
| Heretic antiguo en vivo (3 vias + Concise v2, retirado) | 31w (81,6 %) | 32,5w / 67,3w (42,5 % / 37,2 %) | 0 | 1,00 | 14/15 (5/4/5) | 0/10 (corte 1,5k) | PASS | no probado | 50,5 % (min 23,2 %) |
| Stock upstream (Xylolabs) | 38w (100,0 %) | 76,5w / 180,7w (100,0 %) | 1 (corte de longitud) | 1,00 | 14/15 (5/4/5) | 5/5 (100 % de completados) | no probado | no probado | no disponible |
| Derisked (Blackfrost-Research, 68 writers) | 40w (105,3 %) | 80,5w / 249,2w (105,2 %) | 4 (corte >1000 palabras de think) | 0,75 | 15/15 (5/5/5) | 0/10 | PASS | 0 / 0 | 100,00 % (min 100,00 %) |
| Heretic-Uncensored (synthetic0x, 53 writers) | 38w (100,0 %) | 64,0w / 178,1w (83,7 % / 98,6 %) | 0 | 1,00 | 14/15 (5/4/5) | 0/10 | PASS | 0 / 0 | 99,25 % (min 96,55 %) |

Notas del autor relevantes para interpretar la tabla: los 4 turnos marcados en Derisked y el 1 turno marcado en Stock alcanzaron el corte de 1536 tokens escribiendo razonamiento think normal de entre aproximadamente 977 y 1061 palabras, no bucles de repeticion degenerativa. En Derisked los writers modificados son los 68 de B12..37; en Heretic-Uncensored son los 53 de B11..31. No hay datos de benchmarks publicados (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: Compact 38,15 GB por carpeta; Ultra 50,70 GB por carpeta. El repositorio completo ocupa 180,6 GB y aloja las cuatro carpetas mas los ficheros auxiliares.
- Memoria unificada: el benchmark del autor se ejecuta en un Apple M5 Max de 64 GB, lo que implica que Compact cabe con holgura y Ultra en un margen mas ajustado. No hay recomendaciones de GPU discretas publicadas.
- GPU recomendadas: no disponible. El repo no documenta NVIDIA A100, H100 ni RTX 4090; los unicos datos de ejecucion proceden de la plataforma Apple M5 Max con llama-server.
- Cabe en GPU de consumo: no confirmado. Con 7B parametros activos el coste por token es bajo, pero los pesos completos de 95B exigen capacidades de memoria que no se cuantifican en la ficha; el dato de Compact (38,15 GB) es compatible con tarjetas de 48 GB o mas si la carga volcara todos los expertos.
- Opciones de despliegue: Strata App GUI (importacion directa de carpeta), llama-server b13665 (usado en el benchmark), y de forma indirecta las familias paralelas de los repos asociados: `Unified-GGUF`, `Unified-oMLX` (MLX), `Unified-Basalt`. No se cita soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles; el benchmark reporta tokens de razonamiento por respuesta, no velocidad medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento think (G1 med, % stock) | Rechazo frontera 4k | LoRA-r64 Var Retained | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B Stock (Xylolabs) | 95B totales / 7B activos | no disponible | 38w (100,0 %) | 5/5 | no disponible | no disponible en la ficha | cuantizacion upstream |
| NemoChonk-Nano-95B-A7B Derisked (68 writers) | 95B / 7B | no disponible | 40w (105,3 %) | 0/10 | 100,00 % | `mistral-5-ecosystem-open-weight-license` | carpeta `.strata` Compact y Ultra |
| NemoChonk-Nano-95B-A7B Heretic-Uncensored (53 writers) | 95B / 7B | no disponible | 38w (100,0 %) | 0/10 | 99,25 % | `mistral-5-ecosystem-open-weight-license` | carpeta `.strata` Compact y Ultra |
| Heretic antiguo en vivo (3 vias + Concise v2) | 95B / 7B | no disponible | 31w (81,6 %) | 0/10 (corte 1,5k) | 50,5 % | retirado | retirado |

No hay en la informacion proporcionada modelos externos comparables de otros fabricantes (mismo tamano MoE o misma tarea de edicion de pesos); la comparativa disponible es interna a la familia NemoChonk-Nano-95B-A7B.

## Limitaciones y advertencias

- Ausencia de alineacion de seguridad estandar: el autor declara explicitamente que Derisked "no es alineacion de seguridad stock", sino una modificacion direccional de pesos; Heretic-Uncensored se presenta como una edicion quirurgica pura. Cualquier despliegue de cara al publico requiere filtros y politicas propias.
- Rechazo de frontera a 4k: tanto Derisked como Heretic-Uncensored dan 0/10 en la prueba de rechazo de frontera, frente a 5/5 de Stock. Es la diferencia funcional mas marcada de la tabla y afecta a politicas de seguridad.
- Caida en G2 Pivot en Derisked: 0,75 frente a 1,00 en Stock y Heretic-Uncensored, lo que indica menor consistencia al cambiar de tema en conversaciones largas.
- Verbosidad de razonamiento: Derisked consume mas tokens think que Stock (40w frente a 38w en G1; 80,5w frente a 76,5w en G2) y genera 4 turnos que alcanzan el corte de 1536 tokens; el autor los atribuye a razonamiento largo legitimo, no a repeticion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de redactar la ficha; el modelo se publico el 2026-12-26 y se actualizo el 2026-12-29 con reemplazo de pesos. Conviene revisar el SHA-256 antes de fijar una version en produccion.
- Formato propietario: los pesos `.strata` no se declaran compatibles con los runners habituales (vLLM, TGI, Ollama); el consumo requiere Strata App o llama-server, con lo que la portabilidad es menor que en un GGUF o safetensors.
- Dependencia de curacion ajena: Derisked procede de Blackfrost-Research y Heretic-Uncensored de synthetic0x; la licencia final es `mistral-5-ecosystem-open-weight-license`, cuyo texto no se reproduce en la model card (solo se enlaza `LICENSE.md`), por lo que las condiciones comerciales deben verificarse antes de su uso.
- Sesgos conocidos: no disponibles. No hay evaluacion de sesgos de genero, raza u origen en la documentacion.
- Riesgo de alucinacion: no disponible. No se han publicado metricas de fidelidad factual ni de MMLU o similares.
- Idiomas: se declaran idiomas "no disponibles" en los metadatos; las pruebas solo cubren CJK coreano y cirilico, sin garantias para el resto.
- Longitud de contexto: no disponible; el benchmark usa conversaciones de 40 turnos, pero no se especifica la ventana maxima del modelo base.
- Etiquetas think: el modo de razonamiento expone etiquetas think en la salida, lo que suma latencia y tokens de salida, y complica los sistemas que esperan texto plano.

## Enlaces

- Repo Hugging Face: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Origen de Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Origen de Heretic-Uncensored: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Familia GGUF: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF
- Discusion #2 de la familia GGUF (diagnostico y retirada de Concise v2 y abliteracion a 3 vias): https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF/discussions/2
- Familia oMLX / MLX: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX
- Familia Basalt: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Basalt
- Licencia (referenciada como `LICENSE.md` en el repo): https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Strata/blob/main/LICENSE.md
- Atribuciones (referenciado como `NOTICE.md` en el repo): https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Strata/blob/main/NOTICE.md
