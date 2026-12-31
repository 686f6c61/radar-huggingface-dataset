# Aisaieve/Ternary-Bonsai-2.5-24B-GGUF

## Resumen

Ternary-Bonsai-2.5-24B-GGUF es una build ternaria de 1,75 bits (bloques PTQ1_0 de 1,58 bpw) publicada por Aisaieve sobre el GGUF ternario del modelo base prism-ml/Ternary-Bonsai-2.5-27B-gguf. Se obtiene podando por profundidad (depth pruning) 8 capas intermedias del modelo docente de 64 capas, dejando 56 capas y aproximadamente 23,85 B de parametros, con copia byte a byte de los pesos y sin entrenamiento de recuperacion. El repositorio incluye tres variantes con voces distintas (v1, n2 Terse y m1p Flat) y un LoRA abliterated emparejado para cada una.

La relevancia practica de esta ficha esta en el compromiso que documenta el autor con datos propios: el archivo v1 ocupa 4,95 GiB (un 11,3 % menos que el docente), decodifica un 21,1 % mas rapido, pero cae 10,2 puntos porcentuales en MMLU y 4,75 pp en HellaSwag respecto al docente. No es un recorte gratuito: el modelo ya no pertenece a la misma distribucion del docente (KLD 0,2545, 78,53 % de acuerdo top-1 en generacion codiciosa) y sus errores de calibracion son notables en v1, con 12,15 % de ECE. La arquitectura es un transformer hibrido con atencion completa en 14 de las 56 capas finales y el resto con atencion alternativa (hybrid attention), orientado a inferencia en dispositivo con llama.cpp.

