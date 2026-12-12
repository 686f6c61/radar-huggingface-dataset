# kindlingai/Qwen3.8-Flash-Next-exlr8

## Resumen

Qwen3.8-Flash-Next-exlr8 es una cuantización del modelo multimodal Qwen3.8-Flash-Next (clase `Qwen4ExpForConditionalGeneration`), publicada por kindlingai en el formato propietario exlr8 v2. No es un modelo nuevo, sino un empaquetado de pesos optimizado para dispositivos con memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), servido mediante el motor propio `kindlingai/gr8`. El repositorio ocupa 289,5 GB e incluye los expertos enrejados (trellis) a tres anchos K2, K3 y K4, además de pesos densos, torre de visión, cabezal de vocabulario, borrador MTP y un borrador especulativo DFlash en Q4_0.

El modelo base es un MoE multimodal híbrido de 48 capas de texto (36 de atención lineal Gated DeltaNet y 12 de atención completa GQA-12 con indexador disperso QSA por bloques de 4), 512 expertos enrutados con top-10 más un experto compartido con compuerta por capa, embeddings y LM head no atados de 248.320 tokens, y una torre de visión de 27 capas. La particularidad de esta publicación es que los expertos se almacenan en tres anchos trellis seleccionables en tiempo de carga (`bit200`, `bit300`, `bit400`), lo que permite ajustar el tamaño residente y la fidelidad respecto a BF16 sin cambiar de repositorio.

Su relevancia es doble: por un lado, demuestra una técnica de cuantización extrema (2 a 4 bits por peso en los expertos) con métricas de divergencia KL publicadas frente al modelo en BF16; por otro, está atada a un ecosistema de inferencia muy concreto (gr8 sobre GB10) y a un formato que exige redondeo E4M3 en el cargador, por lo que no es un artefacto intercambiable con llama.cpp, vLLM u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal MoE: 48 capas de texto (36 Gated DeltaNet de atención lineal + 12 GQA-12 de atención completa con indexador disperso QSA bloque-4), 4 hyper-connections de bajo rango (4 × 2560, rango 320), torre de visión de 27 capas, borrador MTP de 1 capa |
| Parametros totales | no disponible (no se publica el recuento agregado; 512 expertos enrutados top-10 + 1 experto compartido por capa) |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados más experto compartido por capa; sin cifra agregada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrejados en trellis K2 / K3 / K4 (perfiles `bit200`, `bit300`, `bit400`); densos y vocabulario en MXFP8 (exlr8 nativo); PLE L001 en `nf4_row`; borrador DFlash en Q4_0; torre de visión, MTP y resto de densos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (densos, visión, vocabulario), ficheros de expertos trellis propios, `ple/exlr8-ple-L001.bin`, `drafter/dflash.q4_0.pack` |

## Arquitectura y entrenamiento

El modelo base combina atención lineal y atención completa: 36 de las 48 capas de texto usan Gated DeltaNet (atención lineal con estado recurrente), mientras que las 12 restantes emplean GQA con 12 cabezas y un indexador disperso QSA por bloques de 4, aplicado en las capas 3, 7, ..., 47. Sobre esa columna vertebral se añaden cuatro hyper-connections de bajo rango (4 × 2560 con rango 320), una tabla de Per-Layer Embedding (PLE) de 2/3-gramas de 320.001.536 × 160 en BF16 en la capa 1, 512 expertos enrutados con top-10 y un experto compartido con compuerta por capa, embeddings y LM head independientes de 248.320 tokens, un borrador especulativo MTP de una capa de atención completa y una torre de visión de 27 capas con MRoPE 3D intercalado.