Este repositorio es un artefacto derivado no oficial de Prism ML: las modificaciones se declaran bajo Apache-2.0 §4(b) y no debe interpretarse como respaldo del proyecto upstream. Su licencia Apache-2.0 y su reducido peso lo hacen util para entornos con VRAM limitada (8 GB), aunque con las advertencias de capacidad y calibracion descritas mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y atencion alternativa (14 de 56 capas con atencion completa; 64 capas y 16 completas en el docente) |
| Parametros totales | 23,85 B (aprox.; segun la model card del derivado; el recount de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario, 1,58 bits por peso en bloques, esquema etiquetado como 1,75-bit; no se probaron bf16, Q8_0 ni Q4 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (exige declarar modificaciones, §4(b)) |
| Formato de pesos | GGUF (safetensors no incluido; libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Ternary-Bonsai-2.5-27B es un transformer hibrido con 64 capas, 16 de ellas con atencion completa, y pesos ternarios PTQ1_0 de 1,58 bits por bloque. El derivado de este repositorio elimina por poda estructurada de profundidad 8 capas intermedias (conjunto 9, 10, 15, 16, 17, 28, 29, 31 en v1), reduciendo la red a 56 capas y 14 capas de atencion completa. Los pesos se copian byte a byte; no hay entrenamiento de recuperacion ni ajuste fino. La nomenclatura "24B" del nombre corresponde a esta configuracion podada, frente a los 26,90 B del docente de 27B.

El autor documenta variantes a partir de la misma malla de 56 capas: n2 (Terse), que elimina de forma adicional la capa 46 y sustituye a la 17; y m1p (Flat), que elimina la 45 y la 46 y sustituye a la 28 y la 29. Las tres comparten presupuesto de borrado (8 capas eliminadas, 56 conservadas, 14 de atencion completa) y difieren en una sola capa entre si. No se realizo RLHF ni DPO en este paso: el derivado hereda las caracteristicas del modelo base, del que la model card no detalla composicion del dataset. Si se declara un ajuste abliterated LoRA emparejado para cada variante, con el objetivo de reducir rechazos, sin detallar el procedimiento.

## Capacidades

- Generacion de texto conversacional en ingles: la model card evalua comportamiento en estilo de rol (RP-Bench, 2,40/5 en v1) y comunicacion multi-turno.
- Razonamiento y conocimiento general, medido en MMLU zero-shot (339/500, 67,80 %) y HellaSwag (848/1204, 70,43 %).
- Tres "voces" estilisticas con identica capacidad: v1 (linea base, 11,6 palabras por frase, uso de guiones largos y 0,17 de dialogo), n2 (Terse, recorta ~47 palabras bajo el mismo prompt, 0,12 de dialogo) y m1p (Flat, frases de 10,3 palabras, ritmo uniforme, sin guiones largos).
- Ejecucion en dispositivo ("on-device") con llama.cpp, pensada para hardware con limite de memoria.
- Compatibilidad con endpoints ("endpoints_compatible" en los tags del repositorio).
- No se documenta soporte de tool calling, uso de agentes, vision ni audio; la informacion disponible no lo confirma.
- Advertencia de calibracion: v1 sobreconfia (16 % de sus errores con confianza ≥0,9; dividir por 1,83 antes de usar la confianza como filtro) y usa T≈1,83; n2 y m1p tienen ECE menor (7,65 % y 7,39 %) con T de 1,52 y 1,44.

## Casos de uso

- Asistentes conversacionales en portatil con GPU de 8 GB: los 4,95 GiB de v1 caben en RTX 4060 Laptop 8 GB (configuracion de referencia del autor), con 34,70 t/s de decodificacion y 584,43 t/s de prefill (pp512) bajo llama.cpp b12262.
- Narracion o escritura creativa con control de ritmo: elegir n2 o m1p segun se necesiten respuestas breves y secas o frases cortas y extaticas, con la misma calidad de conocimiento (MMLU 342/346 frente a 339 en v1, diferencias dentro del ruido).
- Aplicaciones de chat de bajo coste en entornos sin conexion: el modelo solo requiere ingles y un peso de 4,95 GiB, sin dependencias de servidores externos.
- Prototipado de rol o companion IA: v1 es la unica variante con puntuacion RP-Bench (2,40/5) y tasa de bucle/EOS medida; usarlo para ese fin solo con v1.
- Evaluacion de compresion ternaria en investigacion: sirve como caso reproducible de poda estructurada sin recuperacion, con metricas de KLD, acuerdo top-1 y calibracion documentadas para comparar contra otras tecnicas de cuantizacion.
- Filtrado con umbral de confianza: si se usa la probabilidad del modelo para derivar a un modelo mayor, aplicar el escalado de temperatura indicado (T≈1,44–1,52 en n2/m1p, 1,83 en v1) y no emplear v1 para esta tarea por su ECE del 12,15 %.

## Benchmarks y rendimiento

Resultados declarados por el autor (wikitext-2-raw v1 test, i7-12650H, 15,8 GB RAM, RTX 4060 Laptop 8 GB, fork llama.cpp b12262). Las metricas comparan con el docente sin podar y una variante de 22 B.

| Metrica | Docente 27B | 24B v1 | n2 (Terse) | m1p (Flat) | 22B |
|---|---:|---:|---:|---:|---:|
| Capas / parametros | 64 / 26,90 B | 56 / 23,85 B | 56 / 23,85 B | 56 / 23,85 B | 52 / 22,32 B |
| Capas de atencion completa | 16 | 14 | 14 | 14 | 14 |
| Tamano | 5,58 GiB | 4,95 GiB | 4,95 GiB | 4,95 GiB | 4,63 GiB |
| PPL@512×8 | 12,1476 | 11,2064 | 11,4616 | 11,5898 | 11,9528 |
| KLD@512 (docente‖modelo) | — | 0,2545 ± 0,0099 | no disponible | no disponible | 0,3597 ± 0,0117 |
| Acuerdo top-1@512 | 99,951 % (consigo mismo) | 78,53 % | no disponible | no disponible | 74,27 % |
| HellaSwag 1204 | no disponible | 848 (70,43 %) | 852 (70,76 %) | 840 (69,77 %) | 798 (66,28 %) |
| MMLU 500 zero-shot | 390 (78,00 %) | 339 (67,80 %) | 342 (68,40 %) | 346 (69,20 %) | 284 (56,80 %) |
| ECE (cuatro vias, 15 bins) | 7,73 % | 12,15 % | 7,65 % | 7,39 % | no disponible |
| Temperatura de calibracion T | 1,84 | 1,83 | 1,52 | 1,44 | no disponible |
| RP-Bench overall /5 | no disponible | 2,40 | no ejecutado | no ejecutado | 1,70 |
| tg128 (decodificacion) | 28,65 ± 1,37 t/s | 34,70 ± 1,40 t/s | igual | igual | 36,13 ± 1,45 t/s |
| pp512 (prefill) | 414,89 ± 15,40 t/s | 584,43 ± 30,45 t/s | igual | igual | 573,74 ± 44,72 t/s |

Los gaps frente al docente (MMLU −10,2 pp con p = 6,5×10⁻⁷; HellaSwag −4,75 pp) son significativos segun el autor. Las diferencias entre las tres voces (4 items de MMLU, 12 de HellaSwag) se declaran ruido. La PPL no debe usarse para elegir variante (dispersión 0,02–0,03 nats frente a error estandar de ~0,11 con ocho fragmentos de 4.096 tokens).

## Requisitos de hardware

- VRAM o memoria: 4,95 GiB por archivo GGUF (PTQ1_0), mas overhead del runtime; el docente de 27B ocupa 5,58 GiB.
- GPU recomendadas: el autor valido en RTX 4060 Laptop de 8 GB; cabe en tarjetas consumer de 6–8 GB o superiores al ser un modelo de 1,58 bpw.
- Cabe en GPU consumer: si, con 6 GB o mas de VRAM o en modo CPU con 16 GB de RAM (equipo de medida: i7-12650H, 15,8 GB RAM).
- Despliegue: llama.cpp (fork PrismML b12262 como referencia; tags del repositorio incluyen llama.cpp y endpoints_compatible).
- Rendimiento medido en la configuracion indicada: decodificacion 34,70 ± 1,40 t/s (tg128), prefill 584,43 ± 30,45 t/s (pp512) para las tres variantes de 24B; el docente 28,65 t/s y 414,89 t/s; la variante de 22B 36,13 t/s y 573,74 t/s. No se publican latencias extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Capas / atencion completa | Tamano GGUF | MMLU 500 | HellaSwag 1204 | Licencia | Estado |
|---|---|---:|---:|---:|---:|---|---|
| Ternary-Bonsai-2.5-24B v1 (este) | 23,85 B | 56 / 14 | 4,95 GiB | 339 (67,80 %) | 848 (70,43 %) | Apache-2.0 | Podado, sin recuperacion |
| Ternary-Bonsai-2.5-27B (docente) | 26,90 B | 64 / 16 | 5,58 GiB | 390 (78,00 %) | no disponible | no disponible en la info | Referencia upstream |
| Ternary-Bonsai-2.5-22B | 22,32 B | 52 / 14 | 4,63 GiB | 284 (56,80 %) | 798 (66,28 %) | no disponible en la info | Hermano menor |
| n2 Terse / m1p Flat (misma familia) | 23,85 B | 56 / 14 | 4,95 GiB | 342 / 346 | 852 / 840 | Apache-2.0 | Variantes de voz |

La poda de 27B a 24B cuesta ~10 pp en MMLU, pero la familia de 24B se mantiene muy por encima del hermano de 22B (56,80 %) en capacidad de conocimiento con solo 0,32 GiB mas.

## Limitaciones y advertencias

- Degradacion de capacidad real: MMLU −10,2 pp y HellaSwag −4,75 pp respecto al docente; no es una poda sin coste.
- Deriva de distribucion: KLD 0,2545 y acuerdo top-1 del 78,53 %; uno de cada cinco tokens codiciosos difiere del docente.
- Solo ingles; no se documenta soporte multilingue.
- Contexto no declarado; no se debe asumir una ventana larga sin verificar en llama.cpp.
- Calibracion deficiente en v1: 16 % de errores con confianza ≥0,9; temperatura recomendada ~1,83, o usar n2/m1p (T≈1,44–1,52). No usar la probabilidad en bruto como umbral.
- Capacidad y estilo estan desacoplados: n2 y m1p no tienen RP-Bench ni tasa de bucles/EOS medidas, y no deben recibir el comportamiento de rol de v1.
- Ambito de los resultados: todo lo medido aplica solo a PTQ1_0 (1,58 bpw); no se probaron bf16, Q8_0 ni Q4. No extrapolar a esos formatos.
- Procedencia y soporte: repositorio no oficial de Prism ML; no existe respaldo upstream; las modificaciones se declaran bajo Apache-2.0 §4(b).
- Recuento de parametros del repositorio sin verificar; no inferir tamano o VRAM a partir del alcance de ese recuento.
- Solo se ejecuto RP-Bench en v1; las otras dos variantes no tienen evaluacion de comportamiento en conversacion.
- Uso comercial: permitido bajo Apache-2.0 con obligaciones de atribucion y declaration de modificaciones; los pesos heredan ademas las condiciones del upstream, no especificadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-24B-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-gguf (referenciado en la model card)
- llama.cpp: https://github.com/ggml-org/llama.cpp (fork PrismML b12262 usado en las mediciones)
- Technical report del autor (referenciado como §23 en la model card): no disponible como URL en la informacion proporcionada
- Demos y repositorios adicionales: no disponibles en la informacion proporcionada