Esta publicación no entrena nada: cuantiza los expertos enrutados y compartidos de las capas 0 a 47 al códec `pmcgx` con anchos trellis K2, K3 y K4, y deja intactos en BF16 los densos, el vocabulario, el borrador MTP, la torre de visión y la tabla PLE. La innovación técnica clave es el requisito de redondeo E4M3: el codificador buscó únicamente sobre valores redondeados a FP8 E4M3 (round to nearest even, saturante), de modo que un decodificador EXL3 estándar o cualquier cargador que omita ese redondeo lee pesos mediblemente peores de los mismos bytes. La versión v0.4 reempaqueta 364 proyecciones densas y el `lm_head` a MXFP8 nativo y recodifica la fila PLE L001 de BF16 a `nf4_row` (82 bytes/fila, 26,24 GB frente a 102,40 GB), reduciendo el conjunto en 80,03 GB. La v0.3 añadió el borrador especulativo paralelo por bloques DFlash en Q4_0 (523,8 MB), con paridad greedy byte a byte y aceleraciones del 38 % en código y del 61-66 % en tareas estructuradas y de conteo en decodificación de un solo flujo.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline `image-text-to-text`.
- Entrada multimodal de imagen: torre de visión de 27 capas en BF16 con MRoPE 3D intercalado, activable con `GR8_QW38_VISION=1` en el motor gr8.
- Razonamiento y decodificación especulativa: borrador MTP de una capa (hasta `--mtp 0..3`) para concurrencia multi-flujo y borrador DFlash en Q4_0 para decodificación de un solo flujo.
- Capacidades de código y tareas estructuradas o de conteo, según las aceleraciones medidas con DFlash (+38 % en código, +61-66 % en estructuradas/conteo).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Caché de prefijos y sesiones KV en SSD con `O_DIRECT` (`KV_STORE=ssd:...`), útil para conversaciones largas persistentes.

## Casos de uso

- Despliegue en DGX Spark o ASUS GX10: el modelo está empaquetado para memoria unificada de clase GB10 y se sirve con `./gr8 qw38` a TP=1 hasta TP=4, repartiendo los expertos por caja (30,3 / 15,2 GB por caja en `bit200` con TP=1 / TP=2).
- Asistente conversacional con imagen: la torre de visión permite responder preguntas sobre capturas, diagramas o documentos escaneados en un flujo image-text-to-text, con el contexto gestionado por la caché KV en SSD.
- Servicio de un solo flujo con baja latencia: el borrador DFlash en Q4_0 acelera la decodificación greedy con paridad byte a byte, adecuado para autocompletado o generación de código interactiva.
- Atención al cliente multi-turno: la combinación de caché de prefijos en NVMe y decodificación especulativa MTP permite mantener sesiones largas y concurrentes sobre el mismo nodo.
- Generación de código en pipelines internos: el perfil `bit300` mantiene una KL media de 0,0124 frente a BF16 y un top-1 del 96,34 %, suficiente para tareas de completado y transformación de código donde no se requiere fidelidad absoluta.
- Investigación en cuantización extrema: los tres perfiles publicados con KL media/mediana y perplejidad en WikiText-2 permiten estudiar la curva calidad-tamaño de un MoE multimodal de 512 expertos sin reentrenar.
- Escalado horizontal en clúster pequeño: con `GR8_PTAB=2` y `bin/g6layout` se puede cambiar el ancho de tensor-parallel en caliente entre TP=1 y TP=4, útil para laboratorios que comparten nodos entre varios experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí publica métricas de fidelidad de cuantización (KL frente a BF16 y perplejidad en WikiText-2 sobre 65.536 posiciones de test), que se recogen a continuación:

| Perfil | bpw enrutados | Tamano residente | Expertos por caja (TP=1 / TP=2) | KL media / mediana (model-written) | Top-1 (model-written) | KL media / mediana (wikitext) | PPL wikitext (ref. 3,729) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bit200` | 2,00 | 46,4 GB | 30,3 / 15,2 GB | 0,0537 / 0,00743 | 92,60 % | 0,2177 / 0,0557 | 3,845 (+3,11 %) |
| `bit300` | 3,00 | 61,5 GB | 45,4 / 22,7 GB | 0,0124 / 0,00157 | 96,34 % | 0,0796 / 0,0178 | 3,737 (+0,23 %) |
| `bit400` | 4,00 | 76,6 GB | 60,5 / 30,3 GB | 0,0046 / 0,00054 | 97,70 % | 0,0373 / 0,0081 | 3,723 (-0,17 %) |

El tamaño residente incluye todos los expertos enrutados y compartidos de las capas 0-47 al ancho del perfil más 16,0 GB de pesos BF16 (densos, vocabulario, MTP y visión; 15,1 GB sin visión). El borrador DFlash añade 0,52 GB cuando se carga. La tabla PLE L001 (102,4 GB) se transmite desde NVMe local y no computa en el residente.

## Requisitos de hardware

- VRAM o memoria unificada: 46,4 GB (`bit200`), 61,5 GB (`bit300`) o 76,6 GB (`bit400`) en residente, más 0,52 GB si se carga el borrador DFlash. La tabla PLE L001 (102,4 GB) requiere almacenamiento NVMe local rápido.
- Hardware objetivo: dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), en configuraciones de una a cuatro cajas.
- GPU de centro de datos (A100, H100) o consumer (RTX 4090): no hay soporte documentado en la información disponible; el motor gr8 está descrito específicamente para DGX Spark.
- Opciones de despliegue: exclusivamente `kindlingai/gr8`, con `./gr8 qw38` a TP=1..4, `GR8_PTAB=2` y `bin/g6layout` para escalado en caliente, `KV_STORE=ssd:...` para caché KV y `GR8_QW38_VISION=1` para visión. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo aceleraciones relativas del borrador DFlash (+38 % en código, +61-66 % en tareas estructuradas y de conteo) con paridad greedy byte a byte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-exlr8 (este) | MoE 512 expertos top-10, 48 capas de texto, multimodal | no disponible | Trellis K2/K3/K4 + MXFP8 + nf4_row + Q4_0 | qwen-community-1.0 | gr8 sobre GB10 |
| Qwen/Qwen3.8-Flash-Next (base) | misma arquitectura, pesos BF16 | no disponible | BF16 | qwen-community-1.0 | no disponible |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 K2/K3/K4 | no disponible | gr8 |
| kindlingai/glm-5.3-flash-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 K2/K3/K4 | no disponible | gr8 |

Las alternativas más directamente comparables son el modelo base en BF16 (misma arquitectura, sin pérdida de cuantización) y las otras dos publicaciones exlr8 de kindlingai, que comparten formato de bytes y cargador. No se dispone de datos de rendimiento de tareas estándar (MMLU, HumanEval, GSM8K) para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- El formato exige redondeo a FP8 E4M3 (round to nearest even, saturante) de cada valor producido por el códec trellis antes de aplicar los vectores laterales. Un decodificador EXL3 estándar, o cualquiera que omita el redondeo, lee pesos mediblemente peores de los mismos bytes.
- Dependencia total del motor `kindlingai/gr8` y del hardware GB10: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y complica la integración en infraestructura existente.
- El repositorio ocupa 289,5 GB y la tabla PLE L001 (102,4 GB) se transmite en streaming desde NVMe; el almacenamiento local rápido es un requisito práctico, no opcional.
- Los perfiles de menor ancho degradan la fidelidad: `bit200` baja el top-1 al 92,60 % y sube la perplejidad en WikiText-2 un 3,11 %; `bit300` y `bit400` son las opciones razonables para producción.
- Las cifras de tamaño y velocidad publicadas se midieron en la v0.3 o anteriores; la v0.4 cambia el empaquetado de densos y PLE, por lo que pueden no ser directamente extrapolables.
- Los `set_id` distinguen conjuntos de pesos entre versiones: las recetas `gr8` fijan la revisión `0734c70fe395f663812b8d6ca1d18bf1855eb125` o anterior, y mezclar revisiones puede producir cargas inconsistentes.
- Idiomas soportados y sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplican los riesgos habituales de un modelo generativo multimodal.
- Licencia `qwen-community-1.0` (etiquetada como `other`): conviene revisar el fichero LICENSE del repositorio antes de cualquier uso comercial, ya que las condiciones no se detallan en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/Qwen3.8-Flash-Next-exlr8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor de inferencia gr8: https://github.com/kindlingai/gr8
- Documentación de Qwen3.8 en gr8: https://github.com/kindlingai/gr8/blob/main/docs/QWEN38.md
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Receta para 1× DGX Spark: https://github.com/kindlingai/recipes/tree/main/qwen3.8-flash-next/dgx-spark/1x/exlr8-gr8
- Publicación hermana GLM-5.3 exlr8: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Publicación hermana GLM-5.3-Flash exlr8: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
